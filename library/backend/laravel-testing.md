---
name: laravel-testing
description: Test Laravel apps with Pest or PHPUnit feature tests, factories, RefreshDatabase, fakes for queues and mail, and HTTP assertions; use for Laravel QA.
category: backend
triggers: [laravel test, pest, phpunit laravel, feature test, refreshdatabase, laravel factories, laravel fakes]
agents: [tdd-loop, test-swarm]
---
# Laravel testing

A Laravel test suite led by feature tests over HTTP, backed by factories and framework fakes, running fast and in parallel.

## When to use
- Adding tests for routes, jobs, policies or actions in Laravel.
- Writing a failing test before fixing a Laravel bug.
- Speeding up or stabilizing an existing suite.

## Steps
1. Use Pest (`composer require pestphp/pest --dev`, then `./vendor/bin/pest --init`) or PHPUnit; both run with `php artisan test`.
2. Configure `phpunit.xml` env for tests: a separate database, `QUEUE_CONNECTION=sync` or fakes, `MAIL_MAILER=array`, fast hashing with `BCRYPT_ROUNDS=4`.
3. Use `RefreshDatabase` in feature tests to migrate once and wrap each test in a transaction.
4. Build data with model factories and states: `Order::factory()->for($user)->paid()->create()`.
5. Feature-test endpoints end to end:
```php
it('rejects orders with zero quantity', function () {
    $user = User::factory()->create();
    $this->actingAs($user)
        ->postJson('/api/orders', ['sku' => 'A1', 'qty' => 0])
        ->assertUnprocessable()
        ->assertJsonValidationErrors(['qty']);
});
```
6. Authorization tests: guest gets 401 or redirect, another user gets 403 or 404, owner succeeds.
7. Fake side effects: `Queue::fake()`, `Bus::fake()`, `Mail::fake()`, `Notification::fake()`, `Event::fake()`, `Storage::fake('s3')`; then assert with `Queue::assertPushed(SendReceipt::class)`.
8. Fake outbound HTTP with `Http::fake([...])` and call `Http::preventStrayRequests()` so unexpected calls fail.
9. Control time with `$this->travelTo(now()->addDay())` or `Carbon::setTestNow()`.
10. Assert query counts or enable `Model::preventLazyLoading()` in tests to catch N+1.
11. Run in parallel with `php artisan test --parallel`; add coverage with `--coverage --min=80` where a coverage driver is installed.

## Checks (done when)
- Every route has at least one feature test including an auth failure case.
- No test sends real email, HTTP requests or queue jobs to real services.
- Suite passes with `--parallel` and in random order.
- New bug fixes come with a test that failed before the fix.
- Validation errors are asserted by field name, not message text.

## Pitfalls
- Using `DatabaseMigrations` everywhere, re-running migrations per test and slowing the suite.
- Faking the queue and never asserting what was pushed.
- Factories with heavy default relations creating many rows per test.
- Relying on `sync` queues so job failure handling is never tested; unit-test jobs directly too.
- Tests depending on the real current date.
