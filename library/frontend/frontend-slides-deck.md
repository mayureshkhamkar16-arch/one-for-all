---
name: frontend-slides-deck
description: Builds presentation decks as web pages using Markdown-driven slide tools or plain HTML, with code highlighting, speaker notes and PDF export.
category: frontend
triggers: [slides in html, web slide deck, presentation code, slidev, reveal.js, tech talk slides, export slides pdf]
agents: [docs-master, creative-studio, design-master]
---
# Web-Based Slide Decks

You produce a deck that lives in the repo as Markdown or HTML, renders live code and demos, has speaker notes, and exports to PDF for sharing.

## When to use
- Preparing a tech talk, workshop or internal demo with code samples.
- Decks need version control and review like code.
- Live demos or interactive components belong inside slides.
- A team wants reusable branded slide templates.

## Steps
1. Choose a tool:
   - Slidev: Markdown with Vue components, built on Vite, good for developer talks.
   - reveal.js: HTML or Markdown slides, plugin ecosystem, works without a framework.
   - Plain HTML with CSS scroll snap: zero dependencies for very simple decks.
2. Scaffold Slidev with `npm init slidev@latest`, or reveal.js by installing the `reveal.js` package and creating an `index.html` with `.reveal > .slides > section` blocks.
3. Write one idea per slide; keep slides to a headline plus at most about 3 short points or one diagram or one code block.
4. Show code that fits on screen at a readable size (at least 24 px rendered): 10 to 15 lines, with highlighted lines stepping through the explanation.
5. Put speaker notes in the notes section of each slide (HTML comments at the end of a slide in Slidev, `<aside class="notes">` in reveal.js) and rehearse in presenter view.
6. Apply a theme from tokens: one display font, one body font, a 2 to 3 color palette, and a contrast check of 4.5:1 for text.
7. Embed live demos as components or iframes, and always prepare a recorded fallback video in case the network fails.
8. Add slide numbers and a short URL or QR code on the final slide for the deck link.
9. Export to PDF for sharing (Slidev provides an export command that uses a headless browser; reveal.js supports printing with the `?print-pdf` query in Chromium). Check that animations and fragments appear in the export.
10. Build a static version and host it, and keep the deck source in the repo with the talk.

## Checks (done when)
- Deck runs offline from a local build.
- Every code block is readable from the back of a room (large font, short length).
- Speaker notes exist for every content slide.
- PDF export includes all slides and fragment states correctly.
- A fallback recording exists for every live demo.

## Pitfalls
- Walls of text on slides; move detail to speaker notes or a handout.
- Tiny code with full files pasted in; show only the lines that matter.
- Depending on conference wifi for live demos; cache dependencies and keep a video backup.
- Low-contrast themes that look fine on a laptop wash out on projectors.
- Custom fonts from a CDN missing offline; bundle them locally.
