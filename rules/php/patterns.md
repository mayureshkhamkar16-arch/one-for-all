# PHP: patterns
Load with rules/php.md when the task touches patterns.

## Do
- Start every file with `declare(strict_types=1);` and autoload through Composer PSR-4.
- Make classes `final` by default and DTOs `readonly class` (8.2) with constructor promotion.
- Use backed enums (`enum Status: string`) and `Status::tryFrom($raw)` for parsing.
- Use `match` instead of `switch`; it is strict and returns a value.
- Inject dependencies through the constructor; wire them in a PSR-11 container.
- Code to PSR interfaces: PSR-3 logging, PSR-7 and PSR-15 for HTTP, PSR-18 for clients.
- Build immutable value objects with `with*` methods that return a new instance.
- Throw domain exceptions extending `DomainException` or `RuntimeException`; catch at the boundary.
- Use `never` return types for functions that always throw or exit.
- Use the nullsafe operator `?->` and first-class callables `strlen(...)`.
- Type every property, parameter and return; use generics in PHPDoc for collections.

## Avoid
- Associative arrays as structs passed through many layers. Use a DTO.
- Static helper classes holding state. Use injected services.
- `@` error suppression. Handle the failure.
- `global` and service locator calls inside domain code.
- Magic `__get` and `__call` for normal properties and methods.

## Check
- `vendor/bin/phpstan analyse --level=max`
- `vendor/bin/php-cs-fixer fix --dry-run --diff`
- `vendor/bin/rector process --dry-run`
