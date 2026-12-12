---
name: typescript-patterns
description: Applies strict TypeScript patterns for frontend code, including discriminated unions, runtime validation at boundaries and safe generics.
category: frontend
triggers: [typescript, strict mode, type error, discriminated union, generics, zod types, tsconfig, any type]
agents: [language-reviewer, code-review-jury, build-error-resolver]
---
# TypeScript Patterns for Frontend

You get a strict compiler setup and types that make invalid states unrepresentable, with runtime validation where untrusted data enters.

## When to use
- Starting a project or tightening a loose `tsconfig`.
- Bugs from `undefined`, wrong shapes from APIs, or unchecked casts.
- Many `any`, `as`, or non-null `!` assertions in a codebase.
- Designing component props or shared utility types.

## Steps
1. Turn on strictness in `tsconfig.json`: `"strict": true`, `"noUncheckedIndexedAccess": true`, `"exactOptionalPropertyTypes": true` (when the codebase can absorb it), `"noImplicitOverride": true`, and `"verbatimModuleSyntax": true` for bundler setups.
2. Run `tsc --noEmit` in CI as a separate step; bundlers like Vite and esbuild strip types without checking.
3. Model state as discriminated unions, not bags of optional fields:
   ```ts
   type Load<T> =
     | { status: "idle" }
     | { status: "loading" }
     | { status: "error"; error: string }
     | { status: "ok"; data: T };
   ```
   Handle every case with a `switch` and an exhaustive check `const _never: never = state;`.
4. Validate untrusted data (API responses, URL params, storage, postMessage) with a schema library (Zod, Valibot, ArkType) and infer the type from the schema.
5. Prefer `unknown` over `any` for unknown input, and narrow with type guards or schema parsing.
6. Use `satisfies` to check object literals against a type without widening: `const routes = {...} satisfies Record<string, Route>`.
7. Write generics with constraints and let inference work: `function byId<T extends { id: string }>(xs: T[])`.
8. Use `as const` for literal tuples and config objects, and derive unions from them (`typeof ROLES[number]`).
9. Brand primitive ids that must not mix: `type UserId = string & { readonly __brand: "UserId" }`.
10. Generate API types from OpenAPI or GraphQL schemas instead of writing them by hand.
11. Add lint rules from `typescript-eslint` (`no-explicit-any`, `no-floating-promises`, `no-unnecessary-type-assertion`) with type-aware linting.

## Checks (done when)
- `tsc --noEmit` passes in CI with strict flags on.
- Count of `any`, `as` casts and `!` assertions is tracked and does not increase.
- Every external data entry point parses with a schema before use.
- State machines use unions with exhaustive switches.
- API types are generated, not hand copied.

## Pitfalls
- `as SomeType` on fetch results is a lie to the compiler; parse instead.
- Turning on `noUncheckedIndexedAccess` late causes many errors; fix module by module with a tracked list rather than disabling it.
- Overly clever conditional types slow the compiler and confuse readers; keep public types simple.
- Enums emit runtime code and do not work with type-stripping tools that reject them; prefer union literals or `as const` objects.
- `// @ts-ignore` hides future errors too; use `// @ts-expect-error` with a reason.
