# <Project name>: Technical Design One-Pager

Owner: <name> · Version <x.y> · Full detail: `docs/PROJECT_PLAN.md`

Keep this to one printed page. Every line should help an engineer or interviewer understand the design in two minutes.

**Problem.** One or two sentences: who struggles, with what.

**Solution.** One or two sentences: what the system does and its key guarantee.

**Architecture.** A small diagram (ASCII or image) showing components and who calls what. Mark planned parts with `*`.

| Component | Contract (input → output) | Tools / dependencies |
|---|---|---|
| | | |

**Data.** Records passed between components; target schema and storage.

**Guardrails (enforced in code).** Hooks, deny rules, validation, least-privilege tool scoping, error categories, run limits.

**Evaluation.** Baseline, gold set, metrics by slice, release gate.

**Operations.** Telemetry, models used, latency and cost per item (estimate or measured, say which).

**Security and privacy.** Data used, PII handling, logs, secrets, where data goes.

**Alternatives considered.** Two or three options rejected, and why.

**Open questions.** With owners.
