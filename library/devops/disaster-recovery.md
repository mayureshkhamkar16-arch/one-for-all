---
name: disaster-recovery
description: Plans and rehearses disaster recovery with RTO and RPO targets, failover runbooks and game days; use when a region, account or provider loss must be survivable.
category: devops
triggers: [disaster recovery, dr plan, rto rpo, failover, multi region, game day, business continuity, region outage, pilot light]
agents: [devops-master, runbook-generator, plan-critic]
---
# Disaster Recovery Planning

A written, rehearsed plan that restores critical services within agreed RTO and RPO after losing a region, account, provider or key system.

## When to use
- Defining reliability commitments to customers or regulators.
- After a major outage revealed no tested recovery path.
- Architecture review for a new critical system.

## Steps
1. Run a business impact analysis: list services, rank by impact per hour of downtime, and agree RTO and RPO per tier with the business owner (for example Tier 1: RTO 1 hour, RPO 5 minutes).
2. List disaster scenarios: region outage, cloud account compromise or lockout, accidental mass deletion, ransomware, DNS or CDN provider failure, identity provider failure, loss of a key person.
3. Pick a pattern per tier, trading cost for speed:
   - Backup and restore: cheapest, hours to days.
   - Pilot light: data replicated, minimal compute off, tens of minutes to hours.
   - Warm standby: scaled-down copy running, minutes.
   - Active-active: both regions serve, near zero RTO, highest cost and complexity.
4. Replicate data to the recovery site (cross-region database replicas, object storage replication) and keep immutable backups in a separate account.
5. Define all infrastructure as code so the recovery site can be built from scratch; store the code and state access outside the primary region.
6. Plan traffic failover: DNS with health checks and low TTL (60 to 300 seconds) or a global load balancer. Document who decides to fail over and how.
7. Keep break-glass access: emergency accounts with hardware MFA, stored offline, tested quarterly, alerting on any use.
8. Write runbooks per scenario: detection signal, decision owner, step-by-step commands, verification, communication templates, and failback steps.
9. Run game days at least twice a year: simulate a scenario in a controlled way, time each step, and fix gaps found.
10. Review the plan after every architecture change and every real incident.

## Checks (done when)
- Every Tier 1 service has an agreed RTO and RPO and a mapped DR pattern.
- The last game day met RTO and RPO, or gaps have owners and dates.
- The recovery environment can be built from code without access to the primary region.
- Break-glass credentials were tested within the last quarter.
- Contact lists and status page access work when the main SSO is down.

## Pitfalls
- DR plans that depend on the failed component (runbooks in the down wiki, CI in the down region, SSO that is out).
- Replication copies corruption and deletions instantly; replicas are not backups.
- Untested failback; returning to the primary often causes a second outage.
- Hidden single points: one DNS provider, one secrets store, one third-party API.
- Cost-cutting standby capacity below what peak traffic needs; check quotas in the recovery region ahead of time.
