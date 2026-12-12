# WordPress: performance
Load with rules/wordpress.md when the task touches performance.

## Do
- Run a persistent object cache (Redis or Memcached) and use `wp_cache_get` and `wp_cache_set` with a group.
- Cache remote responses in transients with an expiry.
- Trim `WP_Query`: `'no_found_rows' => true`, `'fields' => 'ids'`, `'update_post_meta_cache' => false` when not needed.
- Always cap `posts_per_page`.
- Keep autoloaded options small; set `autoload` off for large or rarely used options.
- Move large or heavily filtered data out of postmeta into an indexed custom table.
- Put a full-page cache in front of anonymous traffic.
- Output images with `wp_get_attachment_image` so `srcset`, `sizes` and lazy loading apply.
- Replace page-load cron with a system cron: `DISABLE_WP_CRON` plus `wp cron event run --due-now`.
- Enqueue scripts and styles only on the pages that use them.
- Inspect queries, hooks and HTTP calls with Query Monitor.

## Avoid
- `'posts_per_page' => -1` on large sites.
- Remote HTTP calls on every page view without caching.
- `meta_query` on unindexed values across many posts.
- `switch_to_blog` inside loops on multisite.
- Loading every asset on every page.

## Check
- `wp option list --autoload=on --format=total_bytes`
- `wp profile stage --all` with the profile command installed.
- Query Monitor panel shows no duplicate or slow queries on key pages.
