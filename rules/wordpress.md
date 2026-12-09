# Rules: WordPress / Elementor (PHP)

Load when the task touches WordPress / Elementor. Apply on top of the field skill, never instead of it.

- Escape on output (`esc_html`, `esc_attr`, `esc_url`), sanitise on input (`sanitize_text_field` etc), verify nonces on forms/AJAX.
- `$wpdb->prepare()` for every query; never raw interpolation. Capability checks (`current_user_can`) before privileged actions.
- Enqueue scripts/styles with `wp_enqueue_*` and versioning; never hardcode `<script>` in templates.
- Keep core, themes and plugins updated; remove unused plugins (top breach vector). Harden `wp-config.php`, disable file edit in admin.
- Child theme for changes; never edit core. Limit login attempts; 2FA for admins; move/protect `wp-login`.
