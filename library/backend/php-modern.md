---
name: php-modern
description: Write modern PHP 8.3+ with strict types, enums, readonly classes, Composer autoloading, PHPStan and PSR standards; use when writing or reviewing PHP code.
category: backend
triggers: [php, modern php, php 8, phpstan, psr-12, composer, php enums, php review]
agents: [language-reviewer, code-review-jury]
---
# Modern PHP

PHP code that uses the type system fully, is checked by static analysis, follows PSR standards and avoids legacy traps.

## When to use
- Writing PHP libraries, services or framework-free scripts.
- Reviewing PHP code in any framework.
- Modernizing PHP 5 or 7 era code.

## Steps
1. Target a supported PHP version (8.3 or newer) in `composer.json`: `"require": {"php": ">=8.3"}`.
2. Start every file with `declare(strict_types=1);` and type all parameters, returns and properties.
3. Use PSR-4 autoloading: `"autoload": {"psr-4": {"App\\": "src/"}}`, then `composer dump-autoload`.
4. Model values with `readonly` classes and constructor promotion, and fixed sets with backed enums:
```php
enum Status: string { case Pending = 'pending'; case Paid = 'paid'; }

final readonly class Money
{
    public function __construct(public int $amountMinor, public string $currency) {}
}
```
5. Use `match` instead of long `switch`, the nullsafe operator `?->`, named arguments for clarity, and first-class callables (`strlen(...)`).
6. Static analysis: PHPStan (`vendor/bin/phpstan analyse --level=8 src`) or Psalm in CI; add a baseline only for legacy code and shrink it over time.
7. Format with PHP-CS-Fixer or PHP_CodeSniffer using PSR-12 or PER Coding Style.
8. Errors: throw exceptions, never return `false` on failure for new code. Define domain exceptions, catch narrowly, and keep the previous exception (`new OrderFailed('msg', previous: $e)`).
9. Database: PDO with `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION` and prepared statements only; never concatenate input into SQL.
10. Output: escape with `htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')` or a template engine that auto-escapes.
11. Passwords: `password_hash($p, PASSWORD_DEFAULT)` and `password_verify`; random values from `random_bytes` and `random_int`.
12. Production php.ini: `display_errors=Off`, `log_errors=On`, OPcache enabled, and `expose_php=Off`.

## Checks (done when)
- Every file declares strict types and PHPStan passes at the agreed level.
- No SQL built by string concatenation with input.
- No `@` error suppression and no `extract()` on request data.
- Composer autoload works and `composer validate` passes.
- `composer audit` is clean.

## Pitfalls
- Loose comparisons (`==`) with mixed types; use `===`.
- `md5` or `sha1` for passwords; use `password_hash`.
- `unserialize` on untrusted input, enabling object injection; use JSON.
- Relying on `$_REQUEST`, which mixes cookies, GET and POST.
- Float math for money; use integer minor units or a decimal library.
