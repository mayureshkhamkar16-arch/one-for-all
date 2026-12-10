---
description: Build an adaptive profile from your receipts and surface the top three usage-based nudges.
---

Load `one-for-all`. Follow the adaptive profile protocol.

Steps:

1. Run `python3 scripts/learn.py update` to rebuild `.ofa/profile.json` from `.ofa/receipts.jsonl`.
2. Run `python3 scripts/learn.py suggest` to print the top three nudges based on your usage.
3. Fold the nudges into the next session's defaults: pin the preferred tone, pre-load the modules you use most, lift the model class on gates you miss most.
4. Receipts never leave the project; the profile is local and ignored by git by default.

Args: $ARGUMENTS (`update`, `show`, `suggest`, or `reset`; default `suggest`).
