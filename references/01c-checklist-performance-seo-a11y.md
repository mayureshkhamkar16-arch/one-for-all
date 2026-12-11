# 01c: Lifecycle Checklist: Performance, SEO (incl. AI search), Accessibility, International, PWA

Legend as in 01a. Deep detail: domains/seo-master.md, lenisap-bits.md (perf of motion), design.md Part 10-11.
Verify anything version- or policy-sensitive with a live search; search-engine rules change.

## 18. Performance
- [M] Core Web Vitals at p75 on mobile: LCP <= 2.5s, INP <= 200ms, CLS <= 0.1 (INP replaced FID in 2024; thresholds unchanged as of 2026) - ranking signal + conversion
- [M] TTFB < ~800ms: caching, CDN, efficient backend, fast hosting - everything downstream waits on it
- [M] LCP element identified; preloaded/`fetchpriority="high"`; never lazy-loaded - largest single win
- [M] JS budget (aim < 170 KB gzipped initial for content sites; justify more); tree-shaking, code splitting, remove unused deps - INP and load
- [M] CSS: purge unused, critical CSS inline for above-fold on content sites, no render-blocking imports - first paint
- [M] Images/fonts/video per 01a sections 4 and 6 - biggest byte reducers
- [M] Third-party tags audited; load after interaction/consent; facades for chat/video/maps - protects INP
- [M] Compression (Brotli/gzip), HTTP/2 or 3, long-cache hashed assets (`immutable`), short-cache HTML - transport efficiency
- [M] No layout shift: reserved space for images/ads/embeds/fonts, no late-injected banners above content - CLS
- [M] Long tasks > 50ms broken up (scheduler.yield, chunking, workers); avoid layout thrash - INP
- [M] Animations use transform/opacity only; `will-change` sparingly; pause offscreen; 60fps on mid-range Android - smooth motion
- [S] Preconnect/dns-prefetch to critical origins; preload critical font + hero; modulepreload - earlier fetches
- [S] Edge caching/ISR/stale-while-revalidate for dynamic pages - speed at scale
- [S] Service worker caching strategy per asset class - repeat visits fast
- [S] Database/query/cache work (see 10) - backend latency
- [S] Lighthouse CI + bundle-size budgets fail PRs on regression - prevents slow creep
- [S] RUM (web-vitals -> GA4/analytics/Sentry) + CrUX/GSC monitoring - field truth over lab score
- [S] Test on throttled 4G + 4x CPU slowdown + a real low-end Android - realistic users
- [S] Bfcache eligibility (no `unload`, no `Cache-Control: no-store` on pages that can be cached) - instant back/forward
- [S] Hosting capacity/region near audience (Mumbai/Singapore/Dubai for IN/Asia/Gulf) - latency
- [O] Speculation Rules prerender - instant next page where safe
- [O] Streaming SSR / partial hydration / islands - less JS on heavy pages
- [O] Image CDN with AVIF auto-negotiation - less ops work
- [O] Green hosting / carbon budget (Website Carbon) - sustainability

