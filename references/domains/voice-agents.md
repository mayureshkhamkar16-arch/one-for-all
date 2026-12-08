# Real-time voice agents

Providers and model names change fast; verify current capabilities, latency and prices (UC-03). Examples to evaluate: ElevenLabs Agents, OpenAI Realtime, LiveKit Agents, Vapi, Twilio for telephony.

## 1. Architecture choices
- Cascaded pipeline: speech-to-text, then language model, then text-to-speech. Flexible, easy to inspect and test, more latency.
- Speech-to-speech realtime models: lower latency and natural turn-taking, less control over each stage.
- Transport: WebRTC for apps and web, SIP or PSTN for phone calls. Phone audio is narrowband; test recognition on real phone audio.

## 2. Conversation design
Persona and scope, greeting that states it is an automated assistant where required, short turns, confirm critical data by reading it back (digits, dates, amounts, names, spellings), explicit handoff to a human, graceful failure lines, silence and no-input handling, barge-in support, DTMF fallback.

## 3. Engineering rules
- Latency budget per turn measured end to end (voice activity detection, recognition, model, synthesis, network). Stream every stage; keep prompts and tool calls short; cache static prompts.
- Turn-taking: tuned voice activity detection, interruption handling that cancels speech output immediately, echo cancellation.
- Tools: idempotent, with spoken confirmation before side effects (booking, payment, cancellation); timeouts with spoken filler.
- Reliability: provider fallback, reconnect logic, call recording of metadata, alerting on failure rates.
- Languages and accents: test each target language and dialect; set recognition language hints; text normalization for numbers, currencies and names.
- Cost: price per minute across telephony, recognition, model and synthesis; set per-call limits.

## 4. Law and ethics (guidance, verify per market)
Consent for recording and for outbound calls (do-not-call lists, calling-hour rules, telemarketing registration rules in several countries), disclosure of automation, no impersonation of real people, voice cloning only with documented consent, secure storage and retention of recordings and transcripts, special handling for payment card numbers spoken on calls (avoid capturing them; use secure payment flows), accessibility alternatives.

## 5. Testing
Scripted conversations and simulated callers with noise, accents, interruptions and silence; metrics: task success, word error rate on key entities, latency percentiles, handoff rate, user satisfaction; regression suite per prompt and model change; red-team calls for prompt injection by voice.
