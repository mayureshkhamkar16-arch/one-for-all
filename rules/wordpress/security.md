# WordPress: security
Load with rules/wordpress.md when the task touches security.

## Do
- Guard every PHP file with `defined( 'ABSPATH' ) || exit;`.
- Add nonces to forms with `wp_nonce_field( 'save_thing', 'thing_nonce' )` and check with `check_admin_referer` or `wp_verify_nonce`.
- Check AJAX requests with `check_ajax_referer( 'action', 'nonce' )`.
- Check capabilities, not roles: `current_user_can( 'edit_post', $post_id )`.
- Unslash then sanitise input: `sanitize_text_field( wp_unslash( $_POST['title'] ) )`, `absint`, `sanitize_email`, `wp_kses_post`.
- Escape late, at output: `esc_html`, `esc_attr`, `esc_url`, `wp_kses`, `esc_html__`.
- Query with `$wpdb->prepare( "SELECT * FROM {$wpdb->posts} WHERE ID = %d", $id )`.
- Give every REST route a real `permission_callback`; use `__return_true` only for public reads.
- Redirect with `wp_safe_redirect( $url ); exit;`.
- Validate uploads with `wp_check_filetype_and_ext` and pass allowed `mimes` to `wp_handle_upload`.
- Fetch user-supplied URLs with `wp_safe_remote_get`.
- Set `DISALLOW_FILE_EDIT` to true and unique salts in `wp-config.php`.

## Avoid
- Using `$_POST` or `$_GET` values without sanitising.
- `is_admin()` as a permission check. It only says the request is for an admin page.
- `extract()` on request data.
- `unserialize` or `maybe_unserialize` on user input.
- Storing API secrets in options readable by low-privilege code. Use constants from `wp-config.php` or the environment.

## Check
- `vendor/bin/phpcs --standard=WordPress .`
- `wp core verify-checksums` and `wp plugin verify-checksums --all`
- `wp plugin check my-plugin` with the Plugin Check plugin installed.
