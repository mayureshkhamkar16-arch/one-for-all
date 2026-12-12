# Vue: testing
Load with rules/vue.md when the task touches testing.

## Do
- Run tests in Vitest with `environment: 'jsdom'` or `'happy-dom'`.
- Mount with `@vue/test-utils` `mount`, or render with `@testing-library/vue` and query by role.
- Await DOM updates: `await wrapper.trigger('click')`, `await nextTick()`, `await flushPromises()`.
- Assert emitted events with `wrapper.emitted('update:modelValue')`.
- Create stores with `createTestingPinia({ createSpy: vi.fn })` from `@pinia/testing`.
- Test composables directly; mount them in a small host component when they use lifecycle hooks or `inject`.
- Stub router links with `global: { stubs: { RouterLink: RouterLinkStub } }` or use a real memory-history router.
- Mock the network with MSW.
- Type-check tests with `vue-tsc --noEmit`.
- Cover user journeys with Playwright or Cypress.
- Set coverage thresholds in `vitest.config.ts`.

## Avoid
- Reaching into `wrapper.vm` internals. Assert rendered output and emitted events.
- `shallowMount` everywhere; it hides integration bugs.
- Large snapshots of rendered HTML.
- Fixed timeouts. Await `nextTick` or `flushPromises`.

## Check
- `npx vitest run --coverage`
- `npx vue-tsc --noEmit`
- `npx playwright test`
