# Impeccable design reference

Load when the task is a hero, a landing page, a marketing site, a pricing page, a design system refresh, or any surface a visitor judges in the first 400 ms. Alongside `references/04-psychology-pns.md` and `references/05-design-direction-anti-slop.md`.

The posture: assume the next viewer is a designer at a company you respect. Nothing templated. Every pixel chosen.

## The five checks before any UI ships

1. **Identity.** One line answers: who made this, for whom, with what point of view. If it can be swapped for any competitor by renaming, it has no identity.
2. **Hierarchy.** The eye lands on exactly one element first. Rank everything else from 2 to 10.
3. **Rhythm.** Every spacing value lives in the system (4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128). Random numbers create visual noise.
4. **Density.** One idea per vertical fold. Two is chatty, three is overloaded. The exception is a pricing or a feature comparison.
5. **Residue.** The user leaves with one phrase, one feeling, one next step. Say what that is before you design.

## Type

- Two typefaces maximum: one for display, one for body. Three only if a monospace is justified by content.
- Pick a display face with a true italic drawing, not a slanted roman.
- Body: 16 to 18 px, line-height 1.5 to 1.65, measure 55 to 75 characters.
- Display: own the scale. 56, 72, 96, 128, 160 px; never 24 then 30 then 36 then 44 (random and tired).
- Letter-spacing: display gets -2% to -3%; body stays at 0; all-caps labels get +4% to +8%.
- Numbers in UI: tabular figures (`font-feature-settings: "tnum"`).

## Color

- Start from one accent, one neutral scale, one surface. Build out only when the content asks.
- Accent contrast against the background: at least 4.5 to 1 for text and the primary CTA.
- Neutrals: never pure `#000` or pure `#FFF` for large surfaces. Use a 4 to 6% warm or cool offset.
- Dark mode: never invert; recomposite. Backgrounds get warmer in dark, text gets slightly cooler.
- Semantic colors: red, amber, green, blue. Nothing else is semantic; everything else is decorative.

## Layout

- 12-column desktop, 4-column mobile. 64 px gutters desktop, 16 to 24 mobile.
- Content width: 1,100 to 1,280 px for reading; 1,440 to 1,600 for designed surfaces. Never full-bleed text past 1,440.
- Card radius: pick one value and use it everywhere (8, 12, 16, or 20 px). Mixing radii breaks the system.
- Shadow: one or two shadows at most in the whole site. Drop shadows are not decoration.

## Interaction

- One primary CTA per screen. Secondary button is ghost or outlined, never two solid primaries.
- Hover state is different enough to be seen without comparing side by side.
- Focus state is always visible. Never remove the focus ring without replacing it.
- Loading states are specific: skeleton of the real layout, not a spinner, when the shape is known.
- Empty states carry a next step, not a sad illustration.

## Content

- First headline: a claim the user did not expect, in under eight words.
- Subheadline: a proof point or the mechanism. Under 20 words.
- Primary CTA: a verb and a noun ("Start building", "See the demo"). Never "Learn more" as the primary CTA.
- Testimonials: name, role, company, photo, date. Any missing field weakens it.
- Logos of customers: 5 to 8, grayscale, equal optical weight. Never 25; that is a graveyard.

## Motion

- Hero: no autoplay carousel. Static or slow deliberate reveal.
- Scroll reveal: one element per viewport maximum.
- Reduced motion respected. See `references/domains/animation-emil.md`.

## What makes work look AI-generated (avoid)

- Centered everything, no asymmetry anywhere.
- Soft purple gradient backgrounds. Soft blue circles. "Nebula" aesthetics.
- 20 identical icon tiles in a 5-column grid.
- "AI-powered" in the hero.
- Stock photos of diverse people on laptops smiling at nothing.
- Lorem ipsum that survived to deploy.
- Three bullet points, each exactly 12 words long.
- Square aspect ratio hero image with a radial blur.
- Testimonials with no company logo or date.

## What makes work look intentional

- One typographic moment per page (a big number, a drop cap, an oversized headline).
- A detail that must have taken thought: a custom cursor, a ligature, a gag in the footer, a signature microinteraction.
- Specific numbers in the copy ("157 ms response", "9,842 teams").
- Writing that could not be swapped for a competitor without rewriting.

## Release gate G9 bridge

Every page shipped through `/ofa-ship` or `/ofa-verify` runs:

- G9 anti-slop: this file plus `references/05-design-direction-anti-slop.md`.
- Signature-moment check: one distinct element not seen on three closest competitors.
- Residue check: ask what phrase the user leaves with; if the team cannot name it, the page is not done.
