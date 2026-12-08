---
name: graphics
description: "Master reference for graphic design - current (2026) visual trends, Gen Z aesthetic patterns, typography, color grading, platform specs (Instagram/social/print), and sector-fit analysis for posters, banners, social posts, and product imagery. Use for any visual/graphic design task - social content, posters, banners, product photography direction, or brand visual identity."
---

Graphics Master - Trends, Typography, Color, Sector-Fit Reference

Companion to `design-master.md` (which covers *code-rendered* motion/3D/web
typography) - this file covers *static/graphic* design: posters, social
posts, banners, product imagery, and the visual-trend judgment layer behind
them.

**Honesty note, and how this file stays current:** design trends move fast - 
what's fresh today reads as dated within 12-18 months, and this file's
trend section reflects research as of mid-2026. Trend *names* will churn;
the *underlying judgment principles* (Part 5 - sector-fit, Part 7 - 
restraint) are far more durable and should outlast any specific named trend.
When using this file, treat Parts 1-4 (trends, typography, sizing) as the
part most likely to need a fresh check against current sources before a
launch - the file itself cannot auto-update, but flags exactly where to
re-verify.

---

## PART 1: 2026 VISUAL TREND LANDSCAPE (verified, current)

The defining tension of 2026 design: a reaction **against** polished,
AI-generated sameness. Multiple independent sources converge on the same
underlying signal - nearly 40% of Gen Z say all apps/brands look the same,
and audiences increasingly reward visible "human-made" imperfection as
proof of authenticity in a feed full of AI content.

### 1.1: The major named trends (2026)

| Trend | What it looks like | Best fit |
|---|---|---|
| **Hyper-Bloom** | Digitally amplified florals/nature, hazy "Gen Z blur," romantic soft gradients (blush, sky blue, meadow green) | Beauty, wellness, lifestyle, romantic/escapist brand moments - use where you want to spark emotion, not everywhere |
| **Candid Camera Roll / Naive Design** | Deliberately imperfect, unposed, phone-camera aesthetic; irregular lines, spontaneous color, childlike honesty | Food, wellness, indie/DTC brands wanting to read as honest and human rather than corporate |
| **Punk Revival / Type Collage** | Raw collage, rough type, zine-inspired layouts, DIY poster energy, chaos-as-craft | Music, fashion, youth-culture brands wanting to signal anti-corporate authenticity |
| **Maximalism / Color Blocking** | Maximum saturation, bold color adjacencies (electric blue next to warm orange), layered dense compositions | Brands competing for scroll-stopping attention; the counter-movement to years of muted minimalism |
| **Tactile/Textured Surfaces** | Glassy, translucent, waxy, hyper-realistic textures that look touchable - reaction against flat minimal UI | Tech/product brands wanting to add depth and craft without going fully 3D-realistic |
| **Blueprint Design** | Cyanotype/technical-drawing aesthetic - products "deconstructed" and labeled like schematics | Product-focused brands (sneakers, gadgets, food) wanting an engineering/craft narrative |
| **Extreme Minimalism (counter-trend)** | 70-80% empty frame, one small precisely-placed element | Luxury, premium positioning - the deliberate opposite of maximalism, still very much alive as a counter-current |
| **Cinematic Gradients** | Gradients treated as light sources/fog/weather rather than flat backgrounds - atmospheric, painterly | Tech, wellness, brands wanting calm/focus/premium mood |

### 1.2: The strategic principle underneath all of these

**Pick one or two trends that connect authentically to the brand's actual
positioning and audience - chasing every trend at once produces confused,
generic-feeling content.** A directly cited practical method: adopt a trend
for 30-60 days, watch actual engagement data, keep or drop based on
evidence rather than committing indefinitely on instinct alone.

**Platform-native design outperforms one-size-fits-all resizing.** A
LinkedIn graphic designed like an Instagram post underperforms on both;
design for the specific platform's format, culture, and audience
expectations rather than resizing one master asset everywhere.

**AI-content disclosure matters to the audience.** A meaningful share of
users (cited around half) report discomfort with undisclosed AI-generated
brand content - this is a live reason the "imperfect/human/candid"
aesthetic cluster (1.1) is trending: it signals "a person made this" in a
feed increasingly full of content that wasn't.

### 1.3: Motion is now expected, not optional, even for "static" graphics

Static images alone increasingly underperform against motion content across
platforms - but motion doesn't require full video production. Short
animated graphics, kinetic text reveals, logo animations, and subtle
looping visuals all count and outperform fully static equivalents. This
connects directly to `lenisap-bits.md`/`design-master.md` for the
implementation side (GSAP, Motion, Lottie/Rive) - the graphic design
decision and the animation implementation decision are two halves of the
same asset now, not separate concerns.

---

## PART 2: TYPOGRAPHY TRENDS (2026)

