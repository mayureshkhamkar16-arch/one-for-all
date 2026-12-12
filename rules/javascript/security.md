# JavaScript: security
Load with rules/javascript.md when the task touches security.

## Do
- Validate every external input (request body, query, headers, env, messages) with a schema library such as Zod, Valibot or Ajv before use.
- Write untrusted text into the DOM with `textContent` or `setAttribute`, never `innerHTML`; sanitize unavoidable HTML with DOMPurify (`DOMPurify.sanitize(html)`).
- Use parameterized queries with your driver: `pool.query('SELECT * FROM users WHERE id = $1', [id])` in `pg`, `?` placeholders in `mysql2`.
- Run child processes with `execFile` or `spawn` and an argument array; never `exec` with user input in the string.
- Set security headers on Node HTTP servers with `helmet()` in Express, including a Content Security Policy.
- Set cookies with `httpOnly: true`, `secure: true` and `sameSite: 'lax'` or `'strict'`.
- Hash passwords with `argon2` or `bcrypt` (cost 12 or more), or `crypto.scrypt` from `node:crypto`.
- Generate tokens with `crypto.randomBytes(32)` or `crypto.randomUUID()`, and compare secrets with `crypto.timingSafeEqual`.
- Block prototype pollution: reject `__proto__`, `constructor` and `prototype` keys when merging user objects, or build lookups with `Object.create(null)` or `Map`.
- Resolve file paths with `path.resolve(base, input)` and confirm the result starts with `base + path.sep`.
- Rate limit auth and costly endpoints (`express-rate-limit` or a proxy limit).
- Commit the lockfile and install in CI with `npm ci`, so the tested dependency tree is the one that ships.

## Avoid
- `eval`, `new Function` and `setTimeout` with a string argument. Use parsed data and plain functions.
- `JSON.parse` output used without a schema check. Parse, then validate.
- Secrets in frontend bundles or `localStorage`. Keep them on the server; use httpOnly cookies for sessions.
- Regexes with nested quantifiers such as `(a+)+` on user input. They allow ReDoS; simplify the pattern or cap input length.
- `cors({ origin: true, credentials: true })`. List exact allowed origins.
- Running `npm install` of new packages without checking the package name and maintainer. Typosquats are common.

## Check
- `npm audit --audit-level=high` (or `pnpm audit`) reports nothing at or above high.
- `npx eslint .` with `eslint-plugin-security` passes, and `grep -rnE '\beval\(|innerHTML\s*=' src/` returns no unsafe uses.
- `npx lockfile-lint --path package-lock.json --allowed-hosts npm --validate-https` passes.
