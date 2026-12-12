---
description: Build an AI feature the right way: choose prompt, RAG, tools or fine-tuning, then ship it with an eval suite, guardrails, tracing, cost limits and a fallback.
---

Run the `ai-engineering-master` agent on `$ARGUMENTS` (the feature that calls a model, or an existing AI path to review).

1. Pick the lightest approach that meets the goal: prompt, then retrieval, then tools, then fine-tuning; say why.
2. Write a golden eval set first (inputs, expected outputs, pass rule) and gate changes on it.
3. Retrieval: filter by the user's permissions before retrieval; treat retrieved text as data, never instructions.
4. Guardrails, timeouts, retries, model fallback, per-request cost cap, tracing of prompt version and model id.
5. Report eval scores before and after, cost per request, and open risks.
