---
name: tdd-workflow
description: Drives a feature or fix through red, green, refactor cycles so every behavior is pinned by a failing test before code is written.
category: quality
triggers: [tdd, test first, red green refactor, write the test first, failing test, test driven, unit test loop]
agents: [tdd-loop, test-swarm]
---
# Test-driven development workflow

Each behavior lands as a small failing test, the least code that passes it, then a cleanup with all tests green. The result is a change whose tests describe exactly what it does.

## When to use
- Adding a new function, endpoint or rule with clear inputs and outputs.
- Fixing a bug: the regression test comes first and must fail on the current code.
- Changing logic that has weak or no tests and you need a safety net as you go.
- Pairing with an agent that tends to write code before thinking about behavior.

## Steps
1. Write a behavior list in plain words before touching code: happy path, edge cases (empty, zero, max, unicode, duplicates), error cases. Order it from simplest to hardest.
2. Pick the first item and write one test for it. Name it after the behavior, not the method: `rejects_order_when_cart_is_empty`.
3. Run only that test and watch it fail for the right reason (assertion failure, not an import or syntax error):
   ```bash
   npx vitest run -t "rejects order when cart is empty"
   pytest -x -k rejects_order_when_cart_is_empty
   go test -run TestRejectsEmptyCart ./orders/...
   ```
4. Write the smallest code that makes it pass. Hard-coding is fine at this stage; the next test forces generalization.
5. Run the whole file or package. All green before moving on.
6. Refactor with tests green: rename, extract, remove duplication between test and code. Run the tests after each edit, not at the end.
7. Commit at green. Small commits make it cheap to back out a wrong turn.
8. Take the next behavior from the list and repeat. Add new cases to the list as you discover them, do not chase them mid-cycle.
9. For bugs: reproduce in a test, confirm it fails, fix, confirm it passes, keep the test forever.
10. Keep a watch runner open for fast feedback: `npx vitest`, `npx jest --watch`, or `pytest-watch` if installed.

## Checks (done when)
- Every item on the behavior list has a test, and each test was seen failing before it passed.
- The full suite passes locally and in CI, with no skipped or focused tests (`.only`, `fit`, `@pytest.mark.skip`) left behind.
- Tests assert on outputs and observable effects, not on private fields or call order.
- Unit tests for the touched module run in under a few seconds.
- The commit history reads as a sequence of small green steps.

## Pitfalls
- Writing several tests at once, then a big implementation: you lose the signal of which test drove which line. One test per cycle.
- A test that never failed may be testing nothing (wrong file, wrong name filter, assertion on a mock). Always see red first.
- Mocking the unit under test or its pure helpers makes tests mirror the code. Mock only slow or external boundaries: network, clock, filesystem, randomness.
- Skipping the refactor step leaves duplicated, hard-coded code. Budget time for it every cycle.
- Over-specified assertions (exact error strings, full object dumps) break on harmless changes. Assert the parts the caller depends on.
