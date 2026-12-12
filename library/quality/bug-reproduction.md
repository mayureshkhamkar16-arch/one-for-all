---
name: bug-reproduction
description: Turns a bug report into a minimal, reliable reproduction and a failing test, isolating the cause with bisection before any fix is attempted.
category: quality
triggers: [reproduce bug, bug repro, minimal reproduction, cannot reproduce, git bisect, failing test for bug, isolate bug, regression hunt]
agents: [debug-loop, tdd-loop, understand-anything]
---
# Bug reproduction

A vague bug report becomes a minimal set of steps or a failing automated test that shows the bug every time, plus the commit or condition that introduced it.

## When to use
- A new bug report arrives with incomplete information.
- A bug is intermittent or only seen by some users.
- Before fixing any bug, so the fix can be proven.
- A regression appeared and you need the commit that caused it.

## Steps
1. Gather facts from the report: exact steps, expected and actual result, version or commit, environment (browser, OS, device, region, locale, timezone), user role, time of occurrence, request or trace IDs, error messages, screenshots.
2. Find logs and traces for the reported time and IDs. Error tracking events often show the exact input and stack.
3. Reproduce in the closest environment to the report: same version, same configuration, similar data. Change one variable at a time until it fails.
4. If it does not reproduce, list differences between your setup and theirs: data shape, permissions, feature flags, locale, timezone, network speed, browser extensions, cache state, concurrency. Test each.
5. Minimize: remove steps, data and code until removing anything more makes the bug disappear. The minimal case often reveals the cause.
6. Capture it as an automated failing test at the lowest level that shows the bug (unit over integration over e2e). Confirm it fails for the reported reason.
7. For regressions, find the introducing commit with bisection using that test:
   ```bash
   git bisect start
   git bisect bad HEAD
   git bisect good v1.3.0
   git bisect run npm test -- tests/cart-total.test.ts
   git bisect reset
   ```
8. For intermittent bugs, run the reproduction in a loop (50 to 200 times), under parallel load, and with varied seeds and clocks to raise the failure rate before investigating.
9. Write the repro summary on the ticket: minimal steps, failing test name, introducing commit if found, suspected cause, affected users or versions.
10. Only then fix: make the failing test pass, run the full suite, and keep the test as a permanent regression guard.

## Checks (done when)
- The bug reproduces reliably from written minimal steps or a failing test.
- The failing test fails for the reported reason, not a different error.
- For regressions, the introducing commit is identified or the search range is documented.
- The ticket contains the repro, environment details and scope of impact.
- After the fix, the test passes and stays in the suite.

## Pitfalls
- Fixing based on a guess without reproducing. You cannot prove the fix works.
- Using production data with personal information in repro cases or tests. Anonymize it.
- Bisecting with a flaky test, which points at the wrong commit. Stabilize the repro first.
- Stopping at "works on my machine". Environment differences are the clue.
- Writing the regression test only at the e2e level when a unit test would catch it faster and more reliably.
