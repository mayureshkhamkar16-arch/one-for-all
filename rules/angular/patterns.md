# Angular: patterns
Load with rules/angular.md when the task touches patterns.

## Do
- Write standalone components and import dependencies in the component's `imports`.
- Hold local state in `signal`; derive with `computed`; expose inputs with `input()` and `input.required()`.
- Emit with `output()`; support two-way binding with `model()`.
- Inject with `inject()` in field initialisers.
- Split smart (data, routing) components from presentational (inputs and outputs only) components.
- Use `@for` with a stable `track` expression on every list.
- Wrap non-critical UI in `@defer (on viewport)` blocks.
- Build typed forms with `inject(NonNullableFormBuilder)`.
- Flatten streams with `switchMap`, `concatMap` or `exhaustMap` chosen by intent; convert to signals with `toSignal`.
- Write guards, resolvers and interceptors as functions (`CanActivateFn`, `HttpInterceptorFn`).
- Lazy load each feature with `loadChildren: () => import('./feature/routes')`.
- Organise by feature folder, not by file type.

## Avoid
- New NgModules and shared mega modules.
- Manual `subscribe` without teardown.
- Calling methods in templates. Use `computed` or pure pipes.
- `effect` to copy one signal into another. Use `computed` or `linkedSignal`.
- `any` in component inputs and forms.

## Check
- `ng lint`
- `ng build` with `strictTemplates: true` in `angularCompilerOptions`.
- `ng generate @angular/core:control-flow` and `ng generate @angular/core:standalone` migrate legacy code.
