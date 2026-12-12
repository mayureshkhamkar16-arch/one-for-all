# Rules: Angular (17 plus, standalone, signals)

Load when the task touches Angular. Apply on top of the field skill, never instead of it.

- Angular 17 plus on new work; keep within two majors of current with `ng update`. TypeScript `strict` and `strictTemplates` on.
- Standalone components only on new code; no new NgModules.
- State with signals: `signal`, `computed`, `input()`, `output()`, `model()`. Use `effect` only for side effects.
- `ChangeDetectionStrategy.OnPush` on every component.
- Built-in control flow: `@if`, `@for (item of items; track item.id)`, `@switch`, `@defer`.
- `inject()` for dependencies; services `providedIn: 'root'` unless scoped on purpose.
- Typed reactive forms; no `any` in form models.
- RxJS: no nested `subscribe`; flatten with `switchMap`; tear down with `takeUntilDestroyed()` or the `async` pipe; bridge with `toSignal`.
- Lazy load routes with `loadComponent` and `loadChildren`; functional guards, resolvers and interceptors.
- Never `bypassSecurityTrust*` on user data. Lint with angular-eslint on every PR.
