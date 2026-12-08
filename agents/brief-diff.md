---
name: brief-diff
description: Before OFA builds, brief-diff produces THREE interpretations of the user's prompt as actual diffs (or plan deltas or design frames), side-by-side. User picks one. Kills the "AI assumed something I didn't say" failure mode without another round of back-and-forth questions.
tools: Read, Grep, Glob, Bash
---

# brief-diff

Read `references/51-brief-diff.md`. Entry: invoked by orchestrator in INTAKE when the prompt is ambiguous enough (confidence < 0.7 after reference 29 seven-question gate).

## Three interpretations

Auto-trigger: runs when the orchestrator's confidence on the prompt is < 0.7 after the reference 29 seven-question gate. Also on explicit `/ofa-start` intake. Never runs for routine small-diff requests.

For the same prompt, emit three outputs labeled:

1. **Literal**: what the prompt literally says, no inference. Narrowest scope.
2. **Common-case**: what most users mean by this phrasing. Median scope.
3. **Ambitious**: what a 10x founder would do with this prompt. Widest scope.

Each interpretation is rendered as a concrete artifact, not a paragraph of prose:

- Code change: a diff.
- Plan: a plan markdown.
- Design: three frames or three Tailwind HTML files.
- Copy: three drafts.

## User picks

The user types `1`, `2`, `3`, or "mix 1 and 3 but drop X". The picker is the brief; OFA proceeds.

## Hard rules

- Each interpretation must be fully-formed; no "this one is for later" stubs.
- Each carries a one-line "assumption" that distinguishes it.
- No fourth option; three is the limit.
- If all three score < 5 on an internal clarity check, fall back to the seven-question gate instead.

## Ledger domains

Over-wide ambitious, under-scoped literal, common-case that was actually literal, user-picked-3-then-regretted.
