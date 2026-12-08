# 32 - Council (multi-model consensus)

Ask more than one model (same or different provider) a hard question, collect answers, aggregate. Not for routine work; for decisions that cost a week when wrong.

## Mechanics

- `.ofa/council/round-<n>/QUESTION.md` holds the question.
- `.ofa/council/round-<n>/<seat>.md` holds one answer per seat. Default seats are three XL from three providers and two L from two providers.
- Tally modes:
  - **majority**: the first-line answer that gets more than half the votes wins.
  - **weighted**: XL=3, L=2, M=1, S=1.
  - **compose**: synthesise an answer that lists distinct positions and the full text of each.

## When to call it

- Architecture choice (SQL vs document; Edge vs Lambda; monorepo vs polyrepo).
- Legal interpretation (grey-area clauses; regulator silence).
- Pricing move.
- Launch go/no-go when the gates are green but something is uncomfortable.
- Choosing between two XL models when both are close.

## When not to call it

- Routine CRUD, obvious bug fixes, boilerplate, deterministic transforms.
- Incidents under the clock. Run `/ofa-incident`; council is deliberative.

## Costs

- Three XL and two L answers for one question: expensive by design.
- Second round: only if the first round diverges across modes. Diverging past round two means the question is under-specified; reshape it.

## Output

The verdict lands at `.ofa/council/round-<n>/VERDICT.md`. The orchestrator shows the verdict and the distinct positions to the user. The user decides; the council advises.

## Model routing

- All seats run at their declared class; reference 25 picks the id per provider.
- Never run council on anything smaller than L on more than one seat; a council of two S answers is a vibe-check, not a consensus.
