---
name: dynamic-workflow-mode
description: Chooses how much process a task needs, from quick fix to full design and review, based on size, risk and reversibility; use at the start of any task.
category: architecture
triggers: [workflow mode, how much process, task triage, quick fix or plan, risk level, scale the process, choose workflow]
agents: [orchestrator, plan-critic, model-router]
---
# Pick the right workflow depth per task

Each task gets a process sized to its risk: tiny changes ship fast with a test, risky or irreversible ones get a plan, review and staged rollout.

## When to use
- At the start of any coding, infra or data task.
- A team applies the same heavy process to one-line fixes, or no process to schema changes.
- Agents or contributors over-plan small work or under-plan dangerous work.
- Deciding whether a change needs an ADR, a design review or a feature flag.

## Steps
1. Score the task on four questions (yes = 1 point):
   - Does it touch data shape, migrations, auth, payments or security?
   - Is it hard to roll back (data deletion, external side effects, public API change)?
   - Does it span more than one module, service or team?
   - Are requirements or the approach unclear?
2. Map score to mode:
   - 0: Quick mode. Reproduce, change, add or update one test, run checks, ship.
   - 1 to 2: Standard mode. Short written plan (5 to 10 lines) in the PR, tests for each changed behaviour, normal review.
   - 3 to 4: Deep mode. Blueprint or design doc, ADR for costly-to-reverse choices, staged rollout behind a flag, rollback plan, second reviewer from the owning team.
3. Always-on rules in every mode: tests pass, linter clean, no secrets in code, small focused diff.
4. Re-score when you learn something: if a quick fix reveals a data problem, stop and switch to standard or deep mode.
5. For unclear requirements, run a time-boxed spike (for example half a day) whose only output is a recommendation; then score again.
6. Record the chosen mode in the PR or ticket (`Mode: deep, reason: migration on orders table`) so reviewers apply the right scrutiny.
7. Review the rule quarterly against incidents: if incidents came from quick-mode changes, tighten the scoring questions.

## Checks (done when)
- The task has a recorded mode and the reason for it.
- The artefacts required by the mode exist (test only, short plan, or design doc plus ADR plus rollback plan).
- Deep-mode changes ship behind a flag or staged rollout with a tested rollback.
- No mode skipped the always-on rules.
- Mode was re-evaluated after any surprise during the work.

## Pitfalls
- Defaulting everything to deep mode: velocity drops and people bypass the process.
- Judging risk by lines changed: a one-line migration can be the riskiest change of the month.
- Never escalating mid-task: new evidence must change the mode.
- Skipping rollback planning because "it is just config": config changes cause many outages.
- Letting the score become a checkbox: the reason line forces actual thought.
