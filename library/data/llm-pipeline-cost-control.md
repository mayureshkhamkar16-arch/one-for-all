---
name: llm-pipeline-cost-control
description: Measures and cuts LLM pipeline cost per completed task with token budgets, caching, batching, model routing and output limits, without losing quality.
category: data
triggers: [llm cost, token cost, reduce ai bill, llm budget, model routing, batch api, token usage, cost per request]
agents: [cloud-finops-master, model-router, ai-engineering-master]
---
# Control LLM pipeline cost

A pipeline whose cost per completed task is measured, budgeted and reduced by levers that keep quality on a fixed evaluation set.

## When to use
- The LLM bill grew faster than usage.
- Launching a feature that calls a model per user action or per document.
- Choosing between models or effort levels for a route.
- Finance asks for unit economics of an AI feature.

## Steps
1. Measure first. Log per call: route name, model, input tokens, cached input tokens, output tokens, latency, retries, and task id. Compute cost per completed task (including retries and failed attempts), not per call.
2. Build or reuse an evaluation set for each route so every cost change is checked against quality before shipping.
3. Apply free wins in this order:
   - Prompt caching: stable instructions, tools and reference documents first, variable content last; confirm cache hits in usage fields.
   - Input hygiene: remove unused tool definitions, duplicate context, verbose JSON, and old turns that no longer matter; retrieve top passages instead of whole documents.
   - Output hygiene: ask for the exact format and length needed, use structured output schemas, set a sensible max output limit per route.
   - Batch processing: send non-urgent work (nightly enrichment, backfills) through the provider's batch API, typically at a large discount.
   - Deduplicate: cache final answers for identical normalized inputs where correctness allows.
4. Then trade-offs, each measured on the eval set:
   - Lower reasoning or effort settings for simple routes.
   - Smaller or cheaper models for classification, extraction and routing steps; keep the strongest model for hard reasoning.
   - Routing: a cheap classifier picks the model per request; check that misroutes do not raise retries and total cost.
5. Replace LLM calls entirely where deterministic code works (regex, parsers, lookups).
6. Control loops in agents: cap steps and tool calls per task, stop on repeated identical actions, and summarize or trim long histories.
7. Budgets and alerts: per route daily spend limits, alerts at 50, 80 and 100 percent, and per tenant or per user quotas to stop abuse.
8. Report weekly: cost per task by route, cache hit ratio, share of batch traffic, and quality score on the eval set.

## Checks (done when)
- Cost per completed task is reported per route with a baseline.
- Every change has before and after eval scores and costs recorded.
- Cache hit ratio is visible and non-zero on routes with stable prefixes.
- Spend alerts and per user quotas exist and were tested.
- Agent loops have step caps.

## Pitfalls
- Optimizing cost per call while a cheaper model needs more retries or turns, raising cost per task.
- Changing prompts for cost without re-running evals, silently lowering quality.
- Timestamps or request ids early in the prompt destroying cache hits.
- Hardcoding prices in code; keep a price table in config and update it from the provider's pricing page.
- Logging full prompts with personal data for cost analysis; log token counts and hashes, redact content.
