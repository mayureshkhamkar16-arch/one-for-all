---
name: on-device-foundation-models
description: Adds on-device language model features to mobile and web apps with availability checks, structured output, fallbacks and privacy-first design.
category: frontend
triggers: [on device ai, foundation models framework, apple intelligence api, gemini nano, local llm app, offline ai feature, private ai]
agents: [ai-engineering-master, mobile-master, security-master]
---
# On-Device Foundation Models in Apps

You ship an AI feature that runs on the user's device when the model is available, returns structured results, degrades gracefully when it is not, and keeps user data local.

## When to use
- Summaries, classification, extraction or short text generation inside an app.
- Privacy or offline use rules out sending text to a server.
- Reducing per-request cloud model costs for simple tasks.
- Evaluating platform models such as Apple's Foundation Models framework, Gemini Nano on supported Android devices, or browser built-in AI APIs.

## Steps
1. Pick tasks that fit small models: short summaries, tagging, extraction into fields, rewriting, and smart replies. Avoid tasks needing broad world knowledge, long documents, or exact facts.
2. Check availability at runtime and design for each outcome: device not eligible, feature turned off by the user, model still downloading, or available. With Apple's framework, read `SystemLanguageModel.default.availability`.
3. Create a session with clear, short instructions and send the user's input separately from instructions:
   ```swift
   import FoundationModels
   let session = LanguageModelSession(instructions: "Summarize the note in two sentences.")
   let response = try await session.respond(to: noteText)
   ```
4. Ask for structured output where the platform supports guided generation (for example `@Generable` types on Apple platforms) instead of parsing free text.
5. Respect limits: small context windows, so chunk or trim input; stream partial results for perceived speed; run one request per session at a time.
6. Handle errors: context too long, unsupported language, guardrail refusals, and cancellation. Show a helpful message and a manual path.
7. Provide a fallback: hide the feature, use a simpler rule-based path, or offer an explicit opt-in cloud model with clear disclosure.
8. Evaluate quality with a fixed set of real-looking inputs per locale; record pass rates before release and after OS updates, since system models change.
9. Keep privacy promises: do not log prompts or outputs with personal data; if any cloud fallback exists, say so in the UI and privacy policy.
10. Label AI-generated content and let users edit or discard it.

## Checks (done when)
- Feature behaves correctly in every availability state, tested on eligible and non-eligible devices.
- Outputs are parsed through structured types or validated before use.
- An evaluation set with pass rates exists for each supported language.
- No prompt or output containing user data is sent off device without explicit consent.
- AI output is clearly labeled and editable.

## Pitfalls
- Assuming the model exists on all devices; many users will not have it.
- Trusting generated facts; small models hallucinate, so avoid factual answers without a source.
- Sending very long input; it exceeds the context window and fails.
- Treating model output as safe HTML or commands; sanitize and validate like any untrusted input.
- Health, legal or financial uses carry risk; add disclaimers and escalate to qualified professionals rather than presenting output as advice.
