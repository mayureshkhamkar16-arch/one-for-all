# Laravel: performance
Load with rules/laravel.md when the task touches performance.

## Do
- Eager load relations with `with()` and `load()` to remove N plus 1 queries, and count with `withCount()`.
- Call `Model::preventLazyLoading(! app()->isProduction())` in a service provider so lazy loading fails in development.
- Select only needed columns: `->select(['id', 'name'])` and `->pluck('name', 'id')`.
- Process large tables with `chunkById(1000, ...)` or `lazyById()` instead of `get()`.
- Paginate lists with `paginate()`, `simplePaginate()` or `cursorPaginate()` for large tables.
- Add indexes in migrations for columns used in `where`, `orderBy` and joins, and confirm with `EXPLAIN`.
- Cache expensive reads with `Cache::remember($key, now()->addMinutes(10), fn () => ...)` on Redis, and clear by key or tag on write.
- Use Redis for cache, session and queue drivers in production instead of `file` or `database`.
- Run `php artisan optimize` on deploy (config, route, event and view caches) and `composer install --no-dev --optimize-autoloader`.
- Enable OPcache in production and consider Laravel Octane for high-throughput APIs.
- Queue slow work and run workers under Supervisor or Horizon with tuned process counts.
- Use `upsert()` and `insert()` for bulk writes instead of `save()` in loops.

## Avoid
- Accessing relations inside loops or Blade `@foreach` without eager loading.
- `Model::all()` on large tables. Filter, paginate or chunk.
- `->get()->count()`. Use `->count()` in SQL, or `exists()` for a yes or no.
- Heavy work in middleware or service provider `boot()` that runs on every request.
- `whereHas` with large subqueries in hot paths without an index. Consider a join or a denormalized column.

## Check
- Laravel Debugbar or Telescope shows the changed page under a fixed number of queries with no duplicates.
- A feature test wrapped in `DB::enableQueryLog()` asserts the query count with `count(DB::getQueryLog())`.
- `EXPLAIN` on the slow query shows index use, and a load test with k6 or `ab` meets the p95 target.
