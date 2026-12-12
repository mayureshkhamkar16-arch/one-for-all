---
name: angular-patterns
description: Builds modern Angular apps with standalone components, signals, OnPush, typed forms and lazy routes for predictable change detection.
category: frontend
triggers: [angular, angular signals, standalone component, onpush, angular rxjs, angular forms, zoneless, angular lazy route]
agents: [language-reviewer, slice-builder, code-review-jury]
---
# Modern Angular Patterns

You get Angular features built from standalone components, signal-based state, OnPush change detection, and lazy routes, with RxJS kept for streams.

## When to use
- Starting features on Angular 17 or later.
- Migrating NgModule-based code to standalone.
- Change detection is slow or components update unpredictably.
- Mixing signals and RxJS and unsure where each belongs.

## Steps
1. Generate standalone components (`ng generate component name`); standalone is the default in recent versions. Migrate older code with the schematic `ng generate @angular/core:standalone`.
2. Set `changeDetection: ChangeDetectionStrategy.OnPush` on every component.
3. Use signals for local and shared synchronous state: `signal`, `computed`, and `effect` only for side effects that leave Angular (logging, storage, third party widgets).
4. Use signal-based APIs for component contracts: `input()`, `input.required()`, `output()`, `model()`, and `viewChild()`.
   ```ts
   export class PriceTag {
     amount = input.required<number>();
     currency = input("USD");
     label = computed(() => formatMoney(this.amount(), this.currency()));
   }
   ```
5. Keep RxJS for async streams (HTTP, websockets, debounced search). Bridge with `toSignal(obs$)` and `toObservable(sig)` from `@angular/core/rxjs-interop`, and use `takeUntilDestroyed()` for manual subscriptions.
6. Use the built-in control flow (`@if`, `@for` with `track`, `@switch`) and `@defer` blocks for heavy below-the-fold content.
7. Inject with `inject()` in field initializers; provide services with `providedIn: "root"` or at route level for feature scope.
8. Lazy load routes with `loadComponent` and `loadChildren`, and guard with functional guards (`CanActivateFn`).
9. Use typed reactive forms (`FormGroup<{ email: FormControl<string> }>` or `NonNullableFormBuilder`) with validators and server error mapping.
10. Evaluate zoneless change detection only after all components are OnPush and signal driven; follow the official guide for your version.
11. Verify with `ng build` budgets in `angular.json` and `ng test`.

## Checks (done when)
- All new components are standalone and OnPush.
- No manual `subscribe` without `takeUntilDestroyed`, `async` pipe or `toSignal`.
- Every `@for` has a `track` expression on a stable id.
- Routes are lazy and the initial bundle stays within the `angular.json` budget.
- Forms are strictly typed with no `any` controls.

## Pitfalls
- Writing to signals inside `effect` to derive state causes loops; use `computed` instead.
- Mutating an array or object held in a signal does not notify; call `set` or `update` with a new value.
- OnPush components that mutate input objects never refresh; pass new references.
- Calling methods in templates runs them every change detection cycle; use `computed` or pure pipes.
- Nested `subscribe` calls hide errors and leak; compose with `switchMap` and friends.
