---
description: Set up or fix CI/CD so nothing reaches production without lint, types, tests, build, audit and size gates, with previews, staged rollout and a rollback.
---

Run the `ci-pipeline` agent on `$ARGUMENTS` (a repo path, a failing CI run, or empty for the current repo).

1. Read existing workflows; list the gates that are missing (lint, types, tests, build, dependency audit, bundle size, secrets scan).
2. Write or fix the jobs: actions pinned to a commit SHA, least-privilege `permissions`, no untrusted input in `run:`, concurrency that cancels stale PR runs, caching.
3. A failing run: read its log, find the first real error, fix the root cause; re-run until green (max 3 loops, then ask).
4. Add preview deploys, flags or staged rollout and a rollback workflow when the project deploys.
5. Report every gate with its job name and the evidence that it ran.
