---
name: story-lifecycle
description: Moves a user story from idea through definition, build, release and outcome measurement with clear states and exit criteria; use for product work.
category: growth
triggers: [user story, story lifecycle, acceptance criteria, definition of ready, definition of done, backlog item, story workflow, outcome measurement]
agents: [spec-writer, ticket-slicer, product-jury]
---
# User story lifecycle

Defines the states a user story passes through, with entry and exit criteria for each, so stories are ready before build and measured after release.

## When to use
- Stories enter sprints half-defined and bounce back.
- Work ships but nobody checks whether it moved the target metric.
- A team is setting up its board workflow.
- Stories are too large to finish in one iteration.

## Steps
1. Use these states on the board: Idea, Discovery, Ready, In progress, In review, Released, Measured, Closed.
2. Idea: capture the problem, who has it and the evidence link. Exit when a product owner agrees it is worth exploring.
3. Discovery: validate the problem and sketch the solution.
   - Write the story: "As a [role], I want [capability], so that [outcome]."
   - Add the outcome metric and target (for example, raise report export completion from 60% to 75%).
   - Sketch the flow or wireframe and note open questions.
4. Ready (definition of ready), all must be true:
   - Acceptance criteria written as testable statements, for example in Given, When, Then form.
   - Small enough to finish in a few days; otherwise split by workflow step, data variation, or rule, not by technical layer.
   - Dependencies known, design available, analytics events named.
   - Edge cases listed: empty, error, permission, large data, accessibility, localization.
5. In progress: build with tests; keep the story's scope fixed and capture new ideas as new stories.
6. In review (definition of done): code reviewed, tests pass, acceptance criteria demonstrated, analytics events firing, docs and changelog updated, feature flag configured.
7. Released: record release date and flag rollout percentage. Notify support and update help content.
8. Measured: after an agreed window (often 2 to 6 weeks), compare the outcome metric to baseline and target. Write a one-line result.
9. Closed: decide keep, iterate (new story) or remove. Link the result to the original idea for future reference.
10. Review flow monthly: average time per state, stories reopened, share of stories that reached Measured.

## Checks (done when)
- Every story in Ready has testable acceptance criteria and a named outcome metric.
- No story in progress is estimated larger than the team's split threshold.
- Released stories have analytics events verified.
- At least 80% of released stories reach Measured with a written result.
- Board states and criteria are documented where the team works.

## Pitfalls
- Splitting by layer (backend story, frontend story) delivers nothing usable until all parts land; split by user-visible slices.
- Acceptance criteria that describe UI details but not behavior; test outcomes.
- Skipping the Measured state, so the team never learns what worked.
- Letting scope grow mid-build; new ideas go into new stories.
- Treating "done" as merged rather than released and verified.
