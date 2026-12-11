# 15: Universal contracts (every agent obeys these; orchestrator enforces)
as_of 2026-10-24. Rule IDs `UC-xx`. A specialist may be stricter, never looser. Honest scope: these reduce breakage across devices and attacks; nothing here makes a site "unbreakable" or "unhackable" - say so.

## UC-01 All-device contract (launch-blocking)
Target: any screen, any OS, any mainstream browser - Indian and foreign, low-end to flagship.
| Axis | Must cover |
|---|---|
| Form factor | phone (320-430 px), foldable (closed ≈280-360, open ≈650-900), small tablet 600-820, tablet 820-1024, laptop 1280-1536, desktop 1920, ultrawide 2560+, 4K 3840; portrait + landscape; split-screen/resized windows; browser zoom 200-400 % |
| OS | Android, iOS/iPadOS, Windows, macOS, Linux, ChromeOS |
| Engines | Blink (Chrome, Edge, Samsung Internet, Opera, Brave, Android WebView), WebKit (Safari; **every iOS browser is WebKit**, apart from EU alternative-engine rules - REPORTED), Gecko (Firefox) |
| Tiers | T1 full fidelity: last 2 majors of Chrome/Edge/Firefox/Safari + Samsung Internet + Android 9+/iOS 15+ (confirm from analytics). T2 works, simplified effects. T3 content + forms + checkout work with no JS/animation (Opera Mini/UC extreme, old WebViews, text browsers) |
| Input | touch, mouse, keyboard, stylus, screen reader, voice control, switch; hover-less devices |
| Conditions | slow 3G/4G, offline-ish, Save-Data, low RAM, 4-6× CPU slowdown, battery saver, dark/light, reduced motion, high contrast/forced colors, large font scale, print |

**Width range:** 280px to 5120px must look intentional (details, matrix and audit: references/21). Ultra-wide screens (2560, 2680, 3440, 3840, 5120) get a capped, centered container and large-screen breakpoints, not a stretched phone or desktop layout.

### Build rules (CSS/HTML/JS)
1. **Mobile-first**, content-driven breakpoints; fluid type/space with `clamp()`; layouts in `rem/%/fr/ch`, never fixed px widths ≥ 320.
2. `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`; never `user-scalable=no`/`maximum-scale`.
3. Flex/grid children get `min-width:0`; long strings `overflow-wrap:anywhere`; media `max-width:100%;height:auto`; `aspect-ratio` or width/height on every image/iframe/video.
4. Heights: `min-height:100svh`/`dvh` (not `100vh`); no `100vw` for full-width blocks (scrollbar overflow) → `100%`/`inline-size:100%`; safe-area padding `env(safe-area-inset-*)` on fixed bars/notches.
5. Touch targets ≥ 44×44 CSS px (WCAG 2.2 minimum 24); inputs `font-size ≥ 16px` (iOS auto-zoom), correct `type/inputmode/autocomplete/enterkeyhint`.
6. **No hover-only functionality**: gate hover effects with `@media (hover:hover) and (pointer:fine)`; everything reachable by tap/keyboard/focus.
7. Fonts: system-safe stack that exists on Linux/Windows/Android/Apple (`system-ui, "Segoe UI", Roboto, "Noto Sans", Helvetica, Arial, sans-serif`) + Noto Sans Devanagari for hi/mr; `font-display:swap`; no `letter-spacing` on Indic text.
8. Feature-detect, never UA-sniff: `@supports`, `CSS.supports`, `'IntersectionObserver' in window`. Provide a working baseline for `:has()`, container queries, `dialog`, `popover`, view transitions, scroll-driven animations, subgrid (check support per target - freshness UC-03).
9. Safari/iOS traps: `position:sticky` breaks inside `overflow` ancestors; `-webkit-` prefixes where required (`backdrop-filter`, `text-size-adjust`); date/time inputs differ; 100vh toolbar jump; rubber-banding; autoplay needs `muted playsinline`; cookies/ITP limits third-party iframes (use redirect flows for payment); IndexedDB/storage eviction.
10. Android traps: soft keyboard resizes viewport (`interactive-widget`, `visualViewport`); WebView outdated engines; Samsung Internet auto-dark (declare `color-scheme`); back-button behaviour; file input from camera; UPI intent links.
11. Linux/desktop: no reliance on Apple/Windows-only fonts; scrollbar widths vary (`scrollbar-gutter`); Firefox form quirks; print stylesheet for invoices.
12. Motion & heavy effects (GSAP/Lenis/Three/WebGL/video): `prefers-reduced-motion` + `prefers-reduced-data` + `Save-Data` fallbacks; WebGL feature-detect + `webglcontextlost` handling + static image fallback; cap DPR (≤2) and particle counts on low `deviceMemory/hardwareConcurrency`; native touch scroll preserved (no scroll-jacking breakage); one rAF loop; destroy on unmount.
13. No-JS/JS-error baseline: content, nav, forms and checkout still work (progressive enhancement); `<noscript>` message for JS-only widgets.
14. Print/PDF and email HTML (tables, inline-safe) tested where used.

### Proof (not assertion)
- `scripts/responsive_lint.py <dir>` (static anti-pattern scan, RL-01..RL-14) must exit 0.
- `qa-perf-a11y-master` Playwright: Chromium + Firefox + WebKit + Pixel 7 + Galaxy-class + iPhone-class + iPad projects, 320 px reflow, zoom/text-spacing, reduced-motion, forced-colors, orientation; visual baselines in a pinned container.
- Real-device pass before launch: ≥1 low-end Android (Chrome), ≥1 iPhone (Safari), ≥1 iPad, Windows Edge/Chrome, macOS Safari, Linux Firefox; BrowserStack/LambdaTest if budget allows. Record in `device-matrix.md`.
- State plainly what was **not** tested ("no physical Samsung Fold tested").