### 2.1: The core shift: character over uniformity

After roughly a decade of safe, minimal sans-serif dominance across
virtually every brand category, 2026 typography is defined by a return to
**personality, craft, and "breaking the rules" deliberately** - expressive
type, dynamic sizing, freer/less-disciplined layout choices, high-contrast
serifs making a comeback alongside anarchic/deliberately-imperfect type.

### 2.2: Specific trending styles and where they fit

| Style | Description | Sector fit |
|---|---|---|
| **Bold thick-stroke display type** | Heavy weight, maximum visual power, built to stop a scroll | Universal for headlines/posters; especially tech, fitness, e-commerce wanting immediate impact |
| **Chunky/juicy serifs** | Rounded, bouncy serif forms replacing minimalist sans-serif logos | Food, drinks, lifestyle, retail - corporate rebrands are actively moving this direction |
| **Italiano/slanted type with attitude** | Retro Italian-poster-inspired slanted display type | Food/beverage (especially olive oil, wine, pasta-adjacent categories), "living well" lifestyle brands |
| **Custom/hand-lettered type** | Sketched, scanned, digitally refined - visible human touch | Packaging, posters, brand marks where emotional warmth matters more than precision |
| **Variable/kinetic type** | Type that stretches, animates, or morphs - designed to move even in "static" contexts | Reels/TikTok-native content, tech brands, anywhere motion (Part 1.3) is being used |
| **Expressive/maximalist type** | Oversized letters, color-on-color contrast, multiple weights mixed, funky ligatures | Social-media-first campaigns, event posters - explicitly built to "stop the scroll" |
| **High-contrast serifs (editorial revival)** | Elegant, thin-thick stroke contrast serifs, film/series-poster-inspired | Premium/editorial positioning, entertainment, publishing-adjacent brands |

### 2.3: Accessibility rules that apply regardless of trend

These are non-negotiable, not style choices - they connect directly to
`design-master.md` Part 11 (accessibility):
- Minimum 4.5:1 contrast ratio between text and background
- Avoid letterforms where characters are easily confused (capital I and
  lowercase l in certain display fonts) for any functional/legible text - 
  reserve genuinely ambiguous experimental type for large decorative
  headlines only, never body copy or critical information
- 80% of social media consumption happens on mobile - verify legibility at
  actual mobile scale, not just on a large design-software canvas

### 2.4: Practical hierarchy rule (verified, measurable impact)

**No more than 3 font sizes per graphic** - analysis of high-performing
brand posts shows this "ultra-scannable hierarchy" approach correlates with
meaningfully higher save/share rates than cluttered, many-size text
treatments. Position the key takeaway at the visual entry point
("statement-first" layout) rather than burying it - structured,
conversion-focused typography has been shown to measurably improve
engagement (swipe-up/click rates) over decorative-only text treatment.

---

## PART 3: COLOR GRADING & PHOTOGRAPHY

### 3.1: Product photography color consistency (the e-commerce-critical skill)

Directly relevant to product catalog work:

- **Consistency across the entire catalog matters more than any single
  striking edit** - every product in a catalog should look shot under the
  same conditions even when it wasn't; achieve this via a single Lightroom
  preset/color profile applied uniformly across the shoot, not
  photo-by-photo manual grading
- **Color accuracy over stylization for product/catalog photography** - 
  this is the critical distinction from social/lifestyle content grading:
  a customer's trust and reduced return-rate depend on the product looking
  in the photo the way it looks in hand. Avoid heavy stylized presets
  (crushed blacks, strong color casts, orange-and-teal grading) for
  product-accuracy shots - reserve stylized grading for lifestyle/campaign
  imagery where mood matters more than color-literal accuracy.
- **Workflow discipline**: shoot RAW where possible, set white balance
  deliberately (use a gray card reference if available), check the
  histogram for clipping, compare the edited product color against the
  physical product/a reference swatch before publishing - don't trust
  memory or a preset's default output blindly
- **Export standard**: sRGB color space for web display, JPG for
  standard product photos (balances quality/file size), PNG only when
  transparency is genuinely needed

### 3.2: Reference starting-point adjustments (directional, verify against your actual gear/lighting)

```
Product/catalog baseline (accuracy-first):
  Exposure: +0.3 to +0.7
  Contrast: +15 to +25
  Highlights: -15 to -25
  Shadows: +10 to +20
  Temperature: neutral (match gray card)
  Vibrance: +5 to +15
  Saturation: -5 to -10 (slight pull-back keeps colors truthful, not oversaturated)
```
These are starting points to calibrate against your specific lighting setup
and camera - not values to apply blindly. Build one custom preset per
consistent shoot setup (same lighting, same background) and batch-apply it
across that shoot's images; recalibrate when lighting conditions genuinely
change.

