# Clinical AI Architect Best Practices

Living guide for every clinical AI project built from this template. The illustrated version is the Claude Doc "Clinical AI Architect Best Practices" in Max's claude.ai artifacts.

## The ten rules

These are the habits to apply on every clinical AI project, from Note2Concept onward. Each later section explains one or two of them.

1. **Let the task pick the pattern.** Use a fixed pipeline when the steps are known. Use an agent only when the next step depends on what it finds.
2. **Route everything through one hub.** Subagents never talk to each other, and each gets its context pasted in full.
3. **Give each tool and agent one job.** Write sharp descriptions and scope tools to the least each role needs.
4. **Return errors the agent can act on.** Say whether to retry, fix the input or escalate.
5. **Enforce "always" and "never" in code.** Hooks and deny rules for anything that must hold; prompts for guidance only.
6. **Never let the model approve its own work.** A check in code issues the approval.
7. **Every claim carries its evidence.** Source id, position and exact text travel with each finding.
8. **Measure before and after.** A deterministic baseline, a gold set, per-slice scores and a gate on dangerous errors.
9. **Treat clinical meaning as data.** Negation, uncertainty and history are part of the fact, never dropped.
10. **Write the design down first.** A non-technical design doc and a technical one-pager before any code.

## Agent architecture

Start with the simplest pattern that works, and add agents only where the path can't be known in advance.

| Pattern | Use it when | Clinical example |
| --- | --- | --- |
| Fixed pipeline (prompt chaining) | Steps and order are always the same | Extract → map → load for every note |
| Routing | Inputs differ in kind or difficulty | Simple lookups to one agent; cohort questions to a research chain |
| Parallel fan-out | Subtasks are independent | One extractor per note batch, all delegated in one response |
| Evaluator-optimizer | Quality has written criteria | A verifier scores extractions and sends back only the gaps |
| Hub and spoke | Several specialists share one goal | Coordinator plus extractor, mapper and verifier |

**Hub-and-spoke rules**

- The hub needs the subagent tool (`Task` in exam terms) in its allowed tools, or nothing spawns.
- Subagents share no memory. Paste findings into each prompt in full, with their sources.
- Spokes never call each other. Everything returns to the hub, which decides what goes where.
- Independent delegations go out in one response so they run in parallel.
- The loop ends on the result's `stop_reason`, never on what the model's text says.
- Set `max_turns` and a budget on every run.

**When a subagent fails,** continue with partial results if the task allows it, and list the coverage gaps in the output. For trial eligibility, mark the missing field unknown rather than guessing.

## Tools and MCP

The model picks tools mostly from their descriptions, so a description is part of your prompt.

**Descriptions**

- Say what the tool does, what it returns, its input format and when NOT to use it.
- Name the neighbouring tool to use instead ("for the standard concept, call get_concept").
- Split generic tools into purpose-specific ones with clear contracts. `lookup` becomes `search_concepts`, `get_concept` and `get_ancestors`.
- Check system prompts for keywords that pull the model toward the wrong tool.

**Scoping**

- Each agent gets only the tools its role needs. Read-only roles get read-only tools.
- Write tools belong to one place, the hub, behind a hook.
- Identity and tenant come from the session, never from a parameter the model fills in.

**Structured errors**

| Category | Meaning | Agent should | Retryable |
| --- | --- | --- | --- |
| Validation | Input is wrong | Fix the input, then retry | No, as sent |
| Not found | No such record or concept | Try another term, else report it | No |
| Transient | Timeout or service down | Retry as-is, with a cap | Yes |
| Policy / business | A rule says no | Escalate to the hub or a person | Never |
| Permission | Not allowed for this role | Stop and report | Never |

Return errors with `is_error: true` and a JSON body naming the category, `is_retryable`, the message and a suggestion. Never throw out of a tool: that kills the loop.

**Where tools run.** Client tools run in your process, so your hooks see them. Server tools and the MCP connector run elsewhere, which bypasses your gates. Keep anything touching patient data as a client tool.

## Guardrails

If a requirement says "always", "never" or "guarantee", enforce it in code. A firmer prompt is still only guidance.

| Layer | What it is | Use it for |
| --- | --- | --- |
| Prompt and CLAUDE.md | Guidance the model usually follows | Style, approach, conventions |
| Tool-side validation | Checks inside the tool function | Input shape, business rules, identity |
| PreToolUse hook | Runs before every matching tool call and can deny it | Blocking unverified writes, PHI in inputs, risky commands |
| PostToolUse hook | Runs after a call | Audit logs, trimming or normalising results |
| Permission deny rules | Settings the agent cannot override | Secrets, gold sets, production paths |

**Habits**

- Deny wins: one deny rule beats any number of allows.
- Put guardrails at the top of each write tool: validate, authorise, limit, then act.
- High-impact writes get human approval above a threshold.
- Log names and ids, never note text or other PHI.
- Make "empty" and "error" impossible to confuse: a failed check returns unknown, never "safe".

## Structured output and evidence

A schema guarantees the shape of an answer, not its truth. Validate the meaning in code after parsing.

