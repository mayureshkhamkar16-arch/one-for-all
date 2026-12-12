---
description: Write a gated spec before any code: assumptions, testable success criteria, boundaries, then stop for approval. With --from-chat, turn this conversation into the spec without an interview.
---

Write a spec for `$ARGUMENTS`.

1. Default: run the `spec-writer` agent. It lists assumptions, turns vague asks into testable success criteria, covers objective, commands, structure, testing and always/ask/never boundaries, then stops for approval.
2. `--from-chat`: run the `spec-synth` agent instead. It writes the spec from what this conversation and the codebase already settled: problem, solution, numbered user stories, decisions, out of scope.
3. Save as `docs/specs/<slug>.md`. Build it with `/ofa-spec` once approved.
