---
name: e2e-testing-playwright
description: Builds stable end-to-end browser tests with Playwright using role locators, auto-waiting, isolated data and traces for fast failure diagnosis in CI.
category: quality
triggers: [playwright, e2e tests, end to end, browser tests, ui automation, playwright config, user journey test, flaky e2e]
agents: [qa-perf-a11y-master, test-swarm, ci-pipeline]
---
# End-to-end testing with Playwright

A small set of critical user journeys run in real browsers on every pull request, fail for real reasons only, and leave a trace that shows exactly what went wrong.

## When to use
- Covering money paths: signup, login, checkout, payment, key form submissions.
- Guarding integrations between frontend, API and auth that unit tests cannot see.
- Replacing a brittle Selenium or Cypress suite, or a pile of manual smoke checks.
- A release keeps breaking flows that every unit test said were fine.

## Steps
1. Install and scaffold: `npm init playwright@latest`, then `npx playwright install --with-deps` in CI.
2. Configure `playwright.config.ts` with the essentials:
   ```ts
   export default defineConfig({
     testDir: './e2e',
     retries: process.env.CI ? 2 : 0,
     forbidOnly: !!process.env.CI,
     use: { baseURL: process.env.BASE_URL ?? 'http://localhost:3000', trace: 'on-first-retry', screenshot: 'only-on-failure' },
     webServer: { command: 'npm run start', url: 'http://localhost:3000', reuseExistingServer: !process.env.CI },
     projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'] } }, { name: 'mobile', use: { ...devices['Pixel 7'] } }],
   });
   ```
3. Pick 5 to 15 journeys by business risk. One test per journey, not per page.
4. Use user-facing locators: `page.getByRole('button', { name: 'Place order' })`, `getByLabel('Email')`, `getByText`. Fall back to `getByTestId` only when no accessible name exists.
5. Use web-first assertions that auto-wait: `await expect(page.getByRole('alert')).toHaveText(/saved/i)`. Never `waitForTimeout`.
6. Log in once with a setup project and `storageState`, then reuse the saved state so tests do not repeat the login UI.
7. Create test data through the API or a seed script per test, with unique values (timestamp or random suffix), so tests can run in parallel.
8. Mock only third parties you do not own (payment sandbox down, maps) with `page.route`; keep your own API real.
9. Debug locally with `npx playwright test --ui` or `--debug`; open failures with `npx playwright show-trace <trace.zip>`.
10. In CI, upload `playwright-report/` and `test-results/` as artifacts on failure. Shard large suites with `--shard=1/4`.
11. Before merging a new test, run it repeatedly: `npx playwright test e2e/checkout.spec.ts --repeat-each=20 --retries=0`.

## Checks (done when)
- Each critical journey has one test that passes 20 of 20 runs with retries disabled.
- No `waitForTimeout`, no CSS or XPath selectors tied to layout, no `.only` (enforced by `forbidOnly`).
- Tests pass in parallel with `--workers` above 1 and in random order.
- A failing CI run produces a trace and screenshot that explain the failure without rerunning.
- Full suite time fits the PR budget, typically under 10 minutes with sharding.

## Pitfalls
- Shared accounts and fixed data cause cross-test collisions. Create data per test and clean up or use disposable tenants.
- Retries hide flakiness. Track tests that only pass on retry and fix them; retries are a safety net, not a fix.
- Testing every edge case through the UI makes the suite slow. Push edge cases down to unit or API tests.
- Asserting on animation timing or toast disappearance races the UI. Assert on the final state.
- Running against a shared staging environment that other people deploy to mid-run. Prefer an ephemeral environment or local `webServer`.
