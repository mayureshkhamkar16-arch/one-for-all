# Django: performance
Load with rules/django.md when the task touches performance.

## Do
- Remove N plus 1 queries with `select_related()` for foreign keys and `prefetch_related()` (or `Prefetch` objects) for reverse and many-to-many relations.
- Fetch only needed columns with `only()`, `defer()`, `values()` or `values_list()`.
- Push work to the database: `annotate()`, `aggregate()`, `F()` expressions and `Subquery` instead of Python loops.
- Use `update()` and `bulk_create()`/`bulk_update()` with `batch_size` for mass writes.
- Use `exists()` instead of `count()` or truthiness on a queryset when you only need a yes or no.
- Add indexes for filtered and ordered columns in `Meta.indexes`, and confirm them with `EXPLAIN`.
- Iterate large querysets with `iterator(chunk_size=2000)` to avoid loading everything into memory.
- Paginate every list endpoint (DRF `PageNumberPagination` or `CursorPagination` for large tables).
- Cache expensive results with Redis through `django.core.cache` and set explicit timeouts; use `cache_page` for anonymous pages.
- Use persistent connections with `CONN_MAX_AGE` (for example 60) or a pooler such as PgBouncer; Django 5.1 also supports `"pool": True` in PostgreSQL `OPTIONS` with psycopg 3.
- Serve static files with WhiteNoise or a CDN and enable `ManifestStaticFilesStorage` for cache busting.
- Move slow work to a task queue and return quickly from the request.

## Avoid
- Accessing related objects inside template loops without `select_related` or `prefetch_related`.
- `len(queryset)` to count rows. Use `count()` when you do not need the objects.
- Calling `.all()` then filtering in Python. Filter in the query.
- Running `save()` per row in a loop of thousands. Use bulk operations.
- Unbounded `ORDER BY ?` (`order_by("?")`) on large tables. Pick random ids another way.

## Check
- `django-debug-toolbar` or `django-silk` shows the changed view under a fixed number of queries.
- A test with `django_assert_num_queries` locks the query count for the endpoint.
- `print(queryset.explain(analyze=True))` on PostgreSQL shows an index scan, not a sequential scan, on large tables.
