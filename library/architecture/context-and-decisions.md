---
name: context-and-decisions
description: Maintains a concise project context file and decision log that people and AI agents read first; use when knowledge is lost between sessions or teammates.
category: architecture
triggers: [project context, decision log, context file, onboarding notes, why was this done, project memory, agent context]
agents: [project-memory, context-curator, docs-master]
---
# Keep project context and a decision log

Two short files at the repository root tell any newcomer, human or agent, what the system is, how to work in it, and which decisions are settled, so nobody re-litigates or re-discovers them.

## When to use
- New teammates or AI coding agents repeatedly ask the same orientation questions.
- Settled decisions get reopened because nobody can find the reasoning.
- Work happens in many short sessions and context is lost between them.
- A project is handed to another team.

## Steps
1. Create `CONTEXT.md` at the root with these sections, kept under about 150 lines:
   - Purpose: what the system does and for whom, two sentences.
   - Map: top-level folders and what lives in each.
   - Run: exact commands to install, test, lint and start locally.
   - Conventions: naming, error handling, where new code goes.
   - Boundaries: what must not be touched without review (migrations, auth, billing).
   - Glossary: domain terms with one-line definitions.
2. Create `DECISIONS.md` as an append-only log, newest first, one entry per decision:
   ```markdown
   ## 2026-03-01 Use cursor pagination for all list endpoints
   Why: offset paging timed out on large tenants. Alternatives: offset with caps. Link: ADR 0007
   ```
   Large decisions get a full ADR; the log links to it.
3. Record decisions the same day they are made, in the PR that implements them when possible.
4. Mark reversals explicitly: a new entry "Reverses 2026-03-01 ..." instead of deleting the old one.
5. Link both files from `README.md` and any agent instruction file your tools read, so they are loaded first.
6. Keep facts verifiable: commands must run, paths must exist. Add a CI step that runs the documented test command, or a script that checks listed paths exist.
7. Prune monthly: remove stale map entries, merge glossary duplicates, keep the log intact.
8. Never store secrets, credentials or personal data in these files; reference where secrets live (secret manager name) instead.

## Checks (done when)
- `CONTEXT.md` exists, is under about 150 lines, and its run commands work on a clean checkout.
- `DECISIONS.md` has dated entries with reasons and alternatives.
- Both files are linked from the README and from agent instruction files.
- No secrets or personal data appear in either file.
- The last review date is within the past month.

## Pitfalls
- Turning the context file into a full manual: link out to docs and keep it short.
- Logging decisions without the why: the reason is the valuable part.
- Editing history to hide reversed decisions: append reversals instead.
- Letting commands rot: verify them in CI or during each onboarding.
- Copying sensitive incident details into the log: summarise and link to access-controlled reports.
