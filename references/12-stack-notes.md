# 12: Stack Notes (PHP/MySQL/Hostinger, WordPress/Elementor, React/Next/Tailwind, any-language secure defaults)

Verify current versions and plan features in official docs before relying on specifics; hosting plans differ.

## 1. PHP 8.x + MySQL/MariaDB (custom apps)
- `declare(strict_types=1);` everywhere; PSR-4 autoload via Composer; `composer audit` in CI; PHPStan/Psalm + PHPCS; one front controller (`public/index.php`) with rewrite rules; app code, config, `.env`, logs, uploads-metadata OUTSIDE the web root where the host allows (otherwise deny via `.htaccess`).
- DB: PDO with `ERRMODE_EXCEPTION`, `ATTR_EMULATE_PREPARES => false`, `utf8mb4`, prepared statements only; transactions + `SELECT ... FOR UPDATE` for stock/balance; money as DECIMAL/int minor units; migrations (Phinx/Doctrine/Laravel) not hand-run SQL; least-privilege DB user; indexes per 01b §10.
- Passwords: `password_hash($p, PASSWORD_ARGON2ID)` (or `PASSWORD_BCRYPT` if Argon2 unavailable) + `password_verify` + `password_needs_rehash`.
- Sessions: `session.use_strict_mode=1`, `cookie_httponly=1`, `cookie_secure=1`, `cookie_samesite=Lax`, `session_regenerate_id(true)` on login/privilege change; idle + absolute timeouts; store sessions outside the web root (or in DB/Redis).
- CSRF: per-session token via `random_bytes` + `hash_equals`, check on every state-changing request; also check `Origin`/`Sec-Fetch-Site`.
- Output: `htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')` in HTML contexts; JSON via `json_encode` with flags; never build HTML/SQL/shell from raw input; avoid `eval`, `extract` on input, `unserialize` on untrusted data, `include` with user-controlled paths.
- Uploads: `finfo` MIME sniffing + extension allow-list + size limit, random filenames, store outside the web root or in object storage, re-encode images, never allow script extensions (`.php`, `.phtml`, `.phar`), serve via a controller or signed URL.
- Errors: `display_errors=0`, `log_errors=1` to a file outside web root; user-safe error pages; exceptions logged with request ID.
- Mail: PHPMailer/Symfony Mailer via authenticated SMTP or an API provider (not raw `mail()`); SPF/DKIM/DMARC; queue/retry.
- Rate limiting on shared hosting: table/APCu/Redis counters with sliding window keyed by IP+route+user; or enforce at Cloudflare/WAF; always return 429 + `Retry-After`.
- Performance: OPcache on, query indexes, cache expensive queries, avoid N+1, gzip/brotli, LiteSpeed/server cache where available, image processing off the request path.
- Cron: set via the host panel, lock with `flock`/DB lock to avoid overlap; log runs.

## 2. Hostinger / shared hosting notes (hPanel, LiteSpeed)
- Web root is usually `public_html`; permissions files 644, dirs 755, never 777; put secrets in `.env` outside `public_html` if the plan layout allows, else deny access by rules.
- Choose the PHP version in hPanel (use a supported 8.x), enable needed extensions, tune `memory_limit`, `upload_max_filesize`, `post_max_size`, `max_execution_time`.
- Free SSL available; force HTTPS with 301 and enable HSTS only after confirming everything works over HTTPS. Cloudflare in front gives CDN/WAF/rate limiting (set SSL mode Full (strict)).
- LiteSpeed cache features (plan-dependent) for WordPress; exclude cart/checkout/account from page cache.
- Backups: use the host's backups AND an independent off-site backup (DB dump + files) with restore tested. SSH/Git deployment availability depends on plan: check; otherwise use CI + SFTP/rsync with a deploy user, or Git pull from hPanel if offered.
- Email: use domain mailboxes with SPF/DKIM/DMARC; for transactional volume use a dedicated provider.
- Baseline `.htaccess` hardening (adapt; test before production; add a tuned CSP separately):
```apache
Options -Indexes
<FilesMatch "^\.(env|git|ht)">
  Require all denied
</FilesMatch>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains" env=HTTPS
</IfModule>
```
- Common pitfalls: leaving `phpinfo.php`/backups/`.sql`/`.zip` in web root, default `admin` paths, world-writable uploads with PHP execution, cron overlaps, huge unoptimized images, no restore test.

