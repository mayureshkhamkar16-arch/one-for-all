# TypeScript: security
Load with rules/typescript.md when the task touches security.

## Do
- Remember types vanish at runtime: parse every external value with a schema (`zod` `safeParse`, `valibot`).
- Type parsed JSON as `unknown` (`const data: unknown = JSON.parse(raw)`) and narrow it through the schema.
- Keep `strict: true`; enable `noUncheckedIndexedAccess` so lookups on input maps are checked.
- Validate environment variables with a schema at startup and export a typed config object.
- Model auth state as a discriminated union so code cannot reach `user` without checking it exists.
- Brand sanitised values (`type SafeHtml = string & { readonly __brand: "SafeHtml" }`) and accept only the brand in sinks.
- Use query builders with bound values: Prisma `$queryRaw` tagged templates, Kysely, Drizzle `sql` templates.
- Use `Object.hasOwn(obj, key)` and `Map` for keyed input to avoid prototype pollution.
- Turn on `@typescript-eslint/no-floating-promises` so rejected auth or write calls are not ignored.
- Turn on `@typescript-eslint/no-unsafe-assignment`, `no-unsafe-member-access` and `no-unsafe-argument` to keep `any` from carrying tainted data.
- Commit the lockfile and install with `npm ci`.

## Avoid
- `as SomeType` on request bodies or API responses. Parse instead.
- `@ts-ignore` that hides a null or type error on input paths.
- `$queryRawUnsafe` or `sql.raw` with interpolated input.
- Putting secrets in files bundled for the browser.
- `eval` and `new Function`.

## Check
- `npx tsc --noEmit`
- `npx eslint .` with the `strict-type-checked` config from typescript-eslint.
- `npm audit --omit=dev --audit-level=high`
