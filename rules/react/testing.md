# React: testing
Load with rules/react.md when the task touches testing.

## Do
- Use React Testing Library with `user-event`: `const user = userEvent.setup(); await user.click(button)`.
- Query by role and name first: `screen.getByRole("button", { name: /save/i })`, then label, then text.
- Use `findBy*` for content that appears after async work; keep `waitFor` for assertions only.
- Add `@testing-library/jest-dom` matchers (`toBeInTheDocument`, `toHaveAccessibleName`, `toBeDisabled`).
- Mock the network with MSW 2: `setupServer(http.get("/api/user", () => HttpResponse.json(user)))`.
- Run unit tests in Vitest with `environment: "jsdom"` or `"happy-dom"`.
- Test hooks with `renderHook` from `@testing-library/react`.
- Wrap providers (router, query client, theme) in a shared custom `render`.
- Run `jest-axe` or `vitest-axe` on key components: `expect(await axe(container)).toHaveNoViolations()`.
- With fake timers, pass them to user-event: `userEvent.setup({ advanceTimers: vi.advanceTimersByTime })`.
- Cover full user flows in Playwright, not in unit tests.

## Avoid
- Asserting on component state or instance methods. Assert what the user sees.
- `container.querySelector`. Use accessible queries.
- `getByTestId` as the first choice. Use it only when no role, label or text exists.
- Large snapshots. Assert specific text and attributes.
- Ignoring `act(...)` warnings. They mean an update escaped the test.

## Check
- `npx vitest run --coverage`
- `npx eslint src` with `eslint-plugin-testing-library` and `eslint-plugin-jest-dom`.
- `npx playwright test`
