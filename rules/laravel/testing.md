# Laravel: testing
Load with rules/laravel.md when the task touches testing.

## Do
- Use Pest or PHPUnit; put HTTP and integration tests in `tests/Feature` and pure logic in `tests/Unit`.
- Reset the database per test with the `RefreshDatabase` trait (or `LazilyRefreshDatabase`).
- Build data with model factories: `User::factory()->has(Order::factory()->count(3))->create()`.
- Test endpoints with `$this->actingAs($user)->postJson('/api/orders', $payload)->assertCreated()->assertJsonPath('data.id', ...)`.
- Assert validation with `assertJsonValidationErrors(['email'])` or `assertSessionHasErrors('email')`.
- Fake side effects: `Mail::fake()`, `Queue::fake()`, `Event::fake()`, `Notification::fake()`, `Storage::fake('s3')`, then assert with `Mail::assertSent(...)`.
- Fake outbound HTTP with `Http::fake([...])` and call `Http::preventStrayRequests()` so unexpected calls fail.
- Freeze time with `$this->travelTo(now()->setDate(2026, 1, 1))` or `Carbon::setTestNow()`.
- Test authorization for each role: guest, owner, other user and admin.
- Assert database state with `assertDatabaseHas`, `assertDatabaseMissing` and `assertModelExists`.
- Run tests on the same database engine as production (MySQL or PostgreSQL) in CI, not only SQLite.
- Run the suite in parallel with `php artisan test --parallel`.

## Avoid
- Real network calls in tests. Use `Http::fake` and `preventStrayRequests`.
- Seeding the whole database for every test. Create only the rows each test needs with factories.
- Asserting only status codes. Also assert the response body and the database change.
- Mocking Eloquent models. Use factories and a real test database.
- Testing private methods directly. Test through the public behavior.

## Check
- `php artisan test` (or `./vendor/bin/pest`) passes.
- `php artisan test --coverage --min=80` passes on the changed code (requires Xdebug or PCOV).
- `php artisan test --parallel` passes, proving tests do not share state.
