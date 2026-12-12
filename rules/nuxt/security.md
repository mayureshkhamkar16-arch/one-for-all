# Nuxt: security
Load with rules/nuxt.md when the task touches security.

## Do
- Put secrets in private `runtimeConfig` keys and override them with `NUXT_*` env vars; expose only what is safe under `runtimeConfig.public`.
- Validate server input with `readValidatedBody(event, schema.parse)` and `getValidatedQuery(event, schema.parse)`.
- Fail with `throw createError({ statusCode: 400, statusMessage: 'Invalid input' })` and never return stack traces.
- Authorize inside each server handler; route middleware alone runs on the client too.
- Manage sessions with `nuxt-auth-utils` (`requireUserSession(event)`) or `setCookie` with `httpOnly: true, secure: true, sameSite: 'lax'`.
- Add security headers, CSP and rate limiting with the `nuxt-security` module or `routeRules` headers.
- Forward only the headers you need from SSR: `useRequestHeaders(['cookie'])`.
- Allowlist hosts before a server route fetches a user-supplied URL.
- Return only the fields the client needs from server routes.
- Keep secrets out of `useState`, `useAsyncData` results and `app.config.ts`; all of these reach the browser.
- Sanitise any HTML rendered with `v-html`.

## Avoid
- Private keys under `runtimeConfig.public` or in `app.config.ts`.
- Trusting raw `getQuery(event)` values.
- Returning whole database rows from API routes.
- Auth checks only in page middleware.

## Check
- `npx nuxi build` then `grep -rE "SECRET|PRIVATE|sk_live" .output/public` finds nothing.
- `curl -sI https://localhost:3000/ | grep -iE "content-security-policy|strict-transport-security"`
- `npm audit --omit=dev --audit-level=high`
