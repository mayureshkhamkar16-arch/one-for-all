# JavaScript: patterns
Load with rules/javascript.md when the task touches patterns.

## Do
- Use ES modules (`import`/`export`) and set `"type": "module"` in `package.json` for new Node packages.
- Use `const` by default, `let` when reassigning, never `var`.
- Use `async`/`await` with `try`/`catch` at the boundary that can handle the error.
- Run independent async work in parallel with `Promise.all`, or `Promise.allSettled` when partial failure is fine.
- Pass `AbortSignal` to cancellable work: `fetch(url, { signal: AbortSignal.timeout(5000) })`.
- Throw `Error` subclasses with a `cause`: `throw new DbError('load user failed', { cause: err })`.
- Use optional chaining `?.` and nullish coalescing `??` instead of `||` when `0` or `''` are valid values.
- Prefer pure functions and return new objects (`{ ...obj, key }`, `arr.toSorted()`) over mutating inputs.
- Use `Map` and `Set` for keyed collections and membership checks.
- Add JSDoc types (`/** @param {string} id */`) on exported functions, and check them with `// @ts-check` or `tsc --checkJs`.
- Keep modules small with one responsibility, and inject dependencies (clients, clock) through function parameters.
- Read config once at startup, validate it, and pass it down instead of reading `process.env` everywhere.
- Handle process signals in servers: on `SIGTERM`, stop accepting connections and close resources.

## Avoid
- Floating promises with no `await` or `.catch`. Unhandled rejections crash Node by default; await them or handle them.
- Mixing callbacks and promises in one API. Use `node:util` `promisify` or the `node:fs/promises` APIs.
- `==` comparisons. Use `===`.
- Extending built-in prototypes. Write a helper function.
- Default exports in shared libraries. Named exports keep names consistent and help tree shaking.

## Check
- `npx eslint .` passes with `no-floating-promises` (typed linting) or `promise/catch-or-return` enabled.
- `npx tsc --noEmit --checkJs --allowJs` reports no type errors on JSDoc-typed files.
- `npx prettier --check .` exits 0.
