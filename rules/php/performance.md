# PHP: performance
Load with rules/php.md when the task touches performance.

## Do
- Enable OPcache in production with `opcache.validate_timestamps=0` and reset it on deploy.
- Size `opcache.memory_consumption` and `opcache.max_accelerated_files` above what the app loads.
- Install with `composer install --no-dev --optimize-autoloader --classmap-authoritative`.
- Preload hot classes with `opcache.preload` on PHP 7.4 plus when the framework supports it.
- Size PHP-FPM `pm.max_children` as available memory divided by average worker RSS.
- Remove N plus 1 queries: fetch related rows in one query or one `IN (...)` batch.
- Stream large result sets with generators (`yield`) and unbuffered queries.
- Cache expensive reads in APCu or Redis with explicit TTLs.
- Use array keys for lookups (`isset($map[$k])`) instead of `in_array` on big arrays.
- Move slow work (mail, PDFs, third-party calls) to a queue worker.
- Profile with `XDEBUG_MODE=profile`, SPX or Blackfire, never guess.
- Try the JIT (`opcache.jit_buffer_size=64M`) only for CPU-bound scripts; it rarely helps web IO.

## Avoid
- Xdebug loaded in production. It slows every request.
- `in_array` inside loops. Flip to a keyed map once.
- `file_get_contents` on huge files. Use `SplFileObject` or `fopen` and read in chunks.
- Building large output with repeated concatenation. Collect parts and `implode`.
- Queries inside templates.

## Check
- `php -i | grep -E 'opcache.enable|opcache.validate_timestamps'`
- `XDEBUG_MODE=profile php script.php` then open the cachegrind file in KCachegrind or QCachegrind.
- `wrk -t4 -c64 -d30s https://localhost/endpoint` before and after.
