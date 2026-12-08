# 27 - Anti-slop audit (unslop pass)

Pattern comes from the `heydamir/unslop` approach: never greenfield-rewrite an AI-looking UI. First audit, then propose a direction, then fix in ordered passes.

Load when the user says "this feels AI-generated", "clean this up", "make it less generic", or the design review in G9 fails.

## The ten signs of slop

1. Soft purple or soft blue gradient on a hero.
2. Centered everything, no asymmetry.
3. "AI-powered" or "intelligent" in the hero copy.
4. Three bullets each exactly the same word length.
5. Twenty icon tiles in a 5x4 grid.
6. Stock photos of diverse people on laptops, smiling at nothing.
7. Lorem ipsum that survived to deploy.
8. Testimonials with no company logo or date.
9. Square aspect ratio hero image with a radial blur.
10. Default system font or geist everywhere.

## Pass order (never skip, never reorder)

1. **Audit.** For each sign found, record `file:line` and a one-line description. If the page has fewer than three signs, say "already good; small refinements" and stop here.
2. **Direction.** Propose three design directions in one line each. The user picks one; default is the first. Never write code in this pass.
3. **Spacing.** Snap all margins and paddings to the system scale (4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128). Remove random values.
4. **Color.** Pick one accent, one neutral scale, one surface. Remove purple gradients, remove radial blurs on hero images, recomposite dark mode.
5. **Icons.** Replace generic icon tiles with content that earns its place. Delete anything that is decoration alone.
6. **Copy.** Rewrite headlines to be unexpected and under eight words. Rewrite the primary CTA as a verb and a noun. Replace lorem ipsum.
7. **Type.** Fix the scale: no 24, 30, 36, 44. Use 16/18 body, 56/72/96/128 display. Set tabular numbers on UI numerals.
8. **Layout.** Introduce one asymmetric moment. Pull one element off center. Right-align one row to break the stack.
9. **Details.** Add one signature detail: custom cursor, oversized headline, drop cap, footer gag, microinteraction, grain overlay.
10. **Motion.** Respect reduced motion. Replace autoplay carousels with static. Replace linear-everywhere tweens with a spring on the one hero element (reference `domains/animation-emil.md`).

## Output shape

```md
# Unslop audit - <page or path>

As of <ISO date>. Signs found: <n>.

## Audit (read-only)

- <file:line> <one-line sign>
- ...

## Direction options

1. <one sentence>
2. <one sentence>
3. <one sentence>

Awaiting selection; default is 1.

## Passes applied

- Spacing: <files changed, one line>
- Color: <files changed, one line>
- ...
```

## Model routing (reference 25)

- Audit: L.
- Direction options: L (needs taste).
- Spacing, color, icons, type, layout: M.
- Copy: XL (hardest writing in the stack).
- Details, motion: L.

## When invoked

- `/ofa-unslop <path>` directly.
- Automatically by `/ofa-audit` when G9 (anti-slop) fails.
- Before every pre-launch design review.

## Receipt

Each pass writes a receipt: `python3 scripts/receipt.py --stage unslop-<pass> --command "fix" --note "<n> edits"`.
