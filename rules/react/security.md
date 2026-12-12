# React: security
Load with rules/react.md when the task touches security.

## Do
- Trust JSX escaping; render HTML only through `dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(html) }}`.
- Validate link targets: allow only `http:`, `https:` and `mailto:` from `new URL(href, location.origin).protocol`.
- Treat every client env var (`VITE_*`, `NEXT_PUBLIC_*`) as public. Keep secrets on the server.
- Keep auth tokens in `HttpOnly; Secure; SameSite` cookies set by the server, not in `localStorage`.
- Enforce authorization on the server. Client route guards only shape the UI.
- Treat server actions and API routes as public endpoints: validate arguments and check the session inside.
- Check `event.origin` against an allowlist in every `message` listener.
- Add `rel="noopener noreferrer"` to `target="_blank"` links.
- Load third-party scripts with `integrity` and `crossorigin="anonymous"`, or self-host them.
- Ship a strict CSP with nonces; keep inline scripts out of the bundle.
- Render user Markdown with `react-markdown` without `rehype-raw`.
- Enable `react/no-danger`, `react/jsx-no-script-url` and `react/jsx-no-target-blank` as errors.

## Avoid
- Spreading untrusted objects onto DOM elements (`<div {...userProps} />`). Pick the props you need.
- Building `style` URLs from input (`backgroundImage: url(...)`). Validate the URL first.
- `eval` or `new Function` on fetched data.
- Putting PII or tokens in URLs or query strings.
- Reading secrets from `window` globals injected by the server.

## Check
- `grep -rn "dangerouslySetInnerHTML" src/` and review every hit.
- `npm audit --omit=dev --audit-level=high`
- Build, then `grep -rE "sk_live|secret|BEGIN PRIVATE" dist/` finds nothing.
