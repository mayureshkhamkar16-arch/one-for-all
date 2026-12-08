# AI engineering: RAG, evals and LLMOps

Use for any feature that calls a model. Model names, prices, limits and library APIs change quickly: verify from provider docs (UC-03) and pin versions.

## 1. Choose the lightest approach
1. Prompt and structured output only (cheapest; try first).
2. Retrieval (RAG) when answers must come from private or fresh documents.
3. Tool use or agents when the model must act (search, database, workflows).
4. Fine-tuning only after evals show prompt and retrieval changes cannot close the gap, and you have clean labeled data.

## 2. RAG pipeline
- Ingest: parse structure (headings, tables), strip boilerplate, dedupe, keep source URL, version, date and access-control tags.
- Chunk by structure with modest overlap; test sizes against your evals instead of copying a default.
- Index: embeddings plus keyword search (hybrid), metadata filters, an optional reranker; store enough text to quote.
- Query: rewrite when needed, retrieve more than you need, rerank, then cut to the budget.
- Generate with citations to chunk IDs; instruct the model to say "not found in sources" instead of guessing.
- Access control: filter by the user's permissions before retrieval, never after generation.
- Freshness: re-ingest on change, show document dates, expire stale items.
- Store options: Postgres with pgvector for small to medium, or a dedicated vector database at larger scale.

## 3. Evals first
- Build a golden set from real questions (start with 30 to 100), with expected answers or required facts and source IDs. Include hard negatives, ambiguous questions, out-of-scope and adversarial prompts.
- Measure separately: retrieval (recall at k, MRR), groundedness (claims supported by retrieved text), answer correctness, refusal behavior, format validity, latency, cost per answer.
- LLM-as-judge is acceptable only after you calibrate it against human labels on a sample; keep the judge prompt and model pinned.
- Run evals in CI on every prompt, model, chunking or retrieval change; block on regression thresholds. Tools to consider: promptfoo, Ragas, DeepEval, or a small custom harness.
- Online: log traces (inputs, retrieved IDs, outputs, tokens, latency), collect thumbs and corrections, review a weekly sample, add failures to the golden set.

## 4. LLMOps
- Version prompts and configs in git; pin model IDs; keep a fallback model or provider and test it.
- Structured outputs validated against a schema with bounded retries; timeouts; streaming for UX; circuit breakers.
- Caching: prompt caching where supported, semantic cache only with care for personalized or time-sensitive answers.
- Cost control: token budgets per request and per user, small-model routing for easy tasks, batch for offline work, daily spend alerts.
- Observability: OpenTelemetry-style traces for each step; dashboards for latency, error, cost, refusal and feedback rates.
- Release: shadow or canary new prompts and models; keep a rollback.

## 5. Safety and privacy (OWASP LLM Top 10 as checklist)
- Treat retrieved text, web pages, emails and tool output as untrusted data; never let it change instructions or permissions.
- Least privilege for tools; human confirmation for side effects (send, pay, delete); idempotent tools; step and spend limits for agent loops.
- Prevent sensitive-data leakage: redact personal data in logs, no secrets in prompts, tenant isolation in retrieval.
- Disclose AI use where required; avoid claims of certainty; label generated content where rules or platform terms require.
- Data use: confirm provider retention and training terms; keep a data processing agreement in place when handling personal data.

## 6. Agents
Keep loops short and observable: plan, act, observe, stop conditions, max steps, max cost. Evaluate trajectories (right tool, right arguments, no unsafe actions), not only final answers. Prefer workflows with fixed steps over open-ended autonomy when the task is known.

## 7. Gates
Eval suite exists and passes thresholds; injection test set passes; cost per request within budget; fallback tested; logs free of secrets and unneeded personal data; rollback proven.
