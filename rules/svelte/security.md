# Svelte: security
Load with rules/svelte.md when the task touches security.

## Do
- Render user content with `{expression}`, which escapes; use `{@html}` only on HTML cleaned with DOMPurify or sanitised on the server.
- Read secrets only from `$env/static/private` or `$env/dynamic/private` in server files; public values need the `PUBLIC_` prefix.
- Keep server-only modules in `$lib/server` so SvelteKit refuses to bundle them for the client.
- Validate `request.formData()` in form actions and params in `load` with a schema; return `fail(400, { errors })` on bad input.
- Resolve the session in `hooks.server.ts` `handle` and set `event.locals.user`.
- Check authorization in every `+page.server.ts` load, action and `+server.ts` handler that needs it, not only in a layout.
- Set cookies with `cookies.set(name, value, { path: '/', httpOnly: true, secure: true, sameSite: 'lax' })`.
- Keep SvelteKit's CSRF origin check enabled; allow cross-origin form posts only through `kit.csrf.trustedOrigins` (`checkOrigin` is removed in SvelteKit 3).
- Configure `kit.csp` with `mode: 'auto'` so SvelteKit adds nonces or hashes.
- Return only fields the page needs from `load`; everything returned is serialised to the client.
- Redirect only to allowlisted paths with `redirect(303, path)`.

## Avoid
- `{@html}` with user or CMS input that is not sanitised.
- Auth checks only in `+layout.server.ts`; child endpoints and actions can be called directly.
- Disabling the CSRF origin check or trusting `'*'` origins.
- Secrets in universal `+page.ts` loads or components.

## Check
- `npx svelte-check --fail-on-warnings`
- `grep -rn "{@html" src/` and review every hit.
- `npm audit --omit=dev --audit-level=high`
