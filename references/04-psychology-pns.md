# 04: Human Psychology Engine: PNS (Personality · Neutrals · Semantics) + Color + Behavior

Purpose: make every build feel like it was designed for specific humans in a specific culture, not generated. Output of this file = the **PNS Brief** (template at the end). Evidence discipline: much of "psychology of design" is convention and folk wisdom. Tag claims as **[evidence]** (replicated/strong), **[convention]** (works because people learned it), or **[hypothesis]** (test it). Color-science honesty lives in domains/design.md Part 7; read it for color work.

---
## P: PERSONALITY

### P1. Brand personality dimensions (Aaker) -> design parameters
| Dimension | Feels like | Type | Shape | Color temp | Motion | Copy voice |
|---|---|---|---|---|---|---|
| Sincerity (wholesome, honest) | farm, family, craft | humanist serif/soft sans | soft radius, organic | warm, earthy | gentle ease-out, slow | plain, warm, specific |
| Excitement (daring, young) | GenZ, events, drops | grotesk, variable, kinetic | mixed, sticker, blobs | saturated, contrast | snappy, springy, playful | short, witty, casual |
| Competence (reliable, smart) | B2B, fintech, export | neo-grotesk/serif pairing | tight grid, small radius | cool/neutral + 1 accent | precise, minimal | clear, evidence-led |
| Sophistication (premium) | luxury, boutique | high-contrast serif/thin sans | sharp or very soft, big whitespace | muted, deep, metallic accents | slow, cinematic | restrained, confident |
| Ruggedness (outdoors, strong) | agri, tools, sports | condensed/slab | blocky, textured | earth, dark | heavy, weighty | direct, short |
Blend max two. Declare primary + secondary + what the brand is NOT.

### P2. Archetype shortcut (pick one, it guides imagery and copy)
Innocent, Sage, Explorer, Outlaw, Magician, Hero, Lover, Jester, Everyman, Caregiver, Ruler, Creator. Example: farm-direct food = Caregiver + Explorer (origin stories); export B2B = Ruler/Sage (credible, authoritative); creative agency = Magician/Creator (showpiece interaction); GenZ drop = Jester/Outlaw.

### P3. Audience personality and context (not stereotypes; treat as hypotheses to validate)
- **Cautious/high-risk-aversion buyers** (large-ticket, B2B, food safety): need proof, certificates, policies, named people, calm motion, plain language.
- **Novelty-seeking explorers** (creative, gaming, fashion): reward discovery, hidden details, bold type, experimental layouts.
- **Conscientious planners** (procurement, finance): tables, specs, downloadable docs, predictable nav.
- **Impulsive/emotional buyers** (D2C snacks, deals): fast path to buy, tactile visuals, social proof, honest urgency only.
- Big Five mapping is weak at individual level; use only to choose defaults, then test with real users **[hypothesis]**.

### P4. Generations and cohorts (generalizations; always check the real analytics)
- **Gen Z (~1997-2012)** [convention]: mobile-native, short attention in feeds but deep attention for things they love; distrust polished ad-speak; value authenticity, humor, community, sustainability signals, creator-style visuals; like scroll-triggered storytelling, bold type, grain/texture, sticker UI, dark mode, fast checkout (UPI/wallets), WhatsApp/Instagram as support channels. Smell fakeness instantly (fake urgency, stock smiles, corporate jargon).
- **Gen Alpha (~2013+)** [convention]: grows up with touch, voice, short vertical video, games; expects instant feedback, haptic-like micro-motion, sound cues, characters/mascots, gamified progress, remixable/customizable things. If the audience may include under-18s: privacy law applies (verifiable parental consent, no behavioral tracking/targeted ads for children under DPDP) - design for the parent as the buyer and the child as the delighted user.
- **Millennials / Gen X** [convention]: value clarity, reviews, price transparency, convenience, loyalty; tolerate more text; dislike gimmicky navigation.
- **Boomers/seniors** [evidence for accessibility needs]: larger type, higher contrast, plain labels, fewer gestures, phone-call/WhatsApp options, generous tap targets.
- **North America** [convention]: cards and wallets (Apple Pay, Google Pay) first, fast shipping and free returns expected, reviews weigh heavily.
- **EU and UK** [convention + law]: privacy-aware, explicit cookie consent, local methods (iDEAL, Bancontact, SEPA, Klarna), prices shown with VAT, several languages.
- **Latin America** [convention]: Pix in Brazil, card instalments, cash vouchers (OXXO, Boleto), WhatsApp support.
- **East Asia** [convention]: QR and super-app payments (Alipay, WeChat Pay, PayPay, KakaoPay), dense information layouts accepted, mobile-first.
- **Africa** [convention]: mobile money (M-Pesa and others), low bandwidth, lightweight pages and SMS or USSD fallbacks in places.
- **India context** [convention + data]: mobile-first, many low/mid-range Android devices and variable networks; UPI is default; COD still trusted; vernacular and Hinglish copy builds warmth; video and WhatsApp are primary discovery/support; trust badges, GST/FSSAI visibility, return clarity matter; pincode checks and delivery dates reduce anxiety.
- **Gulf/Asian B2B importers** [convention]: formal, document-rich, credibility-first (certifications, ports, MOQ, incoterms, packaging photos, sample policy), quick contact via WhatsApp/email, Arabic/RTL where relevant, modest imagery, gold/green/deep neutrals read as premium/trustworthy locally; verify with a local contact.

