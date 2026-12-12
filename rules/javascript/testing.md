# JavaScript: testing
Load with rules/javascript.md when the task touches testing.

## Do
- Use Vitest (or Jest) for unit tests, or the built-in `node:test` runner with `node --test` for small Node libraries.
- Name tests by behavior: `it('rejects an expired token')`, grouped with `describe` per unit.
- Test async code by returning or awaiting the promise and use `await expect(fn()).rejects.toThrow(...)` for failures.
- Mock network at the HTTP layer with MSW (`setupServer` in Node), not by stubbing `fetch` in every test.
- Use fake timers (`vi.useFakeTimers()` or `jest.useFakeTimers()`) and `vi.setSystemTime(...)` for time-dependent logic.
- Reset mocks between tests: `restoreMocks: true` in config or `vi.restoreAllMocks()` in `afterEach`.
- Test HTTP servers with Supertest: `await request(app).get('/health').expect(200)`.
- Use `test.each` or `it.each` for input tables.
- Test DOM code with Testing Library queries by role and label (`getByRole('button', { name: 'Save' })`).
- Run end-to-end flows with Playwright against a built app, and keep them to the critical paths.
- Measure coverage with `vitest run --coverage` (v8 provider) and set thresholds in config for changed packages.
- Keep unit tests isolated from the filesystem and network, so the whole unit suite runs in seconds.

## Avoid
- Snapshot tests of large objects or whole components. Assert the specific values that matter.
- `setTimeout` waits in tests. Use fake timers or `await` the event or condition.
- Tests that pass because an assertion inside a callback never ran. Use `expect.assertions(n)` or `await` the promise.
- Mocking the module under test or deep internals. Mock only boundaries such as network, clock and randomness.
- Shared mutable fixtures across tests. Create fresh data in `beforeEach`.

## Check
- `npx vitest run` (or `npx jest --ci`) passes.
- `npx vitest run --coverage` meets the configured thresholds.
- `npx playwright test` passes for the critical end-to-end flows.
