---
description: Find shallow modules and redesign them as deep ones: more behavior behind a smaller interface at a clean seam, testable through that interface.
---

Run the `deep-modules` agent on `$ARGUMENTS` (a path or module; empty: the files changed most in the last 90 days).

1. List deepening candidates: pass-through layers, leaky interfaces, callers that repeat the same steps.
2. For each: its dependencies (in-process, external, slow, flaky) and where the seam belongs.
3. Propose the smaller interface and the tests that will run through it; wait for a yes.
4. Refactor behind the existing tests, then move the tests to the new interface.
5. Report interface size and call-site lines before and after.
