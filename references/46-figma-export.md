# 46: HTML to Figma export

Entry: `python3 scripts/html_to_figma.py <path-to-html> --out figma.json [--mobile]`. Agent: `agents/figma-export.md`.

## Why

Design handoff goes both ways. Design-to-code is the common path; code-to-design is the reverse, needed when the engineer built ahead of the designer or when a brand refresh starts from a working page that must be redrawn in Figma for the system team.

## Output

A JSON file that imports into Figma as a frame tree via the "html-to-figma" family of plugins. Every frame carries:

- Name: derived from the HTML tag plus the first class or id (e.g. `section.hero`, `nav.top`).
- Position and size in px.
- Fills, strokes, radii, shadows.
- Text: content, font family, weight, size, line height, color.
- Layout: auto-layout where flex or grid is detected; absolute otherwise.
- Annotations: motion, state, data-binding hints flattened into frame notes.

## Tailwind to Figma mapping (compact, common)

| Tailwind class | Figma property |
|---|---|
| `bg-<color>-<n>` | fill from a palette map (Slate, Zinc, Gray, Neutral, Stone, Red through Sky, see `scripts/html_to_figma.py` `TW_COLOR`) |
| `text-<color>-<n>` | text color |
| `p-<n>`, `px-<n>`, `py-<n>`, `pt-<n>` etc. | padding on the frame |
| `m-<n>`, `mx-<n>`, `my-<n>` | margin (synthesised as a wrapping frame since Figma has no margin) |
| `rounded-<size>` | corner radius (none, sm, md, lg, xl, 2xl, 3xl, full) |
| `shadow`, `shadow-<size>` | drop shadow preset |
| `border`, `border-<n>`, `border-<color>` | stroke width and color |
| `flex`, `flex-col`, `items-*`, `justify-*` | auto-layout direction and alignment |
| `grid grid-cols-<n>` | auto-layout grid with n columns (Figma 2024 supports grid layout; for older plugins the exporter falls back to absolute) |
| `w-<n>`, `h-<n>`, `w-full`, `h-screen` | resize constraints |
| `text-<size>`, `font-<weight>`, `leading-<n>`, `tracking-<n>` | typography properties |

## Motion flattening

Figma has no runtime motion. Motion is captured as a frame annotation of the parent:

```
motion: hero
  - kind: scroll-trigger
  - offset: 0 to 200vh
  - elements:
    - .hero-title: translateY(0 to -40px), opacity(1 to 0)
    - .hero-cta: scale(1 to 0.92), opacity(1 to 0.6)
```

Reduced-motion and keyboard-only interactions are flattened the same way.

## Limits (lossy)

- Filters (blur, grayscale, saturate), blend modes, masks: approximated or dropped; the export receipt lists every drop.
- CSS variables: resolved at export time; the original token name is kept as a layer note.
- Gradients beyond two stops: preserved with up to 8 stops; above that, truncated with a note.
- Pseudo-elements (`::before`, `::after`): rendered as sibling frames with the parent's name suffixed `::before`.
- SVG icons: inlined as vector frames; external img src stays as an image fill with the URL in a layer note.

## Rules

- Round numbers to 1 decimal px; sub-pixel positions confuse the plugin.
- Keep layer names from the source tag plus class prefix; never auto-generated ids.
- Every lossy drop lands in the receipt at `.ofa/receipts/<session>/figma-export.md`.
- The exporter runs after `design-master` step 11 captures a PNG via `visual-receipts`, so the JSON ships next to a reference screenshot.

## Flags

- `--mobile`: emits iPhone 13 frame size (390x844) and runs media-query evaluation against that viewport before export.
- `--inline-fonts`: embeds the font family metadata; useful when the receiving file has a custom type system.
- `--strict`: fails on any lossy drop; use for assets that must round-trip exactly.

## Downstream handoff

- Designer opens Figma with an "HTML to Figma" plugin, pastes the JSON.
- The resulting frames are placed on a new page; existing design-system components are not automatically linked. The handoff note names the matching components by id so the designer can swap once.
