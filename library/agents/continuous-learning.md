---
name: continuous-learning
description: Turns repeated corrections and session lessons into reviewed, versioned rules the agent loads next time; use when the same mistakes recur across sessions.
category: agents
triggers: [agent learns, save lessons, learn from mistakes, remember corrections, session learnings, improve agent over time, lessons learned]
agents: [project-memory, context-curator]
---
# Make an Agent Learn Across Sessions

A small, reviewed set of lessons, each with a trigger and evidence, that the agent loads at the right time so corrected mistakes stay corrected.

## When to use
- You correct the agent on the same convention or command in several sessions.
- A debugging session found a non-obvious fact about the project worth keeping.
- New team members (human or agent) keep hitting the same setup traps.
- The rules file is growing with stale or conflicting notes and needs discipline.

## Steps
1. Capture candidates at the end of a session: ask "what did I have to correct or discover that is not in the docs?" Record each as one line: situation, wrong behaviour, right behaviour, evidence (commit, error message, link).
2. Filter hard. Keep a lesson only if it is specific to this project or team, likely to recur, and not something the model already does by default. Drop one-off facts.
3. Write each lesson in a fixed format:
   ```
   - When: editing database migrations
     Do: create a new migration file; never edit an applied one
     Why: applied migrations are checksummed in CI (see ci log 2026-11-03)
   ```
4. Store lessons where the agent loads them: the project rules file for always-relevant items, or a topic file or skill that loads only when its trigger matches, to protect context.
5. Mark new lessons as provisional. Promote to permanent after they prove useful in 2 or more later sessions; delete if never triggered in 30 days.
6. Review lessons as code: changes go through version control and a reviewer, so a wrong lesson cannot spread silently.
7. Monthly, dedupe and resolve conflicts: merge near-duplicates, delete lessons superseded by tooling (a lint rule now enforces it), and keep the always-loaded set short.
8. Where a lesson can be enforced mechanically (lint rule, pre-commit hook, test), do that instead and remove the prose.

## Checks (done when)
- Each lesson has a trigger situation, an action and evidence.
- Lessons live in version control and changes are reviewed.
- The always-loaded rules stay under an agreed size (for example 200 lines).
- Lessons not triggered in 30 days are reviewed for deletion.
- At least one lesson has been converted to an automated check where possible.

## Pitfalls
- Saving everything: the rules file bloats and important lessons get ignored. Filter for recurrence.
- Lessons without evidence: nobody can tell if they are still true. Link the source.
- Auto-writing lessons from the model's own guesses: it can enshrine its own errors. Require human review.
- Never deleting: stale rules conflict with new code. Expire them.
- Prose where a check would do: a linter never forgets; a note can be skipped.
