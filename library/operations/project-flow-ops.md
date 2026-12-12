---
name: project-flow-ops
description: Runs project delivery flow with a visible board, WIP limits, weekly cadence and status reports that surface risk early instead of at the deadline.
category: operations
triggers: [project status, kanban board, wip limit, weekly status report, project plan, delivery cadence, blocked tasks, milestone tracking]
agents: [ticket-slicer, plan-critic, project-memory]
---
# Project Flow Operations

Work moves across one board with explicit limits, blockers are raised within a day, and stakeholders get a short weekly status they can act on.

## When to use
- Starting a project with more than two people or one dependency.
- Work is "90 percent done" for weeks.
- Stakeholders ask for status in many different channels.
- A deadline is at risk and nobody can say how much.

## Steps
1. Write a one-page brief: goal, success measure, scope in and out, owner, target date, known risks.
2. Slice work into items that finish in 1 to 3 days, each with a done definition.
3. Use one board with columns: Backlog, Ready, In progress, Review, Done. Set a WIP limit on In progress of about the number of people, and on Review of about half that.
4. Mark blocked items visibly with the blocker and the person who can unblock. A blocker older than one working day is raised in the team channel.
5. Hold a short weekly planning slot: pull from Ready, re-check the target date, update risks.
6. Track two numbers: throughput (items done per week) and cycle time (start to done). Forecast with them, not with estimates alone.

```text
weeks_left ~= remaining_items / median_weekly_throughput
```

7. Send a weekly status in a fixed format:
   - Status: on track, at risk or off track (one word, honest).
   - Done this week, next week (3 bullets each).
   - Risks and decisions needed, with owner and date.
8. Keep a decision log with date, decision, who decided, and link.
9. Close the project with a short review: what shipped, what slipped and why, one process change.

## Checks (done when)
- The brief exists and the success measure is measurable.
- In-progress items never exceed the WIP limit for more than a day.
- No blocker is older than one working day without being raised.
- The weekly status went out on the same day each week with a clear status word.
- The forecast date comes from throughput data.

## Pitfalls
- Reporting green until the last week; define "at risk" criteria up front (for example forecast slips past the date).
- Huge tickets that hide progress; split until each finishes within days.
- Several boards for one project; one board is the source of truth.
- Starting new work to look busy while items wait in Review; finish before starting.
- Status reports full of activity, empty of decisions; always list what you need from readers.
