# <Project name>: Detailed Design Spec

Owner: <name> · Version <x.y> · Status: <draft / reviewed / agreed>
Companion docs: `PROJECT_PLAN.md` (what and when), `DESIGN_ONE_PAGER.md` (summary), `STAKEHOLDER_BRIEF.md` (non-technical)

**Design principle for every project built from this template:** Anthropic-first. Build on Claude's own tooling (the Messages API, tool use, structured outputs, prompt caching, the Message Batches API, MCP, the Claude Agent SDK and Claude Code) and follow Anthropic's documented practices. Use the Claude Certified Architect – Foundations exam guide as the checklist for design decisions. Reach for another framework only when section 3's evaluation shows a clear need.

How to use: fill every section. Where a section doesn't apply, write "Not applicable, because …" rather than deleting it. Mark every estimate as an estimate until it is measured.

---

## Contents
1. Context and requirements summary
2. Workload profile
3. Framework and orchestration choice
4. Anthropic platform features
5. Agent, tool and prompt design
6. Data model and storage
7. Guardrails: hooks, permissions, validation
8. PII, PHI and data protection
9. Secrets and repository hygiene
10. Evaluation and observability (including LangSmith)
11. Models, cost and latency
12. Frontend
13. Backend and deployment
14. Testing and CI/CD
15. Exam-domain checklist
16. Decision log and open questions

---

## 1. Context and requirements summary
Problem, users, top 5 functional requirements, top 5 non-functional requirements (link to the plan for the full list).

## 2. Workload profile
Answer each; they drive every later choice.

| Question | Answer |
|---|---|
| Is the sequence of steps known in advance, or does it depend on what's found? | |
| Is a person waiting on each result (interactive) or not (batch)? | |
| Items per day, typical and peak? | |
| Input size per item (tokens)? | |
| Does it need to call tools or external systems? Read-only or writes? | |
| Does it handle PII/PHI? Real or synthetic? | |
| Must it run on more than one model provider? | |
| Where must it run (cloud, on-prem, customer environment)? | |
| Who maintains it, and in which languages? | |

## 3. Framework and orchestration choice

**Options**

| Option | What it is | Best when | Watch out for |
|---|---|---|---|
| A. Messages API, single call + structured output | One request returns a schema-validated object | Fixed extraction or classification; batch-friendly; cheapest | No tool loop; you build retries and validation |
| B. Messages API + tool use (hand-written loop or SDK Tool Runner) | Your code runs the agent loop | Custom control over every step; a few tools | You own loop limits, stop reasons, error handling, hooks |
| C. Claude Agent SDK | Claude Code's agent engine as a library: subagents, hooks, permissions, sessions, MCP | Multi-step agents, hub and spoke, enforced guardrails; exam-aligned | Needs the Claude Code runtime in the container; less low-level control; not usable with the Batch API |
| D. Claude Code headless (`claude -p`) | The CLI driven from scripts or CI | Developer automation, code review, CI tasks | Not an application runtime for end users |
| E. LangGraph | Explicit state graph with checkpointing | Long-running, branching workflows; multi-provider; visual debugging | More plumbing; guardrails are yours to build; another abstraction over the API |
| F. LangChain | Integrations and components (loaders, retrievers) | RAG pipelines needing many connectors | Abstraction overhead; version churn; hides API features |

**Evaluation criteria** (score 1-5 per option, weight per project)

| Criterion | Weight | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| Fits the workload profile (section 2) | | | | | | | |
| Guardrails enforceable in code | | | | | | | |
| Uses Anthropic features fully (caching, batch, structured output) | | | | | | | |
| Observability and evals | | | | | | | |
| Deployment fit (runtime, timeouts, cost) | | | | | | | |
| Team skills and maintenance | | | | | | | |
| Learning and exam value | | | | | | | |
| **Weighted total** | | | | | | | |

**Rules of thumb**
- Start with the simplest option that meets the requirements (A before B before C).
- A fixed pipeline is code calling the API in order; it is not an agent.
- Use the Agent SDK when you need subagents, hooks and permission control together.
- Use LangGraph or LangChain when multi-provider support, existing LangChain components or graph checkpointing are hard requirements, and say which.
- A hybrid is normal: e.g. Agent SDK for interactive runs, plain Messages API for batch.

**Decision:** <option(s) chosen, and why, in 3-5 sentences>

## 4. Anthropic platform features
Tick each and say how it's used, or why not.

| Feature | Use it for | Used? How |
|---|---|---|
| Structured outputs (JSON schema) | Guaranteed output shape | |
| Tool use (client tools) | Actions in your environment, behind your hooks | |
| Server tools (web search, web fetch, code execution) | Work run by Anthropic; bypasses your hooks | |
| MCP servers / MCP connector | Reusable tool servers | |
| Prompt caching | Repeated system prompts, tool definitions, documents | |
| Message Batches API | Non-urgent bulk work at lower cost | |
| Token counting | Budgeting context before sending | |
| Citations / documents | Answers grounded in supplied documents | |
| Files API | Reusing uploaded files across calls | |
| Extended thinking / effort | Harder reasoning steps | |
| Agent Skills | Packaged instructions the agent loads on demand | |
| Subagents (Agent SDK) | Parallel or specialised work with clean context | |
| Hooks and permissions (Agent SDK / Claude Code) | Enforced guardrails | |
| Sessions (resume / fork) | Long or branching work | |
| Model routing | Cheaper models for simple steps | |

