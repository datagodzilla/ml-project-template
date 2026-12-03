# <Project name>

<One line: what it does, for whom.> Plan and spec: @docs/PROJECT_PLAN.md · Design: @docs/DETAILED_DESIGN_SPEC.md

## Commands
- Tests: `python -m pytest -q`
- Lint and types: `ruff check . && mypy src`
- Eval gate: <command>
- Project summary: `python scripts/sync_summary.py` (`--check` in CI)

## Rules that always apply
- Anthropic-first: Messages API, tool use, structured outputs, caching, Batches, MCP, Agent SDK, Claude Code; other frameworks only with an ADR.
- Spec-driven and test-driven: no code without a spec entry and a failing test tagged with its requirement id.
- Evals and guardrail tests are tests: CI fails on any of them.
- Every "always/never" rule is a hook, deny rule or validation, with a test proving it blocks.
- Synthetic or de-identified data only; no PII/PHI in logs; keys in `.env` (never committed).
- Every claim carries its evidence (source id, span, exact text).

## Documentation as you build
- Task done: tick it in the plan, add a row to `docs/phases/phase-N/PROGRESS.md`, add a `CHANGELOG.md` entry (project-progress-sync skill).
- Milestone passed: write `docs/phases/phase-N/PHASE_REPORT.md` and update that phase's documents (doc-writer skill).
- `docs/project_summary.html` is generated; never edit it.
