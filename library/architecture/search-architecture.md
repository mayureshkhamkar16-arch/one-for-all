---
name: search-architecture
description: Designs product search with the right engine, indexing pipeline, relevance tuning and filters; use when database LIKE queries no longer serve users well.
category: architecture
triggers: [search, full text search, search engine, relevance, indexing, faceted search, autocomplete, elasticsearch, opensearch]
agents: [backend-data-master, speed-engineer, seo-playbook]
---
# Architect search

Users find what they want quickly through a search index fed reliably from the source of truth, with relevance tuned against real queries and measured.

## When to use
- `LIKE '%term%'` queries are slow or return poor results.
- Users need typo tolerance, filters, facets, sorting or autocomplete.
- Search results lag behind data changes or show deleted items.
- Search must work across languages.

## Steps
1. Start from requirements: corpus size, query rate, freshness target (seconds or minutes), languages, filters and facets, permissions on results.
2. Pick the simplest engine that fits:
   - Database full text (PostgreSQL `tsvector` with a GIN index, or MySQL FULLTEXT) for modest corpora and simple ranking.
   - A dedicated engine (OpenSearch, Elasticsearch, Solr, Meilisearch, Typesense, or a managed search service) for typo tolerance, facets, large scale or advanced relevance.
   - Vector or hybrid search when semantic matching matters; combine with keyword search for exact terms such as SKUs.
3. Design the document: one denormalised document per searchable entity with only fields needed for matching, filtering, sorting and display. Include `tenant_id` and visibility fields.
4. Mapping: choose analysers per language (stemming, stop words), keyword fields for exact filters and facets, and separate fields for autocomplete (edge n-grams or the engine's suggester).
5. Indexing pipeline: the database stays the source of truth. Changes flow via outbox events or change data capture to an indexer that upserts by id and deletes on removal. Make indexing idempotent and versioned to ignore stale updates.
6. Reindexing: build a new index, backfill, then switch an alias atomically; never rebuild in place. Keep the old index until the new one is verified.
7. Query design: multi-field matching with boosts (title above body), filters applied as non-scoring filters, pagination with search-after cursors for deep pages, and a cap on page size.
8. Security: always apply tenant and permission filters server-side; never pass raw user query DSL to the engine.
9. Relevance: collect a set of real queries with judged good results; measure precision at top results or click-through; change one boost at a time and compare.
10. Operations: monitor query latency p95, indexing lag, error rate and zero-result queries; review zero-result queries weekly for synonyms and content gaps.

## Checks (done when)
- A change in the database appears in search results within the freshness target.
- Deleted or permission-restricted items never appear in results (tested).
- Reindexing switches via alias with no downtime.
- A relevance test set exists and runs before ranking changes ship.
- Dashboards show p95 latency, indexing lag and zero-result rate.

## Pitfalls
- Treating the search index as the source of truth: it must be rebuildable from the database.
- Dual writes from the app to database and index: failures cause drift. Use outbox or change data capture.
- Using one analyser for all languages: stemming in the wrong language hurts recall.
- Deep offset pagination: expensive and unstable. Use cursors and cap depth.
- Exposing the engine directly to browsers: queries can bypass tenant filters. Proxy through your API.
