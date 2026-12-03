# Documentation by phase

Documentation is written while the build happens, not after it. Each phase has a folder here.

| When | What happens | Who |
|---|---|---|
| A task is ticked in `docs/PROJECT_PLAN.md` | Append a line to that phase's `PROGRESS.md` (date, task, tests or evals that prove it, files changed); update `CHANGELOG.md` | project-progress-sync skill |
| A milestone gate passes | Write `PHASE_REPORT.md` for the phase; update the documents the plan lists for that phase (eval report, user manual, brief, ADRs) | doc-writer skill |
| Any Claude Code session ends | `scripts/sync_summary.py` regenerates `docs/project_summary.html` | Stop hook in `.claude/settings.json` |
| Every push | `sync_summary.py --check` fails CI if the summary is stale | CI |

Phase folder contents: `PROGRESS.md` (running log), `PHASE_REPORT.md` (written at the gate), and any phase-specific documents.
