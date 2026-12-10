---
description: Deterministic AI-slop scan (design + code) with the interaction floor; slop-guard fixes errors in place, max 3 rounds.
---

Run `python3 scripts/slop_scan.py ${ARGUMENTS:-.}` and hand the findings to `slop-guard` (reference 59). Errors block the stage. Add `--only design` or `--only code` to narrow, `--fail-on warn` for a strict gate in CI.
