---
description: Enter BUILD mode - vertical slices, tests-first for money/auth/data, dispatch waves, minimal diffs. Requires approved AG2.
---

Load `one-for-all`. Enter BUILD. Refuse if `.ofa/plan.md` does not exist or is not marked `approved: yes`.

Steps:

1. Read the approved plan. Confirm scope has not drifted; if it has, return to `/ofa-plan` for AG2 revision.
2. Dispatch wave 1 in parallel per `references/14-orchestration-flow.md`. `security-master` and `qa-perf-a11y-master` always on. For any file touching collections of unknown size, pre-invoke `dsa-coach` and gate on the complexity line.
3. Tests-first for: money paths, auth paths, data mutation paths. Write the failing test, then the smallest code that passes, then refactor.
4. Minimal diffs. No commented-out blocks. Comments explain why, not what.
5. Merge parallel reports with `python3 scripts/merge_reports.py reports/*.json`. Block on any open S1 or S2 finding.
6. After each slice: `/ofa-verify` for the touched files, then move to the next slice.
7. Receipt per slice, and one commit per task so any task can be reverted alone.
8. `slop-guard` after every write: `python3 scripts/slop_scan.py <changed paths>`; errors block the slice.
9. `--auto`: the approved plan is the only approval; tasks run back to back, and the run pauses on a failed gate or a risky step (migration, deletion, money path, auth change).

Scope: $ARGUMENTS