---
## N: NEUTRALS (the 60-70% of every interface)

Neutrals do the heavy lifting of "premium". Cheap sites fail here first: pure white + pure black + default gray.

### N1. Rules
1. Never ship raw `#fff` page + `#000` text by default. Use an off-white (paper) and a tinted near-black (ink). [convention: reduces glare, feels intentional]
2. **Tint neutrals** toward the brand: add 2-6% of the accent hue/temperature so grays harmonize. Warm brand -> warm neutrals (stone/sand/paper). Cool/tech -> slate/ink with a blue note.
3. **9-11 step scale** per neutral: 50 (page bg), 100 (surface), 200 (border/subtle), 300-400 (disabled/placeholder), 500-600 (secondary text), 700-800 (strong text), 900-950 (ink/dark surfaces).
4. **60-30-10:** ~60% base neutral, ~30% secondary surface/neutral/brand-tint, ~10% accent. Accent is rare so it's loud.
5. Hierarchy through neutrals first (size/weight/tone), color second.
6. **Dark mode isn't inversion:** surfaces climb in lightness with elevation (bg < card < popover), text is off-white (not pure white), reduce saturation of accents, re-check contrast, soften shadows into borders/glow.
7. Contrast targets: body text 4.5:1, large/UI 3:1, ideally 7:1 for long reading. Verify with a checker, never by eye.
8. Use OKLCH (or HSL tokens) to build scales that look evenly stepped; export hex fallbacks.
9. Texture adds richness cheaply: subtle grain/noise (2-4% opacity), paper fibers, soft gradients between two neighboring neutrals. Keep it below the perception threshold on text areas.

### N2. Ready neutral families (Tailwind-compatible hex; verify contrast per use)
- **Stone (warm, earthy: food, agri, craft):** 50 #fafaf9 · 100 #f5f5f4 · 200 #e7e5e4 · 300 #d6d3d1 · 400 #a8a29e · 500 #78716c · 600 #57534e · 700 #44403c · 800 #292524 · 900 #1c1917 · 950 #0c0a09
- **Slate (cool, professional: B2B, SaaS, export):** 50 #f8fafc · 100 #f1f5f9 · 200 #e2e8f0 · 300 #cbd5e1 · 400 #94a3b8 · 500 #64748b · 600 #475569 · 700 #334155 · 800 #1e293b · 900 #0f172a · 950 #020617
- **Zinc (neutral modern: portfolios, dev tools):** 50 #fafafa · 100 #f4f4f5 · 200 #e4e4e7 · 300 #d4d4d8 · 400 #a1a1aa · 500 #71717a · 600 #52525b · 700 #3f3f46 · 800 #27272a · 900 #18181b · 950 #09090b
- **Paper/Ink (editorial, premium):** paper #F6F2EA, card #FBF8F2, line #E4DDCF, ink #1B1A17, muted #6B665C (tune hues to brand; check contrast)
- **Midnight (dark-first, GenZ/3D/glass):** bg #07080C, surface #0E1118, raised #151A24, line #232A38, text #E8ECF4, muted #8A93A6
Custom: derive from brand accent via OKLCH (lower chroma to ~0.01-0.03, keep hue) to get a perfectly harmonized neutral.