## 19. SEO: Technical (gates everything else)
- [M] One canonical host (https + www or non-www), 301 from all variants; trailing-slash policy consistent - no duplicate-URL dilution
- [M] robots.txt correct (don't block CSS/JS; staging disallow; sitemap line) - crawl control
- [M] `sitemap.xml` (only 200, indexable, canonical URLs; accurate `lastmod`; split at 50k URLs/50MB); submit in GSC + Bing - discovery. (Google ignores priority/changefreq.)
- [M] Rendering check: key content/links present in initial HTML or reliably rendered; use URL Inspection live test - JS-SEO safety
- [M] Status code hygiene: real 404/410, no soft 404, no redirect chains/loops, 301 for moves - crawl budget and equity
- [M] `noindex` on thin/internal/search/cart/checkout/admin/staging; never `noindex` + `Disallow` the same page by mistake - index quality
- [M] Canonical tags self-referencing; parameters/facets handled - duplicate control
- [M] Mobile parity (same content, structured data, meta on mobile) - mobile-first indexing
- [M] HTTPS valid, no mixed content, HSTS - trust signal
- [M] Core Web Vitals pass (section 18) - page experience
- [M] Clean, readable, stable URLs; lowercase, hyphens, no session IDs - usability and links
- [M] Pagination as real crawlable links (rel=prev/next not used by Google) - deep content discovery
- [M] Migration: 1:1 redirect map, keep URLs where possible, monitor GSC for 4-6 weeks - don't lose rankings
- [S] Internal linking: hub-and-spoke, descriptive anchors, no orphan pages, <= 3 clicks to key pages - authority flow
- [S] Breadcrumbs (visible + BreadcrumbList) - navigation and SERP display
- [S] Log-file/crawl-stats review (GSC Crawl Stats) - find waste/errors
- [S] hreflang (self + reciprocal + x-default) for multi-language/region - correct locale in SERPs (I)
- [S] Image sitemap / video sitemap / news sitemap where relevant - richer discovery
- [S] RSS/Atom for content sites; JSON feed optional - syndication and freshness
- [S] `.well-known`, `security.txt`, `ads.txt` (if ads), `humans.txt` optional - hygiene
- [O] Programmatic SEO templates (commodity x country pages) with unique value, not thin duplicates - scalable but risky; quality gate required
- [O] X-Robots-Tag for non-HTML (PDF) - file indexing control

## 20. SEO: On-Page & Content
- [M] One topic/intent per page; keyword + intent mapping sheet; no cannibalization - clear relevance
- [M] Unique `<title>` (~50-60 chars, primary term early, brand last) - biggest on-page lever and CTR
- [M] Unique meta description (~140-160 chars, benefit + CTA) - CTR (not a ranking factor)
- [M] One H1 matching intent; logical H2-H3 - structure for users and machines
- [M] Helpful, original, experience-backed content (E-E-A-T): real author, real photos, real data - what rankings reward
- [M] Image alt + descriptive filenames; captions where useful - image search + a11y
- [M] Open Graph + Twitter Card tags; 1200x630 image - social CTR
- [M] Descriptive link anchors; external links to credible sources; `rel` for sponsored/UGC - trust and policy compliance
- [S] Answer-first intros, definitions, tables, steps, FAQ - featured snippets/AI answers
- [S] Freshness: visible updated date + real updates, not date-bumping - reliability
- [S] Topic clusters (pillar + supporting) - topical authority
- [S] Search intent SERP analysis (what ranks, format, depth) before writing - match reality
- [S] Entity clarity: About, Contact, address/NAP, author bios, social profiles (sameAs) - brand entity
- [S] CTR experiments on titles/descriptions via GSC - incremental gains
- [O] Digital PR/backlink program, original research, partnerships - authority (white-hat only; no link buying)

## 21. SEO: Structured Data (JSON-LD)
- [M] Organization (or LocalBusiness) + WebSite (+ SearchAction only if site search exists) - brand entity
- [M] BreadcrumbList on inner pages - SERP breadcrumbs
- [M] Product + Offer (price, currency, availability) + AggregateRating only from real, visible reviews (E) - product rich results; fake markup = penalty
- [S] Article/BlogPosting with author, dates, image (C) - article features
- [S] LocalBusiness/OpeningHours/GeoCoordinates for physical presence - local pack
- [S] VideoObject, Event, JobPosting, Recipe where content truly fits - rich results
- [S] FAQPage/HowTo: FAQ rich results are now limited to a few authoritative sites and HowTo rich results were deprecated; use for structure/AI parsing, don't expect SERP widgets - set expectations
- [M] Validate with Rich Results Test + Schema.org validator; data must match visible content; re-check Google's supported-features list periodically (features get retired) - avoid manual actions

## 22. SEO: AI Search / AEO / GEO (additive, not a replacement)
- [M] Be crawlable by search AND decide AI-crawler policy explicitly in robots.txt (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot etc.) - business decision, not default
- [S] Answer-first, self-contained passages with clear headings; definitions; data tables; cite sources - extractable and quotable
- [S] Consistent entity facts (name, address, products, specs, pricing) across site, GBP, directories, socials - models cross-check
- [S] Original data, quotes, firsthand evidence - what AI answers cite
- [S] Third-party mentions/reviews/listings (industry directories, trade portals, news) - off-site corroboration
- [O] `llms.txt` / `llms-full.txt` - cheap, harmless, adoption by engines unproven; Google states generative-search optimization is still SEO; never rely on it
- [S] Track citations/mentions in ChatGPT, Perplexity, Gemini, AI Overviews monthly (manual prompts or tools) - measure what matters now

## 23. SEO: Local, Commerce & Platform Tools
- [M] Google Search Console (domain property) verified via DNS; Bing Webmaster; submit sitemaps - index health
- [M] GA4 + conversion events; link GA4<->GSC; consent-mode aware - measurement
- [S] Google Business Profile complete + categories + products + photos + review process (local/B2C) - local visibility
- [S] NAP consistency + citations (Google Business Profile, Bing Places, Apple Business Connect, Yelp; regional directories such as JustDial or IndiaMART in India) - local/B2B trust signals
- [S] Merchant Center free listings + product feed (E) - Shopping surfaces
- [S] Review acquisition flow (post-purchase, no gating, no fake reviews) - compliant social proof
- [O] YouTube/Instagram/Pinterest content aligned to search topics - multi-surface discovery
- [O] App store optimization if an app exists - separate discipline

## 24. Accessibility (WCAG 2.2 AA; legal exposure: RPwD Act India, ADA US, EAA EU since June 2025)
- [M] Semantic structure: landmarks, one H1, heading order, lists/tables real - screen-reader navigation
- [M] Keyboard: everything reachable/operable, logical order, no traps, visible focus (2.4.7) and focus not obscured by sticky UI (2.4.11) - motor access
- [M] Skip link; focus moves correctly on route change/modal open/close; return focus on close - SPA accessibility
- [M] Contrast: text 4.5:1, large text 3:1, UI components 3:1; don't rely on color alone - low vision/color blindness
- [M] Target size >= 24x24 CSS px minimum (2.5.8), aim 44px for primary touch targets - fat-finger safety
- [M] Forms: programmatic labels, instructions, error identification + suggestion, `aria-describedby`, autocomplete tokens (1.3.5), no redundant re-entry (3.3.7) - completion rates
- [M] Accessible authentication: no cognitive-test-only login; allow paste and password managers (3.3.8) - inclusion
- [M] Drag actions have single-pointer alternative (2.5.7) - motor access
- [M] Consistent help/contact location across pages (3.2.6) - predictability
- [M] Images: meaningful alt, decorative `alt=""`; captions/transcripts for audio/video - perceivable content
- [M] `prefers-reduced-motion` honored (no parallax/zoom/auto-scroll hijack; crossfade instead); no flashing > 3/sec; pause/stop for auto-playing motion > 5s (2.2.2) - vestibular and seizure safety
- [M] Zoom/reflow to 400% without 2D scroll; respect user text size; `lang` attribute - low vision, correct pronunciation
- [M] ARIA only when native HTML can't do it; correct roles/states; live regions for async updates - no ARIA misuse
- [S] Automated (axe, Lighthouse, Pa11y) in CI + manual keyboard pass + NVDA/VoiceOver/TalkBack spot-check - automation catches ~30-40% only
- [S] Accessibility statement + feedback channel - transparency and legal posture
- [S] Smooth-scroll (Lenis) keeps native scroll semantics, keyboard + anchor links, `Home/End`, find-in-page, and disables under reduced-motion - avoids scroll-jacking harm
- [O] Cognitive accessibility: plain language, consistent patterns, undo, time-out warnings - wider usability

## 25. Internationalization & Localization (I)
- [M] Locale-aware formats: date, number, currency, units; store UTC, display local - correctness
- [M] Language switcher visible; URL per locale; `lang` + hreflang - users and search engines
- [S] Translation workflow (ICU messages, no string concatenation, pluralization) - maintainable
- [S] RTL support via logical CSS properties (`margin-inline-start`) and mirrored icons - Arabic/Urdu/Hebrew
- [S] Fonts supporting Devanagari/Arabic/CJK with fallbacks and subsetting - no tofu boxes
- [S] Cultural review: color meanings, imagery, honorifics, address formats, phone formats, payment preferences - market fit
- [S] Currency + tax display rules (inclusive/exclusive GST/VAT) - legal price display
- [O] Machine translation + human review pipeline - scale with quality

## 26. PWA / Mobile / Cross-Device
- [S] Web app manifest, icons (maskable), theme color, display mode - installable
- [S] Offline fallback page + cached shell; background sync for forms/orders (E/A) - resilience on weak networks
- [S] Safe-area insets, `100dvh`, no 100vh bugs, input zoom prevention via 16px font - iOS/Android polish
- [S] Touch gestures with alternatives; hover-only interactions have tap equivalents - works without a mouse
- [S] Orientation, foldables, large screens, TVs/kiosk if relevant - breadth
- [S] Share targets, deep links, Add-to-Home-Screen prompt after value shown - engagement
- [O] Capacitor/React Native/Flutter wrapper decision; store compliance (privacy labels, data safety) - if an app is required
