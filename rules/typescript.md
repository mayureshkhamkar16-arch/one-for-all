# TypeScript rules

Extends `rules/common.md`.

## Version

- TypeScript 5.x. `strict: true`, `noUncheckedIndexedAccess: true`, `exactOptionalPropertyTypes: true`.
- Target ES2022 at the floor, ES2023 for new work.

## Tools

- `eslint` with `@typescript-eslint/recommended` and `eslint-plugin-unicorn` where it does not clash.
- `prettier` for formatting; one config at the repo root.
- `tsx` or `tsup` for scripts, `vite` for apps, `tsc --noEmit` on every PR.

## Typing

- Prefer `type` aliases over `interface` for data shapes. `interface` only for public API contracts where declaration merging matters.
- Narrow with discriminated unions, not with `as`. Never `as any`.
- `unknown` at API boundaries; parse into a typed shape with `zod`, `valibot`, or `arktype`.
- `satisfies` for literal types; prefer it over type annotations when it keeps the literal.
- `readonly` on anything that must not mutate. `ReadonlyArray`, `Readonly<T>`.

## Modules

- ESM only for new packages. CJS only for legacy consumers.
- `import type` for types to avoid runtime imports.
- No default exports in libraries; named exports only.
- Path aliases via tsconfig.paths; avoid long relative imports.

## Null, undefined, and promises

- `null` vs `undefined`: one convention across the codebase; pick `undefined` for "absent", `null` only for explicit "set to empty".
- No floating promises. Enable `no-floating-promises` in eslint.
- Always `await` or `.catch` every promise at the top level.

## Date and time

- `Temporal` or `date-fns` (functional), not `moment`.
- Store UTC in the DB. Format at the edge.
- Never compare Dates with `==`; use `.getTime()`.

## React specific (also see `rules/react.md`)

- No class components in new code.
- Hooks: one per concern, custom hook when it moves between components.
- `useEffect` is a last resort; think state, derived state, event handler first.

## Tests

- `vitest` for new code; `jest` only for legacy.
- `@testing-library/react` for component tests.
- `playwright` for end-to-end; one journey covered minimum.
