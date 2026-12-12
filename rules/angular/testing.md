# Angular: testing
Load with rules/angular.md when the task touches testing.

## Do
- Use the CLI test builder; Vitest is the default for new projects in Angular 21 and later, keep Karma or Jest only where already established.
- Configure standalone components directly: `TestBed.configureTestingModule({ imports: [UserCard], providers: [...] })`.
- Set signal inputs with `fixture.componentRef.setInput('user', user)`, then `fixture.detectChanges()`.
- Wait for async work with `await fixture.whenStable()`.
- Test HTTP with `provideHttpClient()` and `provideHttpClientTesting()`; assert with `HttpTestingController.expectOne` and call `verify()` in `afterEach`.
- Drive Material and CDK components through harnesses: `TestbedHarnessEnvironment.loader(fixture)` and `MatButtonHarness`.
- Query by role and label with Angular Testing Library (`render`, `screen.getByRole`).
- Test routing with `RouterTestingHarness.create()`.
- Test zoneless apps with `provideZonelessChangeDetection()` in the test providers.
- Test pure services and functions without TestBed.
- Cover user journeys with Playwright or Cypress.

## Avoid
- `NO_ERRORS_SCHEMA` or `CUSTOM_ELEMENTS_SCHEMA` to hide template errors.
- Real HTTP calls from unit tests.
- `setTimeout` waits. Use `whenStable` or `fakeAsync` with `tick`.
- Asserting on private fields.
- Deep CSS selectors in tests. Use harnesses or roles.

## Check
- `ng test --no-watch --code-coverage`
- `ng build --configuration production` (template type checking with `strictTemplates`).
- `npx playwright test`