- **One schema per hand-off.** Define Pydantic models and generate the JSON schema from them, so the two never drift.
- **Enforce the final shape.** Use the API's schema-constrained output (`output_format`), not "respond only in JSON" in a prompt.
- **Make unknown a legal answer.** Nullable fields or an explicit `unknown` value, so the model never has to invent a value.
- **Field descriptions are prompts.** Write them as instructions: "one sentence, from the report only".
- **Claim plus source, always.** Each claim carries its source id, character span and exact excerpt. Check `text == source[start:end]` in code.
- **Check `stop_reason` before parsing.** A reply cut off at `max_tokens` gives broken output.
- **Validation-retry loop.** On a validation failure, send back the source, the failed output and the exact error, with a retry cap. Retry format errors; don't retry when the fact isn't in the source.
- **Keep conflicting values.** If two sources disagree, keep both with their sources instead of picking one.

## Evals, latency and cost

One overall score hides the misses that matter. Note2Concept's rule baseline scores F1 0.93 while scoring 0.00 on uncertain findings.

**Evals**

- Build a deterministic baseline first. It sets the bar the model must beat and runs offline in CI.
- Keep a gold set, labelled by domain experts, that grows from every error found in review.
- Score by slice: per field, per domain and per assertion.
- Name your dangerous errors and gate on them separately from accuracy. A release fails on any dangerous error, whatever F1 says.
- Score what was actually written to the database, not what the model says it did.
- Audit a random sample, high-confidence results included.

**Latency and cost**

- Time each subagent and tool through hooks; attribute by `agent_id` when they run in parallel.
- Report p50, p95 and max, plus tokens and cost per model and per item.
- Change one lever at a time and re-run the same eval: a smaller model, parallel fan-out, a deterministic pre-pass, prompt caching.
- Batch processing costs less but has no latency guarantee. Use it only when nobody is waiting. Agent SDK runs can't use the Batch API; batch work needs a plain Messages API path.

## Clinical data and OMOP

Clinical meaning lives in details that generic NLP drops. Keep them as data.

- **Synthetic or de-identified data only** in development, tests, demos and prompts. No PHI in logs.
- **Standard concepts in the main field.** Follow "Maps to" from the source concept and keep both: the standard in `*_concept_id`, the match in `*_source_concept_id`.
- **Use CONCEPT_ANCESTOR** for roll-ups and sanity checks. Every standard concept is its own ancestor at level 0.
- **Assertion is part of the fact.** Present, absent, historical and possible map to `term_exists`, `term_temporal` and `term_modifiers` in NOTE_NLP.
- **Local concepts go at 2,000,000,000 and above**, and are swapped for real Athena vocabulary before any real use.
- **Write to staging first.** Promote to the CDM only after verification and review.
- **Version the vocabulary.** Record which Athena release a run used, so results can be reproduced.
- **The tool supports clinicians; it doesn't decide.** Say so in every user-facing product.

## Claude Code workflow

Plan in writing, build test-first, and let settings enforce what the prompt can't.

1. **Interview first.** Ask Claude Code to question you about scope before it builds. Your answers become the spec.
2. **CLAUDE.md for lasting rules.** Team rules in the project CLAUDE.md; personal ones in `~/.claude/CLAUDE.md`. Import long docs with `@docs/ARCHITECTURE.md` rather than pasting them in.
3. **Plan mode before changes.** Claude explores and proposes without editing files. Approve, then execute.
4. **Tests first.** Write the failing test, hand Claude the failure, iterate until green.
5. **Deny rules in `.claude/settings.json`.** Block reading `.env`, editing gold sets and touching production paths.
6. **Hooks for project rules** that must always run, such as formatting or blocking certain commands.
7. **Skills and slash commands** for workflows you repeat.
8. **CI runs the same checks:** lint, types, tests and the eval gate on every push.
9. **Model routing.** A cheaper model for routine edits; a stronger one for architecture decisions.

## Design-doc habit

Write two short documents before building anything: one for people who decide, one for people who build. In this template they are `STAKEHOLDER_BRIEF_TEMPLATE.md` and `DESIGN_ONE_PAGER_TEMPLATE.md`.

| | Non-technical design doc (stakeholder brief) | Technical one-pager |
| --- | --- | --- |
| Reader | Clinicians, managers, sponsors | Engineers, reviewers, future you |
| Question it answers | Why build this, and is it worth it? | How will it work, and what could break? |
| Length | 3 to 4 pages, no jargon | One page, dense |
| Written | First, before scoping | After the design is agreed, before code |

Keep both in `docs/` and update them when a decision changes. Record each decision as an ADR.

## Pre-ship checklist

Run through this before any demo, release or pilot.

- [ ] Design doc and technical one-pager are current
- [ ] Every agent and tool has one job, a sharp description and scoped tools
- [ ] The hub holds the subagent tool; spokes have no write tools
- [ ] Every tool returns structured errors with a category and `is_retryable`
- [ ] Every "always" and "never" rule is a hook or deny rule, with a test proving it blocks
- [ ] No model output can approve itself
- [ ] Every finding carries source id, span and exact text
- [ ] Final output is schema-enforced and validated in code
- [ ] Baseline, gold set and per-slice scores are recorded
- [ ] The release gate fails on dangerous errors, and CI runs it
- [ ] Latency and cost per item are measured on a live run
- [ ] Only synthetic or de-identified data; no PHI in logs; keys in secrets
- [ ] Roadmap features are labelled as planned in every user-facing document
- [ ] A clinician-review disclaimer appears wherever results are shown
