---
name: deployment-strategies
description: Chooses and runs rolling, blue-green or canary deployments with automated rollback gates; use when planning how a change reaches production safely.
category: devops
triggers: [blue green deployment, canary release, rolling deploy, rollback, feature flags, progressive delivery, zero downtime deploy]
agents: [devops-master, migration-safety, observability-watchdog]
---
# Deployment Strategies and Rollback

Every release reaches users gradually, is judged by metrics, and can be reversed in minutes without data loss.

## When to use
- Designing the release process for a new service.
- A bad deploy took down production and rollback was slow or manual.
- A change includes a schema migration or a risky behavior change.

## Steps
1. Pick the strategy by risk and cost:
   - Rolling: replace instances in batches; cheapest; old and new run together briefly.
   - Blue-green: full parallel environment, switch traffic at the load balancer or DNS; instant rollback; double capacity during release.
   - Canary: route 1%, then 5%, 25%, 50%, 100% to the new version with metric checks between steps.
   - Feature flags: deploy dark, release by flag; decouples deploy from release.
2. Define rollback criteria before release: error rate, p95 or p99 latency, saturation and a key business metric (checkouts, logins) compared against the baseline.
3. Automate canary analysis (Argo Rollouts, Flagger, cloud-native traffic shifting, or a service mesh) with pause durations long enough to collect signal, for example 5 to 10 minutes per step at real traffic.
4. Make every version backward and forward compatible for one release: both old and new code must run against the current schema and message formats.
5. Use expand and contract for schema changes: add nullable column, deploy code that writes both, backfill, switch reads, then drop the old column in a later release.
6. Keep the previous artifact deployable: immutable image tags, retained for at least several releases.
7. Practice rollback: the command or button must be documented and tested, for example `kubectl rollout undo deploy/<name>` or `helm rollback <rel> <rev>`.
8. Announce deploys as annotations on dashboards so regressions line up with releases.
9. Freeze or slow releases around peak events; require extra approval then.

## Checks (done when)
- Rollback criteria and the exact rollback command are written in the release runbook.
- A test release with an injected error is automatically halted or rolled back.
- Old and new versions run side by side against the same database without errors.
- Time from "decide to roll back" to "old version serving 100%" is measured and under 10 minutes.
- Deploy markers appear on the main service dashboard.

## Pitfalls
- Destructive migrations shipped with the code make rollback impossible; contract only after the new version is stable.
- Canary steps too short or traffic too low to detect a 1% error increase; size steps to get statistical signal.
- Sticky sessions or caches that pin users to the canary hide or amplify problems; check routing.
- Feature flags never removed become permanent branches; give each flag an owner and an expiry.
- Blue-green with shared stateful components (queues, cron jobs) runs jobs twice; disable workers on the idle color.