## 5. Agent, tool and prompt design
- Roles: each agent's job, input, output schema, tools, model
- Context passing: what the coordinator pastes into each prompt (agents share no memory)
- Tool descriptions: what, returns, when NOT to use, input format
- Error contract: validation / not_found / transient / policy / permission, with `is_retryable`
- Loop control: stop on `stop_reason`; `max_turns`; budget cap
- Prompts: system prompts versioned in the repo; few-shot examples; field descriptions in schemas

## 6. Data model and storage
Records between components, target schemas, staging versus production, retention, versioning of reference data.

## 7. Guardrails: hooks, permissions, validation
| Rule (always / never) | Enforcement point | Test that proves it |
|---|---|---|
| | PreToolUse hook / PostToolUse hook / deny rule / tool validation / schema | |

Include: write gating, approval for high-impact actions, PII blocking, audit logging (ids, never content), run limits, least-privilege tool lists.

## 8. PII, PHI and data protection
| Topic | Decision |
|---|---|
| Data classes handled (synthetic, de-identified, limited, identified) | |
| De-identification before any API call (tool, method, validation) | |
| Minimum necessary: which fields leave your environment | |
| Data sent to model providers; retention terms checked; agreements needed (e.g. BAA, DUA) | |
| Logging and tracing: what is redacted, where traces are stored (incl. LangSmith) | |
| Access control and audit | |
| Incident response | |

## 9. Secrets and repository hygiene
- [ ] API keys only in environment variables or a secrets manager; `.env` loaded locally
- [ ] `.env.example` committed with empty values; `.env` in `.gitignore`
- [ ] Claude Code deny rule on reading `.env`
- [ ] Secret scanning (e.g. GitHub secret scanning or gitleaks) in CI
- [ ] Separate keys per environment; rotation plan
- [ ] Frontend never holds provider keys (in Next.js, only `NEXT_PUBLIC_` variables reach the browser: never prefix a key with it); calls go through your backend
- [ ] Hosting secrets set in the platform (e.g. Space secrets, Vercel or Cloud Run env)
- [ ] `.gitignore` also covers data exports, run outputs, notebooks' checkpoints, caches

## 10. Evaluation and observability
| Layer | Method | Tooling |
|---|---|---|
| Baseline | Deterministic rules or simplest model | Repo code |
| Offline eval | Gold set, per-slice metrics, named dangerous errors | Repo eval harness; optionally LangSmith datasets and experiments |
| LLM-as-judge (if used) | Written rubric, calibrated against human labels | LangSmith evaluators or repo code |
| Regression gate | Fails CI on metric drop or any dangerous error | CI |
| Tracing | Every model and tool call, with latency and tokens | Hooks + run reports; LangSmith tracing (redact PII first) |
| Online monitoring | Error, escalation and review rates; drift | Dashboards |
| Human review | Sampled audits, including high-confidence items | Review queue |

LangSmith notes: use it for dataset versioning, side-by-side experiment comparison and trace inspection. It works beyond LangChain via its SDK wrappers or OpenTelemetry; confirm the current integration for the Anthropic SDK and Agent SDK. Decide whether traces may contain content at all for sensitive data.

## 11. Models, cost and latency
| Step | Model | Why | Alternative tested |
|---|---|---|---|

Cost model: list prices (source, date) × estimated tokens per item; caching and batch effects; per 1,000 items; budget cap per run. Latency: number of sequential model calls × typical call time; p50/p95 target; streaming for perceived speed. Levers: model routing, caching, parallel fan-out, deterministic pre-pass, batch. Replace estimates with measurements.

## 12. Frontend
| Option | Best for | Trade-off |
|---|---|---|
| Streamlit (Python) | Demos, internal tools, fast iteration | Limited custom UX, multi-user auth and state |
| Next.js + TypeScript | Product UI, auth, rich review workflows | More code; needs a backend for keys and long jobs |
| None (API only) | Integration into existing systems | No direct users |

Decide: users, auth, key screens, accessibility, where it's hosted.

## 13. Backend and deployment
- API layer (e.g. FastAPI), job queue for long or batch work, database
- Runtime needs: the Agent SDK needs the Claude Code CLI in the container, so prefer container hosting over short-timeout serverless functions for agent runs
- Least-cost path, by stage: demo → pilot → production (scale-to-zero containers, free tiers for demos; verify current pricing and limits)
- Environments: dev / staging / prod; config per environment
- Long jobs: background workers, not request-response; status endpoints

| Stage | Frontend | Backend | Data | Est. monthly cost |
|---|---|---|---|---|

## 14. Testing and CI/CD
Unit tests, guardrail tests (prove each hook blocks), eval gate, lint and types, secret scanning, deploy pipeline, rollback.

## 15. Exam-domain checklist
| Domain | Where this design practises it |
|---|---|
| 1 Agentic architecture and orchestration (27%) | |
| 2 Tool design and MCP integration (18%) | |
| 3 Claude Code configuration and workflows (20%) | |
| 4 Prompt engineering and structured output (20%) | |
| 5 Context management and reliability (15%) | |

## 16. Decision log and open questions
| Id | Decision | Date | Why | Alternatives |
|---|---|---|---|---|
