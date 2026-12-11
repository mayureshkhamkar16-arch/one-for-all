# 05: Design Direction & the Anti-Slop Gate

Goal: every site looks authored, specific to its brand, different from the last one, and still ships fast and accessible. Combine with 04 (PNS brief), 06 (motion/3D/SFX), domains/design.md and graphics.md (verified 2026 trend facts).

## 1. What AI slop looks like (the tells to avoid)
Layout: centered hero + gradient blob + two buttons; identical 3-card feature row with icon-in-circle; alternating zig-zag image/text; uniform card grids everywhere; testimonial carousel of stock avatars; "trusted by" logo strip with fake logos; footer with 4 equal columns of filler; everything symmetrical, same padding, same radius.
Type: Inter/Roboto/system default everywhere; one weight; no scale contrast; centered long paragraphs; ALL-CAPS tracking-widest on everything; gradient text on every headline.
Color: purple-to-blue gradient, neon-on-black "AI" palette, pure white + gray-500, five accent colors, low-contrast pastel text, random brand-unrelated hues.
Imagery: generic stock smiles, laptop-on-desk, abstract 3D blobs unrelated to the product, emoji as icons, same Lucide set used mindlessly, mismatched illustration styles.
Copy: "Revolutionize/Unlock/Elevate/Seamless/Cutting-edge/Next-level/Empower", "Welcome to our website", "Your one-stop solution", invented stats/testimonials, em-dash-laden rhythm, three-adjective taglines.
Motion: everything fades up 20px on scroll with same 0.6s ease; floating blobs; parallax with no meaning; hover scale(1.05) on every card; infinite marquee for no reason; auto-playing sound/video.
Code: inline styles, giant monolith components, `any` types, unused imports, lorem ipsum left, placeholder links `#`, `console.log`, no empty/error states, fixed pixel layouts.

## 2. Anti-slop gate (must pass before delivery; record result in design-log)
Score each 0/1; ship at >= 10/12 and no zeros in 1, 2, 3.
1. **Concept:** can I state the site's idea in one sentence beyond "clean and modern"? (e.g. "a harvest calendar you scroll through")
2. **Specificity:** does anything on the page only make sense for THIS brand (copy, imagery, interaction, color story)?
3. **Signature moment:** one memorable, brand-tied interaction/visual that isn't a stock effect.
4. **Type system:** a deliberate pair + scale with strong contrast (size/weight); not default fonts; tested in the target script (Devanagari/Arabic if needed).
5. **Color discipline:** tinted neutrals + at most one loud accent; accent chosen for brand/culture/contrast, not trend.
6. **Rhythm:** spacing and section heights vary on purpose (breathing, density changes); alignment is exact on a grid.
7. **Imagery:** real/owned or art-directed; consistent grade; no generic stock; alt text written.
8. **Copy:** specific nouns, numbers, proof; no banned buzzwords; every CTA verb-first; no invented data.
9. **Motion:** purposeful, choreographed, varied; one motion language; reduced-motion path; performance-safe.
10. **Details:** hover/focus/active/disabled/loading/empty/error states designed; custom 404; cursor/selection/scrollbar/favicon/OG finished.
11. **Responsive craft:** mobile layout is designed (not just stacked); thumb zones; no tiny text; works at 320 and 1920.
12. **Novelty vs last projects:** differs from the previous 5 in design-log in layout archetype or motion system.

## 3. Direction pool (pick ONE primary per project; mix at most one secondary; log it)
| Direction | Core idea | Type/color/motion | Good for |
|---|---|---|---|
| Editorial Warm | magazine layouts, big serif, captions, paper texture | serif display + grotesk text; paper/ink + one earthy accent; slow reveal, image masks | food/agro, craft, hospitality, storytelling |
| Quiet Luxury | restraint, space, tactile detail | thin/high-contrast serif or refined sans; muted neutrals + metal accent; slow fades, subtle parallax | premium D2C, interiors, boutique, export "gold standard" |
| Neo-Brutal Pop | thick borders, hard shadows, loud flat color, playful | grotesk/mono; saturated flat; snappy springs, offset hover | GenZ D2C, creators, indie tools |
| Kinetic Type | typography is the hero; text splits, scrubs, morphs | variable fonts; 2 colors; SplitText/scroll-scrub | agencies, campaigns, portfolios |
| Cinematic Scrollytelling | pinned sections, scenes, camera-like motion | dramatic scale; dark/light acts; GSAP timelines + Lenis | brand stories, launches, origin/traceability |
| 3D Product Stage | interactive product/scene as centerpiece | R3F/Three; soft studio lighting; orbit/tilt, section-linked camera | hardware, packaging, showcase pieces |
| Glass & Aurora (dark) | depth, blur, glow, layers | midnight neutrals; 2-3 hue gradient; slow ambient motion | AI/SaaS, fintech, dashboards (use restraint) |
| Swiss/International | grid, whitespace, systematic type | neo-grotesk; 1 accent; crisp micro-motion | B2B, consulting, documentation, export |
| Bento Dashboard | modular tiles of varied size, each with its own micro-interaction | rounded tiles, tinted neutrals; staggered tile reveals, hover lifts | product overviews, portfolios, feature pages |
| Sticker / Collage / Zine | layered cutouts, tape, scribbles, texture | hand-drawn accents, mixed type; jittery playful motion | youth brands, events, creative shops |
| Y2K / Retro-Futurism | chrome, pixel, gradients, nostalgic UI | pixel/mono + display; iridescent accents; glitch/scanline | entertainment, fashion, fun launches |
| Organic Tactile | soft shapes, grain, natural colors, hand-made feel | rounded humanist type; earthy palette; gentle morphs | wellness, farm-to-table, millets/organic |
| Terminal / Dev | monospace, command UI, code motifs | mono; dark + signal color; typing effects | dev tools, IT agency showpiece |
| Playful Gamified (Gen Alpha) | progress, rewards, mascots, sounds | rounded display; bright friendly palette; bouncy springs + opt-in SFX | kids/family, learning, loyalty programs |
| Utility Minimal | invisible design, speed, clarity | system-adjacent type; neutral + accent; almost no motion | transactional/forms/B2B portals |
Rules: never "just minimal"; pick a direction and commit. Check design-log to avoid repeating the last three. Refresh the pool from the trend radar (templates/trend-radar.md) every few projects.

