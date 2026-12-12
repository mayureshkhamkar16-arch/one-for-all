# Web: testing
Load with rules/web.md when the task touches testing.

## Do
- Run end-to-end tests in Playwright across `chromium`, `firefox` and `webkit` projects.
- Locate elements by role and name: `page.getByRole('button', { name: 'Submit' })`.
- Scan pages with `@axe-core/playwright`: `new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag22aa']).analyze()`.
- Walk every flow with the keyboard: tab order, visible focus, Escape closes dialogs, focus returns to the trigger.
- Smoke test with a screen reader (VoiceOver or NVDA) before release.
- Test widths of 320, 768 and 1280 CSS pixels and zoom at 200 percent.
- Test with JavaScript disabled (`javaScriptEnabled: false` in the Playwright context) for progressively enhanced pages.
- Emulate reduced motion with `page.emulateMedia({ reducedMotion: 'reduce' })`.
- Compare screenshots with `expect(page).toHaveScreenshot()` and mask dynamic regions.
- Validate markup with `html-validate` or the Nu HTML Checker (`vnu`).
- Check links with `lychee`.
- Run Lighthouse CI with budgets on key pages.

## Avoid
- Testing in one browser only.
- CSS selectors tied to layout in e2e tests.
- Treating automated accessibility scans as complete; they find only part of the issues.
- Unmasked screenshots of dates, ads or animations.

## Check
- `npx playwright test`
- `npx lhci autorun`
- `lychee "dist/**/*.html"`
