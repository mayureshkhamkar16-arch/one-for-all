# CSS: security
Load with rules/css.md when the task touches security.

## Do
- Serve a Content Security Policy with a strict `style-src`: `'self'` plus a nonce or hash; add `'unsafe-inline'` only as a documented, temporary exception.
- Add Subresource Integrity to third-party stylesheets: `<link rel="stylesheet" href="..." integrity="sha384-..." crossorigin="anonymous">`.
- Self-host fonts and CSS libraries where possible so a CDN outage or compromise cannot change your styles.
- Treat any user-supplied color, size or URL as data: validate against an allow list (hex color regex, number range) before writing it into `style` or a CSS variable.
- Set user values through the CSSOM (`el.style.setProperty('--accent', value)`), never by concatenating into a `<style>` block or `style` attribute string.
- Strip `style` attributes and `<style>` tags from user HTML with a sanitizer such as DOMPurify unless styling is a reviewed feature.
- Send `Content-Security-Policy: frame-ancestors 'self'` (or `X-Frame-Options: DENY`) so CSS overlays cannot be used for clickjacking your pages.
- Keep secrets and access-controlled data out of the DOM; CSS hiding (`display: none`, `visibility: hidden`) is not access control.
- Serve CSS with `Content-Type: text/css` and `X-Content-Type-Options: nosniff`.
- Make links visually distinct and avoid styles that hide the real destination, such as `pointer-events` tricks over link text.

## Avoid
- Writing raw user input into `url(...)`, `@import` or `content:`. Attackers can load tracking requests or exfiltrate data with attribute selectors.
- Loading `@import url(https://third-party...)` at runtime. Bundle the file or use SRI on a `<link>`.
- `'unsafe-inline'` as the permanent CSP answer to inline styles. Move styles to files or use nonces.
- Hiding admin controls with CSS and calling it permission control. Remove them on the server.

## Check
- Run the page through `npx lighthouse <url> --only-categories=best-practices` and fix any CSP or mixed-content findings.
- `curl -sI https://site.example/ | grep -i -E 'content-security-policy|x-content-type-options'` shows both headers.
- `grep -rn "@import url(http" src/` and a search for `style=` built from template variables return no unsafe uses.
