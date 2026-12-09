# Instincts (always-on reflexes)

Distilled from the mistake ledgers (`knowledge/mistakes/*.md`). Read this first, every task, before the per-domain ledger. Each line is a reflex that applies before the specific work begins. The "Core" list is curated; the "Cross-domain" list is regenerated from the ledger by `scripts/instincts.py --rebuild` (do not hand-edit between the markers).

## Core instincts (apply on every build)
1. Trust nothing from the client: recompute price, totals, roles, permissions and flags on the server.
2. Parameterise every query; escape on output; validate and type external input at the boundary.
3. Secrets live in env or a manager, never in code, logs, client bundles or git history.
4. Money is integer minor units (paise/cents); time is stored in UTC.
5. Every state-changing endpoint has authn, object-level authz, a rate limit and an idempotency story.
6. Verify, don't assume: "done" means a command ran and its output proves it.
7. Mobile-first and responsive is launch-blocking; animate transform/opacity only; honour reduced-motion.
8. Accessibility is not optional: semantic HTML, labelled controls, AA contrast, visible focus, 44px targets.
9. Research current facts before stating them; never cite versions, laws or prices from memory alone.
10. Smallest complete change: reuse what exists, finish every caller/test/fixture the change touches.
11. Migrations are forward-only, reversible, tested on a copy; add nullable, backfill, then enforce.
12. Webhooks and callbacks: verify signature and timestamp, store processed ids, make handlers idempotent.

<!-- AUTO:BEGIN cross-domain instincts (regenerate with scripts/instincts.py --rebuild) -->
- **before** (ai, cloud, devops, growth, legal, security): Verify package exists, owner, downloads, age before install. Check: Lockfile review and audit run
- **missing** (backend, design, hardware, mobile, security, seo): Check ownership on every read, write and delete. Check: Test: user A requests user B's ID, expect 403 or 404
- **keys** (backend, cloud, devops, growth, payments): Masked secrets, OIDC instead of long-lived keys. Check: Search logs for secret patterns
- **match** (cloud, legal, mobile, payments, seo): Draft from a data map, not from a template. Check: Compare policy to actual SDKs and flows
- **images** (devops, frontend, hardware, legal): width and height or aspect-ratio. Check: CLS under 0.1 on throttled mobile
- **logs** (ai, devops, payments, security): Masked secrets, OIDC instead of long-lived keys. Check: Search logs for secret patterns
- **permissions** (ai, devops, qa, security): Recompute price and permissions on the server. Check: Tamper test in dev tools
- **store** (backend, mobile, payments, security): Validate by content, random names, store outside web root. Check: Upload script with image extension, expect reject
- **alerts** (cloud, devops, payments): Budgets and anomaly alerts on day one. Check: Alert test
- **block** (cloud, legal, security): Allow-list hosts, block private ranges and metadata IPs. Check: Request internal IPs, expect block
- **content** (frontend, security, seo): Validate by content, random names, store outside web root. Check: Upload script with image extension, expect reject
- **devices** (frontend, mobile, qa): Device tiers, cap pixel ratio, reduced motion. Check: Throttled CPU run stays interactive
- **fixed** (frontend, growth, qa): Fluid layout with capped, centered container. Check: Audit at 2560, 2680, 3440, 3840 wide
- **gate** (ai, frontend, mobile): Gate hover effects, provide tap and keyboard paths. Check: Test touch emulation and keyboard only
- **instead** (devops, frontend, payments): Masked secrets, OIDC instead of long-lived keys. Check: Search logs for secret patterns
- **layout** (frontend, growth, hardware): Fluid layout with capped, centered container. Check: Audit at 2560, 2680, 3440, 3840 wide
- **matrix** (design, frontend, mobile): Matrix with WebKit, Gecko, low-end Android. Check: Playwright projects plus one real device
- **path** (mobile, payments, security): Validate by content, random names, store outside web root. Check: Upload script with image extension, expect reject
- **plus** (devops, hardware, payments): Integer minor units plus ISO 4217 exponent. Check: Unit tests for JPY, KWD and 2-decimal currencies
- **production** (qa, security, seo): Launch checklist includes robots and meta robots. Check: Fetch live robots and headers
<!-- AUTO:END -->
