---
name: vector-database-choice
description: Chooses a vector store for embeddings search by testing scale, filtering, latency, cost and operations needs, often starting with an existing database.
category: data
triggers: [vector database, pgvector, vector store, choose vector db, qdrant, weaviate, milvus, opensearch knn]
agents: [backend-data-master, archify, cloud-finops-master]
---
# Choosing a vector database

A vector storage choice backed by a benchmark on your data and queries, with the simplest option that meets recall, latency, filtering and cost targets.

## When to use
- Adding embeddings search or RAG to a product.
- An existing vector setup is slow, costly or hard to operate.
- Comparing managed services with self-hosted engines or database extensions.
- Planning growth from thousands to hundreds of millions of vectors.

## Steps
1. Write requirements: number of vectors now and in 2 years, dimensions, queries per second, p95 latency target, recall target versus exact search, update rate, metadata filters (tenant, permissions, dates), hybrid keyword needs, multi-tenancy, data residency and backup needs.
2. Start with what you run already:
   - Postgres with the pgvector extension: vectors next to relational data, transactions, joins and row level security. Supports HNSW and IVFFlat indexes. Good default up to millions of vectors for many teams.
   - Search engines you already use (OpenSearch, Elasticsearch) offer vector fields plus strong keyword search for hybrid ranking.
   - Your cloud provider's database or search services may include vector search.
3. Consider dedicated vector databases (for example Qdrant, Weaviate, Milvus, or managed services) when scale, filtered search performance, or features like quantization and sharding exceed what the existing stack handles.
4. Benchmark on your data: load a realistic sample (ideally full size), run your real queries with filters, and measure recall at k against exact search, p50 and p95 latency, throughput, index build time, memory use and cost per month.
5. Test filters specifically: highly selective filters (one tenant among thousands) can collapse recall or latency in some ANN implementations. Check pre-filtering behavior.
6. Plan memory: HNSW indexes are memory heavy. Estimate raw size as vectors times dimensions times 4 bytes for float32, plus index overhead; consider lower precision or quantization if recall holds.
7. Operations: backups and restore time, replication, upgrades, monitoring, access control, encryption, and region availability for data residency.
8. Keep an abstraction thin: store source text and metadata in your primary database so you can re-embed and migrate vector stores without data loss.
9. Decide with a short decision record listing requirements, benchmark results, cost, and the exit plan.

## Checks (done when)
- Requirements are written with numbers.
- Benchmark results on real data cover recall, latency with filters, memory and cost.
- Chosen option meets targets at projected 2-year scale or has a scaling plan.
- Backup and restore were tested.
- Decision record exists with the migration or exit path.

## Pitfalls
- Adding a new database for a few hundred thousand vectors that pgvector or the current search engine handles fine.
- Benchmarking without filters, then discovering filtered queries are slow in production.
- Comparing vendors on default settings; tune index parameters for each before comparing.
- Storing vectors as the only copy of content; always keep source text to re-embed.
- Ignoring tenant isolation; enforce access filters on the server side in every query.
