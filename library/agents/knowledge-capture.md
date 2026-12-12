---
name: knowledge-capture
description: Captures what an agent session learned (findings, gotchas, commands, decisions) into the right durable doc before the session ends; use after investigations.
category: agents
triggers: [capture knowledge, write down findings, document what we learned, session notes, runbook from session, save learnings, post task notes]
agents: [docs-master, runbook-generator, project-memory]
---
# Capture Knowledge From a Session

Useful findings from a session end up in the right durable place (docs, runbook, decision log, code comment) in a form the next person or agent can act on.

## When to use
- A debugging or investigation session uncovered how something really works.
- You ran a non-obvious sequence of commands that will be needed again.
- A decision was made in chat that others need to know.
- An incident or outage was resolved.

## Steps
1. Before ending the session, list candidate items: facts discovered, commands that worked, traps hit, decisions made, open questions.
2. Route each item to its home:
   - How to do a task: runbook or README section.
   - Why something is the way it is: decision log, or a one-line code comment at the surprising spot.
   - Project-wide convention for agents: the rules file.
   - Incident timeline and cause: a postmortem doc.
   - Open questions: an issue with an owner.
3. Write for action: steps with exact commands, expected output, and what to do if it differs. Use placeholders such as `<API_KEY>` for secrets.
4. Verify commands before saving: rerun them or copy them from the session's successful output, not from memory.
5. Add context in one line: date, versions, and the environment it applies to, so readers can tell when it may be stale.
6. Link both ways: the doc links to the related issue or PR, and the PR links to the doc.
7. Keep it short; remove dead ends unless they are traps others will likely fall into, in which case note them as "do not".
8. Commit docs with the code change when possible so they are reviewed together.

## Checks (done when)
- Every candidate item has a home or an explicit decision to drop it.
- Commands in the docs were verified in this session.
- Each note has a date and environment or version.
- Docs and the related PR or issue link to each other.
- No secrets appear in captured notes.

## Pitfalls
- Leaving knowledge in chat transcripts: nobody will search them. Move it to docs.
- Writing a narrative diary: readers need steps and reasons, not the story.
- Unverified commands: they mislead the next reader. Test them.
- One giant notes file: route items to where people look for them.
