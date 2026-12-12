# Svelte: testing
Load with rules/svelte.md when the task touches testing.

## Do
- Run component tests in Vitest with `@testing-library/svelte` (`render(Component, { props })`) and `@testing-library/user-event`.
- Add `resolve.conditions: ['browser']` to the Vitest config when testing Svelte 5 components in jsdom.
- Name tests that use runes `*.svelte.test.ts` so the compiler processes them.
- Apply pending state updates synchronously with `flushSync()` from `svelte` before asserting.
- Query by role and label: `screen.getByRole('button', { name: 'Save' })`.
- Test `load` functions and form actions as plain functions with a fake `event` (`params`, `locals`, `fetch`, `request`).
- Mock the network with MSW.
- Use Vitest browser mode with `vitest-browser-svelte` for components that need real layout.
- Cover routes and forms end to end with Playwright against `vite preview`.
- Run `svelte-check` in CI to catch type errors in markup.

## Avoid
- Asserting on internal component state.
- Large HTML snapshots.
- Running `$lib/server` code in the jsdom environment.
- Fixed timeouts. Await user events and `findBy*` queries.

## Check
- `npx vitest run --coverage`
- `npx svelte-check --fail-on-warnings`
- `npx playwright test`
