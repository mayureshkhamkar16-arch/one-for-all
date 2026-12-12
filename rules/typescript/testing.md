# TypeScript: testing
Load with rules/typescript.md when the task touches testing.

## Do
- Use Vitest for new projects; keep Jest where established.
- Type-check tests too: include them in `tsconfig` and run `tsc --noEmit` in CI.
- Test types with `expectTypeOf` in Vitest or with `// @ts-expect-error` lines that must fail.
- Build test data with typed factories: `makeUser(overrides: Partial<User> = {}): User`.
- Type mocks with `vi.mocked(fn)` so mocked return values match the real signature.
- Mock HTTP with MSW at the network level.
- Property-test pure functions with `fast-check`: `fc.assert(fc.property(fc.string(), (s) => ...))`.
- Assert exhaustive handling by testing every union member.
- Set coverage thresholds in `vitest.config.ts` (`coverage.thresholds`).
- Fake timers with `vi.useFakeTimers()` and restore in `afterEach`.

## Avoid
- `as any` to build test objects. Use factories.
- Mocking modules you own when a real instance is cheap.
- Snapshot dumps of large objects. Assert the fields that matter.
- Relying on runtime tests to catch type errors the compiler would flag.
- Tests excluded from type checking.

## Check
- `npx vitest run --coverage`
- `npx vitest --typecheck --run`
- `npx tsc --noEmit -p tsconfig.json`
