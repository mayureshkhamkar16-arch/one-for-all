---
description: Multi-model consensus for high-stakes decisions (architecture, launch go/no-go, migrations). For persona-jury voting, use /ofa-<jury>-jury commands instead.
---

Load `one-for-all`. Follow `references/32-council.md`. Invoke `council` agent.

For persona-based juries (design, legal, security, product, code, launch, translation, pricing, ux, vc, qa), use the dedicated `/ofa-<name>-jury` command. The council framework reference is `references/41-council-framework.md`.

Steps:

1. Build: `python3 scripts/council.py build "<question>"`.
2. Orchestrator dispatches each slot to the right model (reference 25 picks the id). Answers paste into `.ofa/council/round-<n>/<seat>.md`.
3. Tally: `python3 scripts/council.py tally --mode <majority|weighted|compose>`.
4. Verdict lands at `.ofa/council/round-<n>/VERDICT.md`.
5. Second round only if the first diverges across modes.

Question: $ARGUMENTS
