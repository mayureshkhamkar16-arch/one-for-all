---
name: skill-authoring
description: Writes an agent skill file with a precise trigger description, ordered steps, checks and pitfalls; use when packaging a repeatable task for agents.
category: agents
triggers: [write a skill, create skill, skill file, agent skill, skill md, package workflow for agent, new skill]
agents: [prompt-forge, docs-master]
---
# Author an Agent Skill

A single, self-contained skill file whose description makes it load for the right requests and whose body lets an agent do the task correctly without other context.

## When to use
- You repeat the same multi-step instructions to an agent across sessions.
- A team procedure (release, migration, review) should run the same way every time.
- Project rules files are bloated with task-specific guidance that should load on demand.
- An existing skill triggers at the wrong times or gets ignored.

## Steps
1. Pick one job with a clear outcome. If you need "and" twice to describe it, split it.
2. Write the description first, as one sentence: what it does plus when to use it, with the words a user would actually type. The description is what the host reads to decide whether to load the skill, so be concrete ("Generates SQL migrations for Postgres schema changes") not abstract ("Helps with databases").
3. Collect 5 to 10 real trigger phrases from past requests. Check that none clearly belong to another skill.
4. Structure the body: one-line outcome, when to use, numbered steps, done checks, pitfalls. Steps use real commands, file paths, config keys and numbers.
5. Put only what the model would not do by default. Skip generic advice; spend lines on project conventions, exact commands, order of operations and traps.
6. Keep the main file short (roughly 40 to 150 lines). Move long references, templates or scripts to sibling files the skill points to, loaded only when needed.
7. Make checks verifiable: a command and expected result, a file that must exist, a test that must pass.
8. Test it: run 3 to 5 realistic prompts with the skill available. Confirm it loads when it should, stays out when it should not, and the result passes the checks. Revise the description if triggering is wrong, the steps if results are wrong.
9. Version it in the repo, with an owner and a review when tools or conventions change.

## Checks (done when)
- The description states what and when in one sentence with user vocabulary.
- Every step is concrete and ordered; no step says only "ensure quality".
- Each check can be verified by running something or looking at a file.
- Trigger tests show it loads for target prompts and not for nearby unrelated ones.
- The file stands alone without needing another skill loaded.

## Pitfalls
- Vague descriptions: the skill never triggers, or triggers everywhere.
- Restating general knowledge: wastes context and buries the project-specific parts.
- Invented flags or APIs: verify every command against real docs or a dry run.
- One giant skill for a whole domain: split by task so each loads only when needed.
- Untested skills: a skill that never fired in testing will not fire in use.
