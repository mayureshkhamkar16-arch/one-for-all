# 40 - Typography Pairings (real, free, awards-tested)

Read this reference BEFORE writing any CSS. The fonts you pick decide 60% of whether the result feels crafted or AI-generated. Inter+Tailwind defaults are the top AI-slop signal.

Every pairing below is:

- real (used in production by named sites or studios)
- free (Google Fonts or Fontshare, no licensing hassle)
- tested (designers using them deliberately, not because they came preinstalled)

## HOW TO PAIR (the rules)

1. **Three fonts max.** One display, one body, one mono. Any more = decorative chaos.
2. **One must be the anchor.** The display or body carries the mood; the others support.
3. **Contrast or kinship, not both.** Serif + mono = contrast (classic). Humanist sans + geometric sans = subtle kinship. Never pair two display fonts.
4. **Weight range matters.** Pick a display font with 4+ weights available; pick a body with regular + medium + bold at minimum.
5. **Load only what you use.** Every extra weight is 20-40KB.
6. **Fall back to system fonts.** Always include `system-ui, sans-serif` at the end of the font-family stack.

## FREE DISPLAY FONTS (ranked by uniqueness)

### Instrument Serif (Google Fonts)
- What: elegant transitional serif with italic at display sizes
- Mood: editorial, luxurious, literary
- Use: hero headlines, pull quotes, section openers
- Pair with: Inter, Instrument Sans, JetBrains Mono

### Bricolage Grotesque (Google Fonts)
- What: humanist display sans with optical size axis
- Mood: modern-editorial, warm-geometric, European
- Use: hero, display, large stats
- Pair with: Inter, Fraunces, JetBrains Mono
- Note: use 700 weight for impact; 500-600 for refinement

### Fraunces (Google Fonts)
- What: variable serif with soft, playful personality
- Mood: friendly-editorial, slow-luxury, writerly
- Use: display and body (both work), especially for long-form
- Pair with: Inter, IBM Plex Mono, Space Grotesk
- Note: axes for optical size, softness, grade

### Space Grotesk (Google Fonts)
- What: geometric sans with slight quirks (unique "g", "y")
- Mood: tech-literary, modern-geometric, unexpected
- Use: display headlines and body on smaller sites
- Pair with: Fraunces, Inter, Space Mono, JetBrains Mono

### PP Editorial New (Pangram Pangram, free for personal)
- What: beautiful serif inspired by 70s editorial design
- Mood: magazine-grade, elegant, timeless
- Use: display on editorial or art-direction-forward sites
- Pair with: Suisse Int'l (paid) or Inter, JetBrains Mono

### Boldonse (Fontshare, free)
- What: condensed display with brutalist energy
- Mood: brutal, political, loud
- Use: giant hero headlines, posters, manifestos
- Pair with: Inter body, Space Mono

### Satoshi (Fontshare, free)
- What: geometric sans with 9 weights, variable axis
- Mood: modern, clean, Apple-adjacent
- Use: display and body (the full stack)
- Pair with: itself (one font, many weights) or Instrument Serif

### Clash Display (Fontshare, free)
- What: tall condensed display with high contrast
- Mood: fashion-editorial, bold, sharp
- Use: display and poster hero
- Pair with: Satoshi body, JetBrains Mono

### Darker Grotesque (Google Fonts)
- What: condensed humanist sans
- Mood: modern-editorial, slightly literary
- Use: display with a condensed feel
- Pair with: Instrument Serif, JetBrains Mono

### Playfair Display (Google Fonts)
- What: high-contrast transitional serif
- Mood: classic-editorial, wedding-invite-coded (overused), fashion
- Use: display when you want traditional elegance (use sparingly, it is a tell)
- Pair with: Inter or Lato body

### Unbounded (Google Fonts)
- What: variable rounded display with character
- Mood: futurist, confident, slightly playful
- Use: display headlines, brand marks
- Pair with: Inter body, Space Mono

### Big Shoulders Display (Google Fonts)
- What: condensed display inspired by Chicago industrial design
- Mood: industrial, loud, confident
- Use: poster-size headlines, manifestos
- Pair with: Inter body

