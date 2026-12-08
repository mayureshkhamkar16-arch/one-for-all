---
name: Feature request
about: A new module, agent, command, or reference that one-for-all should ship
labels: enhancement
---

## Problem

The task you cannot finish with the skill as it stands.

## Proposed addition

- New reference? Name and one-line summary.
- New agent? Name, which stage, which model class (XL, L, M, S).
- New command? Name and one-line description.
- New rule pack? Language.

## Why it fits

The skill ships a workflow, not a library. If a feature is one-off, scope it to a user script instead.

## Checklist

- [ ] Fits the existing stage model (intake, discover, design, build, harden, ship, launch).
- [ ] Does not add a pip dependency.
- [ ] Passes the text-hygiene lint (no em-dashes, no emojis).
- [ ] Stays under 300 lines per reference.
