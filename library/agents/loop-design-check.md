---
name: loop-design-check
description: Reviews a proposed agent loop against a checklist for termination, budgets, idempotency, safety gates and observability; use before running it unattended.
category: agents
triggers: [review agent loop, loop checklist, will this loop terminate, agent loop review, check my agent loop, loop safety]
agents: [plan-critic, red-team-self]
---
# Check an Agent Loop Design

A pass or fail review of a loop design, with each gap named and a fix, done before the loop touches real systems or runs without supervision.

## When to use
- Someone proposes a new autonomous or scheduled agent loop.
- A loop is about to move from a laptop to a server or CI.
- A loop caused an incident (runaway cost, duplicate actions) and needs a redesign.
- You inherit an agent and need a fast risk read.

## Steps
1. Get the design in writing: trigger, unit of work, tools, done check, budgets, outputs. If any is missing, record it as a fail and continue.
2. Termination: is there a hard turn cap, token cap, wall-clock timeout, and a natural done condition? Can the done condition be met without a real check? Fail if any cap is only in the prompt.
3. Progress: does each iteration change observable state (status, file, record)? A loop that can repeat the same action with the same input needs a repeat detector (for example, stop after the same tool plus arguments appears 3 times).
4. Budgets: per unit, per run and per day limits on tokens and money, enforced outside the model.
5. Idempotency: if the loop crashes after an action and restarts, does it repeat it? Require operation IDs, upserts, or a check-before-act step for every write.
6. Safety gates: list every destructive or external action (delete, deploy, send, pay). Each needs an allowlist, a dry-run mode, or human approval.
7. Untrusted input: can content from the web, email or user files steer tool choice? Require that such content is passed as data and cannot trigger gated actions on its own.
8. Observability: per-run log with tool calls, cost, stop reason; alerts on failure streaks and on silence.
9. Rollback: is there a way to undo a bad batch (branch, backup, soft delete)?
10. Score each item pass, fail or not applicable; the loop runs unattended only when all are pass or not applicable.

## Checks (done when)
- All ten areas are scored with a one-line reason each.
- Every fail has a specific fix and owner.
- Caps and gates are verified in code or config, not just described.
- A crash-and-restart test was run or scheduled.

## Pitfalls
- Accepting "the model will know when to stop": termination must be mechanical.
- Reviewing the happy path only: ask what happens on timeout, empty results and rate limits.
- Treating read-only tools as safe: they can still leak data to an external tool.
- Approving with open fails "to fix later": unattended loops fail at night.
