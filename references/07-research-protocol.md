# 07: Research Protocol (explore first, build second)

When the owner gives a detailed prompt, Claude does the legwork: competitors, references, trends, standards, security expectations. Output of research is a short **Research Digest** (<= 25 lines) feeding the PNS brief and plan, not a report dump.

## 1. Budget and stop rules
Quick tweak: none. New page/feature: 3-5 sources. New site/app: 8-15 sources across the 6 lanes below. Deep competitive/market: 15-25 with parallel agents/searches if the session allows. Stop when each major decision (concept, layout archetype, palette, motion level, tech choices, legal flags) is backed by at least one concrete observation.

## 2. The six research lanes
1. **Competitors & category (what users already expect):** 5-10 sites in the same market/country. Capture: positioning line, nav, hero, trust proof, pricing/CTA pattern, product/service page anatomy, checkout/inquiry flow, performance (PageSpeed/CrUX if reachable), SEO setup (title patterns, schema, sitemap, robots), tech stack (Wappalyzer-style hints), weaknesses to exploit.
2. **Inspiration & craft (what great looks like now):** curated galleries and award sites (Awwwards, Godly, Land-book, Siteinspire, Lapa, Httpster, Mobbin for app flows, Dribbble/Behance for visual direction, Pinterest for mood, CodePen/GitHub for techniques, Codrops for effects, Spline/Rive/Lottie communities). Look for last 3-6 months for freshness. Extract principles: type scale, rhythm, motion physics, interaction patterns, copy tone.
3. **Audience & culture (who and where):** how the target segment behaves and what they trust; payment/device norms; language/dialect; color/cultural sensitivities; platforms (WhatsApp/Instagram/YouTube/LinkedIn). Use forums, reviews of competitors, app-store/GBP reviews, Reddit/Quora threads, search suggestions (People Also Ask), GSC if the owner's site exists.
4. **Standards & technology currency:** latest versions/support for chosen frameworks/libs, browser support (caniuse/MDN), OWASP Top 10:2025, WCAG 2.2, Core Web Vitals thresholds, Google Search Central docs and recent core/spam updates, payment gateway docs. Always check official docs for APIs before use.
5. **Security & legal expectations:** known vulnerabilities for the stack/plugins (CVE feeds, WPScan for WordPress, npm/composer advisories), typical attack paths for this site type, legal requirements per market (legal-master:references/global/00-legal-compliance.md).
6. **Trend radar (what's rising/falling):** GenZ/Gen Alpha visual and interaction trends, new CSS/JS platform features, new effects; note maturity (fad/rising/stable) and performance cost. Update templates/trend-radar.md.

## 3. Tools and how to use them
- **WebSearch/WebFetch:** start broad (1-3 words), then narrow; fetch primary sources (docs, vendor pages, regulator sites). Include the current year for time-sensitive queries.
- **Browser (built-in or Claude in Chrome):** open competitor/reference sites; capture screenshots at mobile and desktop widths; read the DOM/network/console for stack, performance, scripts, schema; record scroll behavior; check forms and checkout flow without submitting real data. Follow the browser skills' rules (permissions, no sign-ins unless owner-initiated).
- **Instagram/Reels/TikTok/YouTube Shorts:** these usually block automated fetching and require login. Do NOT scrape or bypass access controls. Instead: ask the owner to paste links/screenshots or screen recordings; analyze what they provide (frames, captions, audio mood); use public search results/blog write-ups and creator-case-study pages; use Remotion/motion-design-pro workflow to recreate the style from references the owner supplies. If the owner is logged in via the browser tool and explicitly asks, view only what is visible to them, no mass collection, no storing personal data.
- **Subagents (if available and the owner has allowed parallel work):** split lanes (competitors / inspiration / standards) and merge a digest. Otherwise do inline.
- **Lighthouse/PageSpeed/WebPageTest, securityheaders-style checks, axe, Rich Results Test:** for competitor benchmarks and for verifying your own build.

## 4. What to extract (and record)
For each reference: URL, why it's relevant, 3 concrete things worth borrowing as PRINCIPLES (not assets), 1 thing to avoid, performance/a11y observations. Keep a one-line verdict. Categories to tag: layout archetype, type system, color story, motion language, signature interaction, trust devices, conversion mechanics, copy voice, tech notes.
Synthesize: patterns repeated across 4+ competitors = table stakes; patterns nobody uses but users need = opportunity; patterns everyone overuses = differentiate away from them.

## 5. Ethics and copyright
- Learn principles, never copy layouts pixel-for-pixel, code, images, copy, fonts, 3D/video assets, or brand marks. No clones of real organizations' login/payment/support pages. Respect licenses; log any asset sources.
- Respect robots/ToS where scraping would apply; don't collect personal data; don't bypass paywalls/logins.
- Quote sparingly with attribution if citing; cite sources in the final summary.

## 6. Research Digest template (put into the project brief and design-log)
```
GOAL/AUDIENCE: ...
COMPETITORS (n): table-stakes = ...; gaps = ...; avoid = ...
REFERENCES (3-5): url -> principle borrowed
TRENDS USED (<=2): ... (why, cost)
STANDARDS/VERSIONS CHECKED: ... (date)
SECURITY/LEGAL NOTES: ...
DECISIONS DERIVED: concept, archetype, motion level, stack, palette direction
OPEN QUESTIONS FOR OWNER: (max 3)
```

## 7. Keeping the knowledge fresh
At the end of every project, spend <= 5 tool calls on "what did I learn that this skill didn't know?" and update templates/trend-radar.md, the relevant reference file's notes, or the ledger. Every ~10 projects (or when something clearly changed), re-verify the time-sensitive facts in 01c, 09 and security-master:references/appsec/00-guide.md with live searches and update the "last verified" dates.
