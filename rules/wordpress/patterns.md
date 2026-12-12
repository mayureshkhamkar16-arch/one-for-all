# WordPress: patterns
Load with rules/wordpress.md when the task touches patterns.

## Do
- Namespace or prefix every function, class, option, hook and handle with the plugin slug.
- Register hooks in one bootstrap class; keep callbacks small and named.
- Register post types and taxonomies on `init`; flush rewrite rules only on activation.
- Enqueue assets with `wp_enqueue_script` and `wp_enqueue_style` with dependencies and a version; load them only where needed.
- Use `'strategy' => 'defer'` in the script args on WordPress 6.3 plus.
- Register settings with `register_setting` and a `sanitize_callback`.
- Define REST routes with `register_rest_route` and an `args` schema for validation.
- Build blocks from `block.json` with `register_block_type( __DIR__ . '/build/block' )`.
- Use `WP_Query` with explicit args and call `wp_reset_postdata()` after custom loops.
- Wrap strings in `__()` and `esc_html__()` with the plugin text domain.
- Clean up in `uninstall.php`; use `register_activation_hook` for setup.
- Build URLs with `plugins_url`, `home_url` and `rest_url`.

## Avoid
- Editing core, parent themes or third-party plugins. Use hooks or a child theme.
- `query_posts`. It replaces the main query.
- Custom tables without `dbDelta` and a schema version option.
- Hardcoded paths and URLs.
- Business logic in theme templates. Put it in a plugin.

## Check
- `vendor/bin/phpcs --standard=WordPress`
- `wp plugin check my-plugin`
- `npx wp-scripts lint-js` for block code.
