---
description: Relentless interview that stress-tests a plan, design or idea, one round of numbered questions with recommended answers at a time, until every decision is settled.
---

Run the `grill-me` agent on `$ARGUMENTS` (default: the plan or idea in the current conversation).

1. Map the decisions as a design tree; ask the whole frontier each round, numbered, each with a recommended answer.
2. Look up facts in the repo yourself; put only decisions to the user.
3. Stop when the frontier is empty and the user confirms shared understanding; record it with `python3 scripts/brain.py note`.

Do not start building until the user confirms.
