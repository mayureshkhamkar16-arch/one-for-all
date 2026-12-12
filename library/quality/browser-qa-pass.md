---
name: browser-qa-pass
description: Runs a structured manual QA pass in real browsers covering flows, viewports, console, network, keyboard and states before a web change ships.
category: quality
triggers: [qa pass, manual qa, browser check, test in browser, smoke test ui, cross browser, responsive check, qa before release]
agents: [qa-perf-a11y-master, qa-jury]
---
# Browser QA pass

A repeatable 20 to 40 minute pass that catches what automated tests miss: broken layouts, console errors, dead states and keyboard traps, recorded as reproducible issues.

## When to use
- Before merging a user-facing change or cutting a release.
- After a dependency, CSS framework or build tool upgrade that touches the frontend.
- When automated tests are green but users report "it looks broken".
- Reviewing a preview deployment for a pull request.

## Steps
1. Scope: list the pages and flows the change touches plus one neighbor flow that shares components. Write them as a checklist.
2. Browsers: latest Chrome, Firefox and Safari (or WebKit via Playwright if no Mac), plus one real phone if possible.
3. Viewports: test at 360, 768, 1280 and 1920 pixels wide. Look for overflow, clipped text, overlapping elements, horizontal scroll.
4. Open DevTools before starting. Keep Console and Network visible. Any red console error or failed request (4xx, 5xx, CORS, mixed content) is a finding.
5. Walk each flow end to end with realistic data: long names, non-Latin characters, zero and large quantities, pasted text with spaces.
6. Exercise every state: loading, empty, error, partial data, success, permission denied, session expired. Use Network throttling ("Slow 4G") and offline mode to force them.
7. Keyboard only: Tab through the page. Focus must be visible, order logical, no traps, Enter and Space activate controls, Escape closes dialogs.
8. Zoom to 200 percent and check content still reflows and stays usable.
9. Check forms: required markers, inline errors tied to fields, double submit prevented, browser back after submit does not resend.
10. Refresh mid-flow and use back and forward buttons. State should survive or reset cleanly, never break.
11. Record each issue with: URL, browser and viewport, steps, expected, actual, screenshot or short recording, console output.
12. Rank issues: blocker (flow cannot complete), major (wrong result or data), minor (visual), and file them.

## Checks (done when)
- Every scoped flow completed in all target browsers and the four viewports.
- Console shows zero errors and the Network panel zero unexpected failed requests on scoped pages.
- Keyboard-only walk finishes every flow with visible focus throughout.
- Loading, empty and error states were each seen at least once.
- All findings are filed with reproduction steps and a severity; blockers are fixed and rechecked.

## Pitfalls
- Testing only on a fast desktop with a warm cache. Use throttling and a private window to see first-visit behavior.
- Using your admin account for everything hides permission bugs. Test as a normal and a new user.
- Vague reports ("checkout weird") waste time. Always include exact steps and environment.
- Ignoring console warnings that later become errors, such as hydration mismatches. Note them as minor findings.
- Repeating the same ad hoc pass each time. Turn recurring checks into automated e2e tests.