## 4. Making a SIMPLE site elegant (the 14 levers, cheapest first)
1. Real, specific headline and subhead. 2. Strong type scale (e.g. 1.250-1.333 ratio) with a bold step jump for display. 3. One accent, tinted neutrals, off-white/ink. 4. Generous, consistent whitespace (8px grid; section padding 6-10rem desktop). 5. Strict alignment and consistent radius. 6. One hero image/visual with art direction (crop, grade). 7. Restrained motion: ordered stagger on entry, one hover language, smooth scroll. 8. Designed states: focus rings, hover underlines, active press. 9. Micro-details: custom selection color, scrollbar styling, cursor feedback, favicon/OG polished. 10. Subtle texture or gradient between neutral steps. 11. Real proof near CTAs. 12. Good microcopy. 13. Consistent iconography. 14. Fast load (feels premium). Do these before adding any heavy effect.

## 5. Layout vocabulary beyond templates
Asymmetric splits (7/5, 8/4); oversized type bleeding off grid; image overlap with z-stacked captions; sticky side column with scrolling content; pinned horizontal gallery; full-bleed section color swaps on scroll; bento mosaics; staggered masonry with real aspect ratios; marquee used as texture not filler; section numbering/index rails; "table of contents" side nav; split-screen hover reveals; scroll-snapped chapter sections; mega footer with brand moment; interactive filters with animated reflow (FLIP); cursor-aware spotlight/magnetic buttons; before/after sliders; timelines; maps/route lines drawn on scroll; count-up numbers triggered once.
Hero patterns: Statement (type only) · Product stage (3D/mockup) · Video loop (muted, optimized, poster) · Mosaic of real photos · Interactive playground · Scroll-intro (curtain/mask reveal) · Split with live data. Choose by the brand's strongest asset.

## 6. E-commerce premium + usable (typical D2C stores)
- Product listing: fast filters (variant/weight/price), sticky filter bar on mobile, clear price per unit (₹/kg), badges only when true (organic, new), quick-add with feedback.
- Product page: gallery with zoom + video, variant selector with price update, origin/batch/farmer story (Caregiver/Explorer), certifications (FSSAI no., lab report downloads), delivery date by pincode, reviews with verified-buyer tag, sticky add-to-cart on mobile.
- Cart/checkout: guest checkout, address autofill by postal code, the market's leading local method first on mobile (for example UPI in India, Pix in Brazil, iDEAL in the Netherlands, wallets in the US), COD with verification where it is common, clear total with tax (VAT, GST, sales tax) and shipping before payment, trust cues near pay button, no surprise fields; error-tolerant; progress indicator. Peak moment = confirmation (animated, WhatsApp/email, tracking link).
- Motion in stores: restraint on cart/checkout (utility), expressiveness on landing/story pages.

## 7. Signature-moment idea bank (brand-tied; invent new ones, log them)
- Agro/organic: grain-to-bowl scroll journey; harvest-calendar timeline; sack-weight selector that "fills"; field-to-city route line; soil/sun/rain micro-scenes.
- Export/B2B: world map where shipping lanes draw as you scroll; container loading animation; document "stamp" reveals for certifications; live incoterm calculator.
- Agency/portfolio: cursor-reactive type/shader hero; case-study "flip-through" cards; code-to-UI morph; sound-reactive toggle.
- SaaS/fintech: product UI that assembles from tiles; live number tickers; privacy-shield visual.
- Education/Alpha: character that reacts to progress; unlockable badges with soft SFX.
- Local services: map-pin hover reveals; before/after sliders; booking wizard with delightful transitions.

## 8. Pixel-precision checklist
Baseline/spacing on 4/8 grid · optical alignment of icons and text · consistent radii/borders (1px hairlines) · image aspect ratios fixed · line-length 45-75ch · tabular numbers for prices · no orphan words in headings (`text-wrap: balance`) · consistent button heights · focus outline offset · retina assets · no subpixel blur on transforms · scrollbars not shifting layout (`scrollbar-gutter`) · safe-area padding · consistent shadow direction.

## 9. Self-critique methods (run on screenshots)
Squint test (hierarchy survives blur) · Grayscale test (structure without color) · 3-second test (what/for whom/what next) · 320px and 1920px test · Dark/light parity · Reduced-motion run · Throttled-3G load filmstrip · Slow-motion record of animations (any jank/overlap?) · Peer-reference comparison (is it at least as crafted as the best competitor?).

## 10. Using trends without becoming them
Trends are vocabulary, not strategy. Use at most two trendy devices per site, each justified by the brand. Retire any effect that appears in the last 3 projects. Refresh from the trend radar and from references/07 research. Record what clients/users loved in the taste model.
