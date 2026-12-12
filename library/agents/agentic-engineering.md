---
name: agentic-engineering
description: Builds software with coding agents through small slices, tests as the contract, reviewed diffs and measured results; use on agent-led work.
category: agents
triggers: [agentic coding, coding with agents, ai pair programming, agent writes code, agent driven development, working with coding agent]
agents: [slice-builder, tdd-loop, two-pass-review]
---
# Engineer Software With Coding Agents

Agent-written changes arrive as small, tested, reviewed slices that a human understands and can revert, rather than large unverified rewrites.

## When to use
- Coding agents write a meaningful share of a team's changes.
- Agent output is fast but review is slow or bugs slip through.
- Agents make sweeping changes when a small one was asked for.
- You want a repeatable routine for any agent-led task.

## Steps
1. Frame the task: goal, acceptance criteria, files in scope, files out of scope. Ask the agent to restate it and list unknowns before writing code.
2. Have the agent read before writing: relevant files, existing patterns, and tests. Ask for a short plan naming the files it will change.
3. Slice: each slice is one behaviour change that can be tested and reviewed in a few minutes (rough guide: under about 200 changed lines).
4. Tests first where practical: write or update a failing test that captures the acceptance criterion, run it to see it fail, then implement.
5. Run the full relevant checks after each slice: tests, type checker, linter, build. Paste the command and result, not a claim.
6. Review the diff yourself (or with a separate reviewer agent) before commit: unexpected files, deleted tests, disabled checks, new dependencies, secrets, broad error swallowing.
   ```bash
   git diff --stat main...HEAD      # scope check
   git diff main...HEAD -- tests/   # any weakened tests?
   ```
7. Commit per slice with a clear message. Never let the agent push to protected branches or merge without review.
8. When the agent goes off track (repeated failures, growing diff), stop, revert to the last good commit, and re-brief with what was learned, rather than piling on corrections.
9. Track a few numbers over time: review time per change, defects traced to agent changes, and rework rate. Adjust briefs and rules where they cluster.

## Checks (done when)
- Each change has acceptance criteria and a test that would fail without it.
- Every slice shows the commands run and their results.
- Diffs contain only in-scope files, with no disabled tests or checks.
- A human reviewed and understood each merged change.

## Pitfalls
- One giant prompt for a whole feature: diffs become unreviewable. Slice.
- Accepting "all tests pass" without output: ask for the command and result.
- Letting the agent weaken tests to pass: flag any test deletion or loosened assertion.
- Correcting a confused session forever: reset to a clean commit and re-brief.
