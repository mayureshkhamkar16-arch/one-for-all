---
name: refactoring-safely
description: Restructures code without changing behavior using characterization tests, small reversible steps and separate commits, so refactors never become outages.
category: quality
triggers: [refactor, refactoring, restructure code, clean up safely, extract function, rename safely, legacy code change, strangler, clean up code, simplify code, improve readability, reduce duplication, restructure module, tidy code]
agents: [deep-modules, tdd-loop, two-pass-review]
---
# Refactoring safely

Code structure improves in small verified steps while observable behavior stays exactly the same, proven by tests that ran green after every step.

## When to use
- Code must change for a feature but its structure makes that risky.
- Hotspot files are long, tangled or duplicated.
- Replacing a module or library behind an interface.
- Preparing legacy code for tests.

## Steps
1. Write down the goal in one sentence: what the code should look like after, and why it helps the next change.
2. Secure behavior with characterization tests: call the current code with representative inputs and assert its current outputs, even odd ones. Cover branches you will touch. Use snapshot or golden files for complex outputs.
3. Run coverage on the area to confirm the tests reach the code you will move.
4. Separate refactoring from behavior change. Never fix a bug or add a feature in the same commit as a refactor. Note bugs you find and fix them after.
5. Work in small named steps, running tests after each:
   - Rename (use the IDE's rename, not find and replace).
   - Extract function or variable.
   - Inline a needless indirection.
   - Move function to the module that owns its data.
   - Replace conditional with polymorphism or a lookup table only when branches keep growing.
   - Introduce a parameter object for long argument lists.
6. Commit at each green step. If tests fail and the cause is not obvious in a few minutes, revert to the last commit instead of debugging forward.
7. For big replacements use the strangler approach: put an interface in front of the old code, route a small share of calls to the new implementation behind a flag, compare results, then migrate fully and delete the old path.
8. Keep public interfaces stable. If one must change, add the new one, migrate callers, deprecate, then remove in a later release.
9. Review the final diff: it should be easy to verify that each change is behavior-preserving. Large mechanical moves go in their own PR.
10. Delete dead code only with evidence: search usages, check dynamic references (reflection, string-based routing, config) and check logs or coverage for runtime use.
11. Measure the result against the goal from step 1: lines removed, duplicate blocks gone, functions simplified, test time, or a benchmark if hot code was touched.

## Checks (done when)
- Characterization tests existed and passed before the first structural change.
- All tests pass after every commit, not only at the end.
- No test expectations changed, except where a test was asserting implementation details and that is explained.
- No behavior change, bug fix or feature is mixed into refactor commits.
- The stated goal is met and the next intended change is now simpler.
- The stated goal is measurably met.

## Pitfalls
- Refactoring without tests and relying on "it looks the same". Write characterization tests first.
- Long-lived refactor branches that conflict with everyone. Merge small steps to main often.
- Changing formatting, naming and logic in one diff that no one can review.
- Introducing abstractions for hypothetical future needs. Refactor toward the change you actually need.
- Forgetting non-code consumers: reflection, serialized class names, config keys, log queries and dashboards that depend on names.
