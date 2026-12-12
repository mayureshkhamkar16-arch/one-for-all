---
name: dead-code-removal
description: Finds and safely deletes unused code, exports, files, dependencies and feature flags using static analysis plus runtime evidence before removal.
category: quality
triggers: [dead code, unused code, remove unused, unused exports, unused dependencies, cleanup flags, delete old code, knip, vulture]
agents: [slop-guard, deprecation-planner, two-pass-review]
---
# Dead code removal

Unused code, files, dependencies and stale flags are found with tools, confirmed unused with runtime evidence, and deleted in small reviewable batches with no behavior change.

## When to use
- After a feature was removed or a migration finished.
- Build times, bundle size or dependency count keep growing.
- Developers waste time reading or updating code that never runs.
- Feature flags have been fully on or off for months.

## Steps
1. Run static finders for the stack:
   ```bash
   npx knip                          # JS and TS: unused files, exports, dependencies
   npx depcheck                      # unused npm dependencies
   vulture src/ --min-confidence 80  # Python
   staticcheck ./...                 # Go, check U1000 unused
   deadcode ./...                    # Go, from golang.org/x/tools
   cargo clippy                      # Rust dead_code warnings
   ```
2. Treat results as candidates, not truth. Static tools miss dynamic use: reflection, dependency injection by name, string-based routing, templates, plugin registries, public library APIs used by other repos.
3. Confirm with evidence for each candidate:
   - `git grep` the name, including strings and config files.
   - Check other repos and services that might import it.
   - For endpoints and jobs: check access logs or metrics for calls in the last 30 to 90 days.
   - For code paths: add a log line or counter in production first if unsure, wait a full business cycle.
4. Stale feature flags: list flags at 0 or 100 percent for over a month. Inline the winning branch, delete the losing branch and the flag definition.
5. Delete in small batches grouped by area, one PR each. Deletion only, no refactoring mixed in.
6. Run the full build, typecheck and tests after each batch. Compiler and type errors confirm what was still used.
7. For public APIs, do not delete directly: deprecate, announce, wait for the agreed window, then remove.
8. Add the finder to CI (for example knip) so new dead code is caught at PR time.

## Checks (done when)
- Each deleted item had static and usage evidence that it was unused.
- Build, typecheck and all tests pass after deletion.
- No public API was removed without a deprecation period.
- Removed dependencies are gone from manifest and lockfile.
- A dead code check runs in CI.

## Pitfalls
- Deleting code called only via reflection, config or another repo. Search strings and check logs.
- Removing code used only by rare jobs (year-end, monthly reports). Check a long enough time window.
- Huge deletion PRs that hide a mistake. Keep batches small.
- Deleting tests along with "dead" code that was actually used. If tests reference it, investigate why.
- Leaving the flag check in place after removing one branch, creating confusing half-dead code.
