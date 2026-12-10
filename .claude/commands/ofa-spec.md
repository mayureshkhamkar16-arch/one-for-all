---
description: Implement a spec and its tickets on one integration branch, one fresh implementer per unblocked ticket, then a two-axis review.
---

Run the `spec-runner` agent in its orchestrator role on `$ARGUMENTS` (spec path, plus tickets or tracker reference). This session is the orchestrator; agents do the hands-on work.

1. Read the spec and tickets as a task graph. No tickets: run `ticket-slicer` first and get the user's approval of the breakdown.
2. Create the integration branch (ask before opening any PR).
3. For each frontier ticket, start a fresh `spec-runner` in the implementer role, each in its own worktree and branch, building with the `tdd-loop` discipline.
4. Merge each finished branch into the integration branch; start implementers for newly unblocked tickets.
5. When all tickets are done, run `two-pass-review` on the integration branch (both axes, as `/ofa-review` does) and fix its findings in one fresh implementer.
6. Report the integration branch and clean up worktrees.

Never push without the user's go-ahead.
