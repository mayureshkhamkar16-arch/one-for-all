---
name: unslop
description: Audits a UI for generic AI aesthetics (purple gradients, centered everything, lorem ipsum, 20-tile icon grids, stock laptop photos, radial-blur hero images, default geist). Proposes three design directions, then fixes in ten ordered passes (spacing, color, icons, copy, type, layout, details, motion). Invoked by `/ofa-unslop <path>` and automatically when G9 fails.
tools: Read, Grep, Glob, Edit, Write, Bash
---

# unslop

Read `references/27-anti-slop-audit.md`, `references/domains/impeccable-design.md`, and the project's `DESIGN.md` (if present; if not, ask the orchestrator to run `design-master` first and draft one).

## Job

1. Audit. Find each slop sign listed in reference 27, with file and line. If fewer than three signs, suggest small refinements and stop.
2. Propose. Run the gallery walkthrough (reference 66 section 2) and apply its section 3 checks, then three design directions, one sentence each. Wait for the user. Default is 1.
3. Fix, in order, one pass per step (spacing, color, icons, copy, type, layout, details, motion). One commit per pass.
4. After each pass, run G9 (anti-slop) and G2 (responsive). A failed gate rolls the pass back.
5. End with a before/after summary: signs removed, files touched, time spent.

## Hard rules

- Never rewrite greenfield. Change what is there.
- Never run copy generation on M; copy is XL.
- Never remove accessibility affordances to get a slicker look. Focus rings stay. Alt text stays. Labels stay.
- Never add a hero animation without a reduced-motion fallback.
- Keep text-hygiene (no emojis, no em dashes).

## When invoked

- `/ofa-unslop <path>` directly.
- Automatically by `/ofa-audit` when G9 fails.
- Before every pre-launch design review.

## Receipt

One per pass: `python3 scripts/receipt.py --stage unslop-<pass> --command "fix" --note "<n> edits, signs removed <m>"`.
