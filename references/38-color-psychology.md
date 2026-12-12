# 38 - Color Psychology and Palette Recipes

Read this reference BEFORE picking a palette. Color is a weapon and a tell at the same time. The default move is to reach for neutral+accent, which reads as safe. This file is for making the harder, more specific choice.

Every palette answers three questions:

1. Who is the audience, and what cultural meaning does this color carry for them?
2. What emotion does the product need to earn in the first 3 seconds?
3. What is the ONE accent that a competitor is not already owning?

If you cannot answer all three in one line each, the palette is premature.

## 1. The emotional map (colors and what they do)

### Warm colors (advance toward the viewer)

- **Red** (`#dc2626`, `#ef4444`, `#991b1b`): urgency, energy, blood, alert, power. Use for CTAs that need adrenaline (buy, start, delete). Overused by fast food and sale banners.
- **Orange** (`#f97316`, `#ea580c`, `#fb923c`): warmth, approachability, creativity, play. Loved by dev tools (Supabase variants, Resend). Risky on luxury.
- **Coral / Salmon** (`#fb7185`, `#f5c9b8`, `#fda4af`): warmth without aggression. Refined, Gen Z-coded, editorial. Apple Human Interface.
- **Yellow** (`#eab308`, `#facc15`, `#fde047`): optimism, visibility, caution, child-friendly, dev-tool (Trigger.dev, Figma-adjacent). Hard to use well on white; easier on dark.
- **Gold / Mustard** (`#ca8a04`, `#a16207`, `#d4a855`): premium, historic, editorial, warm-luxury. Pairs well with deep navy, forest green, cream.
- **Brown / Terracotta** (`#78350f`, `#b45309`, `#9a3412`): earthy, grounded, craft-forward, slow-food. Rare in tech; a differentiator.

### Cool colors (recede from the viewer)

