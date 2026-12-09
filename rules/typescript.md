# Rules: TypeScript (5.x, strict)

Load when the task touches TypeScript. Apply on top of the field skill, never instead of it.

- `"strict": true` (with `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`). Treat `any` as a bug; use `unknown` at boundaries and narrow.
- Model the domain with discriminated unions; make illegal states unrepresentable. Prefer `type` for unions, `interface` for object contracts you extend.
- Parse external input (API, env, JSON) with a schema (zod/valibot) into typed values; never cast with `as` to silence.
- No non-null `!` except right after a checked guard. No `@ts-ignore`; use `@ts-expect-error` with a reason.
- Return types explicit on exported functions. `readonly` for data you do not mutate.
- `satisfies` to check a literal against a type without widening it.
