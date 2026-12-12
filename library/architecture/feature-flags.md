---
name: feature-flags
description: Introduces feature flags for safe rollout, experiments and kill switches with owners, targeting and expiry; use to decouple deploy from release.
category: architecture
triggers: [feature flags, feature toggle, gradual rollout, kill switch, canary release, percentage rollout, dark launch, flag cleanup]
agents: [devops-master, deprecation-planner, observability-watchdog]
---
# Use feature flags safely

Code ships dark and is released by configuration to chosen users or percentages, with a kill switch for risky paths and a cleanup date for every flag.

## When to use
- Deploying unfinished or risky features without exposing them.
- Gradual rollout by percentage, region, plan or internal users.
- Needing an instant off switch for a costly or fragile dependency.
- Running controlled experiments.

## Steps
1. Choose a flag system: a managed or self-hosted flag service, or a simple config-backed store for small apps. The OpenFeature standard offers a vendor-neutral SDK API if you want to keep providers swappable.
2. Classify every flag at creation: release (short-lived), experiment (time-boxed), ops or kill switch (long-lived), permission or entitlement (long-lived, often better modelled as plan data).
3. Define flags in one typed registry with key, type, default, owner, purpose and expiry date:
   ```ts
   export const flags = { newCheckout: { key: "new-checkout", default: false, owner: "payments", expires: "2026-06-30" } };
   ```
4. Evaluate on the server with a context (user id, tenant id, region, plan). Client apps receive evaluated values, not targeting rules.
5. Defaults must be safe: if the flag service is unreachable, use the coded default (usually the old behaviour) with a short evaluation timeout and a local cache of last known values.
6. Percentage rollouts use sticky bucketing on a stable id (user or tenant), so a user does not flip between variants.
7. Keep flag checks at the edges: one check that selects an implementation, not the same flag scattered through dozens of functions.
8. Rollout plan: internal users, then 1 percent, 10, 50, 100, watching error rate, latency and business metrics at each step, with documented rollback (flip off).
9. Audit: flag changes are logged with who, when and old and new values; production changes need review for high-risk flags.
10. Test both paths: run tests with the flag on and off; for long-lived flags, keep both paths in CI.
11. Cleanup: when a release flag reaches 100 percent and is stable for an agreed period (for example 2 to 4 weeks), remove the check and the old code, then delete the flag. CI or a scheduled report lists flags past expiry.

## Checks (done when)
- Every flag has an owner, type and expiry date in the registry.
- The app runs correctly with the flag service unavailable, using defaults.
- Rollout bucketing is sticky per user or tenant (tested).
- Both flag states are covered by tests.
- An expired-flag report exists and has no entries older than the agreed window.

## Pitfalls
- Flags that never get removed: technical debt and combinatorial test paths. Enforce expiry.
- Using flags for authorisation or billing entitlements without auditing: model entitlements as data with access control.
- Evaluating flags in the browser with exposed targeting rules: sensitive segments leak. Evaluate on the server.
- Nested flags that depend on each other: untestable states. Keep flags independent.
- Default "on" for a risky feature: an outage of the flag service then enables it everywhere.
