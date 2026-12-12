---
name: accessibility-audit
description: Audits a web app against WCAG 2.2 AA with automated scans, keyboard and screen reader passes, and a prioritized fix list with owners.
category: frontend
triggers: [accessibility audit, wcag, a11y check, screen reader test, axe, keyboard navigation, color contrast, vpat, accessibility testing, a11y, aria]
agents: [qa-perf-a11y-master, design-critic, test-swarm]
---
# Accessibility Audit (WCAG 2.2 AA)

You produce a list of WCAG 2.2 AA failures per page with severity, reproduction steps and fixes, plus automated checks in CI to prevent regressions.

## When to use
- Before a launch, a redesign, or a procurement or legal review.
- Users report they cannot complete tasks with a keyboard or assistive tech.
- No accessibility testing exists in the pipeline.
- Preparing a conformance report.

## Steps
1. Pick scope: the top user journeys (sign up, search, checkout, settings) and one page per template. List them with URLs.
2. Run automated scans on each page: axe DevTools or `@axe-core/cli`, Lighthouse accessibility, and the browser accessibility tree inspector. Automated tools catch roughly a third of issues, so continue manually.
3. Keyboard pass on every journey with the mouse unplugged:
   - Tab order follows visual order, focus is always visible (WCAG 2.4.7, 2.4.11).
   - All actions work with Enter, Space, Escape and arrow keys as expected.
   - No keyboard traps; modals trap focus and return it on close.
4. Screen reader pass: NVDA or JAWS with a Windows browser, VoiceOver with Safari on macOS and iOS, TalkBack with Chrome on Android. Check names, roles, states, headings, landmarks and live updates.
5. Visual checks: text contrast 4.5:1 (3:1 for large), non-text contrast 3:1, reflow at 320 CSS px width with no horizontal scroll, zoom to 200 percent, text spacing override.
6. Content checks: page titles, `lang` attribute, heading hierarchy, alt text quality, link purpose, error identification and suggestions, captions for video.
7. WCAG 2.2 additions: target size minimum 24 by 24 CSS px (2.5.8), focus not obscured by sticky headers (2.4.11), dragging alternatives (2.5.7), accessible authentication without cognitive tests (3.3.8), no redundant entry (3.3.7).
8. Log each finding: page, element, WCAG criterion, severity (blocker, serious, moderate), steps, and fix.
9. Add automated gates: axe in component tests and Playwright e2e (`@axe-core/playwright`), failing on serious and critical.
10. Re-test fixes with the same assistive tech that found them.
11. Playwright gate example (also use jest-axe, vitest-axe or the Storybook accessibility addon for components):
   ```ts
   import AxeBuilder from '@axe-core/playwright';
   const results = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
   expect(results.violations).toEqual([]);
   ```
   Scan each key page in each state that matters: logged out, logged in, form errors shown, dialog open, menu open.
12. Respect `prefers-reduced-motion`, and prefer native HTML (`button`, `a`, `label`, `select`) over ARIA on divs; use ARIA only to fill gaps, and test it.
13. Existing violations go in a baseline list with owners; CI fails only on new ones, and entries are removed as they are fixed.

## Checks (done when)
- Every journey completes using keyboard only and with at least two screen reader and browser pairs.
- Findings list maps each issue to a WCAG 2.2 criterion and severity.
- All blockers and serious issues have owners and dates.
- Automated axe checks run in CI on key pages.
- Re-test confirms fixes with assistive tech, not only automated tools.
- CI fails on new violations, and the baseline list only shrinks.

## Pitfalls
- Treating a clean Lighthouse score as conformance; manual testing finds most real barriers.
- Adding ARIA to fix native element misuse; use a real `<button>` or `<a>` first.
- Testing only on desktop; mobile screen readers and zoom reveal different failures.
- Auditing once and never again; regressions return within weeks without CI gates.
- Making legal conformance claims without expert review; escalate to an accessibility specialist or counsel for formal statements.
- Testing only the default state: errors, dialogs and dynamic content are where most issues hide.