## UC-02 Security & abuse baseline (every build; `security-master` leads, `backend-data-master` + `devops-master` implement)
Defence in depth; assume breach; least privilege. **Defaults below are starting points - tune from real traffic and state it.**
| Surface | Minimum control |
|---|---|
| Rate limiting | Token-bucket/sliding window in Redis (or edge/WAF) keyed by **IP + account/phone + route class**; return `429` + `Retry-After`; never trust a single header for client IP (use the platform's trusted proxy setting). Starting limits: login 5/min per IP & 10/15 min per account then back-off; OTP send 3/10 min per phone, 10/h per IP; signup 5/h per IP; password reset 3/h per account; checkout/payment-create 20/min per user; search/autocomplete 60/min; public API 120/min per key; webhooks: signature-verified, not rate-limited by IP |
| Bots | Cloudflare/Turnstile or hCaptcha on signup/OTP/contact/checkout abuse paths; honeypot field + time-to-submit check; WAF managed rules; block known-bad ASNs only with evidence |
| Auth | Argon2id/bcrypt, session rotation on login, `HttpOnly; Secure; SameSite=Lax/Strict` cookies, CSRF tokens on state change, OTP single-use + expiry + attempt cap, MFA for admin, no user enumeration in messages/timing |
| Access control | Authorization on **every** route and object (IDOR), deny by default, tenant scoping in queries, admin on separate path + IP/MFA |
| Input/output | Server-side validation (schema), parameterised SQL, output encoding, strict file uploads (type sniff, size cap, random names, outside webroot, no exec), SSRF allow-lists |
| Transport/headers | TLS 1.2+, HSTS, CSP (nonce/hash, no `unsafe-inline` unless justified), `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `frame-ancestors`; cookies flags above |
| Secrets & supply chain | No secrets in repo/client/logs; env + secret manager; rotate on exposure; lockfiles, `npm audit`/OSV in CI, pinned Actions by SHA, SRI for third-party scripts |
| Payments | Server-side amount/price, signed webhooks (HMAC over raw body), idempotency keys, reconciliation (see `ecommerce-master`) |
| Detection/response | Structured logs without PII, alerts on 401/403/429 spikes, WAF logs, uptime check, offsite backups with restore test, written incident runbook; compromise → INCIDENT mode in `14-orchestration-flow.md` |
Never claim "100 % secure". Report residual risk and what monitoring will catch.

## UC-03 Freshness protocol (future-proofing; "verify before use")
Trigger: any statement about a **version, API, flag, browser support, law/rule/deadline, price/plan/limit, trend, threshold, benchmark** that is older than its staleness limit or was not verified this session.
| Class | Stale after | Verify with |
|---|---|---|
| Package/framework versions & breaking changes | 60 days | `npm view <pkg> version`, official release notes/changelog |
| Browser support / CSS-JS features | 90 days | MDN browser-compat-data, caniuse, web.dev baseline |
| Standards (WCAG, ARIA, CWV thresholds) | 180 days | w3.org, web.dev |
| National laws and rules of each market served (GDPR guidance, CCPA regulations, DPDP, consumer and tax rules) | 90 days | official gazette, regulator and ministry pages |
| Gateway/platform pricing & limits (Stripe, Razorpay, Vercel, Cloudflare, hosting providers) | 30 days | official pricing/docs |
| SEO/AI-search guidance & trends | 30 days | Google Search Central, official blogs; label opinion as REPORTED |
Procedure: (1) mark the claim; (2) fetch the **primary** source (WebSearch/WebFetch; `deep-research` for hard questions); (3) if the source differs from the skill: use the source for this task, tag `VERIFIED <date> <url>`, and add an entry to the ledger "SKILL-PATCH: <skill>/<file>: <old> → <new>"; (4) at end of task, propose the patch to the user (installed skills are read-only; use the skill-proposal flow) - never silently edit installed files; (5) if unverifiable, tag `UNVERIFIED`/`REPORTED` and give the exact check command. `scripts/freshness_scan.py` lists every `as_of` date older than the limit across installed skills - run it at the start of long projects and monthly.

## UC-04 Memory & learning
Keep durable facts in: the ledger (`templates/ledger.md`), design log, taste model, and - when the user asks "yaad rakh" - the memory tools. Record: decisions + why, owner preferences, mistakes, verified facts with date, skill patches pending. Don't store secrets, card/ID numbers, or sensitive categories (see memory privacy rules). Read ledger before work, write after.

## UC-05 Test gate after every update (non-negotiable)
Any change to a skill, script, template or agent → run, in order: (1) `python3 scripts/check_suite.py --skills-dir <dir>` (frontmatter valid, routing table ↔ router ↔ agents consistent, links resolve, no dot-file fixtures); (2) the skill's own tests (`python3 -m unittest discover gold/tests` or its `gold/test-cases.md` runner); (3) `quick_validate.py`; (4) repackage. Red = do not ship; fix root cause (no skipped/xfail to go green).

## UC-06 Conflict priority
Security > legal/compliance > data-integrity/correctness > accessibility > performance > UX polish > aesthetics. A lower item may not weaken a higher one (e.g. a parallax effect that breaks reduced-motion or keyboard use is cut, not shipped). Log conflicts and the decision.

## UC-07 Honesty
No invented APIs/versions/prices/laws; tag evidence (VERIFIED/REPORTED/UNVERIFIED); say what was executed vs only reviewed; report residual risk; not legal advice.
