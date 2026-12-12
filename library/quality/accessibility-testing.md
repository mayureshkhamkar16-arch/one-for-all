---
name: accessibility-testing
description: Tests web UI accessibility with automated axe checks in CI plus keyboard, screen reader and zoom checks against WCAG 2.2 AA success criteria.
category: quality
triggers: [accessibility testing, a11y, wcag, axe, screen reader test, keyboard navigation, color contrast, aria]
agents: [qa-perf-a11y-master, design-critic, test-swarm]
---
# Accessibility testing

Key pages and flows meet WCAG 2.2 AA as checked by automated scans on every PR and by a manual keyboard, screen reader and zoom pass, with violations tracked to fixed.

## When to use
- Building or changing user-facing UI, components or a design system.
- Preparing for a release, audit or procurement review that requires accessibility conformance.
- Users report they cannot use a flow with keyboard or assistive technology.
- Adding accessibility checks to CI for the first time.

## Steps
1. Add automated scans to e2e tests with axe-core. Playwright example:
   ```ts
   import AxeBuilder from '@axe-core/playwright';
   const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
   expect(results.violations).toEqual([]);
   ```
   For components, use axe in unit tests (for example jest-axe or vitest-axe) or Storybook's accessibility addon.
2. Scan each key page in each important state: logged out, logged in, form errors shown, dialog open, menu open.
3. Quick page checks during development: `npx pa11y <url>` or `npx lighthouse <url> --only-categories=accessibility`.
4. Automated tools catch only part of the issues. Do a manual pass on each key flow:
   - Keyboard: Tab and Shift+Tab reach every control in logical order, focus is always visible, no traps, Escape closes dialogs, focus returns to the trigger.
   - Screen reader: NVDA (Windows), VoiceOver (macOS, iOS), TalkBack (Android). Check headings, landmarks, labels, button names, error announcements and live regions.
   - Zoom and reflow: 200 percent zoom and a 320 pixel wide viewport without horizontal scroll or lost content.
   - Motion: respect `prefers-reduced-motion`.
   - Target size: interactive targets at least 24 by 24 CSS pixels (WCAG 2.2).
5. Check contrast: 4.5:1 for normal text, 3:1 for large text and UI components and focus indicators.
6. Prefer native HTML elements (`button`, `a`, `label`, `select`) over ARIA on divs. Use ARIA only to fill gaps, and test it.
7. Record each issue with the WCAG criterion, element, steps, and impact. Fix blockers (cannot complete a flow) first.
8. Fail CI on new axe violations; track existing ones in a baseline list with owners and remove entries as fixed.

## Checks (done when)
- Automated axe scans run in CI on key pages and states with zero new violations.
- A keyboard-only walk completes every key flow with visible focus.
- A screen reader pass on key flows announces names, roles, states and errors correctly.
- Content works at 200 percent zoom and 320 pixel width.
- Each remaining known issue has a WCAG reference, owner and due date.

## Pitfalls
- Treating a clean automated scan as compliance. Manual testing is required for many criteria.
- Adding ARIA roles to fix symptoms, which often makes things worse. Use semantic HTML first.
- Removing focus outlines for looks without a visible replacement.
- Testing only the default state. Errors, dialogs and dynamic content are where most issues hide.
- Legal compliance depends on jurisdiction and contracts; escalate to a qualified accessibility specialist or legal professional when a formal conformance claim is needed.
