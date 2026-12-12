# Laravel: security
Load with rules/laravel.md when the task touches security.

## Do
- Set `APP_DEBUG=false` and `APP_ENV=production` in production, and keep `.env` out of git and out of the web root.
- Validate every request with Form Requests (`php artisan make:request`) and use only `$request->validated()` or `$request->safe()->only([...])`.
- Protect against mass assignment with explicit `$fillable` on models; never `$guarded = []` with request data.
- Use Eloquent or the query builder with bindings; pass values as bindings in raw SQL: `DB::select('... where id = ?', [$id])`.
- Authorize with Policies and Gates: `$this->authorize('update', $post)` or `Gate::authorize(...)`, and `->can('update', 'post')` on routes.
- Scope queries to the owner: `$request->user()->orders()->findOrFail($id)` instead of `Order::findOrFail($id)`.
- Keep CSRF middleware on (`VerifyCsrfToken`, or `PreventRequestForgery` in Laravel 13) and use `@csrf` in forms; exclude only signed webhook routes.
- Escape output with `{{ }}` in Blade; use `{!! !!}` only for HTML you sanitized.
- Rate limit login, password reset and APIs with `RateLimiter::for(...)` and the `throttle` middleware.
- Use Sanctum or Passport for API auth and set token abilities and expiry (`sanctum.expiration`).
- Validate uploads with rules such as `file|mimes:pdf,jpg|max:5120`, store them with `Storage::disk('private')`, and serve them through an authorized route.
- Hash passwords with `Hash::make` (bcrypt or Argon2id via `config/hashing.php`) and encrypt sensitive columns with the `encrypted` cast.

## Avoid
- `whereRaw("email = '$email'")` or `DB::raw` with user input. Use bindings.
- `$request->all()` passed to `create()` or `update()`. Pass validated data only.
- `{!! $user->bio !!}` on unsanitized input. Escape it or sanitize with a vetted HTML purifier.
- Leaving `APP_KEY` shared across environments or committed. Generate one per environment with `php artisan key:generate`.
- Disabling CSRF globally to fix an AJAX error. Send the `X-CSRF-TOKEN` or `X-XSRF-TOKEN` header.

## Check
- `composer audit` reports no known vulnerable packages.
- A feature test acting as another user (`actingAs($other)`) gets 403 or 404 on the protected resource.
- `php artisan route:list --except-vendor` shows `auth` and `throttle` middleware on every non-public route.