### N3. Glass, gradients, shadows (GenZ toolkit, used with restraint)
- Glassmorphism works on busy/gradient backgrounds, with `backdrop-filter: blur`, 1px translucent border (white/10-20%), subtle inner highlight, and a solid fallback; never over text-heavy areas without a scrim; keep contrast. Throttle on low-end devices.
- Mesh/aurora gradients: 2-3 hues max, close in OKLCH hue, animate slowly (>20s) or not at all; provide static fallback.
- Shadows: layered, low-opacity, tinted by background hue (not pure black); colored glow only on dark themes.

---
## S: SEMANTICS (meaning at every layer)

### S1. Semantic color (functional meaning in code)
- Define **role tokens**, not literal colors: `--bg`, `--surface`, `--surface-raised`, `--border`, `--text`, `--text-muted`, `--accent`, `--accent-contrast`, `--success`, `--warning`, `--danger`, `--info`, `--focus`. Components consume roles; themes remap them. Tailwind: map roles in `theme.extend.colors` to CSS variables.
- Never use color alone to carry meaning (color-blindness ~8% men): pair with icon/text/shape.

### S2. Color psychology: honest version
- **[evidence]** Color is processed fast and affects first impressions; contrast and hierarchy matter more than hue; meaning is culture- and context-dependent; no universally best CTA color.
- **[convention]** (Western/global web unless noted): blue = trust/competence · green = growth/health/success · red = urgency/passion/danger · orange = friendly energy/affordable · yellow = optimism/caution · purple = creative/premium (overused by AI templates) · black = luxury/power · white/off-white = clean/space · gold = prestige.
- **India [convention]:** saffron/orange (auspicious, also strongly religious/political: use with care), red (auspicious, weddings, festive), turmeric yellow (auspicious), green (nature, agri, also Islam), white (purity; also mourning attire), blue (trust; devotional associations), black (sometimes avoided at celebrations). Festive audiences respond to warm saturated palettes; premium urban audiences to restrained neutrals + one accent.
- **Gulf [convention]:** green (positive, Islamic association - avoid disrespectful use), gold/deep neutrals (luxury), avoid imagery clashing with local norms; keep modest and professional.
- **East Asia [convention]:** red = luck/prosperity (China), white = mourning in some contexts, strong local conventions: ask a native.
- **Food/agro palettes [convention]:** grain gold, field green, earth brown/terracotta, cream/paper, deep forest, millet purple/red accents for variety; avoid neon and cold blues for food (appetite/fresh cues are warm and natural).
- **Palette recipe:** 1 neutral family + 1 primary accent + 1 supporting accent (optional) + semantic set. Max 3 hues visible per screen. Test in grayscale (hierarchy survives?), on a dim phone outdoors (contrast), and with color-blindness simulation.
- Evaluate accent by: brand fit, contrast on both backgrounds, vibrance vs. competitors (differentiate within category), cultural check, dark-mode behavior.

