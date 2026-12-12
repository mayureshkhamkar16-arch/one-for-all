---
name: module-regression-check
description: Checks that a changed module still behaves as before for all its dependents by comparing outputs, tests and contracts against the main branch.
category: quality
triggers: [regression check, did i break anything, module regression, compare with main, golden output, behavior diff, regression test]
agents: [test-swarm, qa-jury, tdd-loop]
---
# Module regression check

After changing a module, you have evidence that its existing behavior is unchanged for every dependent, except for the intended change, which is listed explicitly.

## When to use
- After refactoring, optimizing or upgrading a shared module.
- After an agent made broad edits across a module.
- Before merging changes to parsers, formatters, pricing, permission rules or serializers.
- A bug fix that might change outputs for other inputs.

## Steps
1. State the intended behavior change in one or two sentences. Everything else must stay identical.
2. Run the module's own tests and the tests of its dependents, not only the files you edited (see change-impact tools such as `jest --changedSince`, `nx affected`, or a reverse dependency search with `git grep`).
3. Build a golden output comparison for pure or data-transforming modules:
   - Collect a representative input set: production samples (anonymized), existing fixtures, edge cases.
   - Run inputs through the main branch build and save outputs to files.
   - Run the same inputs through your branch and diff:
   ```bash
   git worktree add ../base origin/main
   (cd ../base && ./run_module.sh inputs/ > /tmp/base_out.jsonl)
   ./run_module.sh inputs/ > /tmp/new_out.jsonl
   diff <(sort /tmp/base_out.jsonl) <(sort /tmp/new_out.jsonl)
   ```
4. Every diff line must be explained by the intended change. Unexplained differences are regressions until proven otherwise.
5. Check the public surface did not change by accident: exported names, function signatures, default values, thrown error types, event names, HTTP status codes.
6. For services, replay a sample of recorded requests against both versions and compare status codes and response bodies, ignoring timestamps and IDs.
7. Check non-functional regressions on hot modules: run the existing benchmark on both builds and compare.
8. Add a regression test for each behavior you verified that had no test before, especially cases found in the golden diff.
9. Clean up with `git worktree remove ../base`.

## Checks (done when)
- Module and dependent test suites pass.
- Golden output diff is empty, or every difference is tied to the stated intended change.
- Public API surface is unchanged or the change is documented.
- Performance on hot paths is within noise of the main branch.
- New regression tests cover the previously untested behaviors that were checked.

## Pitfalls
- Comparing against your own earlier output instead of the main branch build.
- Golden inputs that are too clean. Include malformed, empty, huge and unicode inputs.
- Diff noise from timestamps, random IDs or map ordering. Normalize or sort before comparing.
- Updating snapshots or expectations in bulk to make tests pass. Each changed expectation needs a reason.
- Using production samples without removing personal data.
