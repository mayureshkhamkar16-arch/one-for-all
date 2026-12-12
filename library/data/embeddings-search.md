---
name: embeddings-search
description: Builds semantic search with text embeddings, choosing a model, normalizing vectors, indexing for nearest neighbors and evaluating relevance on real queries.
category: data
triggers: [embeddings, semantic search, vector search, similarity search, cosine similarity, ann index, sentence embeddings, hnsw]
agents: [ai-engineering-master, backend-data-master, speed-engineer]
---
# Semantic search with embeddings

A search feature that returns relevant results for paraphrased queries, with measured quality, predictable latency and a plan for model upgrades.

## When to use
- Keyword search misses results that use different words for the same idea.
- Finding similar items, duplicates or related tickets.
- Powering retrieval for RAG.
- Clustering or classifying short texts by meaning.

## Steps
1. Build an eval set: 50 to 200 real queries with the documents that should rank high. Include exact identifier queries and queries in every language you support.
2. Choose an embedding model by testing 2 to 3 candidates on your eval set, considering languages, max input length, dimensions (storage cost), hosting (API vs self-hosted), and price. Public leaderboards are a starting point, not a decision.
3. Prepare text the same way at index and query time: clean markup, keep titles, and chunk long documents. Some models expect different prefixes or task types for queries and documents; follow the model's documentation.
4. Normalize vectors to unit length and use cosine or inner product consistently. Store the model name and version with every vector.
5. Index: exact (brute force) search is fine up to roughly hundreds of thousands of vectors; beyond that use approximate nearest neighbor indexes such as HNSW or IVF. Tune recall vs latency (for HNSW, `ef_search` at query time and `M`, `ef_construction` at build) against exact search results.
6. Combine with filters (tenant, language, date) in the same query, and check that filtering does not drop recall when filters are very selective.
7. Hybrid ranking: merge vector results with keyword (BM25) results using reciprocal rank fusion; optionally rerank the top 50 with a cross-encoder.
8. Measure recall at k, MRR or NDCG at 10, and p95 latency. Record results per model and index setting.
9. Model upgrades: embeddings from different models are not comparable. Re-embed the whole corpus into a new index, evaluate, then switch traffic; keep the old index until rollback is not needed.
10. Cost: batch embedding calls, cache embeddings by content hash, and re-embed only changed documents.

## Checks (done when)
- Eval results (recall at 10, MRR) are recorded for the chosen model and index settings.
- ANN recall versus exact search is measured and above the agreed threshold (for example 0.95).
- Every stored vector has model and version metadata.
- Identifier and exact-phrase queries still work (hybrid or keyword fallback).
- p95 query latency meets the target at production corpus size.

## Pitfalls
- Mixing vectors from two models or versions in one index returns nonsense neighbors.
- Forgetting normalization when the index uses inner product distorts rankings.
- Embedding very long documents as one vector blurs meaning; chunk them.
- Similarity thresholds copied from another model; calibrate thresholds per model on your data.
- Treating high cosine similarity as proof of relevance; always validate on labeled queries.