### S3. Shape, type, space, motion, sound, imagery semantics
- **Shape:** circles/soft radii = friendly, safe; right angles = precise, serious; diagonals = energy; organic blobs = natural/playful. Keep one radius system (e.g., 4/8/16/full), don't mix randomly.
- **Type:** serif = tradition/editorial/trust; geometric sans = modern/neutral; humanist sans = warm/approachable; grotesk = bold/urban; mono = technical/hacker; script = personal (sparingly, never for body). Weight and scale contrast create drama; pair one expressive display face with one quiet text face. Check Indic/Arabic script support when needed.
- **Space:** generous whitespace = premium/confidence; tight density = utility/data/marketplace. Match to context and audience tolerance.
- **Motion:** ease-out/decelerate = arriving, friendly; ease-in-out = elegant; spring/overshoot = playful; linear = mechanical; slow + long = luxury; fast + snappy = utility/GenZ. Direction semantics: up/forward = progress, down = loading/settling, left-right = navigation. Keep motion consistent per product.
- **Sound (opt-in only):** soft ticks/pops for confirmations, low whoosh for page transitions, no autoplay audio; default muted with visible toggle; <80 KB per sound; respect OS settings. Sound semantics: rising pitch = success/positive, falling = error/close, short = acknowledgment.
- **Imagery:** real people/places/products beat stock; consistent crop, lighting, color grade; show scale and process (farms, hands, packaging); diverse and region-appropriate; illustrate abstract ideas with ownable metaphors.
- **Copy semantics:** verb-first CTAs ("Get a quote", "Add to cart"), specific nouns, no hype adjectives without proof, numbers over adjectives, same word for same thing everywhere (don't alternate Cart/Basket/Bag). Error text: what happened, why, what to do next.
- **Iconography:** one family, one stroke weight, labeled when ambiguous.
- **Code semantics:** HTML5 landmarks, correct heading levels, `button` vs `a`, `time`, `address`, `figure`, `nav`, lists for lists; schema.org for meaning to machines (see seo-master).

---
## B: BEHAVIORAL & COGNITIVE LAWS (apply, don't recite)
| Law | Use it for | Boundary |
|---|---|---|
| Fitts | big, close targets for primary actions; thumb zones on mobile | don't make destructive actions the biggest |
| Hick | fewer, grouped choices; progressive disclosure | don't hide essentials |
| Miller (chunking) | group info into digestible chunks | "7±2" is memory, not a menu limit |
| Jakob | follow familiar patterns (cart top-right, logo home) | innovate in delight, not in basic navigation |
| Gestalt (proximity, similarity, common region, continuity, closure, figure-ground) | layout grouping without lines | keep consistent spacing logic |
| Von Restorff | one standout CTA/element per view | too many standouts = none |
| Serial position | key items first/last in lists/nav | |
| Peak-end | craft the best moment and the final moment (order confirmation, thank-you) | don't neglect the middle friction |
| Aesthetic-usability | polish raises perceived usability and forgiveness | beauty can't fix broken flows |
| Doherty threshold | respond < ~400ms or show progress; skeletons, optimistic UI | |
| Zeigarnik / goal-gradient | progress bars, steps, "2 of 3 done" | honest progress only |
| Tesler | move complexity to the system (autofill, defaults, pincode lookup) | |
| Postel | accept messy input (spaces, formats), output clean | validate safely |
| Cognitive load | one primary task per screen, reduce extraneous detail | |
| Processing fluency / familiarity | readable type, simple words, consistent patterns increase trust | |
| First impression (~50ms visual judgment, [evidence]) | above-fold clarity, quality visuals, no layout jump | impression ≠ conversion alone |
| F/Z scanning, banner blindness [evidence] | place key info along scan paths; avoid ad-like blocks for real content | |
| Social proof, authority, reciprocity, commitment, scarcity, anchoring, default, framing | real reviews/numbers, credentials, free value first, small first step, true stock/deadlines, price anchoring with honest comparisons, sensible defaults | **Never fabricate**: fake urgency/scarcity, basket sneaking, confirm-shaming, disguised ads, hidden fees are prohibited dark patterns in India (see 09) and erode trust |

Trust formation checklist: real faces/names, physical address, phone, policies visible, secure checkout cues, consistent design quality, reviews with dates, response-time promises kept, no popups on arrival, fast load.

---
## THE PNS BRIEF (fill this before design; ≤ 25 lines; store in the project and design-log)
```
PROJECT: ____  MARKET/LANG: ____  AUDIENCE (age, device, culture, buying mode): ____
P  Personality: primary ____ + secondary ____ ; archetype ____ ; NOT: ____ ; voice: 3 adjectives ____
N  Neutrals: family ____ (hex 50/100/200/500/800/950) ; texture ____ ; dark mode: yes/no
   Accent(s): ____ (contrast vs bg: __:1) ; semantic set ____
S  Semantics: radius system ____ ; type pair (display/text) ____ ; scale ratio ____ ;
   motion language ____ (easing/duration) ; sound: none/opt-in ____ ; imagery rules ____ ;
   CTA verb set ____ ; cultural checks ____
B  Behavior levers used (ethical): ____ ; dark patterns avoided: ____
SIGNATURE MOMENT: ____ ; 3D/shader/SFX decision: ____ ; perf & a11y budget: ____
REFERENCES (3 liked, 1 disliked, what principle taken from each): ____
```
