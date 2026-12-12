---
name: click-path-audit
description: Audits every clickable element and link in a web app so each one leads to a real outcome, with no dead buttons, 404s or silent failures.
category: quality
triggers: [click path audit, dead buttons, broken links, every button works, link checker, ui wiring check, nothing happens on click]
agents: [qa-perf-a11y-master, qa-jury, test-swarm]
---
# Click path audit

Every button, link, menu item and form control is inventoried and exercised, and each one produces a visible, correct outcome: navigation, state change, or a clear error.

## When to use
- After a large UI build, especially one generated quickly or by an agent.
- Before a launch or demo where a dead button would be embarrassing.
- After a routing, framework or navigation refactor.
- Users report "nothing happens when I click".

## Steps
1. Crawl links first. For a running site: `npx linkinator https://staging.example.com --recurse`. Fix every 4xx, 5xx and redirect loop.
2. Inventory interactive elements per page. In Playwright, collect `page.getByRole('button')`, `getByRole('link')`, `getByRole('menuitem')`, `getByRole('tab')` and inputs, then log accessible name and page URL to a sheet.
3. For each element, record the expected outcome: navigates to X, opens dialog Y, submits and shows Z, downloads a file.
4. Click each one, with DevTools open, and record the actual outcome. Flag:
   - Nothing visible happens.
   - Handler throws (console error) or a request fails.
   - `href="#"` or `javascript:void(0)` placeholders.
   - Disabled-looking controls that are clickable, or enabled controls that do nothing.
   - Links to wrong locale, staging URLs or localhost in production builds.
5. Search the codebase for placeholder handlers: empty `onClick={() => {}}`, `TODO` in handlers, `console.log` only handlers, and routes that render a stub page.
6. Check that every async action shows feedback: loading indicator, success message, or error message. Silent failure counts as a defect.
7. Check auth-gated paths both logged out (should redirect or prompt) and logged in.
8. Turn the inventory into an automated smoke test that visits each route and asserts no console errors and a non-error status.
9. Fix findings, then rerun the crawl and the smoke test.

## Checks (done when)
- Link crawler reports zero broken internal links.
- Every inventoried interactive element has an expected and actual outcome recorded, and they match.
- No placeholder handlers or `href="#"` remain in shipped code.
- Every async action shows loading and error feedback.
- An automated route smoke test runs in CI.

## Pitfalls
- Crawling only links. Buttons and JavaScript handlers are where dead paths hide; click them.
- Auditing only the happy path. Error responses must also produce visible feedback.
- Missing elements behind menus, tabs, hover states or mobile-only navigation. Audit at mobile width too.
- Checking in development mode only. Production builds can drop code or change routes.
- Clicking destructive actions against real data. Use a disposable account and environment.