## FREE BODY FONTS

### Inter (Google Fonts)
- Ubiquitous, legible, 9 weights, variable.
- When: it will work everywhere, but it is the AI-slop body default. Use it only when paired with a distinctive display, or the result reads as template.

### Geist Sans (Vercel, free via Fontshare)
- Vercel's modern sans. Sharper than Inter, more intentional.
- When: dev-tool body text, modern tech brand.

### Söhne Buch (paid) / fallback: Inter Medium
- The industry-standard editorial sans used by Linear, Framer, etc. Paid, no free equivalent exactly, but Inter Medium at 500 weight comes close.

### Public Sans (Google Fonts)
- US government-commissioned sans, highly legible, warm.
- When: body for trust-forward brands, serious products.

### IBM Plex Sans (Google Fonts)
- IBM's house typeface, humanist with slight geometry.
- When: enterprise, tech-with-warmth brands.

### Lato (Google Fonts)
- Humanist sans, friendly, common. Overused but reliable.
- When: body for warm, approachable products.

### Roboto Flex (Google Fonts)
- Google's variable sans with many axes (slant, grade, optical size).
- When: when you need one font for everything (variable axes replace multiple styles).

## FREE MONO FONTS

### JetBrains Mono (Google Fonts)
- Developer-targeted, slightly taller than ideal, ligatures.
- When: code blocks, terminal UI, inline meta labels.

### Geist Mono (Fontshare, free)
- Vercel's mono. Modern, slightly narrower than JetBrains.
- When: pair with Geist Sans for unified system.

### IBM Plex Mono (Google Fonts)
- IBM's mono, classic grid.
- When: enterprise-feeling dev tools.

### Space Mono (Google Fonts)
- Geometric mono with quirks.
- When: display mono moments, poster-grade monospace, hero accent.

### Berkeley Mono (paid) / fallback: JetBrains Mono
- The dev-cool mono. Paid but worth it. Fallback to JetBrains for a similar feel.

### Fira Code (Google Fonts)
- Mozilla's mono with programming ligatures.
- When: code-heavy sites, documentation.

### Courier Prime (Google Fonts)
- The classic typewriter mono. Great for zines and editorial.
- When: receipt/zine/retro moments.

## 20 TESTED PAIRINGS (ready to use)

### 1. Editorial Developer
- Display: **Instrument Serif** (Google) at 700 weight
- Body: **Inter** (Google) at 400/500
- Mono: **JetBrains Mono** (Google) at 400
- Use: dev tool with literary feel. Example vibe: ECC, Supabase editorial.

### 2. Modern Dev
- Display: **Geist Sans** (Fontshare) at 700
- Body: **Geist Sans** at 400
- Mono: **Geist Mono** at 400
- Use: unified system, Vercel-adjacent tech brand.

### 3. Warm Literary
- Display: **Fraunces** (Google) at 700, soft axis mid
- Body: **Fraunces** at 400
- Mono: **IBM Plex Mono** at 400
- Use: long-form, podcasts, personal brands, slow luxury.

### 4. Tech Editorial
- Display: **Bricolage Grotesque** at 700
- Body: **Inter** at 400
- Mono: **JetBrains Mono** at 400
- Use: modern dev tool with warmth.

### 5. Brutalist Mono
- Display: **JetBrains Mono** at 700 (yes, mono as display)
- Body: **JetBrains Mono** at 400
- Mono: **JetBrains Mono** at 400
- Use: all-mono brutalist landing. Nothing else needed.

### 6. Swiss Grid
- Display: **Inter** at 800 at tight tracking
- Body: **Inter** at 400
- Mono: **Space Mono** at 400
- Use: Swiss discipline, agency, structured brand.

### 7. Y2K Revival
- Display: **Unbounded** at 700
- Body: **Space Grotesk** at 400
- Mono: **Space Mono** at 400
- Use: Gen Z, nostalgic-futurist, bold.

### 8. Fashion Editorial
- Display: **Clash Display** (Fontshare) at 700
- Body: **Satoshi** (Fontshare) at 400
- Mono: **JetBrains Mono** at 400
- Use: fashion, drop culture, high-contrast brands.

