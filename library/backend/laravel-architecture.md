---
name: laravel-architecture
description: Structure a Laravel app with thin controllers, form requests, actions, Eloquent best practices, queues and config caching; use for Laravel backends.
category: backend
triggers: [laravel, laravel architecture, eloquent, form request, laravel queues, laravel structure, php framework]
agents: [backend-data-master, archify]
---
# Laravel application architecture

A Laravel codebase where controllers stay thin, validation lives in form requests, business logic sits in actions or services and Eloquent queries stay efficient.

## When to use
- Starting a Laravel 11 or newer application.
- Refactoring fat controllers or models.
- Fixing slow pages from N+1 Eloquent queries.

## Steps
1. Keep the default layout; add `app/Actions/` (single-purpose classes like `PlaceOrder`) and `app/Services/` for integrations. Group by feature inside these when the app grows.
2. Validate in Form Requests (`php artisan make:request StoreOrderRequest`) with `rules()` and `authorize()`; controllers receive validated data via `$request->validated()`.
3. Controllers: one action call and one response. Use API Resources (`make:resource OrderResource`) to shape JSON so models never leak hidden fields.
```php
public function store(StoreOrderRequest $request, PlaceOrder $placeOrder): OrderResource
{
    return new OrderResource($placeOrder->handle($request->user(), $request->validated()));
}
```
4. Eloquent: guard mass assignment with `$fillable`, cast attributes with the `casts()` method (Laravel 11+), eager-load relations (`Order::with('items')->paginate(20)`), and call `Model::preventLazyLoading(! app()->isProduction())` in `AppServiceProvider::boot` to catch N+1 in dev.
5. Wrap multi-write operations in `DB::transaction(fn () => ...)`; dispatch follow-up jobs with `->afterCommit()` or set `after_commit` on the queue connection.
6. Move slow work to queued jobs (`implements ShouldQueue`), set `$tries`, `$backoff` and `$timeout`, and make handlers idempotent. Run workers with Horizon or `php artisan queue:work --max-time=3600`.
7. Use migrations for every schema change, with indexes and foreign keys (`$table->foreignId('user_id')->constrained()`).
8. Bind interfaces to implementations in service providers for swappable integrations (payment, mail, storage).
9. Authorization in Policies (`make:policy OrderPolicy --model=Order`) called with `$this->authorize('update', $order)` or `Gate`.
10. Production: `php artisan config:cache`, `route:cache`, `view:cache`, `event:cache` during deploy; read env only in config files, never with `env()` elsewhere.
11. Static analysis with Larastan (`phpstan analyse`) and formatting with Pint.

## Checks (done when)
- Controllers contain no query building or business rules beyond calling an action.
- Every write endpoint uses a Form Request and a Policy check.
- Lazy loading prevention is on outside production and the test suite passes with it.
- `config:cache` works, proving no `env()` calls outside `config/`.
- Larastan passes at the agreed level.

## Pitfalls
- `env()` in application code returns null after `config:cache`.
- `$guarded = []` with `$request->all()`, allowing mass assignment of admin fields.
- Dispatching jobs inside a transaction without `afterCommit`, so workers see missing rows.
- Returning models directly from controllers, exposing columns you did not intend.
- Long-running queue workers holding stale code after deploy; run `php artisan queue:restart`.
