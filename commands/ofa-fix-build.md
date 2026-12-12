---
description: Fix a failing build, test, lint or type-check run at the root: read the first real error, classify it, apply the smallest patch, re-run until green.
---

Run the `build-error-resolver` agent on `$ARGUMENTS` (the failing command, or pasted error output; empty: detect and run the project's build).

1. `python3 scripts/stack_detect.py --pretty` names the stack; read its manifest (package.json scripts, Makefile, pyproject, go.mod and so on) for the build, test and lint commands.
2. Run the failing command; take the first error, not the cascade.
3. Classify: dependency, syntax, type, assertion, config, network or flake.
4. Smallest patch that fixes the root cause; never silence a check, skip a test or pin around a real bug.
5. Re-run the same command, then the full suite. Max 3 loops, then stop and ask with the evidence.
