---
description: Pick the cheapest model that can do each subtask: classify it XL, L, M or S and get the model id for your provider.
---

Run the `model-router` agent on `$ARGUMENTS` (the subtasks of the current plan, or one task).

1. Classify each subtask by reference 25: XL (architecture, security, hard debugging), L (feature work), M (routine edits, tests), S (search, formatting).
2. `python3 scripts/model_pick.py --class <XL|L|M|S> --provider <anthropic|openai|google|openrouter|local>`; `--print-table` shows the whole table.
3. Report one table: subtask, class, model id, why.

Model ids change often: confirm them against the provider's model list before a long run.
