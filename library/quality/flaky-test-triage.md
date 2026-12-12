---
name: flaky-test-triage
description: Finds, quarantines and fixes flaky tests by reproducing them under repetition, classifying the root cause and tracking each until stable.
category: quality
triggers: [flaky test, intermittent failure, test passes on retry, random ci failure, nondeterministic test, quarantine test, unstable test]
agents: [debug-loop, test-swarm, ci-pipeline]
---
# Flaky test triage

Flaky tests are found from CI history, reproduced on demand, fixed at the root cause, and kept out of the main signal while being fixed, so a red build means a real problem again.

## When to use
- CI fails and a rerun passes with no code change.
- Developers routinely hit "retry" on pipelines.
- A test fails only in CI, only in parallel, or only at certain times of day.
- Before trusting retries as a long-term setting.

## Steps
1. Collect evidence: list tests that failed then passed on the same commit over the last 2 to 4 weeks from CI results or JUnit XML reports. Rank by frequency.
2. Reproduce with repetition and no retries:
   ```bash
   npx playwright test path.spec.ts --repeat-each=50 --retries=0
   npx jest path.test.ts --runInBand    # loop in a shell: for i in $(seq 50); do ...; done
   pytest tests/test_x.py --count=50     # needs pytest-repeat
   go test -run TestX -count=200 -race ./pkg/...
   ```
3. Try to reproduce the CI conditions: parallel workers, random order (Jest `--randomize`, pytest-randomly), CPU limits, a different timezone (`TZ=Pacific/Auckland`), a different locale.
4. Classify the root cause:
   - Timing: fixed sleeps, missing awaits, assertions before async work completes.
   - Order or shared state: globals, singletons, shared DB rows, leaked mocks, test pollution.
   - Time and date: `now()` near midnight, DST, month ends, timezone assumptions.
   - Randomness: unseeded random data hitting rare values.
   - Concurrency: real races in the code (the test may be right).
   - Environment: network calls to real services, port collisions, resource limits.
5. Fix the cause: await the real condition, isolate data per test, inject a fake clock, seed random generators, mock external network, fix the race in product code.
6. If the fix will take longer than a day, quarantine: tag the test (for example `@flaky`) and run it in a separate non-blocking job. Open a ticket with an owner and due date.
7. Verify the fix with the same repetition count that reproduced it, at least 50 to 200 runs.
8. Track a flaky-rate metric (failed-then-passed runs per week) and review it in team rituals.

## Checks (done when)
- Each flaky test has a recorded root cause category and a fix or a ticket with an owner.
- The fixed test passes the repetition run that previously reproduced the failure.
- Quarantined tests still run in a non-blocking job and are not forgotten.
- Retry counts in CI are not increased to mask the problem.
- The weekly flaky rate trends down.

## Pitfalls
- Adding sleeps. They slow the suite and only shrink the window. Wait for a specific condition.
- Deleting the test. If it found a real race, you lose the only detector.
- Assuming the test is wrong. Some flakes are real concurrency bugs that users will hit.
- Quarantine without ownership turns into permanent skipped tests.
- Reproducing only alone. Many flakes need parallel runs or a specific order to appear.
