---
description: Multi-model consensus for high-stakes decisions (architecture, legal, launch go/no-go). Builds the round folder, collects answers, tallies by majority/weighted/compose.
---

Load `one-for-all`. Follow `references/32-council.md`. Invoke `council` agent.

Steps:

1. Build: `python3 scripts/council.py build "<question>"`.
2. Orchestrator dispatches each slot to the right model (reference 25 picks the id). Answers paste into `.ofa/council/round-<n>/<seat>.md`.
3. Tally: `python3 scripts/council.py tally --mode <majority|weighted|compose>`.
4. Verdict lands at `.ofa/council/round-<n>/VERDICT.md`.
5. Second round only if the first diverges across modes.

Question: $ARGUMENTS
