---
description: Diagnosis loop for a hard bug or performance regression: tight red-capable feedback loop first, then reproduce, minimise, hypothesise, instrument, fix with a regression test, clean up.
---

Run the `debug-loop` agent on `$ARGUMENTS` (the symptom, error or failing behavior).

1. Build and run one fast, deterministic command that goes red on the user's exact symptom. No loop, no hypotheses: ask the user for access or artifacts instead.
2. Minimise the repro, then show 3 to 5 ranked falsifiable hypotheses.
3. Instrument one variable at a time with tagged `[DEBUG-xxxx]` logs.
4. Regression test at a correct seam, fix, re-run the original loop, remove all debug tags.

Redact every secret in what you show.
