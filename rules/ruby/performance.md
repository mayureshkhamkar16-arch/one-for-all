# Ruby: performance
Load with rules/ruby.md when the task touches performance.

## Do
- Remove N plus 1 with `includes`, `preload` or `eager_load`; turn on `strict_loading` for new models.
- Run the Bullet gem in development and test to flag N plus 1 and unused eager loads.
- Read only what you need: `pluck(:id)`, `select(:id, :name)`, `exists?`.
- Iterate large tables with `find_each(batch_size: 1000)` or `in_batches`.
- Write in bulk with `insert_all` and `upsert_all`.
- Add `counter_cache: true` for counts shown in lists.
- Index every foreign key and every column used in `where` or `order`.
- Cache with `Rails.cache.fetch(key, expires_in: 12.hours)` and Russian-doll fragment keys.
- Enable YJIT on Ruby 3.3 plus (`RUBY_YJIT_ENABLE=1`, default in Rails 7.2 plus).
- Match Puma `RAILS_MAX_THREADS` to the database pool size.
- Profile with `rack-mini-profiler`, `stackprof` and `memory_profiler`.
- Move work over about 200 ms to background jobs.

## Avoid
- `.count` on an already loaded relation. Use `.size`.
- `Model.all.each` on big tables. Batch it.
- `relation.present?` when you only need existence. Use `exists?`.
- N plus 1 hidden in serializers and partials.
- Unbounded caches without expiry.

## Check
- `Model.where(...).explain` shows index use.
- `bundle exec derailed bundle:mem` for boot memory.
- Bullet log is empty after the request spec suite.
