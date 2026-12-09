# 01a: Lifecycle Checklist: Plan, Design, Frontend, Content, Media

Legend: `[M]` must for production · `[S]` should · `[O]` optional/situational.
Project filters: (E) e-commerce · (A) web app/SaaS · (API) API/backend · (C) content/blog · (B) brochure/business site · (R) realtime · (I) international.
Format: item - what it does. One line each. Filter by project type, close every [M], write down every deliberate skip.

## 1. Discovery & Planning
- [M] Business goal + measurable KPIs - fixes what "success" means (leads, sales, signups, rank)
- [M] Target audience + personas (age, device, income, region, tech comfort) - decides tone, UI density, payment methods
- [M] Market/country + language + currency + legal region - drives law, SEO, color culture, payments
- [M] Competitor teardown (5-10) - finds table stakes, gaps, positioning
- [M] Scope doc / PRD with explicit non-goals - stops scope creep (templates in docs-master:references/core/01-sdlc-lifecycle-and-docset.md)
- [M] User stories + acceptance criteria (Given/When/Then) - each feature has a testable "done"
- [M] Sitemap / information architecture - page hierarchy, nav, URL plan
- [M] Key user flows (signup, checkout, inquiry, search) - maps friction before design
- [M] Tech stack decision recorded as ADR - reason survives team changes
- [M] Hosting + domain + email plan (who owns what account) - avoids hostage-ware and lock-in
- [M] Budget, timeline, milestones, owner per task - realistic delivery
- [M] Risk register + pre-mortem ("it failed, why?") - kills surprises early
- [S] Content inventory + owner + deadline - copy and images are the #1 launch blocker
- [S] Definition of Done (tests, a11y, perf, SEO, security) - shared quality bar
- [S] Analytics measurement plan (events, funnels, conversions) - decide what to track before building
- [S] Third-party/vendor list with cost, limits, exit plan - avoids surprise bills and lock-in
- [S] Accessibility target (WCAG 2.2 AA) declared up front - cheaper than retrofitting
- [S] Performance + SEO budgets (LCP/INP/CLS, JS KB, image KB) - enforceable numbers
- [S] Data model sketch + PII map (what personal data, where stored, why) - privacy by design
- [S] Environments + branching + release plan - repeatable shipping
- [O] Stakeholder RACI + approval flow - avoids "final-final-v7" loops
- [O] Support/maintenance plan + SLA - sets post-launch expectations
- [O] Migration plan (old site -> new): URL map, data, redirects - preserves rankings (I/B/E)

## 2. UX Research & Strategy
- [M] Top tasks list (what users came to do) - navigation is built around these
- [S] Heuristic review of competitors (Nielsen 10) - cheap usability findings
- [S] Jobs-to-be-done statement per persona - ties features to motives
- [S] Content/keyword research mapped to pages - SEO and IA aligned from day one
- [S] Trust requirements list (proof, policies, certifications, contact) - what must be visible to convert
- [S] Objection list + answers (price, delivery, quality, refund) - becomes FAQ/microcopy
- [O] User interviews / survey / session recordings from old site - evidence over opinion
- [O] Card sorting / tree testing for large IA - validates navigation labels
- [O] Accessibility needs of audience (elderly, low-vision, low-bandwidth) - informs defaults

## 3. UI Design & Design System
- [M] Brand + concept direction (PNS brief: design-master:references/ui/21-psychology-and-direction-pns.md and 22-direction-and-anti-slop-gate.md) - one idea the whole site expresses
- [M] Wireframes of key pages (mobile first) - structure before skin
- [M] Design tokens: color, type, spacing, radius, shadow, z-index, motion - single source of truth (CSS vars/Tailwind theme)
- [M] Neutral scale (warm or cool, 9-11 steps) + one accent + semantic colors (success/warn/error/info) - palette that scales
- [M] Contrast checked (text 4.5:1, large 3:1, UI 3:1) in light and dark - legibility and law
- [M] Type scale + pairing + line-length (45-75ch) + line-height - readability and voice
- [M] Spacing grid (4/8px) + layout grid + breakpoints - alignment rhythm
- [M] Component states: default, hover, focus-visible, active, disabled, loading, error, empty, success - no half-designed UI
- [M] Responsive behavior per component (stack, collapse, truncate) - breakpoints designed, not accidental
- [M] Forms UX: labels above, helper text, inline validation, input types/autocomplete, error summary - highest drop-off point
- [M] Navigation: clear primary action, sticky/mobile nav, search where catalog > ~30 items, breadcrumbs - findability
- [M] Empty, error (404/500), offline, maintenance, no-results pages - dead-ends handled
- [M] Iconography + imagery rules (style, ratio, alt policy) - visual consistency
- [S] Dark mode (prefers-color-scheme + toggle, no pure-black glare, re-checked contrast) - expected in 2026
- [S] Motion spec (durations, easings, choreography, reduced-motion fallback) - see design-master:references/web-motion/13-motion-3d-sfx-playbook.md
- [S] Microcopy for buttons, errors, empty states, confirmations - see design:ux-copy skill
- [S] Prototype + 5-user quick test - catches obvious friction pre-code
- [S] Handoff specs (Figma Dev Mode / tokens JSON) - pixel parity
- [S] Favicon set, app icons, OG/social image templates - brand everywhere
- [S] Print stylesheet for invoices/docs (E/B) - receipts and quotes print correctly
- [O] Illustration/3D asset system - ownable visuals instead of stock
- [O] Sound design guide (opt-in only) - see design-master:references/web-motion/13-motion-3d-sfx-playbook.md
- [O] Design system documentation / Storybook - scale across projects

