---
name: blueprint-planning
description: Turns a feature or system goal into an implementation blueprint with components, interfaces, phases and risks; use before writing code for non-trivial work.
category: architecture
triggers: [blueprint, implementation plan, technical plan, design doc, plan the build, break down feature, system plan, roadmap phases]
agents: [plan-critic, spec-writer, ticket-slicer]
---
# Plan an implementation blueprint

A short written blueprint that names the components, interfaces, data changes, phases and risks, so implementation becomes a sequence of small verified steps.

## When to use
- Work spans several modules, services or more than a few days.
- Data model or public API changes are involved.
- Several people or agents will build parts in parallel.
- Requirements are clear enough to plan but the path is not.

## Steps
1. Restate the goal in two sentences and list non-goals. Write measurable success criteria (for example "checkout p95 under 400 ms", "import 1M rows under 10 min").
2. Inventory what exists: relevant modules, tables, endpoints, jobs, and their owners. Note constraints (deadlines, compliance, budget, team skills).
3. Draw the target shape: a component list with one-line responsibilities and the calls or events between them. A simple box-and-arrow diagram in Mermaid or plain text is enough.
4. Specify interfaces first: API endpoints with request and response shapes, event schemas, function signatures for module boundaries, and table changes as migration sketches.
5. Plan data changes with expand and contract: add new columns or tables, backfill, switch reads, then remove old fields in a later phase.
6. Split into phases that each ship something verifiable behind a flag:
   - Phase 0: scaffolding, interfaces, migrations (expand).
   - Phase 1: thinnest end-to-end path.
   - Phase 2+: remaining cases, performance, cleanup (contract).
7. For each phase list tasks of at most one day, their dependencies, and the test that proves each done.
8. Write a risk table: risk, likelihood, impact, mitigation, owner. Include rollback for each deploy step.
9. Mark open questions with an owner and a decision deadline; anything costly to reverse becomes an ADR.
10. Review the blueprint with one person who will build it and one who will run it, then freeze scope for phase 1.

## Checks (done when)
- Goal, non-goals and numeric success criteria are written.
- Every new interface (API, event, table) has a concrete shape.
- Each phase ends in a deployable, testable state with a rollback path.
- Tasks are at most one day each and have explicit dependencies.
- Risks and open questions have owners.

## Pitfalls
- Planning to the last detail before touching code: plan phase 1 deeply, later phases roughly.
- Phases that leave the system broken between deploys: each phase must be shippable.
- Skipping data migration strategy until the end: it usually dictates the phase order.
- No success metrics, so nobody can tell if it worked: write the numbers first.
- Hiding unknowns: list them and schedule a spike to resolve each.
