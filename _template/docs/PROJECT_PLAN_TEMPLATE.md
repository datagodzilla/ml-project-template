# <Project name>: Project Plan and Spec

Owner: <name> · Version <x.y> · Status: <draft / agreed / in progress>
This single document holds the scope, requirements, design decisions, plan and open questions. Keep it current; don't split it into a separate spec.

---

## Deliverables

List everything the project must produce first, so each phase builds toward it.

| # | Deliverable | Location | Audience | Produced in | Status |
|---|---|---|---|---|---|
| DL-01 | Project plan and spec (this file) | `docs/PROJECT_PLAN.md` | Team, reviewers | Phase 0 | |
| DL-02 | Technical design one-pager | `docs/DESIGN_ONE_PAGER.md` | Engineers | Phase 1 | |
| DL-02b | Detailed design spec | `docs/DETAILED_DESIGN_SPEC.md` | Engineers, reviewers | Phase 1 | |
| DL-03 | Stakeholder brief (3-4 pages) | `docs/STAKEHOLDER_BRIEF.md` | Leadership, sponsors | Phase 1, final phase | |
| DL-04 | Working system (code, tests, CI) | `src/`, `tests/` | Engineers | | |
| DL-05 | Evaluation report | `docs/EVAL_REPORT.md` | Leadership, engineers | | |
| DL-06 | User manual | `docs/` or `marketing/` | Users | | |
| DL-07 | Brand guide and brochure | `marketing/` | Prospects | | |
| DL-08 | White paper | `marketing/white-paper/` | Decision makers | | |
| DL-09 | Release and final stakeholder pack | Git tag, `marketing/` | Stakeholders | Final phase | |
| DL-10 | Architecture decision records | `docs/adr/` | Architects | From Phase 1 | |
| DL-11 | Test plan and traceability matrix | Sections 15-16 | Reviewers | Phase 1, every phase | |
| DL-12 | Explainability spec | Section 17, user manual, eval report | Clinicians, leadership | | |
| DL-13 | Risk and compliance assessment | Section 18 | Leadership, compliance | Phase 1, final | |
| DL-14 | Data card and model card | `docs/DATA_CARD.md`, `docs/MODEL_CARD.md` | Reviewers | | |
| DL-15 | Runbook | `docs/RUNBOOK.md` | Operators | Before any deployment | |
| DL-16 | Changelog | `CHANGELOG.md` | Everyone | From Phase 1 | |

---

## Guiding principle
Anthropic-first: design around Claude's own tooling (Messages API, tool use, structured outputs, caching, Batches, MCP, Agent SDK, Claude Code) and Anthropic's documented practices, using the Claude Certified Architect – Foundations exam guide as the design checklist. Other frameworks only where the detailed design spec shows a clear reason.

---

## Contents

1. Summary and goals
2. Scope and users
3. Requirements
4. Architecture and decisions
5. Data model
6. Components, tools and guardrails
7. Evaluation plan
8. Security, privacy and PII
9. Models, latency and cost
10. Phases of development
11. Learning or certification alignment (optional)
12. Go-to-market (optional)
13. Risks and mitigations
14. Open questions
15. Development approach: spec-driven and test-driven
16. Test plan
17. Explainability
18. Risk and compliance
19. Data card and model card
20. Operations: runbook and incident plan
21. Versioning and changelog
22. Architecture decision records

---

## 1. Summary and goals
One paragraph: what it is, for whom, and the end state.

**Goals** (3-4, numbered) · **Success criteria**

| Area | Criterion | Measured by |
|---|---|---|
| | | |

## 2. Scope and users
**In scope:** · **Out of scope:**

| Persona | Goal | Workflow | Needs most |
|---|---|---|---|

## 3. Requirements
| Id | Functional requirement | Priority (Must/Should/Could) | Status |
|---|---|---|---|
| FR-01 | | | |

| Id | Non-functional requirement | Target |
|---|---|---|
| NFR-01 | | |

## 4. Architecture and decisions
Short description + link to the one-pager.

| Id | Decision | Why | Rejected alternative |
|---|---|---|---|
| D1 | | | |

## 5. Data model
Records passed between components, their key fields, and the target schema mapping.

## 6. Components, tools and guardrails
Each component's input, output and tools. Every "always/never" rule and the code that enforces it.

## 7. Evaluation plan
Baseline, gold set versions, metrics by slice, named dangerous errors, release gates.

## 8. Security, privacy and PII
| Area | Rule | Enforced by |
|---|---|---|

What must happen before any real or sensitive data is used.

## 9. Models, latency and cost
| Use | Model | Why |
|---|---|---|

List prices with source and date; cost-per-item estimate with stated assumptions and formula; latency estimate; levers. Replace estimates with measured values.

## 10. Phases of development
| Phase | Weeks | Milestone (gate) | Documents generated |
|---|---|---|---|
| 0 | | | |

For each phase: **Milestone**, task checklist (`- [ ]`), **Documents** generated.

## 11. Learning or certification alignment (optional)
## 12. Go-to-market (optional)
## 13. Risks and mitigations
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|

## 14. Open questions
15. Development approach: spec-driven and test-driven
16. Test plan
17. Explainability
18. Risk and compliance
19. Data card and model card
20. Operations: runbook and incident plan
21. Versioning and changelog
22. Architecture decision records
Numbered, each with an owner and the phase it must be answered by.

---

# Part B: Quality, safety and governance

## 15. Development approach: spec-driven and test-driven
Per feature: spec entry with acceptance criteria → failing test tagged with the requirement id → build → eval → CI gate (unit, guardrail, eval, lint, types, secret scan) → update docs. Per phase: exit review against the spec using the traceability matrix.

| Requirement | Proved by (test or eval) | Status |
|---|---|---|

## 16. Test plan
| Level | What it checks | When | Tooling |
|---|---|---|---|
| Unit | | Every push | |
| Guardrail (each hook and deny rule blocks) | | Every push | |
| Eval regression (per slice, dangerous errors) | | Every push / release | |
| Integration (live, budget-capped) | | Nightly / release | |
| Red-team (prompt injection in inputs, PII-like strings, malformed inputs) | | Before release | |
| Performance (latency, cost) | | Before release | |
| UI and clinical acceptance | | | |

## 17. Explainability
| Feature | What the clinician sees | Why we build it | What the evals tell us |
|---|---|---|---|

Every feature is explained in the user manual and in the eval report's plain-language section.

## 18. Risk and compliance
| Area | Position now | Before pilot or clinical use |
|---|---|---|
| HIPAA and PHI | | |
| De-identification | | |
| Vendor agreements (BAA, DUA, data retention) | | |
| IRB | | |
| FDA software as a medical device / CDS assessment | | |
| Bias and generalisability | | |
| Security | | |
| Accessibility | | |
| Intended use statement | | |

Not legal or regulatory advice; confirm with advisors.

## 19. Data card and model card
What each will contain and when (templates in `docs/`).

## 20. Operations: runbook and incident plan
| Incident | Detect | First response | Prevent |
|---|---|---|---|

## 21. Versioning and changelog
| Thing | Version scheme | Where recorded |
|---|---|---|
| Code | | |
| Prompts | | |
| Schemas | | |
| Reference data / vocabulary | | |
| Gold sets | | |
| Models | | |

## 22. Architecture decision records
List of ADRs, their status and links.