## 3. WordPress + Elementor (for example a brand marketing site)
- Security: keep core/themes/plugins updated; delete unused plugins/themes; minimal trusted plugins; unique admin username, strong password + 2FA; login rate limiting/Turnstile; `define('DISALLOW_FILE_EDIT', true);`; disable XML-RPC if unused; restrict `wp-admin` by IP where practical; security headers; WAF (Cloudflare/Wordfence-style) ; hide nothing as "security"; monitor with logs/alerts; separate admin email; no nulled themes/plugins ever (malware + license risk).
- Performance: lightweight theme; Elementor optimized markup (flexbox containers), disable unused widgets/fonts/icons, avoid heavy sliders/animations, lazy-load backgrounds, preload hero, self-host fonts with `font-display: swap`, image optimization (WebP/AVIF) with proper sizes, page + object caching (LiteSpeed Cache on LiteSpeed hosts), defer non-critical JS, remove unused CSS, DB cleanup of revisions/transients, CDN.
- SEO: one SEO plugin (Rank Math/Yoast) configured: titles/meta templates, canonical, sitemap, breadcrumbs, schema types, noindex for thin archives/tags, redirects manager, OG images. Permalinks `/%postname%/`. Fix duplicate H1s from page builders.
- Content ops: staging site, backups before updates, CPTs + ACF for structured content (products/specs), forms plugin with entries saved in DB + anti-spam + email/WhatsApp notification, custom 404, accessibility pass on builder output.
- WooCommerce (if used): official gateway plugins, HPOS, exclude cart/checkout/my-account from cache, limit extensions, test emails, tax plugin configured for every market sold to, structured data validated, keep checkout lean.
- Custom code via a child theme or a small custom plugin (not `functions.php` of a parent theme); use hooks/filters; sanitize/escape/nonce for every form/AJAX handler.

## 4. React / Next.js + Tailwind (+ GSAP/Lenis/Framer/R3F)
- Choose Next (App Router) when SEO/SSR/ISR/image/font optimization/route handlers are needed; Vite SPA for authenticated apps where SEO is irrelevant. Verify current major versions and APIs in docs before using (Server Components, Server Actions, caching semantics changed across versions).
- Next: metadata API for titles/OG/canonical/JSON-LD; `next/image` with explicit sizes/priority for LCP; `next/font` (self-hosted, no CLS); `generateStaticParams`/ISR (`revalidate`) for catalogs; route handlers validated with zod; middleware for light auth/redirects/headers; env vars: only `NEXT_PUBLIC_*` reach the browser; server actions must validate + authorize like any endpoint; set security headers in `next.config` `headers()` or the host config.
- Tailwind: tokens in the theme (`@theme` in v4 CSS-first config or `tailwind.config` in v3); no inline `style=` (use utilities, arbitrary values `[]`, or CSS variables); `clsx` + `tailwind-merge`; variants via `cva`; consistent spacing/typography scale; dark mode via class/data attribute and semantic color roles; accessible primitives from Radix/shadcn-ui (copy-in components, own the code).
- State: server state with TanStack Query/RSC fetch; UI state local; global store only when needed (Zustand); URL for shareable state; forms with React Hook Form + zod.
- Animation in React: `useGSAP` with scope + cleanup, Lenis in a single provider, Motion for component presence animations, R3F canvas dynamically imported with `ssr: false` and a fallback; avoid layout-affecting animations; reduced-motion gating (06).
- Testing: Vitest/Jest + Testing Library, Playwright E2E, Storybook for components; ESLint (+ jsx-a11y), TypeScript strict.
- Deploy: Vercel/Netlify/Cloudflare Pages; preview deployments per PR; env vars per environment; `_redirects`/`vercel.json`/`netlify.toml` for redirects/headers; set caching headers for static assets; check bundle with analyzer.

## 5. Any language: secure-default cheat sheet
| Stack | Password hash | Validation | DB access | Rate limit | Dep audit | Lint/static |
|---|---|---|---|---|---|---|
| Node/TS | argon2 / bcrypt | zod / valibot | Prisma/Drizzle/knex (parameterized) | express-rate-limit / rate-limiter-flexible (Redis store) + helmet | `npm audit`, osv-scanner | ESLint, tsc strict |
| PHP | `password_hash` | Symfony Validator / Respect | PDO prepared / Eloquent / Doctrine | Symfony RateLimiter / Laravel throttle | `composer audit` | PHPStan/Psalm, PHPCS |
| Python | argon2-cffi / passlib | pydantic | SQLAlchemy / Django ORM | django-ratelimit / slowapi | `pip-audit` | Ruff, mypy |
| Java/Kotlin | Spring Security encoders (BCrypt/Argon2) | Bean Validation | JPA/JDBC with bind params | Bucket4j / Resilience4j | OWASP Dependency-Check | SpotBugs, detekt |
| Go | x/crypto argon2/bcrypt | go-playground/validator | database/sql with args / sqlc | x/time/rate or middleware | `govulncheck` | staticcheck, go vet |
| .NET | ASP.NET Identity hasher | FluentValidation / DataAnnotations | EF Core / Dapper params | built-in RateLimiter middleware | `dotnet list package --vulnerable` | analyzers, nullable on |
| Ruby/Rails | has_secure_password (bcrypt) | strong params / dry-validation | ActiveRecord | rack-attack | bundler-audit, Brakeman | RuboCop |
Universal: parameterized queries, output encoding, authz on every request, secrets via env/vault, logging without PII, CI with lint+test+audit, pinned dependencies.
