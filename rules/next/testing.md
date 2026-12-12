# Next.js: testing
Load with rules/next.md when the task touches testing.

## Do
- Unit test utilities, hooks and Client Components with Vitest or Jest plus React Testing Library.
- Configure Jest with `next/jest` (`const createJestConfig = nextJest({ dir: './' })`) so SWC, aliases and CSS mocks match the app.
- Query by role and label (`getByRole('button', { name: /save/i })`) and drive interaction with `@testing-library/user-event`.
- Mock network with MSW so components and Route Handlers see realistic responses.
- Test Server Actions and data access functions as plain async functions, with the database or auth layer replaced by a test double.
- Test Route Handlers by calling the exported `GET` or `POST` with a `new Request(url, init)` and asserting on the `Response`.
- Cover async Server Components and full pages with Playwright end-to-end tests, since unit test tools do not fully support them.
- Run Playwright against a production build: `next build && next start`, using the `webServer` option in `playwright.config.ts`.
- Mock `next/navigation` (`useRouter`, `usePathname`, `useSearchParams`) in unit tests of components that use them.
- Test loading, error and not-found states (`loading.tsx`, `error.tsx`, `notFound()`) as well as the happy path.
- Add `@axe-core/playwright` checks on key pages.
- Run type checks in CI with `tsc --noEmit`, since `next build` errors are slow to find.

## Avoid
- Testing against `next dev` in CI. Dev mode behaves differently; test the production build.
- Snapshotting whole pages. Assert visible text, roles and navigation results.
- Calling real third-party APIs from tests. Use MSW or stub the client.
- Fixed waits like `page.waitForTimeout(2000)`. Use web-first assertions such as `await expect(locator).toBeVisible()`.

## Check
- `npx vitest run` (or `npx jest`) passes.
- `npx playwright test` passes against `next start`.
- `npx tsc --noEmit` and `next lint` (or `npx eslint .`) report no errors.
