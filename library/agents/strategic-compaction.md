---
name: strategic-compaction
description: Plans when and how to compact or reset an agent's context at phase boundaries, preserving decisions in files; use for long sessions near the window limit.
category: agents
triggers: [compact context, when to compact, context reset, long session, summarize conversation, lost context after compaction, fresh session]
agents: [context-curator, project-memory]
---
# Compact Context at the Right Moment

Long work keeps its key decisions and state through compaction because they live in files, and compaction happens between phases rather than mid-change.

## When to use
- A session is past about 60 to 70 percent of the context window with work left.
- You are switching phases: research to plan, plan to implement, implement to review.
- After compaction the agent repeats work or contradicts earlier decisions.
- A long debugging session filled context with logs that no longer matter.

## Steps
1. Keep durable state outside the conversation from the start: a plan file (goal, decisions, open questions), a task checklist, and notes on non-obvious findings. Update them as you go.
2. Pick boundaries: compact or reset after a phase completes and its output is saved, not in the middle of an edit with uncommitted reasoning.
3. Before compacting, write a handoff block to the plan file:
   ```
   ## Handoff 2026-12-12 14:20
   Done: parser rewrite, tests green (commit a1b2c3d)
   Next: wire parser into CLI, update docs
   Decisions: keep old flag names for compatibility
   Watch out: fixture X is generated, do not edit by hand
   ```
4. Compact with guidance on what to keep, if your tool supports it (some CLIs accept instructions after a `/compact` command, such as "keep the file list and failing test names"). Otherwise start a fresh session and load the plan file.
5. Prefer a clean reset over compaction when the next phase needs little of the old history; reading a 40-line plan is cheaper and more reliable than a lossy summary.
6. After compaction, verify: ask the agent to restate the goal, next step and key constraints; correct any drift immediately.
7. Drop noise before it accumulates: summarize long logs to the error lines, and avoid pasting whole files when a range will do.

## Checks (done when)
- A plan or handoff file exists and is current before compaction.
- Compaction happened at a phase boundary with work committed or saved.
- After compaction the agent restates goal, next step and constraints correctly.
- No completed step was redone after the reset.

## Pitfalls
- Waiting for automatic compaction at the limit: it may fire mid-edit and drop key detail. Compact earlier, on purpose.
- Trusting the summary alone: decisions not written to a file are often lost.
- Compacting during a failing-test investigation: the exact error output disappears. Save it first.
- Re-loading everything after reset: load the plan and only the files needed next.
