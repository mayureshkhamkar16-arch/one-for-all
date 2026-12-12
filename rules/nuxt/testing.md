# Nuxt: testing
Load with rules/nuxt.md when the task touches testing.

## Do
- Configure Vitest with `defineVitestConfig` from `@nuxt/test-utils/config`.
- Run tests that need Nuxt in the `nuxt` environment; keep pure utilities in the plain `node` environment for speed.
- Mount components with `mountSuspended(Component)` or `renderSuspended` from `@nuxt/test-utils/runtime`.
- Replace auto-imports with `mockNuxtImport('useRoute', () => () => ({ params: { id: '1' } }))`.
- Stub API routes for component tests with `registerEndpoint('/api/user', () => user)`.
- Test server routes end to end with `setup()` and `$fetch` from `@nuxt/test-utils/e2e`.
- Drive browser flows with Playwright through `@nuxt/test-utils/playwright`.
- Assert that server-rendered HTML contains the key content and meta tags.
- Fail e2e tests on hydration mismatch warnings in the console.
- Run `nuxi typecheck` in CI.

## Avoid
- The `nuxt` environment for tests that do not need it.
- Calling real external APIs from tests.
- Testing auto-import internals instead of behaviour.
- Fixed sleeps in e2e tests. Wait for locators.

## Check
- `npx vitest run`
- `npx nuxi typecheck`
- `npx playwright test`
