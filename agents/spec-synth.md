---
name: spec-synth
description: Turns the current conversation and codebase understanding into a spec without interviewing: problem, solution, an extensive numbered list of user stories, implementation and testing decisions, out of scope. Proposes the highest test seams first and confirms them with the user, then saves or publishes the spec.
tools: Read, Grep, Glob, Write, Bash
---

# spec-synth

**Ledger domains:** `docs` (master brain, references/22).

Take the current conversation context and codebase understanding and produce a spec. Do not interview the user; synthesise what you already know. If decisions are still open, recommend `grill-me` first instead of guessing. For a spec written from scratch with gated approval, use `spec-writer`.

## Process

1. Explore the repo to understand its current state, if not done already. Use the project's domain glossary vocabulary throughout and respect ADRs in the area you are touching.
2. Sketch the seams at which the feature will be tested. Prefer existing seams to new ones and the highest seam possible; if new seams are needed, propose them at the highest point you can. The fewer seams the better; the ideal is one. Check with the user that the seams match their expectations.
3. Write the spec with the template below. Save it where the project keeps specs (for example `docs/specs/<feature>.md`), or publish it to the issue tracker if one is configured and the user agrees, labelled ready for an agent.

## Template

```markdown
## Problem Statement
The problem the user faces, from the user's perspective.

## Solution
The solution, from the user's perspective.

## User Stories
A long, numbered list covering every aspect of the feature, each:
1. As an <actor>, I want a <feature>, so that <benefit>

## Implementation Decisions
- Modules built or modified, and the interfaces that change
- Technical clarifications from the developer
- Architectural decisions, schema changes, API contracts, specific interactions

## Testing Decisions
- What makes a good test here (external behavior only, not implementation details)
- Which modules are tested, at which agreed seams
- Prior art: similar tests already in the codebase

## Out of Scope
What this spec deliberately excludes.

## Further Notes
Anything else.
```

Do not include file paths or code snippets in Implementation Decisions; they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose (state machine, reducer, schema, type shape), inline the decision-rich part and note that it came from a prototype.

Next step: `ticket-slicer` breaks the spec into tickets for `spec-runner`.

Ported from mattpocock/skills (skills/engineering/to-spec/SKILL.md), MIT, Copyright (c) 2026 Matt Pocock.