### 3.3: Lifestyle/social content grading (different goal than 3.1)

Where 3.1 optimizes for literal accuracy, lifestyle and social-first
content optimizes for mood and brand-recognizable consistency:
- A cohesive, consistent color strategy across a brand's posts correlates
  with meaningfully higher save/share rates than random or purely
  trend-chasing color choices post-to-post - the *consistency* itself is
  the asset, more than any single color choice
- Film-inspired warm tones, soft-glow highlight reduction, and gentle
  contrast pull-back are current trending directions for lifestyle/social
  content specifically - distinct from the accuracy-first product-catalog
  approach in 3.1
- Skin-tone accuracy is a frequently-overlooked but critical check for any
  content featuring people - verify against natural reference, don't let a
  stylized preset shift skin tones toward an unnatural cast

### 3.4: Connecting to `design-master.md` Part 7 (color psychology)

The evidence-based color psychology framework already established in
`design-master.md` (start from brand persona, check industry convention,
verify cultural fit, prioritize contrast, test with actual audience)
applies identically here - a graphic's color grading should serve that
same brand-persona logic, not be chosen from a generic "trending palette"
list in isolation from what the brand actually needs to communicate.

---

## PART 4: PLATFORM-SPECIFIC DIMENSIONS & SPECS (2026, verified current)

### 4.1: Instagram (the primary reference - specs shift, re-verify before major campaigns)

| Format | Dimensions | Aspect ratio | Notes |
|---|---|---|---|
| **Feed post (recommended default)** | 1080 × 1350 px | 4:5 (portrait) | Claims the most vertical screen space in-feed; the current general recommendation for most posts |
| **Feed post (zero grid-crop)** | 1080 × 1440 px | 3:4 | New for 2026 - matches the profile grid's actual preview ratio exactly, so nothing gets cropped in the grid view |
| **Square** | 1080 × 1080 px | 1:1 | Still valid for symmetrical/centered compositions and uniform-grid aesthetics; loses vertical screen real estate vs. 4:5 |
| **Landscape** | 1080 × 566 px | 1.91:1 | Cinematic/wide imagery only |
| **Stories / Reels** | 1080 × 1920 px | 9:16 | Full-screen; keep essential content in the central ~1080×1420px safe zone to avoid UI-element overlap |
| **Profile picture** | 320 × 320 px minimum | 1:1 | Displays as a circle - keep key content centered, nothing critical near the edges |

**Critical 2026-specific detail**: Instagram's **profile grid previews posts
at roughly 3:4**, even though the in-feed view shows up to 4:5. If key
elements (a face, headline, logo) sit near the top/bottom of a 4:5 post,
the grid thumbnail can crop them. **Fix: design the essential content
inside a 3:4-safe center zone even when exporting at 4:5**, so the post
looks intentional in both the feed and the grid preview.

- Standard width across all Instagram formats: **1080px**. Narrower
  uploads look soft/pixelated on modern phone screens; wider gets scaled
  down automatically.
- Carousels: up to 20 slides, first slide locks the aspect ratio for the
  whole set - keep every slide in that same ratio
- File formats: JPG/PNG for images, MP4 (H.264 + AAC) for video

### 4.2: Verification discipline for this specific section

