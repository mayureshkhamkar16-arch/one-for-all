---
name: recursive-decision-ledger
description: Keeps a ledger where big choices split into sub-decisions with options, choice, reason and reversibility; use so agents reuse past decisions.
category: agents
triggers: [decision log, decision ledger, record decisions, why did we choose, architecture decisions, track tradeoffs, sub decisions]
agents: [project-memory, archify, council]
---
# Keep a Recursive Decision Ledger

A single, append-only ledger of decisions, organized as a tree from big choices to sub-choices, that agents read before deciding and update after, so settled questions stay settled.

## When to use
- Agents or people reopen choices that were already made.
- A large decision (platform, data model) has many dependent smaller ones.
- New sessions or teammates need to know why things are the way they are.
- You want to see which decisions are cheap to reverse and which are not.

## Steps
1. Create the ledger as a version-controlled file or folder (for example `docs/decisions/ledger.md`) with one entry per decision:
   ```
   D-014 Store order totals as integer minor units
   Parent: D-009 Order data model
   Status: accepted 2026-12-02
   Options: decimal column; integer minor units; float (rejected)
   Choice and reason: integer, exact arithmetic and simple currency rules
   Reversibility: hard (data migration)
   Revisit if: we support currencies with more than 3 minor digits
   ```
2. Decompose: when a decision needs further choices, add children that point to it with `Parent`. Stop when a choice is cheap and local to one file.
3. Classify reversibility: easy (config or one file), medium (several modules), hard (data, public API, contracts). Spend effort in proportion.
4. Require a ledger lookup before deciding: agents search the ledger by keyword and cite the entry they follow.
5. Supersede, never edit history: a changed decision gets a new entry with `Supersedes: D-014` and the old one is marked superseded.
6. Link evidence: benchmarks, research notes, incidents or discussions that informed the choice.
7. Review open and hard entries monthly; check whether any "revisit if" condition has occurred.

## Checks (done when)
- Each decision has options, choice, reason, reversibility and a revisit condition.
- Child decisions point to their parent; no orphans except root decisions.
- Superseded entries are marked and link to their replacement.
- Recent changes that made significant choices cite a ledger entry.

## Pitfalls
- Recording only the winner: without rejected options, people re-propose them.
- Editing old entries: history is lost. Supersede instead.
- Logging trivial choices: the ledger becomes noise. Record what is costly or contested.
- A ledger nobody reads: make lookup a step in agent briefs and reviews.
