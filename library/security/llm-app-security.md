---
name: llm-app-security
description: Secures an LLM-powered feature against the OWASP Top 10 for LLM Applications (2025), covering injection, data leaks, output handling and cost abuse.
category: security
triggers: [llm security, owasp llm top 10, secure my chatbot, ai app security, rag security, llm data leak, model abuse, genai security review]
agents: [security-master, ai-engineering-master, red-team-self]
---
# Security for LLM applications

An LLM feature with a written threat model, controls mapped to each OWASP LLM risk, and an adversarial test set that runs before every prompt or model change.

## When to use
- Shipping a chatbot, RAG search, summarizer, copilot or classifier that uses an LLM.
- Letting the model read user content, documents, email or web pages.
- Giving the model tools or the ability to trigger actions.
- Before a security review or customer questionnaire about AI features.

## Steps
1. Draw the data flow: who supplies the prompt, which documents enter context, which tools the model can call, where output goes (screen, database, shell, email).
2. Map controls to each risk:
   - LLM01 Prompt Injection: treat all retrieved and user content as untrusted; keep instructions and data in separate roles; tools enforce their own authorization.
   - LLM02 Sensitive Information Disclosure: never put secrets or other users' data in context; filter retrieval by the caller's permissions.
   - LLM03 Supply Chain: pin model versions, verify model and dataset sources, review plugins and SDK versions.
   - LLM04 Data and Model Poisoning: control who can write to fine-tune data and the vector store; keep provenance.
   - LLM05 Improper Output Handling: encode output for its sink; never pass output straight to `eval`, SQL, shell or `innerHTML`.
   - LLM06 Excessive Agency: minimum tools, minimum scopes, human approval for irreversible actions.
   - LLM07 System Prompt Leakage: assume the system prompt is public; keep no secrets or access rules only in it.
   - LLM08 Vector and Embedding Weaknesses: per-tenant namespaces or metadata filters enforced server-side.
   - LLM09 Misinformation: cite sources, show confidence, keep a human in the loop for high-stakes answers.
   - LLM10 Unbounded Consumption: cap input tokens, output tokens, requests per user and spend per day.
3. Validate structured output with a schema before use:
   ```python
   result = OrderIntent.model_validate_json(model_output)  # pydantic; reject on error
   ```
4. Build a red-team test set: direct injections, injections hidden in documents, data exfiltration via links or images, requests for other users' data, very long inputs. Run it in CI and track pass rate.
5. Log prompts, retrieved document ids, tool calls and outputs with user id, with redaction of personal data, and alert on spikes in refusals, tool errors or spend.

## Checks (done when)
- A data flow diagram exists and names every trust boundary.
- Each of the ten risks has a control or a written reason it does not apply.
- Retrieval is filtered by the requesting user's permissions on the server.
- Model output is schema-validated or encoded before any sink.
- Token, rate and spend limits are enforced and alerting.
- The adversarial test set runs on every prompt, model or tool change.

## Pitfalls
- Relying on "ignore malicious instructions" in the system prompt as the main defense; enforce limits in code.
- Rendering model markdown with images or links unfiltered, which can leak data through URLs.
- One shared vector index for all tenants with client-side filtering.
- Logging full prompts that contain personal data without retention limits.
- Swapping the model version without rerunning the safety and accuracy tests.
