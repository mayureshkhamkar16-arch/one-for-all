---
name: canary-watch
description: Watches a canary release against the stable baseline using error, latency and business metrics, then promotes or rolls back on set thresholds.
category: quality
triggers: [canary, canary release, progressive rollout, watch deploy, rollback decision, compare canary baseline, gradual rollout]
agents: [observability-watchdog, devops-master, runbook-generator]
---
# Canary watch

A new version takes a small share of real traffic, is compared side by side with the stable version on agreed metrics, and is promoted or rolled back by rule rather than by feel.

## When to use
- Deploying a risky change to a service with real traffic.
- Rolling out a new mobile backend, payment flow, or database access path.
- Your platform supports traffic splitting (service mesh, load balancer weights, Argo Rollouts, Flagger, feature flags).
- After an incident caused by a deploy that full rollout made worse.

## Steps
1. Before deploying, write the canary plan: traffic steps (for example 1, 5, 25, 50, 100 percent), minimum time per step (10 to 30 minutes, longer for low traffic), and the metrics with pass and fail thresholds.
2. Pick comparison metrics, canary versus baseline at the same time:
   - Error rate (5xx and handled errors): canary not more than baseline plus 0.5 percentage points.
   - Latency p95 and p99: canary not more than 10 to 20 percent above baseline.
   - Saturation: CPU, memory, connection pool, queue lag.
   - Business signal: checkout success, login success, events per minute.
   - Crash or exception counts by new signature.
3. Label metrics and logs with version so you can split them (a `version` or `revision` label on every metric and log line).
4. Confirm the rollback path works before starting: one command or one click, tested recently, and data migrations backward compatible.
5. Start at the smallest step. Watch dashboards and new error signatures in logs and error tracking.
6. Hold each step for the full minimum time even if things look fine. Some failures (cache expiry, batch jobs, memory growth) take time.
7. Make the decision by rule at each step: all metrics within thresholds means advance; any hard threshold breached means roll back immediately, investigate later.
8. With automated analysis (Argo Rollouts AnalysisTemplate, Flagger metrics), encode the same thresholds as queries so promotion is automatic.
9. After 100 percent, keep watching for one business cycle (often 24 hours) and keep the previous version ready for fast rollback.
10. Record the outcome, metric snapshots and any rollback reason in the release notes.

## Checks (done when)
- The canary plan with steps, durations and thresholds existed before the deploy.
- Canary and baseline metrics are separable by version label.
- Each promotion step has a recorded metric comparison.
- A breached threshold triggered rollback without debate.
- The post-rollout watch period ended without a new error signature.

## Pitfalls
- Too little traffic on the canary to be statistically meaningful. With low volume, extend step time or use synthetic traffic.
- Comparing canary to last week instead of the live baseline. Time of day and traffic mix change everything.
- Sticky sessions or caching sending only certain users to the canary, skewing results.
- Non-backward-compatible schema changes make rollback impossible. Expand first, contract later.
- Watching only technical metrics while a business flow silently fails with 200 responses.
