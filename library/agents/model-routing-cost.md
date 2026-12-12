---
name: model-routing-cost
description: Routes each agent step to the cheapest model that meets its quality bar, with fallbacks and measured savings; use when LLM spend or latency is too high.
category: agents
triggers: [model routing, cheaper model, llm cost reduction, which model to use, route by difficulty, model fallback, reduce ai spend]
agents: [model-router, cloud-finops-master, benchmark-suite]
---
# Route Steps to the Right Model

Each type of agent step uses the smallest model that passes its quality bar, harder cases escalate automatically, and the savings are measured against a single-model baseline.

## When to use
- One large model handles every call, including trivial ones.
- Monthly LLM spend is growing faster than usage value.
- Latency matters for some steps (chat replies) but not others (nightly batch).
- You want resilience when one provider is slow or down.

## Steps
1. List step types in your agent: classification, extraction, summarization, planning, code generation, review. Record volume and current cost for each from usage logs.
2. Build a small eval set per step type (20 to 50 cases) with automatic grading where possible.
3. Run each step type on two or three model tiers (small, medium, large). Record pass rate, latency and cost per case.
4. Set a quality bar per step type (for example 95 percent of the large model's pass rate) and pick the cheapest tier that meets it.
5. Add escalation rules: move to a stronger model when the small one returns invalid output, low confidence, a failed check, or the input exceeds a size threshold. Cap escalations per run.
6. Add provider fallback: on timeout or rate-limit errors, retry with backoff, then switch to an equivalent model from another provider if configured.
7. Put routing in one place (a config table mapping step type to model and fallbacks) so changes do not touch agent logic.
8. Combine with other savings: prompt caching for stable prefixes, batch APIs for non-urgent work, and shorter outputs via max tokens and structured formats.
9. Monitor per step type: cost, pass rate on sampled outputs, escalation rate. Re-run evals when providers release new models or change prices.

## Checks (done when)
- Every step type has a measured pass rate on at least two tiers.
- Routing config is in one place and reviewed.
- Escalation and fallback paths were exercised in tests.
- Cost per task dropped against the baseline with quality within the bar.
- Monitoring shows cost and quality per step type.

## Pitfalls
- Routing by guess: small models fail in surprising places. Measure per step type.
- Escalation loops: cap them or hard cases cost more than before.
- Ignoring retries in cost: a cheap model that fails half the time is not cheap.
- Hard-coding model IDs across the code: one config makes upgrades and rollbacks easy.
