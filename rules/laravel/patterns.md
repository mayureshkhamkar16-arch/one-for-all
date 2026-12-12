# Laravel: patterns
Load with rules/laravel.md when the task touches patterns.

## Do
- Keep controllers thin: validate with a Form Request, call an action or service class, return a response or API Resource.
- Use single-purpose action classes (`CreateOrder::handle($data)`) for business operations shared by controllers, jobs and commands.
- Shape API output with Eloquent API Resources (`OrderResource::collection($orders)`), never raw models.
- Use route model binding and scoped bindings (`Route::scopeBindings()`) for nested resources.
- Put reusable query filters in local scopes (`scopeActive`) and casts in the `casts()` method (Laravel 11 or later) or `$casts`.
- Use enums with `casts` for status columns (`'status' => OrderStatus::class`).
- Wrap multi-step writes in `DB::transaction(function () { ... })`, and dispatch jobs with `->afterCommit()`.
- Move slow work (mail, exports, webhooks) to queued jobs implementing `ShouldQueue`, with `$tries`, `$backoff` and `$timeout` set.
- Read config through `config('services.stripe.key')`; call `env()` only inside `config/*.php` files.
- Use events and listeners for side effects that other modules react to.
- Use database migrations for every schema change and never edit one that has run in production.
- Follow PSR-12 and Laravel naming: singular models, plural tables, `snake_case` columns.

## Avoid
- Business logic in Blade views or route closures. Move it to actions or models.
- `env()` calls outside config files. They return null after `php artisan config:cache`.
- Fat models with hundreds of methods. Extract actions, query scopes and value objects.
- Facades deep inside domain code where injection makes testing clearer. Inject the contract instead.
- Catching exceptions only to log and continue. Let the handler in `bootstrap/app.php` (or `App\Exceptions\Handler`) report and render them.

## Check
- `./vendor/bin/pint --test` exits 0.
- `./vendor/bin/phpstan analyse` with Larastan at level 6 or higher passes.
- `php artisan config:cache && php artisan route:cache` succeed, proving no `env()` outside config and no closure routes.
