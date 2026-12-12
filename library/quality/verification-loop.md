---
name: verification-loop
description: Runs build, typecheck, lint, tests and a real run of the change in a loop until all pass, before claiming any work is done.
category: quality
triggers: [verify, verification loop, is it done, check before done, run all checks, prove it works, before handoff, green build]
agents: [build-error-resolver, tdd-loop, slop-guard]
---
# Verification loop

No change is reported as done until it builds, passes static checks and tests, and has been exercised for real, with the evidence captured.

## When to use
- At the end of any coding task, before saying "done" or opening a pull request.
- After an agent or teammate claims a fix works but has not shown output.
- After resolving merge conflicts or a large rebase.
- After upgrading dependencies or changing build configuration.

## Steps
1. Find the project's real commands. Read `package.json` scripts, `Makefile`, `pyproject.toml`, CI workflow files. Use what CI runs, not guesses.
2. Run the gates in order, cheapest first, stopping at the first failure:
   ```bash
   npm run build && npx tsc --noEmit && npx eslint . --max-warnings 0 && npm test
   ruff check . && mypy src && pytest -q
   go build ./... && go vet ./... && go test ./...
   cargo build && cargo clippy -- -D warnings && cargo test
   ```
3. On failure, read the first error fully. Fix the root cause, not the symptom. Do not silence it with ignores, `any`, `# type: ignore` or skipped tests.
4. Rerun from the gate that failed, then the full chain again once green.
5. Exercise the change for real: run the CLI with sample input, call the endpoint with `curl -i`, open the page and click the flow. Tests alone do not prove the feature is wired up.
6. Check the edges you touched: empty input, invalid input, the error path.
7. Review the diff yourself: `git diff` (or `git diff --staged`). Remove debug prints, commented code, stray files, unintended formatting churn.
8. Capture evidence: the command lines and their final output lines (test counts, exit code 0). Paste them in the PR or handoff.
9. If any gate cannot run (missing service, no credentials), say so explicitly and state what was not verified.

## Checks (done when)
- Build, typecheck, lint and tests all exit 0 in one uninterrupted run.
- The changed behavior was run outside the test suite and observed working.
- No new ignore comments, skipped tests or lowered thresholds were added to get green.
- The diff contains only intended changes.
- The handoff lists the exact commands run and any checks that were not possible.

## Pitfalls
- Running only the one test you wrote. Run the whole suite; your change may break a neighbor.
- Trusting a cached or incremental build. If results look odd, clean and rebuild.
- Declaring done after the tests pass when the new code is never called from the entry point. Always do the real run.
- Fixing a lint error by disabling the rule. Fix the code or justify the exception in the PR.
- Hiding unverifiable parts. Saying "could not test the email send, no SMTP in this environment" is better than implying it works.
