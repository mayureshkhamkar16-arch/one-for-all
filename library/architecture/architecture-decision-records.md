---
name: architecture-decision-records
description: Records significant architecture decisions as short versioned ADRs with context, options and consequences; use when making or revisiting a technical choice.
category: architecture
triggers: [adr, architecture decision, decision record, why did we choose, tech choice, design decision, supersede decision]
agents: [docs-master, archify, council]
---
# Write architecture decision records

Every decision that is costly to reverse gets a one to two page record in the repository, so future readers know what was decided, why, and what it cost.

## When to use
- Choosing a database, queue, framework, cloud service or hosting model.
- Changing a boundary, protocol, data ownership rule or security model.
- A recurring debate keeps restarting because nobody remembers the reasoning.
- Reversing or replacing an earlier decision.

## Steps
1. Create `docs/adr/` in the repository. Number files sequentially: `0007-use-postgres-for-orders.md`. Never renumber.
2. Use one template for all records:
   ```markdown
   # 7. Use PostgreSQL for the orders service
   Status: Proposed | Accepted | Superseded by 0012 | Deprecated
   Date: 2026-03-01
   Deciders: <names or roles>
   ## Context
   ## Options considered
   ## Decision
   ## Consequences (good, bad, follow-ups)
   ```
3. Context: state forces and constraints with numbers (expected load, latency budget, team skills, budget, compliance needs). Avoid opinions without evidence.
4. Options: list at least two real alternatives, including "do nothing". For each, give pros, cons and a rough cost or risk.
5. Decision: one sentence in active voice ("We will use..."), then the deciding reasons.
6. Consequences: include the downsides you accept, the migration or operational work created, and a review trigger (for example "revisit if writes exceed 5k per second").
7. Open the ADR as a pull request with status Proposed. Reviewers comment on the PR; merge with status Accepted.
8. Records are immutable once accepted. To change a decision, write a new ADR and set the old one to "Superseded by NNNN"; edit only the status line of the old file.
9. Link the ADR from the code or config it governs (a comment in the module or the infra file) and from an index list in `docs/adr/README.md`.
10. Keep records short: if a record passes two pages, move analysis to an appendix or a linked design doc.

## Checks (done when)
- The ADR file exists with a number, status, date and all four sections filled.
- At least two options are compared with explicit trade-offs.
- Consequences list at least one accepted downside and one follow-up.
- The index lists the record and any superseded record points to its replacement.
- The decision was reviewed by someone who will operate or maintain the result.

## Pitfalls
- Writing the ADR after the fact as justification: draft it while options are still open.
- Recording trivial choices (a lint rule) dilutes the log: reserve ADRs for costly-to-reverse decisions.
- Editing an accepted ADR to reflect a new decision erases history: supersede it instead.
- Storing ADRs in a wiki nobody versions with code: keep them in the repository next to the code.
- Vague context ("needs to scale"): write the actual numbers and constraints.
