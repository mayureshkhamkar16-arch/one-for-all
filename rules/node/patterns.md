# Node.js: patterns
Load with rules/node.md when the task touches patterns.

## Do
- Layer the service: routes map HTTP, services hold logic, repositories own SQL. Handlers stay thin.
- Load config once at startup, validate it with a schema, and exit non-zero when it is wrong.
- Build the app with a factory that takes its dependencies: `createApp({ db, logger, clock })`.
- Throw typed errors with a cause: `new AppError("db failed", { cause: err })`; map them in one error middleware.
- Put a timeout on every outbound call: `fetch(url, { signal: AbortSignal.timeout(5000) })`.
- Carry request context with `AsyncLocalStorage`; log JSON with `pino` and a request id.
- Use `stream/promises` `pipeline()` for streams so errors and cleanup propagate.
- Handle `SIGTERM`: stop accepting, `server.close()`, drain the pool, then exit.
- Expose `/healthz` (process up) and `/readyz` (dependencies reachable) separately.
- Declare `"type": "module"`, an `"exports"` map and `"engines"` in `package.json`.
- Parse CLI flags with `util.parseArgs` instead of a dependency.
- Accept an idempotency key on POST routes that create resources.

## Avoid
- Mixing callbacks and promises. Use `fs/promises` and `util.promisify`.
- `process.exit()` inside library code. Throw and let the entry point decide.
- Connecting to the database at import time. Connect in the factory.
- Catching an error and replying 200. Return the right status with problem+json.
- Business logic inside middleware chains.

## Check
- `npx madge --circular src` finds import cycles.
- `npx eslint .` and `npx tsc --noEmit` when typed.
- `kill -TERM <pid>` on a running server exits cleanly within the grace period.
