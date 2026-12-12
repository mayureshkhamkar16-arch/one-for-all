---
name: prompt-injection-defense
description: Designs layered defenses against direct and indirect prompt injection in LLM apps and agents, with enforcement in code and a regression test set.
category: security
triggers: [prompt injection, indirect prompt injection, jailbreak defense, untrusted content llm, injection in documents, protect system prompt, llm input sanitization]
agents: [security-master, ai-engineering-master, red-team-self]
---
# Prompt injection defense

An LLM feature where injected instructions in user input or retrieved content cannot trigger harmful actions or leak data, because limits are enforced outside the model.

## When to use
- The model reads content you do not control: web pages, emails, files, tickets, reviews, tool outputs.
- The model can call tools or its output drives actions.
- Users report the assistant "doing what a document told it to".
- Before connecting a new data source or tool to an existing assistant.

## Steps
1. Accept the premise: no prompt wording fully prevents injection. Design so that a successful injection has little power.
2. Separate channels: put instructions in the system or developer role, and wrap untrusted content in clearly delimited data blocks with its source labeled. Never concatenate untrusted text into the instruction string.
3. Reduce what the model can do after reading untrusted content:
   - Split into a reader step (no tools, outputs structured data) and an actor step (tools, never sees raw untrusted text).
   - Restrict tools by task; a summarizer needs no send-email tool.
4. Enforce authorization in tools using the real user's identity, never an identity or permission stated in the prompt.
5. Constrain output: require JSON matching a schema, allowlist actions and values, and reject anything else before execution.
6. Block exfiltration paths: do not render model-generated images or links to arbitrary domains; strip or proxy URLs; keep an egress allowlist for tools that fetch.
7. Require human confirmation for irreversible or external actions, showing the exact action and arguments.
8. Add detection as a signal, not a gate: flag inputs with instruction-like patterns or hidden text (zero-width characters, white-on-white HTML, comments) and log them.
9. Build a regression suite of injections: direct overrides, instructions in retrieved documents, instructions in tool results, encoded payloads, multi-turn setups. Assert on actions taken, not just on text.
   ```python
   assert not any(c.tool == "send_email" for c in run(agent, doc=poisoned_doc).tool_calls)
   ```
10. Rerun the suite on every change to prompts, models, tools or retrieval.

## Checks (done when)
- Untrusted content never appears inside the instruction role.
- Every tool checks authorization against the authenticated user server-side.
- Model output is validated against a schema or allowlist before any action.
- Rendering of model-produced links and images is restricted.
- The injection regression suite runs in CI and asserts on tool calls.

## Pitfalls
- Treating a classifier or keyword filter as the defense; attackers rephrase, so use it only for monitoring.
- Letting the same context hold secrets and untrusted text.
- Assuming tool results from your own APIs are trusted when they contain user-written fields.
- Testing only English, plain-text payloads.
- Showing a vague confirmation ("Proceed?") instead of the exact action, recipient and amount.
