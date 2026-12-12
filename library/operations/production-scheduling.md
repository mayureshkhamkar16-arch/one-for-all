---
name: production-scheduling
description: Builds a finite-capacity production schedule that respects machines, labor, materials and changeovers, then tracks adherence and replans on disruptions.
category: operations
triggers: [production schedule, shop floor plan, capacity planning, changeover time, bottleneck, work orders, schedule adherence, manufacturing plan]
agents: [dsa-coach, backend-data-master]
---
# Production Scheduling

Work orders are sequenced on real capacity with materials confirmed, the bottleneck stays busy, and the plan is updated fast when a machine or supplier fails.

## When to use
- Due dates are missed while some machines sit idle.
- Scheduling lives in one planner's spreadsheet.
- Changeovers eat a large share of capacity.
- Adding shifts or equipment and need to see the effect.

## Steps
1. Model resources: machines or lines with available hours per shift, calendars, planned maintenance; labor skills where they limit output.
2. Model routings per product: operations in order, resource, setup time, run time per unit, transfer batch size.
3. Check material availability (bill of materials against on-hand and incoming) before releasing an order. Unreleasable orders wait with a reason.
4. Find the bottleneck: the resource with highest load / capacity over the horizon. Schedule it first, then the steps before and after around it.
5. Sequence on the bottleneck:
   - Group similar products to cut changeovers (setup families).
   - Order by due date within families, then check lateness.
   - Protect the bottleneck with a small time buffer of work in front of it.
6. Freeze the next 1 to 3 days (frozen zone) so the floor is not whipsawed; allow changes only beyond it unless a priority order is approved.
7. Publish the schedule per resource with order, quantity, start and end, and materials staged.
8. Measure daily: schedule adherence (orders started and finished as planned), output vs plan, bottleneck utilization, changeover time, on-time delivery.
9. On disruption (breakdown, missing material), reschedule from the current state, notify affected customers early, and log the cause.

```text
load_pct = sum(setup + qty * run_time) / available_hours * 100   # per resource per period
```

## Checks (done when)
- No resource is loaded above 100 percent in the published schedule.
- Every released order has materials confirmed.
- The frozen zone is defined and changes inside it are logged with an approver.
- Daily adherence and bottleneck utilization are reported.
- A disruption replanning was done within the agreed time.

## Pitfalls
- Scheduling to infinite capacity, which produces plans no one can meet.
- Optimizing non-bottleneck utilization; it only builds inventory.
- Ignoring setup times in run-time estimates.
- Releasing orders without materials, filling the floor with half-finished work.
- Replanning the whole horizon every hour; respect the frozen zone.
