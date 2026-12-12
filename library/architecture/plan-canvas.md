---
name: plan-canvas
description: Captures a project on a one-page plan canvas covering problem, users, constraints, options, risks and milestones; use to align a team before committing effort.
category: architecture
triggers: [plan canvas, one page plan, project canvas, kickoff, scope alignment, project brief, align team, lean plan]
agents: [plan-critic, product-jury, spec-writer]
---
# Fill a one-page plan canvas

One page that everyone can read in five minutes and agree on: the problem, who has it, what done looks like, the chosen approach, the main risks and the next milestones.

## When to use
- Kicking off a project, epic or spike.
- Stakeholders disagree on scope or priority.
- Before writing a detailed blueprint or spec.
- Restarting a stalled project that lost its direction.

## Steps
1. Create `PLAN.md` (or a page in your docs tool) with these nine boxes, each limited to three to five bullets:
   ```markdown
   ## Problem      ## Users and jobs   ## Success metrics
   ## Constraints  ## Options          ## Chosen approach
   ## Risks        ## Milestones       ## Open questions
   ```
2. Problem: describe the current pain with evidence (support tickets, metrics, quotes). No solution words here.
3. Users and jobs: who is affected and what they are trying to get done; name the primary user if there are several.
4. Success metrics: two or three measurable outcomes with baseline and target and a date, for example "manual reconciliation time from 6 h to 1 h per week by Q3".
5. Constraints: deadline, budget, team size, mandatory tech, regulatory or data residency needs, dependencies on other teams.
6. Options: at least two approaches including the cheapest possible one (process change, off-the-shelf tool). One line on cost and risk each.
7. Chosen approach: pick one and state why in one or two lines; link an ADR if it is costly to reverse.
8. Risks: top three with a mitigation each. Include at least one delivery risk and one adoption risk.
9. Milestones: three to five dated, demonstrable checkpoints (a demo, a pilot with N users), not activity names.
10. Open questions: each with an owner and a date.
11. Review in a 30-minute session; record agreement or changes on the page and date it. Revisit at each milestone.

## Checks (done when)
- All nine boxes are filled and the page fits on one screen or printed page.
- Metrics have baseline, target and date.
- At least two options were compared, including a low-cost one.
- Every risk and open question has an owner.
- Key stakeholders have reviewed and the review date is recorded.

## Pitfalls
- Writing the solution into the problem box: keep problem and approach separate.
- Vanity metrics (lines shipped, tickets closed): measure user or business outcomes.
- A canvas that is never updated: revisit at each milestone and mark changes.
- Letting the canvas grow into a spec: if a box needs more than five bullets, link out.
- Skipping the cheap option: sometimes it wins and saves the project.
