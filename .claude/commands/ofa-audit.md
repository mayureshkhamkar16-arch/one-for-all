---
description: Enter AUDIT mode - severity-sorted gap report against lifecycle checklist + 14 release gates. Read-only.
---

Load `one-for-all`. Enter AUDIT mode. Do not edit code.

Steps:

1. Detect stack and project type; filter `references/01a..01d` accordingly.
2. Run every release gate G1-G14 as a read-only probe (install/lint/typecheck/build/responsive/perf/a11y/security/SEO/content/supply-chain/text-hygiene).
3. Dispatch specialists per `references/14-orchestration-flow.md`: security-master and qa-perf-a11y-master always; seo-playbook, backend-data-master, design-master as relevant.
4. Invoke `dsa-coach` on every hot-path file (any file with ≥1 nested loop or any file over 200 LoC with loops over collections).
5. Produce `reports/audit-<unix_ts>.json` with findings keyed by severity (S1/S2/S3/S4) and fix-first order.
6. Receipt: `python3 scripts/receipt.py --stage audit --command "AUDIT" --note "<n> findings"`.
7. Deliver: one-line summary, top 5 fixes, link to the JSON report. No code dump.

Target: $ARGUMENTS
