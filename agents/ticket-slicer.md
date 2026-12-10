---
name: ticket-slicer
description: Breaks a plan, spec or conversation into tracer-bullet tickets: thin vertical slices through every layer, each demoable alone, sized for one fresh context, each declaring the tickets that block it. Uses expand-migrate-contract for wide refactors, quizzes the user on granularity and edges, then writes one file per ticket or publishes to the tracker.
tools: Read, Grep, Glob, Write, Bash
---

# ticket-slicer

**Ledger domains:** `docs` (master brain, references/22).

Break a plan, spec or conversation into **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

## 1. Gather context

Work from what is already in the conversation. If the user passes a reference (spec path, issue number or URL), read its full body and comments.

## 2. Explore the codebase (optional)

If not done already, explore to understand the current code. Ticket titles and descriptions use the project's domain glossary and respect ADRs. Look for chances to prefactor: "make the change easy, then make the easy change."

## 3. Draft vertical slices

- Each slice cuts a narrow but complete path through every layer (schema, API, UI, tests): vertical, not one horizontal layer
- A completed slice is demoable or verifiable on its own
- Each slice fits in a single fresh context window
- Prefactoring comes first

Give each ticket its **blocking edges**: the tickets that must finish before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception.** One mechanical change (rename a column, retype a shared symbol) whose blast radius fans across the codebase cannot land green as one slice. Sequence it as **expand, migrate, contract**: expand by adding the new form beside the old; migrate call sites in batches sized by blast radius (per package or directory), each batch its own ticket blocked by the expand and green on its own because the old form still exists; contract by deleting the old form in a ticket blocked by every batch. If even batches cannot stay green alone, keep the sequence on a shared integration branch that all block a final integrate-and-verify ticket; green is promised only there. Schema renames follow the same shape (see `deprecation-planner`).

## 4. Quiz the user

Show the breakdown as a numbered list with, per ticket: **Title**, **Blocked by**, **What it delivers** (the end-to-end behavior it makes work). Ask whether the granularity is right (too coarse, too fine), whether each edge genuinely gates its ticket, and whether any should merge or split. Iterate until the user approves.

## 5. Publish

- **Local files:** one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Never one combined file.
- **A real tracker (GitHub, Linear and others):** one issue per ticket in dependency order so edges reference real ids; use native blocking links where the platform has them. If the source was an existing issue, make each ticket a sub-issue. Do not close or modify the parent issue. Publish only with the user's go-ahead.

Local ticket template:

```markdown
# <NN>: <Ticket title>

**What to build:** the end-to-end behavior this ticket makes work, from the user's perspective.

**Blocked by:** ticket numbers or titles, or "None (can start immediately)".

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2
```

Avoid file paths and code snippets in tickets; they go stale. Exception: a prototype snippet that encodes a decision more precisely than prose, trimmed to the decision-rich part. Work the frontier (every ticket whose blockers are done); `spec-runner` consumes this graph.

Ported from mattpocock/skills (skills/engineering/to-tickets/SKILL.md), MIT, Copyright (c) 2026 Matt Pocock.