- **Blue** (`#2563eb`, `#1e40af`, `#3b82f6`): trust, authority, corporate, finance, SaaS default. Overused to the point of invisibility. If you must use blue, make it deep (navy #0d1824) or weird (periwinkle, electric cyan).
- **Teal / Cyan** (`#06b6d4`, `#0e7490`, `#5eead4`): fresh, clean, clinical, startup-coded. Crypto adjacency.
- **Green** (`#16a34a`, `#059669`, `#22c55e`): growth, health, money, nature, dev (GitHub, Supabase). Danger: crypto-green if too bright.
- **Mint / Sage** (`#a8e6cf`, `#86efac`, `#bbf7d0`): calm, soft, wellness, slow luxury. Underused in tech.
- **Purple** (`#9333ea`, `#6d28d9`, `#a855f7`): creative, royal, mystic, Twitch-coded. AI-slop tell when paired with blue gradient.
- **Lavender / Lilac** (`#c4b5fd`, `#ddd6fe`, `#a78bfa`): delicate, feminine-coded (traditional), calming.

### Neutrals

- **Black** (`#000`, `#0a0a0a`, `#111`): absolute, luxury, confident. Pure black is cold; use warm black (`#0d0d0d`, `#121010`) or cool black (`#0a0d14`) for atmosphere.
- **Charcoal / Deep gray** (`#1f2937`, `#374151`): softer than black, still authoritative. Great base for dev tools.
- **White** (`#fff`, `#fafafa`): clarity, honesty, luxury minimal. Harsh on screens; prefer off-white (`#fafafa`, `#f5f5f5`, `#fafaf7`).
- **Cream / Bone / Ivory** (`#f5f1e8`, `#fafaf2`, `#f0ebe0`): warm, editorial, craft-forward. Signals print heritage.
- **Beige / Taupe** (`#d4c7b8`, `#a89d8a`): earthy, muted, timeless. Sophisticated, unisex.

## 2. Audience-driven choices

### If you are selling to developers

- Deep warm dark (`#0d0d0d`, `#0d1824`, `#121010`) + ONE accent (green `#39d353`, orange `#ff7849`, amber `#ffb000`, yellow `#facc15`, salmon `#f5c9b8`, mint `#86efac`).
- Avoid: pure black, bright blue, purple-blue gradients.
- Developers read copy, not colors; use color as an affordance (accent on links, CTAs, status badges), not as mood.

### If you are selling to designers

- Idiosyncratic palette with one surprising move. Risk is the point. Cream + ink. Lavender + mustard. Forest + peach.
- Avoid: safe neutrals only; they will know you are not a designer.
- Reference: Base Design, Humaan, Area 17, Pentagram project colors.

### If you are selling to Gen Z

- High-chroma pastels, Y2K revivals, neon pops, unexpected combos. Lime + hot pink. Chartreuse + indigo. Peach + teal.
- Avoid: slate grays, corporate blue, muted palettes (reads old).
- Reference: Figma community, Obsidian themes, Vercel's bolder moments.

### If you are selling to enterprise

- Deep navy (`#0d1824`), charcoal, white. One restrained accent (muted teal, deep gold, soft red).
- Avoid: bright accents, neon, chaotic palettes.
- Reference: Stripe, Linear Enterprise, Salesforce, IBM Carbon system.

### If you are selling to consumers (mass market)

- Warm, inviting, approachable. Orange, coral, soft green, warm yellow.
- Avoid: pure black, deep navy (reads corporate, intimidating).

### If you are selling to luxury

- Black + one metal (gold, bronze, silver). Or cream + black. Or deep green + brass. OR all black.
- Avoid: any high-chroma color, gradient, glow.
- Reference: Aesop, Rimowa, Loewe.

### If you are selling to older audiences (50+)

- High contrast (navy on white, black on cream). Classic serif + sans pairing. Avoid trendy palettes.
- Avoid: thin type, low contrast, trend accents.

## 3. Cultural context (avoid mistakes)

Color meaning is not universal. Check your audience geography before locking.

- **Red:** celebration/luck in China, Korea; danger/stop in US/EU; passion/love globally.
- **White:** purity/weddings in West; mourning in China, Japan, India.
- **Black:** luxury/formal in West; mourning in most cultures; stylish youth in Japan.
- **Green:** nature, money (US), Islam, Ireland; infidelity in China.
- **Yellow:** royal in Thailand; cowardice in Russia; mourning in Egypt; happiness in US.
- **Purple:** royalty in Europe; mourning in Brazil, Thailand; spiritual in India.
- **Blue:** trust in West; mourning in Iran; heaven in India (Krishna).
- **Orange:** sacred in India/Hindu/Buddhist; danger in Netherlands; autumn in US.

If the audience spans cultures, default to colors with neutral or converging meaning (muted neutrals, blue for tech-trust, green for health, red for alerts).

## 4. Accessibility ratios (non-negotiable)

- **Body text on background:** at least 4.5:1 (WCAG AA). Target 7:1 for body (WCAG AAA).
- **Large text (18pt+ regular, or 14pt+ bold):** at least 3:1 (AA), 4.5:1 (AAA).
- **Non-text UI (borders, focus rings, icons):** at least 3:1.
- **Check every pair:** fg on bg, muted on bg, accent on bg, text on accent background.

Tool: https://webaim.org/resources/contrastchecker/ or a local Python script in a receipt.

If you need a pair that fails AA, you have the wrong color. Do not "tune the design" by lowering contrast.

## 5. Palette recipes (ready to use)

Each recipe has 5 roles: base (large surface), surface (cards), fg (body text), muted (secondary), accent (CTA + highlight). Add border (3-5% of fg) and surface-2 (slight shift).

### Recipe: "Deep navy + peach" (editorial dev)
- base `#0d1824` - surface `#121f2e` - fg `#ecf0f5` - muted `#8fa0b5` - accent `#f5c9b8`
- When: dev tool that wants warmth without yellow
- Reference: Resend-adjacent editorial dev sites

### Recipe: "Cream + ink + ember" (editorial print)
- base `#f5f1e8` - surface `#ebe4d3` - fg `#0e0e0e` - muted `#5a544a` - accent `#dc2626`
- When: content-forward, long-form, newsletter, blog
- Reference: The New Yorker, Pitchfork, Craig Mod

### Recipe: "Warm black + chartreuse" (Y2K bold)
- base `#0d0d0d` - surface `#161614` - fg `#f0f0e8` - muted `#8a8a80` - accent `#d4ff00`
- When: Gen Z, unexpected, viral potential
- Reference: Bottega Veneta, Supreme adjacency

### Recipe: "Pure white + warm black + mustard" (confident minimal)
- base `#ffffff` - surface `#fafaf7` - fg `#0a0a0a` - muted `#6b6b6b` - accent `#eab308`
- When: product that is confident, no dark mode needed
- Reference: Stripe docs, Pentagram brand projects

### Recipe: "Forest + cream + brass" (craft slow-luxury)
- base `#14281d` - surface `#1a3326` - fg `#f5f1e8` - muted `#8a9589` - accent `#d4a855`
- When: craft brand, artisan, premium slow
- Reference: Aesop, Patagonia, boutique

### Recipe: "Sage + terracotta" (wellness earthy)
- base `#f0ebe0` - surface `#dde1d5` - fg `#2d3328` - muted `#6b7363` - accent `#b45309`
- When: wellness, food, sustainability, D2C
- Reference: Everlane adjacency, slow food brands

### Recipe: "Deep brown + butter yellow" (warm nostalgic)
- base `#1a1310` - surface `#2a1f18` - fg `#f5ead8` - muted `#a89882` - accent `#fde047`
- When: podcast, independent publication, personal brand
- Reference: It's Nice That, independent zines

### Recipe: "Electric blue + pure white" (clinical sharp)
- base `#ffffff` - surface `#f0f4f8` - fg `#0a0a0a` - muted `#5a6670` - accent `#0066ff`
- When: fintech, medical, trust-signal product
- Reference: Revolut, Wise, N26

### Recipe: "Lavender + mustard + ink" (unexpected editorial)
- base `#f0edf7` - surface `#e3deed` - fg `#1a1430` - muted `#6b5d80` - accent `#ca8a04`
- When: creative tool, editorial, design-adjacent
- Reference: Linear's purple side, Figma community

### Recipe: "Charcoal + salmon + mint" (warm modern dev)
- base `#1a1a1a` - surface `#242424` - fg `#f0f0f0` - muted `#8a8a8a` - accent-warm `#fb7185` - accent-cool `#86efac`
- When: dev tool that needs two accents (status: ok/warn/error)
- Reference: Supabase variants

### Recipe: "Deep red + cream + black" (bold editorial print)
- base `#f5f1e8` - surface `#e8e0d0` - fg `#0a0a0a` - muted `#5a5248` - accent `#991b1b`
- When: zine, magazine, political, cultural
- Reference: Baffler, London Review of Books

### Recipe: "Pure dark + teal + apricot" (dual-accent craft)
- base `#0a0d14` - surface `#141822` - fg `#e8ecf0` - muted `#7d8590` - accent-cool `#5eead4` - accent-warm `#fda4af`
- When: ambitious consumer product, two-tone brand
- Reference: Linear variants, Framer

## 6. Process

For every brief:

1. **Write the audience in one line.** ("Enterprise CTOs in finance, US")
2. **Write the emotion needed in one line.** ("Trust, speed, confident competence")
3. **List 2 colors from section 1 that fit the emotion.** ("Deep navy, deep gold")
4. **Name the ONE competitor color you will NOT use.** ("Stripe blue")
5. **Pick a recipe or compose your own.**
6. **Check accessibility on body text and CTA.**
7. **Name the palette in 2-3 words.** ("Deep navy + peach" beats "the dark one").

Then open the editor.

## 7. When in doubt

- Fewer colors beat more colors. 3-color palette (base + fg + accent) beats 7-color.
- One bold accent beats three safe ones.
- Warm beats cool for human products; cool beats warm for enterprise.
- A palette the client cannot copy is better than one they can.
