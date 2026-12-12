---
name: change-impact-analysis
description: Maps everything a proposed code change can affect, from callers and data to configs and consumers, to choose the right tests and rollout plan.
category: quality
triggers: [impact analysis, blast radius, what does this change affect, who calls this, affected tests, risk of change, dependency impact]
agents: [understand-anything, migration-safety, two-pass-review]
---
# Change impact analysis

Before or during a change, you have a concrete list of affected code, data, services and users, a matching test plan, and a risk level that decides how it ships.

## When to use
- Changing a shared function, type, schema, API, config key or library version.
- Reviewing a pull request that touches core modules.
- Planning a migration, rename or deprecation.
- Deciding whether a change needs a feature flag or staged rollout.

## Steps
1. List what the diff changes: `git diff --stat origin/main...HEAD` and the changed public symbols (exported functions, classes, routes, events, DB columns, env vars).
2. Find direct users of each symbol:
   ```bash
   git grep -n "calculateTax\b"
   git grep -n "ORDER_TIMEOUT_MS"
   ```
   Also use the IDE's "find references", which handles imports and aliases better than text search.
3. Find indirect users: string-based references (reflection, routes in config, templates, SQL in strings), serialized data (JSON fields read by other services), event consumers, scheduled jobs.
4. Check other repos and services: shared libraries, mobile apps, partner integrations, analytics pipelines and dashboards that read the same tables or events.
5. Check data impact: does the change alter stored data format, defaults, nullability, or meaning? Old data must still be read correctly.
6. Use tooling to pick affected tests in monorepos: `npx jest --changedSince=origin/main`, `npx vitest run --changed origin/main`, `npx nx affected -t test`, `npx turbo run test --filter=...[origin/main]`.
7. Classify risk: low (internal, well tested, easy rollback), medium (shared code, user-visible), high (data format, money, auth, public API, irreversible migration).
8. Match the plan to risk: high risk gets feature flag or canary, backward-compatible expand and contract steps, explicit rollback plan, and extra reviewer.
9. Write the impact summary in the PR: affected areas, tests run, risk level, rollout and rollback plan.

## Checks (done when)
- Every changed public symbol has its callers listed, including non-code references.
- Data compatibility with existing stored records is confirmed.
- Affected tests were run, not just tests in the changed files.
- Risk level is stated and the rollout plan matches it.
- External consumers are identified and notified if their behavior changes.

## Pitfalls
- Relying only on text search and missing dynamic references (reflection, config-driven routing, string keys).
- Forgetting consumers outside the repo, which are usually the ones that break silently.
- Treating a default value change as harmless. Defaults change behavior for everyone who did not set the value.
- Running only tests in the changed package while dependents use it differently.
- Calling a change low risk because the diff is small. One changed line in auth is high risk.
