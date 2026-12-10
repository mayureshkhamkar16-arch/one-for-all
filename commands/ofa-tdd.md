---
description: Test-driven development in vertical slices: agree the seams first, then red to green one test at a time through public interfaces.
---

Run the `tdd-loop` agent on `$ARGUMENTS` (the feature or bug to build test-first).

1. Propose the seams under test with what each catches and misses; wait for the user to confirm.
2. One slice per cycle: failing test, watch it fail, minimal code, watch it pass.
3. Mock only at system boundaries; no implementation-coupled or tautological tests.
4. Report the seams, each cycle, and the final full-suite result.

Refactoring belongs to `/ofa-review`, not this loop.