## 4. Frontend Engineering
- [M] Semantic HTML + landmarks (header/nav/main/footer) - SEO + accessibility base
- [M] Mobile-first responsive CSS; fluid type/spacing (clamp), container queries where useful - works on every screen
- [M] Tailwind (or tokens) with no inline styles; consistent utility patterns - maintainable styling
- [M] Rendering strategy chosen per page (SSG/ISR/SSR/CSR) - SEO and speed trade-off
- [M] Routing + code splitting + route-level lazy loading - send only needed JS
- [M] Data fetching with cache + dedupe (TanStack Query/SWR/RSC) - no duplicate calls, stale handling
- [M] State separation: server state vs UI state vs URL state - fewer bugs
- [M] Form handling + schema validation (zod/valibot) mirrored on server - one contract
- [M] Error boundaries + global error handler + user-safe messages - UI never white-screens
- [M] Loading skeletons/Suspense + optimistic UI where safe - perceived speed
- [M] Images: responsive srcset/sizes, AVIF/WebP, explicit width/height, lazy below fold, eager + fetchpriority on LCP - LCP and CLS
- [M] Fonts: self-host, subset, `font-display: swap`/optional, preload critical weight, variable fonts - no FOIT/CLS
- [M] Meta/head management per route (title, description, canonical, OG, robots) - SEO and sharing
- [M] Env handling: public vs secret split, `.env.example` - no secret leaks
- [M] Third-party scripts loaded deferred/consent-gated/via worker - protects INP and privacy
- [M] Security in the client: no `dangerouslySetInnerHTML` without sanitizing, escape output, CSP-compatible code - XSS defense
- [M] Keyboard navigation, focus management (modals, route change), ARIA only where needed - accessibility
- [M] Browser support matrix declared and tested (latest 2 Chrome/Edge/Firefox/Safari + iOS Safari + Android Chrome + low-end Android) - realistic reach
- [S] Scroll libs (Lenis) + GSAP ScrollTrigger cleaned up on unmount; refresh on layout change - see design-master:references/web-motion/00-guide.md
- [S] View Transitions API / page transitions with fallback - app-like feel
- [S] CSS scroll-driven animations, `:has()`, `@layer`, `@property`, `dialog`, `popover`, anchor positioning where supported - less JS
- [S] Virtualized lists/tables for 500+ rows - keeps INP healthy
- [S] Debounce/throttle search, resize, scroll handlers; passive listeners - smooth interactions
- [S] Service worker/PWA (manifest, offline page, install prompt) - installable, resilient on flaky networks (R/E)
- [S] Web vitals RUM (web-vitals lib -> analytics) - real-user numbers
- [S] Bundle analyzer in CI + budget - stops bloat
- [S] Storybook or component playground - isolated component QA
- [S] Typed API client generated from OpenAPI/schema - drift-proof
- [S] i18n scaffolding (ICU messages, locale routing, RTL logical properties) - future-proofs (I)
- [S] Print/share/copy-link/QR utilities where relevant - real-world usage
- [O] WebGL/WebGPU/3D with fallback + pause offscreen - see design-master:references/web-motion/13-motion-3d-sfx-playbook.md
- [O] Web Components for embeddable widgets - framework-agnostic
- [O] WASM for heavy compute (image/PDF/crypto) - offload CPU
- [O] Speculation Rules prefetch/prerender for likely next pages - instant navigations (verify support)
- [O] Micro-frontends - only for multiple teams at scale

## 5. Content & UX Writing
- [M] Clear value proposition above the fold (what, for whom, why you) - 5-second test
- [M] One primary CTA per screen, consistent verbs - conversion clarity
- [M] Real copy and real images before launch - design on real content
- [M] Plain language, scannable structure (headings, short paragraphs, bullets) - readability
- [M] Legal pages written/approved: Privacy, Terms, Refund/Shipping (E), Cookies - compliance and trust
- [S] Tone-of-voice guide + do/don't examples - consistent brand voice
- [S] FAQ from real objections, with FAQ schema where valid - conversion + SEO
- [S] Error and empty-state copy written, not default - humane UX
- [S] Local language versions (Hindi/Marathi/Arabic etc.) per market - reach and trust (I)
- [S] Readability pass (grade level, inclusive language) - wider audience
- [O] Case studies/testimonials with real, attributable proof - credibility (never fabricate)
- [O] Microinteraction sound/voice copy - personality

## 6. Media Pipeline
- [M] Image compression and format pipeline (AVIF/WebP + fallback), CDN/resize on demand - bytes and speed
- [M] Alt text policy (informative vs decorative) - accessibility + image SEO
- [M] Licensed/owned assets only, license log - avoids copyright claims
- [S] Video: compressed MP4/WebM, poster, `preload="metadata"`, muted autoplay only when short and decorative, captions - performance + a11y
- [S] Lazy-load iframes (maps, YouTube) with facade - avoids heavy third-party cost
- [S] SVG optimized (SVGO), icons as sprite/inline, no icon-font bloat - crisp and small
- [S] Lottie/Rive size budget, pause offscreen - motion without jank
- [S] OG image generation per page - better share CTR
- [O] Image art direction via `<picture>` - right crop per breakpoint
- [O] Blurhash/LQIP placeholders - smooth loading