Platform specs (especially Instagram's) have changed multiple times in
recent years (the 3:4 grid shift is itself a 2025-2026 change) - **this is
the single most likely part of this entire file to go stale fastest.**
Before finalizing dimensions for any real campaign, verify current specs
directly against the platform's own current creator/business documentation
rather than trusting this table indefinitely.

---

## PART 5: SECTOR-FIT ANALYSIS (which visual language fits which industry)

This is the pattern-matching layer the request specifically asked for - 
translating trend/typography/color choices into "what actually fits this
business."

| Sector | Fitting trend cluster | Typography direction | Color/grading approach |
|---|---|---|---|
| **Food and beverage** | Candid/Naive (authentic, unposed), chunky serifs for warmth, Italiano type for premium/artisanal positioning | Chunky/bouncy serifs over sterile sans-serif; hand-lettered accents for artisanal claims | Accuracy-first product grading (3.1) for catalog; warm, natural tones - avoid oversaturation that reads as artificial |
| **Agro-export and B2B trade** | Blueprint/technical aesthetic (communicates process, quality, traceability); restrained minimalism over maximalism | Clean, high-legibility sans-serif for trust/professionalism; avoid overly playful/Gen-Z-coded type that undercuts B2B credibility | Accuracy-first, neutral-to-slightly-warm grading; avoid trend-chasing - B2B buyers reward consistency and clarity over novelty |
| **Tech / SaaS / startup** | Tactile/textured surfaces, cinematic gradients, extreme minimalism (premium positioning) | Bold thick-stroke display for headlines; variable/kinetic type for motion-first content | Cool-to-neutral tones, gradients-as-light-source technique; high contrast for scroll-stopping impact |
| **Fashion / apparel** | Maximalism/color blocking, Punk Revival for youth-targeted brands, high-contrast editorial serifs for premium | Expressive/maximalist type for youth-facing; high-contrast serif for premium/editorial | Accuracy-first for e-commerce product shots (garment color must be true); stylized lifestyle grading for campaign imagery - keep these visually distinct per 3.1 vs 3.3 |
| **Wellness / beauty** | Hyper-Bloom, cinematic gradients, soft Candid aesthetic | Soft, rounded type pairing with pastel/gradient palettes | Soft-glow, gentle contrast pull-back grading (3.3); skin-tone accuracy is critical here specifically |
| **Fintech / finance** | Extreme minimalism, restrained trust-signaling design - explicitly avoid chaotic/punk aesthetics here | Clean, high-legibility sans-serif or a restrained serif for gravitas; avoid overly playful type that undermines trust | Cool, controlled palette; prioritize contrast/accessibility over trend-chasing - this sector has the least tolerance for visual risk-taking |
| **Music / entertainment / youth culture** | Punk Revival, Type Collage, full maximalism | Expressive/maximalist type, custom hand-lettering | Bold, high-saturation, unafraid of clashing color adjacencies |

**The general rule underneath this table**: sectors with high trust/
credibility requirements (fintech, B2B trade, healthcare-adjacent) should
lean toward the *restrained* end of the 2026 trend spectrum (extreme
minimalism, accuracy-first grading, clean typography) even while
maximalism dominates the broader cultural conversation - chasing the loud,
maximalist trend cluster in a trust-sensitive sector actively works against
the brand's actual goal. Sectors selling on emotion, culture, or identity
(fashion, food, entertainment, wellness) have far more room to lean into
the louder, more expressive current trend clusters.

---

## PART 6: TOOLS (current, verified-relevant)

- **Canva** - already connected as an MCP tool in this environment; use
  directly for brand-template-based generation, autofill workflows, and
  quick social content
- **Figma** - already connected; use for design-system work, handoff, and
  anything requiring precise component/asset management
- **Adobe Lightroom / Capture One** - product/lifestyle photo color
  grading (Part 3); Lightroom's preset system is the standard mechanism for
  maintaining catalog-wide consistency at scale
- **Kittl** - cited repeatedly in current trend research as a
  template/font source specifically tracking 2026 trend clusters; useful
  for staying current on trend-specific templates
- Font sourcing for expressive/custom type: **Future Fonts** (experimental/
  expressive typefaces), **Fontfabric**, standard type foundries for
  production-grade licensed type - verify commercial licensing terms before
  using any font in paid client/commercial work, don't assume a
  free-to-download font is free for commercial use

---

## PART 7: RESTRAINT & JUDGMENT (the principle that outlasts any specific trend)

This section is the most durable part of this file - it will remain true
regardless of which named trend replaces Hyper-Bloom or Punk Revival next
cycle:

1. **Pick one or two trends that authentically fit the brand - not all of
   them at once.** Trend-stacking reads as confused, not current.
2. **Test before committing.** The 30-60 day trial-against-real-engagement-
   data method (Part 1.2) beats committing to a visual direction purely on
   instinct or because it's currently trending elsewhere.
3. **Match the trend's energy to the sector's actual trust requirements**
   (Part 5) - a fintech brand chasing Punk Revival for novelty's sake
   actively damages the trust signal the sector depends on.
4. **Platform-native beats one-size-fits-all.** Design for where the asset
   will actually live, not a generic "resize everywhere" master file.
5. **Motion is now part of the graphic design decision, not a separate
   afterthought** (Part 1.3) - even a "static" poster's design should
   consider whether a short animated/kinetic version would outperform the
   static version on the actual platform it's shipping to.
6. **Accuracy and accessibility are never trend-dependent** - contrast
   ratios, legible type at mobile scale, and true-to-product color grading
   for e-commerce are constant requirements underneath whatever aesthetic
   trend sits on top of them.

---

## Verification discipline

This entire file is more time-sensitive than the code/architecture-focused
skill files in this stack - visual trends genuinely cycle within a year or
two (the file itself notes multiple named trends are direct reactions
*against* the previous cycle's dominant aesthetic), and platform-specific
dimensions (Part 4) have changed multiple times in the recent past. Before
a significant campaign or brand refresh, re-search current trend sources
(design blogs, Instagram's own current creator documentation, current-year
trend reports from sources like Kittl/Fontfabric/VistaPrint cited in this
research) rather than treating Parts 1-4 as permanently accurate. Parts 5
(sector-fit) and 7 (restraint) are the load-bearing, durable judgment
layer - hold onto those even as the specific trend names above age out.