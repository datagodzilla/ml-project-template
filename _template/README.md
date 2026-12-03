# Project template: documents and marketing

Clinical AI project template, built Anthropic-first with the Claude Certified Architect – Foundations exam as the design checklist. Copy this folder's contents into any new project, rename the files without `_TEMPLATE`, and fill them in. Note2Concept's `docs/` and `marketing/` folders are a filled-in example of every file here.

```
_template/
├── docs/
│   ├── CLINICAL_AI_ARCHITECT_BEST_PRACTICES.md  the ten rules and practices every project follows (keep, don't rename)
│   ├── PROJECT_PLAN_TEMPLATE.md        single plan + spec: deliverables first, phases, open questions
│   ├── DETAILED_DESIGN_SPEC_TEMPLATE.md framework choice, Anthropic features, guardrails, PII, secrets, evals, cost, UI, deployment
│   ├── DESIGN_ONE_PAGER_TEMPLATE.md    technical design on one page
│   ├── STAKEHOLDER_BRIEF_TEMPLATE.md   3-4 page non-technical brief for leadership and partners
│   ├── USER_MANUAL_TEMPLATE.md         how clinicians use it and read the results
│   ├── EVAL_REPORT_TEMPLATE.md         results by slice, dangerous errors, what it means for clinicians
│   ├── DATA_CARD_TEMPLATE.md           data sources, labelling, gaps
│   ├── MODEL_CARD_TEMPLATE.md          models per role, intended use, failure modes
│   ├── RUNBOOK_TEMPLATE.md             operations and incident plan
│   ├── adr/ADR_TEMPLATE.md             one record per significant decision
│   └── phases/README.md                documentation-as-you-build: PROGRESS.md and PHASE_REPORT.md per phase
├── CLAUDE_TEMPLATE.md                  rename to CLAUDE.md: project rules for Claude Code
├── .claude/settings.json               deny rules + Stop hook that syncs the project summary
├── tests/test_traceability.py         spec gate: fails if a built requirement has no tagged test
├── scripts/sync_summary.py             builds docs/project_summary.html from the plan (--check for CI)
├── CHANGELOG_TEMPLATE.md               rename to CHANGELOG.md
├── .env.example                        empty keys to copy to .env
├── gitignore.template                 rename to .gitignore
└── marketing/
    ├── README.md                       index of selling material
    ├── brand/                          brand guide: logo, colours, type, voice
    ├── brochure/                       multi-page brochure (sources + exported PDF)
    ├── pamphlets/                      one-page flyers, one per use case
    └── white-paper/                    WHITE_PAPER_TEMPLATE.md + drafts
```

## Canonical home

The master copy of this template is `OHDSI/60_MINUTE_PROJECTS/_TEMPLATE` (the clinical AI cookiecutter template) on Max's laptop. Every new project is generated from it once you commit to building one. This GitHub branch is a staging copy; changes flow into `_TEMPLATE` with the add-only sync kit, never by overwriting. Files here contain no Jinja markers (double curly braces, or a curly brace followed by a percent or hash sign), so cookiecutter copies them unchanged.

## Order of work for a new project

1. **Plan:** fill `PROJECT_PLAN` first, starting with the Deliverables table, so every phase builds toward it.
2. **Design:** fill the detailed design spec (it decides the framework and deployment), then summarise it in the one-pager before any code.
3. **Brief:** write the stakeholder brief once the use cases are clear; refresh it at the end.
4. **Marketing:** brand guide and brochure once the product works; white paper after the first measured results.

## Way of working

Spec-driven and test-driven: the project plan is the spec; tag each test with `@pytest.mark.req("FR-01")` and register the marker (`markers = ["req(*ids): ..."]` in pytest config), and `tests/test_traceability.py` fails CI when a built requirement has no test; every requirement and guardrail gets a test or eval before it's built; evals and guardrail checks run in CI like unit tests; each phase ends with a review of the traceability matrix against the spec. See Part B of the plan template.

## Rules that apply to every document

- Label anything not built yet as **planned**.
- No invented statistics, testimonials or customers. Use `[PLACEHOLDER]` for missing facts.
- Mark estimates as estimates and replace them with measured values as soon as they exist.
- Clinical products carry a disclaimer: supports review and research; does not diagnose.
- Keep `docs/` current: update the plan's status column at the end of every phase.
