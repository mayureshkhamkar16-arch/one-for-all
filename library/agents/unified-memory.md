---
name: unified-memory
description: Designs one agent memory layer with typed stores, retrieval and expiry rules for facts, decisions and episodes; use when memory is scattered.
category: agents
triggers: [agent memory, long term memory, shared memory for agents, memory store, remember across sessions, memory design, vector memory]
agents: [project-memory, context-curator, backend-data-master]
---
# Design a Unified Agent Memory

One memory layer that every agent and session uses, with clear types, sources, retrieval rules and expiry, so agents recall what matters without filling context with stale notes.

## When to use
- Memory lives in several places (rules files, notes, chat history, a vector store) that disagree.
- Agents forget decisions between sessions or recall outdated facts.
- Several agents need the same project knowledge.
- Memory grows without limits and retrieval returns noise.

## Steps
1. Define memory types and where each lives:
   - Facts: stable project truths (stack, commands, owners). Plain files in the repo.
   - Decisions: choices with reasons. A decision log.
   - Preferences: user or team style choices. A small settings file.
   - Episodes: summaries of past sessions and incidents. Dated notes or a database.
2. Give every record: id, type, content, source (link or commit), created and last-confirmed dates, scope (project, team, user), and an expiry or review date.
3. Write rules for writing: only record what is likely to be reused; cite a source; prefer updating an existing record over adding a near-duplicate.
4. Retrieval: load facts and preferences that apply to most tasks at session start (keep this small); fetch decisions and episodes on demand by keyword or semantic search, top few results only.
5. Use semantic search only where keyword search fails; store embeddings next to records with the model name so they can be rebuilt.
6. Conflict handling: newer confirmed records supersede older ones; superseded records are marked, not silently deleted.
7. Privacy and safety: no secrets or personal data in memory; scope user-specific memory to that user; allow deletion on request.
8. Expire: review records past their review date; delete or reconfirm. Track memory size and retrieval hit rate.

## Checks (done when)
- Each memory type has one home and a documented schema.
- Every record has a source and dates.
- Session-start memory stays within an agreed token budget.
- No secrets or personal data are stored, verified by a scan.
- Stale records are reviewed on a schedule.

## Pitfalls
- Storing everything: retrieval returns noise and costs context.
- Memory without sources: nobody can tell if it is still true.
- Only vector search: exact names and commands match better with keyword search.
- Agents writing memory unreviewed: errors become permanent beliefs. Review important writes.
