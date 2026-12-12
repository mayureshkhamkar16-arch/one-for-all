# TypeScript: performance
Load with rules/typescript.md when the task touches performance.

## Do
- Turn on `incremental: true` and split large repos with project references built by `tsc -b`.
- Set `skipLibCheck: true` to skip checking `.d.ts` files from dependencies.
- Set `isolatedModules: true` so esbuild, swc or the bundler transpile files independently.
- Type-check in a separate CI step (`tsc --noEmit`) in parallel with the bundle.
- Find slow types with `tsc --extendedDiagnostics` and `tsc --generateTrace <dir>`.
- Annotate return types of exported functions so the checker does not re-infer them across files.
- Use `import type` so type-only imports disappear from the runtime graph.
- Set `"sideEffects": false` in `package.json` when true, so bundlers tree-shake.
- Target a modern `target` (ES2022 or later) to avoid downlevel helpers.
- At runtime, use `Map` and `Set` for dynamic keys and keep object shapes stable.
- Compile for production; run `tsx` or `ts-node` only in development.

## Avoid
- Unions of thousands of members and deeply recursive conditional types.
- Barrel files that pull a whole module graph into every import.
- `const enum` with `isolatedModules`.
- Huge intersection types built from many mapped types.
- Type checking inside the dev server hot path.

## Check
- `npx tsc --noEmit --extendedDiagnostics`
- `npx tsc --noEmit --generateTrace trace` then `npx @typescript/analyze-trace trace`
- `npx tsc -b --verbose` shows which projects rebuild.
