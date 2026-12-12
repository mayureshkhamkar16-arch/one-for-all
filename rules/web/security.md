# Web: security
Load with rules/web.md when the task touches security.

## Do
- Send a strict CSP: `default-src 'self'; script-src 'self' 'nonce-<random>'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'`.
- Send `Strict-Transport-Security: max-age=63072000; includeSubDomains` once every subdomain serves HTTPS.
- Send `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin` and a `Permissions-Policy` that disables unused features.
- Set cookies with `Secure; HttpOnly; SameSite=Lax`, and the `__Host-` prefix for session cookies.
- Write text with `textContent`; sanitise any HTML with DOMPurify before inserting it.
- Enforce Trusted Types with `require-trusted-types-for 'script'` where browser support allows.
- Add `integrity` and `crossorigin="anonymous"` to third-party scripts and styles, or self-host them.
- Call `postMessage` with an explicit target origin and check `event.origin` in every listener.
- Protect state-changing forms with CSRF tokens or SameSite cookies plus origin checks.
- Use correct `autocomplete` values (`current-password`, `new-password`, `one-time-code`).
- Sandbox untrusted iframes with the `sandbox` attribute and only the permissions they need.
- Isolate the browsing context with `Cross-Origin-Opener-Policy: same-origin` where popups are not needed.

## Avoid
- Inline `onclick` attributes and inline scripts; they force `'unsafe-inline'`.
- `eval`, `new Function` and `document.write`.
- Mixed content: any `http:` subresource on an `https:` page.
- Tokens in `localStorage` or in URLs.
- `Access-Control-Allow-Origin` reflecting any origin.

## Check
- `curl -sI https://example.com | grep -iE "content-security-policy|strict-transport-security|x-content-type-options"`
- Scan the deployed URL with the Mozilla HTTP Observatory.
- `npx html-validate "dist/**/*.html"`
