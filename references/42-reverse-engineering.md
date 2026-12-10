# 42: Reverse engineering a public site or app

Entry: agent `agents/reverse-engineer.md`. Call `scripts/reverse_engineer.py <url>` where it exists, otherwise the agent runs the inspection by hand through the sequence below.

## Goal

Given a public URL, infer the stack, hosting, CDN, analytics, likely database shape, hero and conversion patterns, and a replication path. The output is a short report the user can act on: what to copy, what to avoid, what would take a weekend versus a quarter.

## Hard scope

- Public pages only. No auth bypass. No scraping of PII. No rate-limit testing of production services the user does not own.
- Read-only: inspect, do not interact. One GET per path.
- Refuses when `OFA_OFFLINE=1`.

## Inspection order (shallow then deep)

1. **DNS and ASN**: `dig +short A <host>`, `whois <ip>`, `dig NS`, `dig MX`. Names a CDN or a cloud range (Cloudflare, Fastly, Akamai, CloudFront, Azure Front Door, GCP CDN).
2. **TLS**: `openssl s_client -connect <host>:443 -servername <host> </dev/null`. Reads issuer, SAN list, protocol floor. A Let's Encrypt cert on a small shop is a signal; a GlobalSign or DigiCert EV cert on a big brand is another.
3. **HTTP headers**: `curl -sI https://<host>/`. Looks for `server`, `x-powered-by`, `cf-ray`, `x-vercel-id`, `x-amz-cf-id`, `x-azure-ref`, `set-cookie` patterns (session names: `laravel_session`, `_next_auth`, `JSESSIONID`, `PHPSESSID`, `_rails_session`), `strict-transport-security`, `content-security-policy`.
4. **HTML inspection**: `curl -s https://<host>/ | head -c 200000`. Looks for `<meta name="generator">`, framework-specific markers (`__NEXT_DATA__`, `data-reactroot`, `data-vue-app`, `ng-version`, `data-sveltekit-hydrate`, `data-remix-run`), build hashes in script src, Tailwind class fingerprints.
5. **Assets**: open DevTools-equivalent list. Image CDN hostnames, font CDN (Google, Adobe, self-hosted), icon set (Lucide, Feather, Heroicons, FontAwesome), analytics (ga4, GTM, Plausible, Fathom, Mixpanel, Amplitude, PostHog, Segment, Rudderstack), A/B tool (Optimizely, VWO, Statsig, LaunchDarkly), chat widget (Intercom, Crisp, Drift, Freshchat).
6. **robots.txt and sitemap.xml**: reveal surface, hidden sections, CMS hints (`/wp-admin`, `/admin/login`, `/wp-sitemap.xml`, `/sitemap_index.xml`).
7. **Known paths probe**: `/.well-known/security.txt`, `/humans.txt`, `/package.json` (surprisingly common on misconfigured Node apps), `/_next/data/`, `/wp-json/`, `/api/health`, `/swagger`, `/graphql`.
8. **Behaviour timing**: three GETs on the hero page; p50 under 200 ms suggests edge-cached; variance over 500 ms suggests origin-only or warm-cache first-hit.
9. **Data model shape**: category filters, sort options, facet counts, URL slug patterns (`/p/<sku>`, `/product/<slug>`, `/<collection>/<slug>`). Reveals the entity schema and the likely ORM choice.
10. **Conversion surface**: count CTAs, their copy length, where social proof sits, pricing page layout (anchors, decoys, charm pricing, bundle), checkout entry point (bare link, modal, dedicated route).

## What to report

- Stack: front end framework plus UI kit plus animation lib plus fonts plus icon set plus color tokens.
- Back end hints: headers, cookies, cache rules, timing, third-party endpoints the site clearly calls.
- Infra: DNS, ASN, CDN, TLS, image CDN, page cache evidence.
- Data model: best-guess entities and relations, labelled "best guess" when not confirmed by a header, meta tag, or asset path.
- Growth stack: analytics, A/B, chat, email capture, social login providers.
- Legal surface: the exact strings used in cookie banner, consent flow, policy links.
- Replication plan: three tiers (weekend MVP, one-month alpha, one-quarter clone) with the minimum stack, the maximum stack, and which pieces are commodity.

## Fingerprint table (common tells)

| Tell | Likely stack |
|---|---|
| `__NEXT_DATA__` script | Next.js (App or Pages router) |
| `data-sveltekit-hydrate` | SvelteKit |
| `ng-version` | Angular |
| `data-reactroot` with no Next marker | plain React (Vite or CRA) |
| `_next/static/chunks/` paths | Next.js |
| `wp-content/`, `wp-includes/` paths | WordPress |
| Cookie `laravel_session` | Laravel |
| Cookie `JSESSIONID` | Java (Tomcat, Jetty) |
| `cf-ray` header | Cloudflare |
| `x-vercel-id` | Vercel |
| `server: cloudflare` with `cf-cache-status: HIT` | Cloudflare edge cache |
| `x-powered-by: Express` | Node + Express |
| `/_nuxt/` paths | Nuxt |
| `data-turbo` or `turbo-frame` | Hotwire (Rails) |
| `x-shopify-stage` | Shopify |

## Honesty rules

- A guess is labelled "best guess". A confirmed tell gets the exact header or path as evidence.
- Never claim an internal fact (DB, ORM, schema) unless a public endpoint confirms it. "Likely Postgres because the search facet count returns exact zero" is honest; "they use Postgres" is not.
- Never recommend bypassing a paywall, reversing a client-side gate, or decompiling obfuscated JS.
- Every conclusion ships with its evidence and its limits, and the report ends with what is still unknown.
- Binary or native app analysis (Ghidra, IDA, Hopper; the `rea` MCP toolkit, MIT) only for software the user owns or is licensed and legally allowed to analyze. Never to defeat licensing, DRM or anti-cheat.
- Receipts list every URL fetched and every header inspected, so the audit trail is rebuildable.
