---
name: csp-and-headers
description: Configures a strict Content Security Policy and core HTTP security headers, rolled out in report-only mode first so nothing breaks in production.
category: security
triggers: [content security policy, csp, security headers, hsts, x-frame-options, clickjacking, referrer policy, permissions policy, strict csp nonce]
agents: [security-master, devops-master, qa-perf-a11y-master]
---
# CSP and security headers

A site that sends a nonce-based strict CSP and the core security headers, verified in report-only mode before enforcement, reducing XSS, clickjacking and data leakage.

## When to use
- Launching a web app or adding third-party scripts.
- After an XSS finding, as defense in depth.
- When a scan or audit reports missing headers.
- Before applying for HSTS preload.

## Steps
1. Inventory scripts, styles, frames, fonts, images and connect targets the site loads (browser devtools Network tab across key pages).
2. Start with a strict nonce-based policy in report-only mode:
   ```
   Content-Security-Policy-Report-Only: script-src 'nonce-<random>' 'strict-dynamic' https: 'unsafe-inline'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; report-to csp
   Reporting-Endpoints: csp="https://example.com/csp-reports"
   ```
   Generate a new random nonce (at least 128 bits, base64) per response and put it on every script tag. With `'strict-dynamic'`, modern browsers ignore `https:` and `'unsafe-inline'`; they remain only as fallbacks for old browsers.
3. Remove inline event handlers (`onclick=`) and `javascript:` URLs; move them into scripts that carry the nonce.
4. Collect reports for one to two weeks, fix violations, then switch the header name to `Content-Security-Policy`.
5. Add the core headers:
   ```
   Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
   X-Content-Type-Options: nosniff
   Referrer-Policy: strict-origin-when-cross-origin
   Permissions-Policy: camera=(), microphone=(), geolocation=()
   Cross-Origin-Opener-Policy: same-origin
   ```
   Add `preload` to HSTS only after every subdomain serves HTTPS. Keep `X-Frame-Options: DENY` for old browsers alongside `frame-ancestors`.
6. Remove headers that leak versions (`X-Powered-By`, detailed `Server`).
7. Set headers in one place (framework middleware or edge config) so every route, including error pages, gets them.
8. Verify: `curl -sI https://example.com/ | grep -iE "content-security|strict-transport|nosniff|referrer|permissions"` and test a page in the browser with no console CSP errors.

## Checks (done when)
- CSP is enforced, nonce-based, and includes `object-src 'none'` and `base-uri 'none'`.
- Nonces differ on every response (check two requests).
- All listed headers appear on HTML pages, API responses and error pages.
- CSP report volume after enforcement is near zero and monitored.
- No `'unsafe-eval'` in the policy, or a documented reason for it.

## Pitfalls
- Caching HTML with a nonce at a CDN, which reuses the nonce for everyone; skip caching or inject nonces at the edge.
- Allowlisting whole CDNs (`https://cdn.example-cdn.com`) that host attacker-controllable scripts.
- Enabling HSTS preload before all subdomains support HTTPS; removal from preload lists is slow.
- Setting headers only on the app server while static files are served by a CDN without them.
- Treating CSP as the XSS fix; output encoding still comes first.
