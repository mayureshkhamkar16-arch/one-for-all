# Clarify, plan and preview

## Questions (Gate AG1)

- The grill comes first (`grill-me`, loop step 2): rounds of the whole answerable frontier until every decision is settled and the user confirms. After it, this gate asks only new questions research raised, usually none.
- One round, at most seven questions, numbered.
- Each question has a recommended answer, worded so "yes" accepts it. Offer "accept all defaults".
- Ask only what changes the build: audience, platform, scale, budget and timeline, brand and tone, data sensitivity, integrations, hosting, locale, accessibility needs, success metric.
- Facts come from research or the repo, never from the user.
- Record answers in `.ofa/decisions.md`. Never ask a recorded decision again.

## Plan contents (`.ofa/plan.md`)

Goal, scope, non-goals, architecture, data model, API and design contracts, file map with one owner per file, tasks, risks, test seams, rollout and rollback.

Each task is the smallest unit with its own test and a command that proves it. Format: task, files, interface, test, check command, owner role.

## Previews by project type

| Project | Preview before code |
|---|---|
| Website or app | Sitemap, low-fidelity wireframes, storyboard of the main flows, optional static HTML mock |
| Backend or API | Sequence diagram, entity diagram, endpoint table with error cases |
| Hardware or embedded | Block diagram, bill of materials with verified part numbers, wiring diagram, pin map, power budget, safety notes (voltage, current, heat), bench test plan |
| Data or ML | Data flow, evaluation plan, failure cases |
| Motion or video | Storyboard frames, shot list, timing |
| Any | A PDF export of the plan when the user wants to circulate it |

## Gate AG2 protocol

1. Present a short summary, the decisions made and the open risks.
2. Version the plan (v1, v2). On change requests, route design changes through the Designer, update contracts, and note the change in `decisions.md`.
3. Repeat until the user approves. No code before approval.
4. A change that alters scope or cost after approval returns to AG2.
