# TypeScript: patterns
Load with rules/typescript.md when the task touches patterns.

## Do
- Model variants as discriminated unions and switch on the tag with an `assertNever(x: never)` default.
- Use `satisfies` to check an object against a type while keeping literal inference.
- Brand IDs (`type UserId = string & { readonly __brand: "UserId" }`) so they cannot be swapped.
- Prefer `readonly` properties and `ReadonlyArray<T>`; use `as const` for literal tables.
- Return a `Result` union for expected failures; throw only for bugs.
- Derive types from schemas (`z.infer<typeof User>`) instead of writing them twice.
- Use `unknown` for values of unknown shape and narrow them.
- Use `import type` and enable `verbatimModuleSyntax`.
- Constrain generics (`<T extends { id: string }>`) and avoid more than two type parameters per function.
- Use `type` for unions and mapped types; `interface` for object shapes meant to be extended.
- Use `as const` objects or literal unions instead of `enum`; enable `erasableSyntaxOnly` (TS 5.8 plus) where code runs through type stripping.

## Avoid
- `namespace` in modules. Use ES modules.
- Making every property optional. Model the states explicitly.
- Overloads where a union parameter works.
- Deep conditional types nobody can read. Write simpler explicit types.
- Large barrel files re-exporting a whole package.

## Check
- `npx tsc --noEmit`
- `npx eslint .`
- `npx knip` reports unused exports, files and dependencies.
