---
description: Two-axis review of the changes since a fixed point: Standards (repo rules plus a code-smell baseline) and Spec (does it do what was asked), reported side by side.
---

Run the `two-pass-review` agent on `$ARGUMENTS` (the fixed point: commit, branch, tag or `main`; ask if missing).

1. Confirm the ref resolves and the diff is non-empty; find the spec and the standards sources.
2. Run two `two-pass-review` agents in parallel with fresh contexts: one with axis Standards, one with axis Spec. Skip Spec if no spec exists and say so.
3. Present the reports under `## Standards` and `## Spec` without merging or reranking, then one line with findings per axis and the worst issue within each.

For a multi-persona verdict use `/ofa-code-jury` instead.
