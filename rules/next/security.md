# Next.js: security
Load with rules/next.md when the task touches security.

## Do
- Treat every Server Action and Route Handler as a public endpoint: authenticate, authorize and validate input inside each one.
- Validate Server Action and Route Handler input with Zod (`schema.safeParse(Object.fromEntries(formData))`) before use.
- Check authorization next to the data, in a data access layer, not only in `middleware.ts` (`proxy.ts` in Next 16); middleware can be skipped by misconfiguration and is not enough alone.
- Mark server-only modules with `import 'server-only'` so secrets and database code can never be bundled for the client.
- Expose only public values with the `NEXT_PUBLIC_` prefix; every other env var must stay server side.
- Return minimal DTOs from Server Components to Client Components; never pass whole database rows with private fields as props.
- Set security headers in `next.config.js` `headers()` or middleware: Content Security Policy with nonces, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `frame-ancestors`.
- Set session cookies with `(await cookies()).set(name, value, { httpOnly: true, secure: true, sameSite: 'lax' })`.
- Restrict remote images with `images.remotePatterns` listing exact hosts.
- Use an auth library such as Auth.js or a managed provider, and verify the session in every protected Server Action.
- Verify webhook signatures in Route Handlers with the raw body (`await req.text()`) before parsing.
- Keep Next.js patched; apply security releases promptly.

## Avoid
- `dangerouslySetInnerHTML` with user content. Sanitize with DOMPurify or render as text.
- Relying on hidden UI to protect a Server Action. Anyone can call it; check permissions inside.
- Reading secrets in Client Components or passing them as props. Keep them in server code.
- Wildcard `remotePatterns` such as `hostname: '**'`. It turns the image optimizer into an open proxy.
- Redirecting to a user-supplied URL (`redirect(searchParams.next)`) without checking it is a relative path on your site.

## Check
- `npm audit --audit-level=high` reports nothing at or above high, and `next` is on the latest patch of its major.
- `curl -sI https://site.example/ | grep -i content-security-policy` shows the header on rendered pages.
- A test calls each Server Action or Route Handler without a session and with another user's session and gets an auth error.
