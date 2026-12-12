# Node.js: security
Load with rules/node.md when the task touches security.

## Do
- Validate every body, query and param with a schema (`zod`, `ajv`) at the route; reject unknown keys.
- Cap body size: `express.json({ limit: "100kb" })`.
- Set headers with `helmet()` and a real Content-Security-Policy; call `app.disable("x-powered-by")`.
- Rate-limit auth and expensive routes (`express-rate-limit` or the proxy).
- Run commands with `execFile` or `spawn` and an argv array; keep `shell: false`.
- Resolve paths and check containment: `const p = path.resolve(root, input); if (!p.startsWith(root + path.sep)) throw ...`.
- Use `crypto.randomBytes(32)` or `crypto.randomUUID()` for tokens and `crypto.timingSafeEqual` to compare them.
- Hash passwords with `argon2` or `bcrypt`, or `crypto.scrypt` with a per-user salt.
- Verify JWTs with an explicit algorithm list: `jwt.verify(token, key, { algorithms: ["RS256"] })`.
- Set cookies with `httpOnly: true, secure: true, sameSite: "lax"`.
- Block prototype pollution: use `Map` or `Object.create(null)` for keyed data and reject `__proto__` and `constructor` keys.
- Install with `npm ci` from a committed lockfile; use `--ignore-scripts` for untrusted packages.
- On Node 22.13 plus (stable), consider the permission model: `node --permission --allow-fs-read=/app app.js`.

## Avoid
- `eval`, `new Function`, or `node:vm` as a sandbox. `vm` is not a security boundary.
- `Math.random()` for tokens or IDs.
- `res.redirect(req.query.next)`. Allowlist redirect targets.
- Logging `req.headers.authorization` or cookies. Redact in the logger config.
- Regexes with nested quantifiers on user input (ReDoS). Bound input length first.

## Check
- `npm audit --omit=dev --audit-level=high`
- `npx lockfile-lint --path package-lock.json --allowed-hosts npm --validate-https`
- `npx eslint .` with `eslint-plugin-security` enabled.
