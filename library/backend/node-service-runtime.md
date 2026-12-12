---
name: node-service-runtime
description: Run production Node.js and Bun HTTP services safely with correct runtime config, async error handling, graceful shutdown and observability; use for JS backends.
category: backend
triggers: [node.js, bun, node server, express, fastify, hono, graceful shutdown node, node production]
agents: [backend-data-master, speed-engineer, observability-watchdog]
---
# Node.js and Bun service runtime

A JavaScript or TypeScript HTTP service that starts fast, validates input, never crashes on unhandled promises, shuts down cleanly and runs the same on Node.js or Bun where intended.

## When to use
- Building or hardening an HTTP API on Node.js (Express, Fastify, Hono) or Bun.
- Debugging memory growth, event loop stalls or crashes in production.
- Deciding whether to run a service on Node.js or Bun.

## Steps
1. Pin the runtime: Node.js active LTS (`"engines": {"node": ">=22"}` plus `.nvmrc`) or a specific Bun version in CI and the container image. Commit the lock file (`package-lock.json`, `pnpm-lock.yaml` or `bun.lock`).
2. Prefer a framework with schema validation built in (Fastify with JSON schema, or Hono or Express with a schema library such as Zod); validate every body, query and param at the edge.
3. Handle async errors: use a framework that catches rejected handler promises (Fastify, Hono, Express 5). Add process hooks that log and exit, letting the orchestrator restart:
```js
process.on('unhandledRejection', (err) => { logger.fatal({ err }, 'unhandled rejection'); process.exit(1); });
```
4. Graceful shutdown on `SIGTERM`: stop accepting connections (`server.close()` or `fastify.close()`), finish in-flight requests, close DB pools, then exit; force exit after a deadline (for example 25 seconds).
5. Never block the event loop: no sync file or crypto calls (`readFileSync`, `pbkdf2Sync`) in request paths; move CPU work to `worker_threads` or a job queue. Monitor event loop delay with `perf_hooks.monitorEventLoopDelay`.
6. Set server timeouts: `server.requestTimeout`, `server.headersTimeout` and `server.keepAliveTimeout` (keep-alive slightly above the load balancer idle timeout).
7. Outbound HTTP with `fetch` and `AbortSignal.timeout(5000)`; reuse connection pools; retry only idempotent calls with backoff.
8. Config from env validated at startup; secrets never logged. Use `node --env-file=.env` (Node 20.6+) or Bun's automatic `.env` loading only in development.
9. Structured JSON logs (pino) with request ids; metrics and traces via OpenTelemetry.
10. Bun specifics: `Bun.serve({ fetch })` or a framework adapter; check Node API compatibility for native addons and test the full suite under Bun before switching; run tests with `bun test` or keep the existing runner.
11. Containers: `NODE_ENV=production`, install with `npm ci --omit=dev` (or `bun install --production`), run as a non-root user, and start the runtime directly (`node dist/server.js`) so signals reach the process, not via `npm start`.
12. Set a memory limit aware heap (`--max-old-space-size` below the container limit) and capture heap snapshots when memory grows.

## Checks (done when)
- Invalid input returns 400 from schema validation on every route.
- SIGTERM drains traffic and the process exits within the deadline.
- Event loop delay p99 stays low under load tests.
- Every outbound call has a timeout.
- `npm audit` (or the equivalent) reports no unaccepted high or critical issues.

## Pitfalls
- Starting with `npm start` as PID 1, so SIGTERM never reaches Node and pods are killed hard.
- Express 4 async handlers without error forwarding, leaving requests hanging on rejection.
- Assuming Bun supports every Node API and native addon; verify before migrating.
- Unbounded in-memory caches or arrays causing memory growth; use an LRU with limits.
- Logging full request bodies with credentials or personal data.
