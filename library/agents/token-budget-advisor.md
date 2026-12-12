---
name: token-budget-advisor
description: Estimates tokens, cost and latency for an agent task before running it and sets caps on input, output and turns; use when planning large or repeated runs.
category: agents
triggers: [token estimate, how much will this cost, token budget, llm cost estimate, cap tokens, max tokens, cost per run]
agents: [cloud-finops-master, model-router]
---
# Plan a Token Budget

A written estimate of tokens and cost per run and per batch, with enforced caps, so large or recurring agent jobs do not surprise anyone on the bill.

## When to use
- Before running an agent over hundreds of files, tickets or documents.
- When setting up a scheduled agent that will run many times a day.
- When choosing between models with different prices and context sizes.
- When finance or a client asks for a cost forecast.

## Steps
1. Measure, do not guess: run the task on 5 representative inputs and record input tokens, output tokens, turns and wall time per run from the provider's usage fields.
2. Note the split: input tokens usually dominate in agent loops because history is resent every turn. Total input grows roughly with turns times average context size.
3. Compute cost per run with current published prices for the chosen model:
   ```
   cost = in_tokens/1e6 * price_in + out_tokens/1e6 * price_out
   batch = cost_p90 * items * (1 + retry_rate)
   ```
   Use the 90th percentile run, not the mean, for the forecast.
4. Apply discounts you actually use: prompt caching for stable prefixes (system prompt, tool schemas), batch APIs for non-urgent work. Check the provider's current terms rather than assuming rates.
5. Set caps in code: max output tokens per call, max turns per run, max total tokens per run, and a batch spend ceiling that halts the job.
6. Reduce before scaling: trim the fixed prompt, cap tool output size, route simple items to a cheaper model, and stop early when the answer is found.
7. Present the plan: per-run p50 and p90 cost, batch forecast, caps, and the assumptions (model, prices date, retry rate).
8. After the real run, compare actual to forecast and update the estimates.

## Checks (done when)
- Estimates come from at least 5 measured runs, not a formula alone.
- The forecast uses p90 cost and includes retries.
- Caps on output, turns and batch spend are set in code.
- Price assumptions name the model and the date they were checked.
- Actual versus forecast is recorded after the run.

## Pitfalls
- Counting only the first prompt: agent loops resend growing history every turn.
- Using mean cost: a few long runs dominate the bill. Plan with p90.
- Hard-coding prices from memory: prices change; check the provider's page.
- Setting max output tokens too low: answers truncate and retries cost more than the savings.
- Forgetting failed runs: they cost tokens too. Include the retry rate.