### 9. Enterprise Trust
- Display: **IBM Plex Sans** at 700
- Body: **IBM Plex Sans** at 400
- Mono: **IBM Plex Mono** at 400
- Use: enterprise, fintech, trust-forward.

### 10. Craft Zine
- Display: **PP Editorial New** or **Fraunces** at 700
- Body: **IBM Plex Sans** at 400
- Mono: **Courier Prime** at 400
- Use: independent magazine, zine, art-direction-forward.

### 11. Poster Brutalist
- Display: **Boldonse** at 700 (massive, 150px+)
- Body: **Inter** at 400
- Mono: **Space Mono** at 400
- Use: manifestos, political, loud brand launches.

### 12. Soft Luxury
- Display: **Fraunces** at 500 at soft axis max
- Body: **Public Sans** at 400
- Mono: **IBM Plex Mono** at 400
- Use: wellness, slow-luxury, considered consumer.

### 13. Industrial
- Display: **Big Shoulders Display** at 800
- Body: **Inter** at 400
- Mono: **JetBrains Mono** at 400
- Use: industrial brands, hardware, physical products.

### 14. Classic Magazine
- Display: **Playfair Display** at 700
- Body: **Lato** at 400
- Mono: **Courier Prime** at 400
- Use: classic editorial (traditional, less cutting-edge).

### 15. Modern Minimal
- Display: **Satoshi** at 700
- Body: **Satoshi** at 400
- Mono: **Geist Mono** at 400
- Use: product that is modern-minimal, single-font system.

### 16. Dense Dev Tool
- Display: **Space Grotesk** at 700
- Body: **Inter** at 400
- Mono: **Fira Code** at 400 (with ligatures)
- Use: code-forward dev tool, docs sites.

### 17. Playful
- Display: **Unbounded** at 700
- Body: **Satoshi** at 400
- Mono: **Space Mono** at 400
- Use: creative tools, playful brands.

### 18. Literary Soft
- Display: **Fraunces** at 600, soft axis high
- Body: **Fraunces** at 400
- Mono: **IBM Plex Mono** at 400
- Use: personal brands, writer sites, podcasts.

### 19. Dark Atmosphere
- Display: **Instrument Serif** italic at 700
- Body: **Inter** at 400
- Mono: **JetBrains Mono** at 400
- Use: moody dark-mode brands, music, nighttime products.

### 20. Teenage Engineering
- Display: **Space Mono** at 700 as DISPLAY
- Body: **Inter** at 400
- Mono: **Space Mono** at 400
- Use: hardware-adjacent, Teenage-Engineering-aesthetic products.

## LOADING STRATEGY

Load fonts via Google Fonts or Fontshare `<link>`. Only the weights you use:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;700&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
```

In CSS, use `font-display: swap` (the Google URL already includes it), and set `font-feature-settings` for OpenType features when relevant (e.g. `"ss01", "cv11"` for Inter stylistic sets).

## FALLBACK STACKS

Always include system fallbacks:

```css
--display: "Instrument Serif", Georgia, "Times New Roman", serif;
--sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
--mono: "JetBrains Mono", ui-monospace, "SF Mono", Menlo, Monaco, Consolas, monospace;
```

The fallback should reach the same classification (serif to serif, sans to sans, mono to mono).

## WHAT NOT TO DO

- Pair two display fonts (always visually confused).
- Load 15 weights (hits performance and never used).
- Use serif body with sans display (reads backwards).
- Pick Comic Sans as a joke (it stops being funny after shipping).
- Use Google Fonts hosted on your own CDN without CORS fonts.
- Use a display font at body size (illegible).
- Use Inter for everything without a distinct display (AI-slop tell).

## CHECKLIST BEFORE SHIPPING

- Three fonts max.
- Display has clear mood (mood word stated).
- Body is legible at 14-18px in the reader's environment.
- Mono is used for code/meta, not decorative.
- Weights loaded match what is used.
- System fallbacks in every family declaration.
- OpenType features used where they add value (small-caps, ligatures, old-style numerals).

Then and only then, write the first `font-family` declaration.
