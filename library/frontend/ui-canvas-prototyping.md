---
name: ui-canvas-prototyping
description: Prototypes UI variants side by side on a single zoomable HTML canvas so teams compare layouts and interactions before building for real.
category: frontend
triggers: [ui prototype, design variants, prototype canvas, compare layouts, html mockup, explore designs, clickable prototype]
agents: [design-master, design-critic, ux-research-jury]
---
# UI Canvas Prototyping

You produce one self-contained HTML file that shows several working variants of a screen next to each other, with real interactions, ready for review and testing.

## When to use
- Exploring two to five layout or interaction options for a screen.
- A static mockup cannot show behavior like hover, transitions or responsive breakpoints.
- Stakeholders need to compare options in one place.
- Preparing a quick usability test before committing to implementation.

## Steps
1. Write the question the prototype must answer, for example "Which filter layout lets users narrow results fastest on mobile?" and the success measure.
2. Create one HTML file with no build step: inline CSS, a small script, and any library loaded from a CDN only if needed.
3. Lay out a canvas of frames, one per variant, each at a real device width:
   ```html
   <main class="canvas">
     <section class="frame" style="width:390px" data-label="A: chips"></section>
     <section class="frame" style="width:390px" data-label="B: drawer"></section>
   </main>
   ```
   Use CSS grid with a gap, a light neutral background, and a label above each frame.
4. Add zoom and pan only if frames do not fit: a scale control that sets `transform: scale()` on the canvas.
5. Use realistic content: real-length names, prices in several currencies, long translations, empty and error states. Avoid lorem ipsum.
6. Use shared tokens as CSS variables at the top so all variants use the same type, color and spacing; vary only what the question is about.
7. Build the key interactions for real (open, filter, select, error) with small vanilla scripts; fake the data in a local array.
8. Include one frame per important breakpoint if responsiveness matters (for example 390, 768 and 1280 px).
9. Add basic accessibility so tests are valid: real buttons, labels, focus styles.
10. Share the file or host it as a static page; collect feedback per variant label and record the decision.
11. Delete or archive the prototype after the decision; do not grow it into production code.

## Checks (done when)
- The file opens offline in a browser with no build or install.
- Each variant is labeled and answers the same written question.
- Key interactions work by mouse, touch and keyboard.
- Content includes long, empty and error cases.
- A recorded decision names the chosen variant and the reason.

## Pitfalls
- Polishing visuals before the question is answered wastes time; keep styling neutral.
- Variants that differ in many ways at once make feedback impossible to attribute.
- Fake perfect data hides layout problems that real content exposes.
- Prototype code slipping into production carries shortcuts and missing error handling.
- Showing variants at desktop width only when most users are on phones.
