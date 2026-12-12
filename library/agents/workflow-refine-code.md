---
name: workflow-refine-code
description: Guides an agent through refactoring without changing behaviour: pin with tests, small steps, checks after each, measure the gain; use to clean up code.
category: agents
triggers: [refactor, clean up code, simplify code, improve readability, reduce duplication, restructure module, tidy code]
agents: [deep-modules, two-pass-review, tdd-loop]
---
# Refine Code Without Changing Behaviour

Code becomes simpler, smaller or clearer through small, test-guarded steps, and observable behaviour stays exactly the same.

## When to use
- Code is hard to change, duplicated, or confusing to new readers.
- A feature is blocked by tangled structure in the area it touches.
- Review comments keep pointing at the same module.
- Dead code, unused flags or leftover experiments have built up.

## Steps
1. State the goal in measurable terms: remove duplication between two modules, cut a function under a size limit, delete dead code, or separate I/O from logic.
2. Confirm tests cover the behaviour you will touch. If coverage is thin, add characterization tests first and run them on the current code.
3. Make one refactoring at a time: rename, extract function, inline, move, replace conditional with lookup, delete unused code. Prefer the editor's or language server's automated refactorings where available.
4. After each step run tests, type checker and linter. Commit when green. If red, revert that step instead of debugging a pile of changes.
   ```bash
   <test command> && git commit -am "refactor: extract parse_header"
   # on failure: git restore . and take a smaller step
   ```
5. Keep behaviour identical: no new features, no bug fixes mixed in. If you find a bug, note it and fix it in a separate change.
6. Find dead code with evidence before deleting: search usages, check dynamic references (reflection, string-based routing, config), and check logs or coverage for runtime use.
7. Keep public interfaces stable, or add a compatibility shim and a deprecation note.
8. Measure the result: lines removed, functions simplified, duplicate blocks gone, test time, or a performance check if hot code was touched.

## Checks (done when)
- Tests covering the area passed before and after every step.
- No behaviour change: public outputs, APIs and stored formats are identical.
- Each commit is a single refactoring step that builds and passes.
- The stated goal is measurably met.
- Bugs found along the way are logged separately.

## Pitfalls
- Refactoring without tests: behaviour changes slip through. Pin first.
- Mixing fixes and features with refactors: review cannot tell intended changes from accidents.
- Big-bang rewrites: they stall and conflict. Take small steps.
- Deleting code that is used dynamically: search strings and config, not only symbols.
