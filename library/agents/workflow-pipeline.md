---
name: workflow-pipeline
description: Chains agent stages (plan, build, test, review, ship) with typed handoffs and gates between them; use to run a repeatable end-to-end delivery pipeline.
category: agents
triggers: [agent pipeline, chain agents, multi stage workflow, plan build review ship, workflow orchestration, staged agent process]
agents: [orchestrator, ci-pipeline, plan-critic]
---
# Run a Staged Agent Pipeline

Work moves through fixed stages, each with one job, a defined input and output, and a gate that must pass before the next stage starts.

## When to use
- The same kind of task (feature, fix, doc update) runs often and should go the same way each time.
- Single-agent runs skip steps like review or tests.
- You want to swap the model or prompt for one stage without touching others.
- You need a record of which stage failed and why.

## Steps
1. Define stages and their contracts, for example:
   ```
   plan    -> plan.md (goal, criteria, slices, risks)
   build   -> branch + commits
   test    -> test report (commands, results)
   review  -> findings list (blocker, major, minor)
   ship    -> PR or release note
   ```
2. Give each stage its own brief, tools and permissions: planner reads only; builder writes code in scope; reviewer reads only; ship stage opens a PR but cannot merge.
3. Define gates: plan has acceptance criteria and was critiqued; tests pass; review has no blockers; ship has a changelog entry. Gates are checks in code where possible.
4. Pass artifacts, not transcripts: each stage reads the previous stage's output files and the repo, in fresh context.
5. On gate failure, route back to the stage that owns the fix with the failure details, with a cap (for example 2 loops) before escalating to a human.
6. Persist pipeline state (stage, status, artifact paths, attempts) in a file or table so a run can resume after interruption.
7. Log per stage: duration, tokens, cost, gate result. Use this to find the slowest or most failure-prone stage.
8. Start with a dry run on 3 real tasks; review every artifact by hand before trusting the pipeline unattended.

## Checks (done when)
- Each stage has a written input, output and gate.
- Stage permissions are separated and enforced.
- A gate failure loops back with a cap and then escalates.
- A run can resume from the last completed stage.
- Per-stage metrics are recorded.

## Pitfalls
- Passing whole conversations between stages: context bloats and bias carries over.
- Reviewer with write access: it fixes instead of reporting, and nobody reviews the fix.
- Gates checked by the model's opinion only: use tests and validators.
- Too many stages for small tasks: keep a short path for trivial changes.
