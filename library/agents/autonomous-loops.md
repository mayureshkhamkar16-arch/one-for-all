---
name: autonomous-loops
description: Designs an autonomous plan, act, verify loop with budgets, checkpoints and escalation so an agent can work unattended safely; use for long multi-step jobs.
category: agents
triggers: [autonomous agent, unattended agent, agent runs overnight, plan act verify, long running agent, self driving loop, autonomous coding]
agents: [orchestrator, ai-engineering-master, plan-critic]
---
# Design an Autonomous Agent Loop

An agent that works through a multi-step job without a human at each step, while staying inside hard budgets, saving progress, and stopping to ask when risk rises.

## When to use
- A job has many steps (migrate 200 files, triage a backlog) and each step is checkable.
- A human cannot supervise every turn but can review results in batches.
- You already have a working single-step agent and want to chain it.
- Failures must be contained to one step, not the whole run.

## Steps
1. Split the job into units with a clear done check each (a file migrated and its tests pass, a ticket labelled). Write them to a queue file or table with status `todo`, `doing`, `done`, `failed`, `needs_human`.
2. Define the loop per unit: plan (short, written), act (tool calls), verify (run the unit's check), record (status plus evidence). Only `verify` passing can mark `done`.
3. Set budgets at three levels: per unit (for example 15 turns, 50k tokens, 10 minutes), per run (total spend cap, max units), and per failure (max 2 retries then `failed`).
4. Checkpoint after every unit: status, commit or artifact reference, and a one-paragraph note. A restart reads the queue and resumes at the first `todo`, never redoing `done` units.
5. Isolate side effects: work on a branch or copy, never directly on production data. Use idempotent operations or record operation IDs so a retry cannot double-apply.
6. Define escalation triggers that set `needs_human` and move on: ambiguous requirements, a destructive operation outside the allowlist, repeated verify failure, or cost above the per-unit cap.
7. Add a circuit breaker: if 3 consecutive units fail, or the failure rate passes 30 percent, pause the whole run and alert.
8. Produce a run report: counts per status, total cost, time, and a list of `needs_human` items with reasons.
9. Start with a dry run on 5 units and review every result by hand before scaling up.

## Checks (done when)
- Every unit has an executable done check.
- Budgets exist per unit and per run and are enforced in code, not the prompt.
- Killing the process mid-run and restarting does not repeat completed side effects.
- The circuit breaker trips in a test where the check always fails.
- The run report lists every unit that needs a human, with a reason.

## Pitfalls
- One giant prompt for the whole job: context fills and quality decays. Loop over small units with fresh context.
- Verify by asking the model: use real checks or it marks failures as done.
- No resume state: a crash at unit 150 restarts at unit 1. Persist status after each unit.
- Silent skipping: units that fail must be visible in the report.
- Scaling before a reviewed dry run: errors multiply across hundreds of units.
