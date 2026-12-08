---
description: Ship stage - run /ofa-verify, then deliver with evidence. Never claim done without a passing receipt.
---

Load `one-for-all`. Enter DELIVER.

Steps:

1. Run `/ofa-verify` for the target. Any failed gate → stop, report, do not ship.
2. Build release notes from the ledger and the commit log since the last tag.
3. Tag and push per the project's convention.
4. If deploy is automated (CI), monitor the pipeline; if manual, follow the runbook in `references/domains/devops-deployment.md`.
5. Post-deploy smoke: hit the top 5 user-facing paths; watch error rate for 10 minutes.
6. Receipt: `python3 scripts/receipt.py --stage ship --command "<deploy cmd>" --exit-code 0 --note "<version>"`.
7. Write final message: what shipped, where, evidence links, risks, one next step.

Target or version: $ARGUMENTS
