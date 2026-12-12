# CSS: testing
Load with rules/css.md when the task touches testing.

## Do
- Lint every stylesheet with Stylelint using `stylelint-config-standard` (and `stylelint-config-standard-scss` for SCSS).
- Run visual regression tests with Playwright: `await expect(page).toHaveScreenshot('home.png')` on key pages and components.
- Capture screenshots at fixed viewports that match your breakpoints, for example 360, 768, 1280 and 1920 px wide.
- Mask or freeze dynamic content in screenshots with the `mask` option and disabled animations (`animations: 'disabled'`).
- Test dark mode and reduced motion with `page.emulateMedia({ colorScheme: 'dark', reducedMotion: 'reduce' })`.
- Run axe-core through `@axe-core/playwright` and fail on `color-contrast` violations.
- Test keyboard focus visibility: tab through the page and assert `:focus-visible` styles are present in screenshots.
- Test long and translated text, including German strings and right-to-left (`dir="rtl"`), for overflow and clipping.
- Test zoom at 200 percent and text spacing overrides; content must not be cut off.
- Keep component stories (Storybook or similar) for every state: hover, focus, disabled, error, empty, loading.
- Check browser support for new features against your target list with `browserslist` and `doiuse` or Stylelint `plugin/no-unsupported-browser-features`.

## Avoid
- Snapshot tests of computed class strings. They break on refactors and miss real visual bugs; compare pixels instead.
- One screenshot at one desktop width. Layout bugs live at the breakpoints and the smallest width.
- Updating baseline images without looking at the diff. Review each changed image.
- Screenshots on different OS or font setups than the baseline. Run them in the same container in CI.

## Check
- `npx stylelint "**/*.{css,scss}"` exits 0.
- `npx playwright test --project=chromium` passes, and `npx playwright test --update-snapshots` is only run after the diff is reviewed.
- An axe scan reports zero `color-contrast` and zero `focus` related violations on the changed pages.
