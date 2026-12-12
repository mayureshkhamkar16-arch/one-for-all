---
name: automation-audit
description: Audits existing workflow automations, bots and scheduled jobs for owners, failures, permissions, cost and silent data damage, then fixes or retires them.
category: operations
triggers: [audit automations, zapier audit, scheduled jobs, bot inventory, broken workflow, automation cleanup, cron review, integration audit]
agents: [observability-watchdog, security-master, runbook-generator]
---
# Automation Audit

Every automation is listed with an owner, purpose, trigger, credentials and failure alerting, and the risky or unused ones are fixed or switched off.

## When to use
- Nobody knows what all the bots, zaps, scripts and cron jobs do.
- A silent automation failure caused lost or duplicated data.
- A staff member with many personal integrations is leaving.
- Before a security review or tool migration.

## Steps
1. Inventory from every source: no-code workflow tools, scheduled jobs (`crontab -l` per host, cloud schedulers), CI scheduled pipelines, chat bots, OAuth apps connected to the workspace, webhook endpoints.
2. Record per automation: name, purpose, owner team, trigger, systems read and written, credential used and its scope, last successful run, failure alert target, monthly cost.
3. Score risk 1 to 3 on each: writes data, touches money or customers, uses personal credentials, has no alerting, broad scopes. Sort by total.
4. For each high-risk item, check:
   - Is it idempotent on retry?
   - What happens if it runs twice or not at all?
   - Does it log enough to reconstruct what it did?
5. Replace personal credentials with service accounts and least-privilege scopes; store them in a secret manager.
6. Add failure alerts to an owned channel, plus a heartbeat check for jobs whose failure is silence.
7. Retire automations with no runs in 90 days or no owner who will claim them: disable first, wait two weeks, then delete.
8. Document each kept automation in a one-line registry entry plus a link to its runbook.
9. Schedule the audit every 6 months.

## Checks (done when)
- The registry lists every discovered automation with owner and credential.
- No automation runs on a departed person's account.
- Every money- or customer-touching automation has failure alerting and a heartbeat.
- Disabled items were verified unused for two weeks before deletion.
- Scopes were reduced where broader than needed.

## Pitfalls
- Deleting an unknown job immediately; disable first and watch for complaints.
- Only checking the tools you know; OAuth app lists and CI schedules hide many.
- Alerting on errors but not on missing runs; add heartbeats.
- Leaving secrets in workflow step configs visible to all editors.
- Fixing in place without telling the owner team; record changes in the registry.
