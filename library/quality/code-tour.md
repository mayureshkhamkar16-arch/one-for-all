---
name: code-tour
description: Produces a guided tour of a codebase that follows one real request or job end to end, with file and line anchors, for fast understanding.
category: quality
triggers: [code tour, walk me through the code, explain this codebase, how does this work, trace a request, code walkthrough, architecture tour]
agents: [understand-anything, archify, diagram-maker]
---
# Code tour

A short ordered walkthrough that follows real execution paths through the code, so a reader can explain how a request or job moves through the system within an hour.

## When to use
- Explaining a codebase to a new teammate, reviewer or agent.
- Before changing an unfamiliar area.
- Documenting a critical flow (checkout, auth, ingestion) that only one person understands.
- Preparing a handover.

## Steps
1. Get the shape first:
   ```bash
   git ls-files | sed 's|/[^/]*$||' | sort | uniq -c | sort -rn | head -25
   git log --format= --name-only --since=6.months | sort | uniq -c | sort -rn | head -20
   git shortlog -sn --since=1.year | head
   ```
   This shows where code lives, what changes most, and who knows it.
2. Find entry points: `main` functions, server bootstrap, route tables, CLI command registry, queue consumers, cron definitions, framework config files.
3. Pick 2 to 4 flows that matter most, such as "user places an order" or "nightly import runs".
4. Trace each flow by reading, not guessing. Follow the call chain from entry point to storage and back. Confirm with a debugger breakpoint or a log line when unclear.
5. Write the tour as numbered stops. Each stop: `path/to/file.ext:line`, the function name, one or two sentences on what happens there and why.
6. Note cross-cutting pieces met on the way: auth middleware, validation, transactions, error handling, logging, caching, feature flags.
7. Add one small diagram per flow (sequence or boxes and arrows) if it has more than 5 stops.
8. Mark surprises: hidden side effects, global state, magic config, dead branches. These are what readers most need to know.
9. Keep line anchors stable: link to a commit hash or tag, or anchor on function names rather than line numbers.
10. Save the tour next to the code (for example `docs/tours/checkout.md`) and update it when the flow changes.

## Checks (done when)
- Each flow starts at a real entry point and ends at storage, a response or an external call.
- Every stop points to an existing file and symbol at the referenced commit.
- A reader new to the repo can answer "where would I change X" for each flow.
- Surprises and side effects are called out explicitly.
- The tour fits in under 15 minutes of reading per flow.

## Pitfalls
- Describing folders instead of execution. Folder trees do not explain behavior.
- Writing the tour from memory or file names. Read the code or run it.
- Covering everything. A tour of 3 core flows beats a shallow tour of 30 files.
- Raw line numbers that rot on the next commit. Pin to a commit or use symbol names.
- Skipping error paths. How failures propagate is often the most important part.
