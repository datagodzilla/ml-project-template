"""Rebuild docs/project_summary.html from the plan and the eval harness.

Run after every completed task or milestone (a Claude Code Stop hook does this automatically):
    python scripts/sync_summary.py           # write docs/project_summary.html
    python scripts/sync_summary.py --check   # CI: exit 1 if the page is out of date

The page is generated, never edited by hand. Its inputs are the single sources of truth:
docs/PROJECT_PLAN.md (phases, tasks, deliverables) and the eval harness. Live run reports in runs/
are git-ignored, so measured latency and cost reach this page through docs/EVAL_REPORT.md and the
plan, not directly. Output is deterministic (no clock), so --check can compare byte for byte.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "docs" / "PROJECT_PLAN.md"
OUT = ROOT / "docs" / "project_summary.html"

PHASE_RE = re.compile(r"^### (Phase \d+): (.+)$")
TASK_RE = re.compile(r"^- \[( |x|X)\] (.+)$")


def parse_phases(text: str) -> list[dict]:
    phases: list[dict] = []
    current: dict | None = None
    for line in text.splitlines():
        m = PHASE_RE.match(line)
        if m:
            current = {"name": m.group(1), "title": m.group(2), "done": [], "todo": []}
            phases.append(current)
            continue
        if line.startswith("## ") or line.startswith("# "):
            current = None
            continue
        t = TASK_RE.match(line)
        if t and current is not None:
            (current["done"] if t.group(1).lower() == "x" else current["todo"]).append(t.group(2))
    return phases


def parse_deliverables(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.startswith("| DL-"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows


def eval_summary() -> dict | None:
    try:
        sys.path.insert(0, str(ROOT / "src"))
        from note2concept.baseline import extract
        from note2concept.evaluate import load_gold, report, to_keys
        from note2concept.tools import Toolkit
    except Exception:  # a project without an eval harness still gets a page
        return None
    kit = Toolkit()
    out = {}
    for label, unc in (("Rules, no uncertainty", False), ("Rules + uncertainty", True)):
        preds = [m for nid in kit.note_ids() for m in extract(kit, nid, detect_uncertainty=unc)]
        rep = report(to_keys(preds), load_gold(), kit.vocab)
        out[label] = {"f1": rep["overall"]["f1"], "dangerous": rep["dangerous_flips"]}
    return out


def _esc(text: str) -> str:
    """Escape HTML, then show `inline code` from the plan as <code>."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text))


def project_title(text: str) -> str:
    first = next((line[2:] for line in text.splitlines() if line.startswith("# ")), "Project")
    return first.split(":")[0].strip()


def render(plan_text: str) -> str:
    e = _esc
    title = html.escape(project_title(plan_text))
    phases = parse_phases(plan_text)
    deliverables = parse_deliverables(plan_text)
    evals = eval_summary()
    total = sum(len(p["done"]) + len(p["todo"]) for p in phases) or 1
    done = sum(len(p["done"]) for p in phases)
    sha = hashlib.sha256(plan_text.encode()).hexdigest()[:10]

    phase_html = []
    for p in phases:
        n = len(p["done"]) + len(p["todo"])
        pct = round(100 * len(p["done"]) / n) if n else 0
        nxt = "".join(f"<li>{e(t)}</li>" for t in p["todo"][:4])
        more = f"<li class='muted'>and {len(p['todo']) - 4} more</li>" if len(p["todo"]) > 4 else ""
        phase_html.append(
            f"<section class='phase'><div class='ph'><h3>{e(p['name'])}: {e(p['title'])}</h3>"
            f"<span class='pct'>{len(p['done'])}/{n} tasks · {pct}%</span></div>"
            f"<div class='bar' role='img' aria-label='{pct}% complete'><div style='width:{pct}%'></div></div>"
            + (f"<ul>{nxt}{more}</ul>" if p["todo"] else "<p class='muted'>All tasks complete.</p>")
            + "</section>"
        )

    rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r[:6]) + "</tr>" for r in deliverables)
    eval_html = (
        "".join(f"<tr><td>{e(k)}</td><td>{v['f1']:.2f}</td><td>{v['dangerous']}</td></tr>" for k, v in evals.items())
        if evals
        else "<tr><td colspan='3'>No eval harness found.</td></tr>"
    )
    run_html = "<p class='muted'>Measured latency and cost per report: see docs/EVAL_REPORT.md (from Phase 1).</p>"

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} Summary</title>
<style>
:root{{--ink:#14202B;--paper:#F7F6F2;--amber:#F5C451;--cobalt:#2F5BD3;--muted:#4B5563;--rule:#D9D6CE;--card:#FFFFFF}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--ink:#EDEBE6;--paper:#14202B;--muted:#B8C2CC;--rule:#33424F;--card:#1B2A37}}}}
:root[data-theme="dark"]{{--ink:#EDEBE6;--paper:#14202B;--muted:#B8C2CC;--rule:#33424F;--card:#1B2A37}}
body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif}}
main{{max-width:960px;margin:0 auto;padding:32px 16px 64px}}
h1{{font:500 36px/1.1 Newsreader,Georgia,serif;margin:0 0 8px}} h2{{font-size:20px;margin:32px 0 12px}} h3{{font-size:16px;margin:0}}
.muted{{color:var(--muted)}} code{{font-family:'JetBrains Mono',monospace;font-size:13px}}
.overall .bar,.phase .bar{{height:10px;background:var(--rule);border-radius:5px;overflow:hidden;margin:8px 0}}
.bar div{{height:100%;background:var(--cobalt)}}
.phase{{background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:14px 16px;margin:10px 0}}
.ph{{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}} .pct{{color:var(--muted);font-size:14px}}
ul{{margin:6px 0 0 18px;padding:0}} li{{font-size:14px}}
.table{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:14px}}
th,td{{text-align:left;border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}}
</style></head><body><main>
<h1>{title} project summary</h1>
<p class="muted">Generated from <code>docs/PROJECT_PLAN.md</code> (sha {sha}) by <code>scripts/sync_summary.py</code>. Do not edit by hand.</p>
<div class="overall"><strong>{done} of {total} planned tasks complete</strong>
<div class="bar" role="img" aria-label="{round(100 * done / total)}% complete"><div style="width:{round(100 * done / total)}%"></div></div></div>
<h2>Phases</h2>{"".join(phase_html)}
<h2>Quality</h2>
<div class="table"><table><thead><tr><th>Evaluation (gold set)</th><th>F1</th><th>Dangerous flips</th></tr></thead>
<tbody>{eval_html}</tbody></table></div>{run_html}
<h2>Deliverables</h2>
<div class="table"><table><thead><tr><th>#</th><th>Deliverable</th><th>Location</th><th>Audience</th><th>Phase</th><th>Status</th></tr></thead>
<tbody>{rows}</tbody></table></div>
</main></body></html>
"""


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true", help="exit 1 if the summary is out of date")
    args = p.parse_args()
    page = render(PLAN.read_text())
    if args.check:
        if not OUT.exists() or OUT.read_text() != page:
            print("docs/project_summary.html is out of date: run python scripts/sync_summary.py", file=sys.stderr)
            return 1
        print("project_summary.html is up to date")
        return 0
    OUT.write_text(page)
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
