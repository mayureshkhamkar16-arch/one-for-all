# 55: Scaffold from a screenshot or layout spec

Entry: `python3 scripts/scaffold.py --spec layout.json --out dist/`. Agent: `agents/scaffold-from-screenshot.md`.

## Why

Design handoff from a flat image (Figma frame, Dribbble shot, screenshot of a reference) to usable HTML plus Tailwind in one pass. The output is production-grade semantic HTML, not placeholder markup; it routes through the design unslop pack, design-critic and design-jury before it is declared done.

## Two input shapes

### A. Layout spec (JSON)

A deterministic description of what to render:

```json
{
  "page": {
    "title": "Example landing",
    "sections": [
      { "type": "nav", "logo": "Example", "links": ["Features", "Pricing", "Blog"], "cta": "Sign up" },
      { "type": "hero", "eyebrow": "New", "h1": "Ship data products", "sub": "In one afternoon.", "cta_primary": "Start free", "cta_secondary": "Read the docs" },
      { "type": "grid-3", "title": "Why teams pick Example", "cards": [
        { "icon": "lightning", "h3": "Fast", "p": "..." },
        { "icon": "lock", "h3": "Safe", "p": "..." },
        { "icon": "check", "h3": "Simple", "p": "..." }
      ]},
      { "type": "cta", "h2": "Try it", "button": "Create an account" },
      { "type": "footer", "columns": [{ "title": "Product", "links": [...] }, ...] }
    ],
    "theme": { "primary": "#0ea5e9", "font_body": "Inter", "font_head": "Instrument Serif" }
  }
}
```

### B. Screenshot (PNG or JPG)

An image that the orchestrator first converts into a layout spec via a vision model call, then feeds back into (A). The intermediate spec is saved so the user can edit it before rendering.

## Registered section renderers

```
nav       hero       grid-3      grid-4       grid-6
split     feature-ladder     testimonial-row     logo-cloud
pricing-3  faq        cta        footer       stat-row
blog-list  team-grid  contact-form          newsletter
```

Each renderer emits semantic HTML plus Tailwind classes. A section not in this list fails fast with a hint naming the closest match; the renderer registry is in `scripts/scaffold.py` as `SECTION_RENDERERS` and the fix is to add a renderer, not to loosen the fail.

## Theme tokens

The `theme` block carries:

- `primary` (hex), auto-derived `primary-50` through `primary-900` via a Tailwind-shade generator.
- `font_body`, `font_head`: resolved to a Google Fonts or Fontshare `<link>` tag; the pairing is checked against `references/40-typography-pairings.md` and a warning is emitted if the pairing is a known bad pair.
- `radius_base`: default `8px`; carried through every rounded element.
- `density`: `comfortable`, `compact`, `airy`; shifts spacing by 0.75x, 1.0x, 1.25x.

## Unslop pass

Before emit, the layout is run through `references/36-design-anti-patterns.md`:

- Hero copy over 10 words: flagged and trimmed.
- Four or more centered CTAs on one screen: flagged, keep the top.
- Icon-plus-title-plus-paragraph cards without a visual anchor: critiqued.
- A "Trusted by" logo cloud with fewer than 5 logos: removed.
- "Learn more" as a CTA text: replaced with a verb-object phrase.

## Design-critic pass

An adversarial review with 10-axis scoring (`references/37-design-craft-canon.md`). A score under 9 on any axis triggers one revision loop; up to 5 loops; if it still falls short, show the user the scores and what is left before shipping.

## Design-jury pass

The 10-persona voting council runs on the final draft. Verdict:

- `ship` if 8 or more personas vote ship.
- `revise` for the specific fixes 3 or more personas asked for.
- `rethink` if 6 or more vote rethink.

## Output structure

```
dist/
  index.html              # the page
  styles.css              # Tailwind entry; the user runs `tailwindcss -i styles.css -o out.css` to compile
  tailwind.config.js      # minimal config with the theme tokens
  fonts.html              # the <link> tags to paste into <head> if not self-hosted
  README-handoff.md       # how to compile, run, and swap tokens
```

The React target is `--target react`: emits a Next.js App Router page tree instead of raw HTML. Current status: layout spec supported, section renderers mapped; full component extraction and client/server split planned.

## Hard rules

- Semantic HTML first. `<nav>`, `<main>`, `<section>`, `<article>`, `<header>`, `<footer>`.
- ARIA only to patch a real gap, never to label an element whose semantics already carry the role.
- Every image has `alt`; decorative images get `alt=""`.
- Every interactive element is keyboard-reachable with a visible focus state.
- No inline styles beyond dynamic values driven by the theme.
- Lint runs on emit; failure blocks emit.

## Flags

- `--spec <path>`: JSON layout spec.
- `--screenshot <path>`: image input; routes through the vision-spec conversion first.
- `--target html|react`: output target. Default `html`.
- `--theme-overrides <path>`: a second JSON file that overrides theme tokens.
- `--skip-jury`: skip the design-jury pass; the receipt stamps "jury skipped" so the audit trail stays honest.

## Honesty rules

- A screenshot with ambiguous sections (unclear hierarchy, missing copy) gets a `needs clarification` section in the output instead of invented content.
- The exporter never fabricates testimonials, logos, or statistics; placeholders are explicit (`Testimonial placeholder`, `Logo placeholder`).
- When the jury verdict is `rethink`, the output is still written to disk but `README-handoff.md` headlines the rethink verdict and names the axes that failed.
- The receipt lists every renderer called, every unslop fix applied, every revision loop run, and the final jury score per axis.
