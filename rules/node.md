# Rules: Node.js (server, 20+)

Load when the task touches Node.js. Apply on top of the field skill, never instead of it.

- ESM modules; `node:` prefix for builtins. Never block the event loop with sync I/O or heavy CPU; offload to workers.
- Validate every request body/query/param at the boundary; never trust `req`. Rate-limit and set security headers (helmet/CSP).
- Secrets from env; never log them. Graceful shutdown on SIGTERM; close the server and DB pool.
- Async: always `await` or `.catch`; add a global `unhandledRejection` handler. Stream large responses.
- Use a connection pool; parameterise SQL; set query timeouts. Return RFC 9457 problem+json errors.
