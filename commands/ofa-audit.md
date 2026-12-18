---
description: Audit. Default is the branch audit before a push (8 checks, verdict Clean, Minor or Blocking, file:line table). "deep" runs project-wide deep dives with sub-agents plus the release gates. Read-only.
---

Load `one-for-all`. Run the `audit` agent. Do not edit code.

- `/ofa-audit` or `/ofa-audit branch`: Level 1. `python3 scripts/audit_branch.py`, then the project's build and tests, then the verdict and findings table.
- `/ofa-audit deep`: Level 2. One sub-agent per deep-dive area (agents/audit.md), then every release gate G1 to G14 as a read-only probe (G6 as G6a to G6d), `dsa-coach` on hot-path files, and `/ofa-prelaunch` and `/ofa-agent-scan` where they apply.

Write `reports/audit-<unix_ts>.json`. Receipt: `python3 scripts/receipt.py --stage audit --command "AUDIT" --note "<verdict>, <n> findings"`. Deliver: verdict, top 5 fixes, what was not checked. No code dump.

Target: $ARGUMENTS
