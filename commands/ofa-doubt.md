---
description: Doubt cycle for one non-trivial decision: name the claim, extract artifact and contract, run a fresh adversarial reviewer, reconcile, max 3 cycles.
---

Run the doubt cycle from the `doubt-reviewer` agent on `$ARGUMENTS` (the decision, diff or assertion). This session orchestrates; `doubt-reviewer` is the fresh-context reviewer.

1. CLAIM: write the decision and why it matters in two or three lines. Keep it to yourself.
2. EXTRACT: the smallest artifact (diff, function, or 3 to 5 sentence proposal) plus the contract it must satisfy, reasoning stripped, contradicting evidence kept.
3. DOUBT: run `doubt-reviewer` with ARTIFACT and CONTRACT only, never the claim. In an interactive session, offer a cross-model second opinion and never skip it silently; any external CLI needs a PATH check, a test run, the exact command confirmed by the user, and stdin input.
4. RECONCILE: classify each finding as contract misread, actionable, trade-off or noise against the artifact text.
5. STOP: trivial findings only, 3 cycles (then escalate to the user), or the user says ship it.
