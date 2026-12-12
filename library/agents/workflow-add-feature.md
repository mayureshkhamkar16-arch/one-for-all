---
name: workflow-add-feature
description: Guides an agent through adding a new feature: clarify, find patterns, plan, test first, build in slices, verify and document; use for net-new functionality.
category: agents
triggers: [add a feature, new feature, implement feature, build new functionality, feature request, add endpoint, add screen]
agents: [slice-builder, tdd-loop, spec-writer]
---
# Add a New Feature

A new capability lands as small reviewed slices with tests, following existing project patterns, with docs and a changelog note.

## When to use
- Adding functionality that does not exist yet (endpoint, screen, command, job).
- The request has clear users and value but no design yet.
- The project has existing patterns the feature should follow.
- You want a predictable sequence an agent can run with light supervision.

## Steps
1. Clarify: write the goal, users, acceptance criteria as examples, non-goals, and constraints (performance, permissions, data). Ask about anything that would change the design.
2. Explore: find 2 or 3 similar existing features and note their structure, naming, error handling, tests and config. Search for reusable helpers.
3. Plan: list files to add or change, data or schema changes, API contracts, feature flag if needed, and slices in order. Each slice is independently testable.
4. Check the plan for risk: migrations, permission checks, external calls, and backward compatibility of public interfaces.
5. Slice by slice:
   - Write a failing test for the slice's behaviour.
   - Implement the minimum to pass.
   - Run the related tests, type checks and linter.
   - Commit with a message naming the slice.
6. Wire it up last: routes, menu entries, flag defaults. Keep the feature off behind a flag if it is incomplete.
7. Verify end to end: run the acceptance examples manually or with an end-to-end test; check error and permission paths.
8. Document: user-facing docs or help text, API reference updates, and a changelog entry.
9. Open a pull request with summary, slices, test evidence, risks and rollout plan.

## Checks (done when)
- Every acceptance example is covered by a passing test.
- The feature follows the structure of comparable existing features.
- Permission and error paths are tested.
- Docs and changelog are updated.
- The PR includes test evidence and a rollout or flag plan.

## Pitfalls
- Skipping exploration: the feature invents its own patterns and confuses maintainers.
- One huge commit: review is shallow. Slice.
- Missing authorization checks on new endpoints: test access as a user who should be denied.
- Enabling an unfinished feature by default: use a flag.
