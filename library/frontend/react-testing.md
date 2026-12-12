---
name: react-testing
description: Writes behavior-focused React tests with Testing Library, user-event and mocked network so tests catch regressions without breaking on refactors.
category: frontend
triggers: [react testing library, test component, vitest react, jest react, user event, msw mock, flaky react test]
agents: [tdd-loop, test-swarm, qa-jury]
---
# Testing React Components

You get fast, readable tests that drive components the way a user does and assert on visible output, with the network mocked at the HTTP layer.

## When to use
- Adding a component or hook that carries business logic.
- Fixing a UI bug: write the failing test first.
- Existing tests break whenever markup or internal state changes.
- Setting up a test stack for a new Vite or Next.js project.

## Steps
1. Install the stack: a runner (Vitest or Jest), `@testing-library/react`, `@testing-library/user-event`, `@testing-library/jest-dom`, and a DOM environment (`jsdom` or `happy-dom`). For Vitest set `test.environment: "jsdom"` and a `setupFiles` entry that imports `@testing-library/jest-dom/vitest`.
2. Query by what users perceive, in this order: `getByRole` with `name`, `getByLabelText`, `getByText`. Use `data-testid` only when no accessible handle exists.
3. Drive interactions with `user-event`, set up once per test:
   ```tsx
   const user = userEvent.setup();
   render(<LoginForm />);
   await user.type(screen.getByLabelText(/email/i), "a@example.com");
   await user.click(screen.getByRole("button", { name: /sign in/i }));
   expect(await screen.findByText(/welcome/i)).toBeInTheDocument();
   ```
4. Mock the network with MSW (`setupServer` from `msw/node`) in the test setup, and call `server.resetHandlers()` after each test. Override per test with `server.use(...)` for error cases.
5. Wrap providers once in a custom `renderWithProviders` helper (router, query client, theme, i18n). Create a fresh query client per test with retries off.
6. Test hooks through a tiny component or `renderHook` from `@testing-library/react`.
7. Cover states, not lines: loading, empty, error, success, and permission denied for each data view.
8. Use fake timers (`vi.useFakeTimers()` or `jest.useFakeTimers()`) only for debounce and timeout logic, and pass `advanceTimers` to `userEvent.setup` when you do.
9. Add a quick a11y assertion with `jest-axe` or `vitest-axe` on key components.
10. Run in CI with coverage on, and fail on unhandled console errors by spying on `console.error` in setup.

## Checks (done when)
- Tests use role or label queries; `data-testid` count is low and justified.
- Every async assertion uses `findBy*` or `waitFor`, with no arbitrary `sleep`.
- Network is mocked with MSW and unhandled requests fail the test (`onUnhandledRequest: "error"`).
- Each data component has tests for loading, error and success.
- Suite passes 10 consecutive runs locally with no flakes.

## Pitfalls
- Asserting on implementation details (state values, class names, child component props) makes tests break on refactors; assert on screen output.
- Forgetting `await` on `user-event` calls causes act warnings and flaky passes.
- Sharing one query client across tests leaks cached data between tests.
- Snapshot tests of whole pages hide real changes in noise; snapshot small stable output only, or skip them.
- Mocking `fetch` per module couples tests to the HTTP client; mock at the network layer instead.
