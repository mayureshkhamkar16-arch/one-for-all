# Node.js: testing
Load with rules/node.md when the task touches testing.

## Do
- Use the built-in runner (`node --test`, `node:test`, `node:assert/strict`) on new code; keep Vitest or Jest where already set up.
- Test HTTP handlers with `supertest(app)` against the app object, without binding a port.
- Assert async failures with `await assert.rejects(fn, /message/)`.
- Fake time with `mock.timers.enable({ apis: ["setTimeout", "Date"] })` in `node:test` or `vi.useFakeTimers()` in Vitest.
- Block real outbound HTTP: undici `MockAgent` with `agent.disableNetConnect()` and `setGlobalDispatcher(agent)`, or `nock`.
- Run database tests against the real engine via `testcontainers`; give each test its own rows or a transaction.
- Build the app through a factory (`createApp({ db, logger })`) so tests pass fakes.
- Cover error paths: invalid input returns 400, missing auth returns 401, dependency failure returns 503.
- Test graceful shutdown: send `SIGTERM` and assert the server closes and the pool drains.
- Measure coverage with `c8` and fail the build under the agreed threshold.

## Avoid
- `setTimeout` sleeps to wait for async work. Await the promise or fake the timer.
- Calling real third-party APIs from tests.
- Shared database state across test files. Reset or isolate per test.
- Snapshotting whole responses that contain timestamps or IDs.
- Forgetting `await` on an async assertion: the test passes before it runs.

## Check
- `node --test`
- `npx c8 --check-coverage --lines 80 node --test`
- `npx vitest run --coverage` where Vitest is the runner.
