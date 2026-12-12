---
name: laravel-security
description: Harden Laravel apps covering auth, policies, mass assignment, CSRF, XSS, SQL injection, uploads, secrets and production config; use before launch or audit.
category: backend
triggers: [laravel security, laravel hardening, sanctum, csrf laravel, mass assignment, laravel audit, xss blade]
agents: [security-master, red-team-self, code-review-jury]
---
# Laravel security hardening

A Laravel app with safe production config, enforced authorization on every resource and no common injection, mass assignment or upload holes.

## When to use
- Before a Laravel app goes live.
- During a security review, pentest remediation or after a framework upgrade.
- When adding APIs or file uploads.

## Steps
1. Production env: `APP_ENV=production`, `APP_DEBUG=false`, a unique `APP_KEY` from `php artisan key:generate`, HTTPS only. Never commit `.env`; keep `.env.example` with placeholders.
2. Force HTTPS URLs (`URL::forceScheme('https')` behind a TLS proxy) and configure trusted proxies (`$middleware->trustProxies(at: [...])` in `bootstrap/app.php` on Laravel 11+) with the real proxy addresses, not `*`, unless the platform guarantees it.
3. Session cookies: `SESSION_SECURE_COOKIE=true`, `http_only` true, `same_site` `lax` in `config/session.php`.
4. Keep CSRF middleware on for web routes; exclude only webhook routes that verify their own signatures.
5. APIs: use Sanctum tokens or SPA cookie auth; give tokens abilities and check them with `$request->user()->tokenCan('orders:write')`.
6. Authorization: a Policy per model, called on every show, update and delete. Scope queries by owner or tenant (`$request->user()->orders()->findOrFail($id)`) to prevent IDOR.
7. Mass assignment: define `$fillable`; pass `$request->validated()`, never `$request->all()`.
8. SQL: use Eloquent or the query builder with bindings. In `DB::raw`, `whereRaw` and `orderByRaw`, pass bindings and allowlist column names.
9. XSS: Blade `{{ }}` escapes; use `{!! !!}` only for sanitized HTML. Add a Content Security Policy via middleware or a maintained package.
10. Uploads: validate with `mimes:`, `max:` and image dimensions rules, store on a non-public disk or object storage with random names, and serve through signed URLs (`Storage::temporaryUrl` where supported).
11. Rate limit login and sensitive routes with `RateLimiter::for(...)` and the `throttle` middleware; hash passwords with the default bcrypt or argon2id.
12. Dependency scanning: `composer audit` in CI; update Laravel within days of security releases.

## Checks (done when)
- Visiting a forced error in production shows a generic page with no stack trace.
- IDOR test: user A cannot read, update or delete user B's records by id.
- `grep -rn 'request()->all()\|\$request->all()' app/` returns no writes to models.
- `composer audit` reports no known vulnerabilities.
- Uploaded files cannot be executed or served as HTML from the app domain.

## Pitfalls
- `APP_DEBUG=true` in production exposing env values on error pages.
- Leaving the default `TrustProxies` wildcard on bare servers, allowing IP and scheme spoofing.
- Signed or temporary URLs with very long expiry treated as permanent access.
- `orderByRaw($request->sort)` style injection through sort parameters.
- Storing uploads under `public/` with user-supplied extensions.
