---
name: workflow-fix-defect
description: Guides an agent through fixing a bug: reproduce, write a failing test, find the root cause, fix once in shared code and check related paths; use for any defect.
category: agents
triggers: [fix bug, defect, something is broken, regression, error in production, bug report, it does not work]
agents: [debug-loop, tdd-loop, build-error-resolver]
---
# Fix a Defect at the Root

The bug is reproduced, captured in a failing test, fixed at its root cause in one place, and checked for siblings so it does not return.

## When to use
- A bug report, failing test, crash or production error arrives.
- A regression appeared after a recent change.
- The same symptom has been patched before and came back.
- You want a repeatable debugging routine for an agent.

## Steps
1. Collect facts: exact error and stack trace, input, environment, version or commit, and when it started. Ask for missing ones rather than guessing.
2. Reproduce locally or in a test environment with the smallest input. If it will not reproduce, add logging around the suspected path and gather more data before changing code.
3. Write a failing automated test that shows the bug. Run it and see it fail for the reported reason.
4. Find the root cause: trace from the symptom back to the first wrong value or state. For regressions, `git bisect` between a known good and bad commit narrows it fast:
   ```bash
   git bisect start <bad> <good>
   git bisect run <test command>
   git bisect reset
   ```
5. Search all callers of the faulty function and code with the same pattern (`rg -n "<pattern>"`); decide whether they share the bug.
6. Fix once, in the shared place, with the smallest change that addresses the cause. Avoid patching each symptom site.
7. Run the new test, the related suite and the full suite if fast. Check edge cases near the fix (empty, null, boundary values).
8. Write the PR or commit message with cause, fix and how it was verified. Link the issue.
9. If the bug reached production, note how detection could be faster (alert, test, validation) and file that follow-up.

## Checks (done when)
- A test reproduced the bug and now passes.
- The root cause is stated in one or two sentences.
- Callers and same-pattern code were checked.
- The full relevant suite passes.
- The change message explains cause and verification.

## Pitfalls
- Fixing the symptom (catching the error, adding a null check) while the bad data source remains.
- No failing test first: you cannot prove the fix works or prevent a return.
- Large refactors inside a bug fix: separate them so the fix is reviewable and revertible.
- Assuming the first plausible cause: confirm with the reproduction.
