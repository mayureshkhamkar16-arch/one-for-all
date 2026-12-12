# WordPress: testing
Load with rules/wordpress.md when the task touches testing.

## Do
- Scaffold the integration suite with `wp scaffold plugin-tests my-plugin` and `bin/install-wp-tests.sh`.
- Extend `WP_UnitTestCase` and build data with `self::factory()->post->create()`.
- Run tests in a disposable stack with `@wordpress/env` (`npx wp-env start`).
- Unit-test logic without WordPress loaded using Brain Monkey to stub hooks and functions.
- Assert hooks are registered with `has_action( 'init', [ $obj, 'register' ] )`.
- Test REST routes in-process: `rest_do_request( new WP_REST_Request( 'GET', '/my/v1/items' ) )`.
- Write negative tests: a missing nonce and a user without the capability must both be refused.
- Run with `WP_DEBUG` on and fail on notices and deprecations.
- Test multisite with `WP_TESTS_MULTISITE=1` when the plugin supports it.
- Test a matrix of supported WordPress and PHP versions in CI.
- Test block JavaScript with `wp-scripts test-unit-js` and editor flows with `@wordpress/e2e-test-utils-playwright`.

## Avoid
- Testing against a live or shared site.
- Depending on default theme content or sample posts.
- Leaking global state such as `$post` or current user between tests.
- Skipping security negative tests.

## Check
- `npx wp-env run tests-cli --env-cwd=wp-content/plugins/my-plugin vendor/bin/phpunit`
- `vendor/bin/phpcs --standard=PHPCompatibilityWP --runtime-set testVersion 8.1- .`
- `npx wp-scripts test-unit-js`
