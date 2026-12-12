---
name: snapshot-and-visual-tests
description: Adds focused snapshot and visual regression tests with stable rendering and strict review of diffs, so UI and output changes are always intentional.
category: quality
triggers: [snapshot test, visual regression, screenshot test, update snapshots, screenshot comparison, ui diff, pixel diff, golden files]
agents: [qa-perf-a11y-master, test-swarm, design-critic]
---
# Snapshot and visual tests

Unintended changes to rendered UI or serialized output fail CI with a readable diff, while intended changes are reviewed and accepted on purpose, not blindly updated.

## When to use
- Protecting a design system or shared components from accidental visual changes.
- Guarding serializers, code generators, CLI output or email templates.
- Large CSS or framework upgrades where many screens could shift.
- Reviewers cannot spot layout changes from code diffs alone.

## Steps
1. Choose the right kind:
   - Output snapshots (Jest or Vitest `toMatchSnapshot`, `toMatchInlineSnapshot`, pytest golden files) for text and data.
   - Visual screenshots (Playwright `toHaveScreenshot`, Storybook with a visual testing service) for rendered UI.
2. Keep snapshots small and focused. Snapshot one component state or one function output, not whole pages of HTML. Inline snapshots under about 20 lines are easiest to review.
3. Make rendering deterministic:
   - Fixed data, seeded random, frozen clock (`vi.useFakeTimers()`, `jest.useFakeTimers()`, Playwright `page.clock`).
   - Stable fonts: bundle web fonts and wait for `document.fonts.ready`.
   - Disable animations: Playwright `toHaveScreenshot({ animations: 'disabled' })`.
   - Mask dynamic regions: `toHaveScreenshot({ mask: [page.getByTestId('timestamp')] })`.
4. Generate baselines in the same environment as CI. Font rendering differs between operating systems, so run visual tests in a pinned container image or only on CI.
5. Set a small tolerance only when needed: `maxDiffPixelRatio: 0.01` or `threshold`. Large tolerances hide real changes.
6. Cover key states: default, hover or focus, disabled, error, loading, empty, long text, right-to-left if supported, mobile and desktop widths.
7. On failure, read the diff image or text diff. Decide: bug (fix code) or intended (update baseline).
8. Update baselines intentionally and narrowly: `npx playwright test button.spec.ts --update-snapshots`, `npx vitest run -u path`, `npx jest -u -t "name"`. Never update the whole suite to make CI green.
9. Review baseline changes in the PR like code. Reviewers look at the before and after images.

## Checks (done when)
- Snapshots are small and each covers one clear state.
- Visual tests pass 10 runs in a row in CI with no diffs (no flakiness).
- Baselines are generated in the CI environment, not on individual laptops.
- Every baseline change in a PR is tied to an intended change in the description.

## Pitfalls
- Giant snapshots nobody reads, updated with `-u` whenever they fail. They give false confidence.
- Generating screenshots on macOS and comparing on Linux CI. Pin the environment.
- Unmasked timestamps, avatars or ads causing constant diffs.
- Using snapshots instead of real assertions for logic. Assert the important values explicitly.
- Committing obsolete snapshot files. Remove them with the runner's obsolete-snapshot cleanup.
