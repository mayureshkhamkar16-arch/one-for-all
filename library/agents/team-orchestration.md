---
name: team-orchestration
description: Sets up a lead agent that plans, assigns scoped roles to worker agents, tracks status and integrates results; use for tasks too large for one context.
category: agents
triggers: [agent team, orchestrator agent, lead agent, sub agents, multi agent team, coordinate agents, manager worker agents]
agents: [orchestrator, ticket-slicer, plan-critic]
---
# Orchestrate a Team of Agents

One lead agent owns the plan and the final answer; worker agents each own a scoped piece with a clear contract, and nothing ships without integration checks.

## When to use
- The task spans several areas (backend, frontend, docs, tests) that each need deep context.
- A single agent's context fills before the work is done.
- Different parts benefit from different tools, permissions or models.
- You want review separated from implementation.

## Steps
1. Lead writes the plan: goal, acceptance criteria, and a task list where each task has an owner role, inputs, outputs, dependencies and a done check.
2. Define roles narrowly, for example `implementer` (write access to `src/`), `tester` (write access to `tests/`), `reviewer` (read only). Give each the minimum tools and paths it needs.
3. Keep a shared task board as a file or table: `id`, `role`, `status`, `depends_on`, `artifact`, `notes`. Only the lead changes task assignment; workers update status and artifact.
4. Brief each worker with a standalone prompt: the task, the relevant file paths, interfaces it must respect, what not to touch, and the output format. Do not pass the whole lead conversation.
5. Run independent tasks in parallel, dependent ones in order. Cap the team size (3 to 5 active workers) and nesting depth (workers do not spawn their own teams unless planned).
6. Require workers to return evidence: diff summary, tests run with results, open questions. "Done" without evidence is sent back.
7. Integrate: lead merges artifacts, runs the full check suite, and resolves interface mismatches. A reviewer role then checks the integrated result against the acceptance criteria.
8. Escalate to a human when workers disagree on requirements, a task fails twice, or the plan needs to change scope.
9. Close with a summary: what was done, by which role, checks run, and remaining risks.

## Checks (done when)
- Every task has one owner role, inputs, outputs and a done check.
- Worker permissions match their role and nothing broader.
- The task board reflects the true state at the end of the run.
- Integrated checks pass after merging, not only per-worker checks.
- A reviewer separate from the implementers signed off against the criteria.

## Pitfalls
- Vague handoffs: workers guess and build the wrong thing. Brief with paths and interfaces.
- Too many agents: coordination cost exceeds the gain. Start small.
- Workers editing the same files: conflicts and lost work. Partition ownership.
- Lead doing the work itself: it loses the overview. Lead plans, integrates and verifies.
- Trusting worker self-reports: rerun the checks at integration.
