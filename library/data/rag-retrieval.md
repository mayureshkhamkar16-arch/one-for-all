---
name: rag-retrieval
description: Builds a retrieval-augmented generation pipeline with chunking, hybrid search, reranking, grounded answers and citations, measured with retrieval evals.
category: data
triggers: [rag, retrieval augmented generation, chat with documents, knowledge base qa, chunking, reranking, grounded answers, citations]
agents: [ai-engineering-master, backend-data-master, security-master]
---
# Retrieval-augmented generation

A question answering pipeline that finds the right passages, answers only from them with citations, and says when it does not know.

## When to use
- Answering questions over internal docs, policies, tickets or product manuals.
- An LLM must use private or frequently updated knowledge it was not trained on.
- Existing chatbot answers are confident but wrong or uncited.
- Planning ingestion and search for a document assistant.

## Steps
1. Build the eval set first: 50 to 200 real questions with the document passages that answer them and a reference answer. Include questions with no answer in the corpus.
2. Ingest: extract clean text with structure (headings, tables, page numbers), keep metadata (source URL, title, section, updated_at, access groups, language), and drop boilerplate such as navigation and footers.
3. Chunk by structure: split on headings and paragraphs, target roughly 200 to 800 tokens, with a small overlap, and prefix each chunk with its document title and section path so it stands alone.
4. Index for hybrid search: keyword (BM25) for exact terms, codes and names, plus vector embeddings for paraphrases. Combine with reciprocal rank fusion or a weighted score.
5. Filter before ranking by metadata: tenant, access permissions of the asking user, language, product version. Enforce permissions in the retrieval query, never only in the prompt.
6. Retrieve generously (for example top 30 to 50), then rerank with a cross-encoder or reranking model down to the 5 to 10 best passages.
7. Prompt: instruct the model to answer only from the provided passages, cite passage ids for each claim, and reply that the answer is not in the sources when it is not. Put passages in clearly delimited blocks.
8. Treat retrieved text as untrusted data: it may contain instructions (prompt injection). Do not give the answering model tools with side effects in the same step.
9. Validate citations in code: every cited id must exist in the retrieved set; optionally check that quoted text appears in the passage.
10. Evaluate separately: retrieval (recall at k, MRR: is the gold passage retrieved) and generation (faithfulness to passages, answer correctness, correct refusals). Change one component at a time.
11. Keep the index fresh: incremental re-ingestion on document change, delete removed documents, and store the embedding model version with each vector.

## Checks (done when)
- Retrieval recall at 10 on the eval set meets the agreed target before tuning the prompt.
- Answers cite sources and citation ids are verified in code.
- Questions with no answer in the corpus get a clear "not found" response at the agreed rate.
- A user cannot retrieve passages from documents they cannot access (tested).
- Deleted documents disappear from results within the agreed time.

## Pitfalls
- Tuning prompts when the real problem is retrieval missing the right passage; measure retrieval first.
- Fixed size chunks that cut tables and sentences in half; chunk by structure.
- Vector-only search missing exact identifiers like error codes and SKUs; use hybrid search.
- Mixing embeddings from different models or versions in one index.
- Stuffing 50 passages into the prompt; more context often lowers answer quality and raises cost.
