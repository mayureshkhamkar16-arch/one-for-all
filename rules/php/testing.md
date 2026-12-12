# PHP: testing
Load with rules/php.md when the task touches testing.

## Do
- Use PHPUnit 10 plus or Pest. Set `failOnWarning="true"` and `failOnRisky="true"` in `phpunit.xml`.
- Feed cases with `#[DataProvider('cases')]` and a `public static function cases(): iterable`.
- Assert failures with `$this->expectException(DomainException::class)` before the call.
- Declare what a test covers with `#[CoversClass(Invoice::class)]`.
- Prefer hand-written fakes; use `createMock` or Mockery only at IO boundaries.
- Inject a PSR-20 `Psr\Clock\ClockInterface` and freeze it in tests.
- Stub HTTP with Guzzle `MockHandler` and a `HandlerStack`.
- Wrap each database test in a transaction rolled back in `tearDown`, against the production engine.
- Run in parallel with `vendor/bin/paratest -p 4` once tests are isolated.
- Measure test strength with Infection mutation testing on core modules.
- Collect coverage with PCOV or `XDEBUG_MODE=coverage`.

## Avoid
- Testing private methods through reflection. Test the public behaviour.
- `sleep()` in tests. Advance a fake clock.
- Relying on `$_SESSION`, `$_SERVER` or other globals in unit tests. Pass request objects.
- One huge test class per module. Split by behaviour.
- Mocking value objects. Construct real ones.

## Check
- `XDEBUG_MODE=coverage vendor/bin/phpunit --coverage-text`
- `vendor/bin/pest --coverage --min=80`
- `vendor/bin/infection --min-msi=70 --threads=4`
