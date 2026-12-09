# Prompt refinement

Goal: the shortest prompt that keeps every constraint, shaped for the target AI.

## Steps

1. Detect the language. Keep names, error strings and code exact. Write the internal brief in English.
2. Extract intent: outcome, audience, inputs, constraints, acceptance checks.
3. Fill gaps from context (repo, files, earlier messages). Ask only if the answer changes the result.
4. Pick the target format below.
5. Compress: remove politeness, repeated context and vague adjectives. Keep numbers, limits and acceptance checks. Never drop a constraint.
6. Emit. Show the refined prompt only when the user asks or when it is meant for another AI.

## Universal skeleton

Role (one line), Context, Task, Constraints, Output format, Examples (only if they change the output), Success check. Put long reference material first and the task last; Anthropic reports that placing the query at the end can improve quality by up to 30 percent in its tests.

## Target adapters

Vendor guidance changes. Check the vendor's current prompting page when it matters.

**Claude.** Wrap each content type in its own XML tag with consistent names, such as `<instructions>`, `<context>`, `<input>`. Put examples in `<example>` tags. State the output format. Use numbered steps when order matters. Explain why a rule exists. Prefer positive framing ("write flowing prose") over prohibitions. Test with this rule: a colleague with no context should be able to follow the prompt. Newer Claude models have model-specific prompting pages; read the one for the model in use.

**GPT (OpenAI).** Remove vague or conflicting instructions, since the model follows instructions closely and conflicts hurt. Set reasoning effort to match the task (the GPT-5 family accepts minimal, low, medium, high; use higher for complex work, lower if it overthinks). Set verbosity deliberately. XML-like delimiters help structure. For reasoning and tool-calling flows, OpenAI recommends the Responses API. State when the agent should act without asking and when it should check in.

**Gemini.** Give clear, specific instructions and explicit constraints. Include few-shot examples, since Google recommends them. A workable order is context, examples, constraints, output format, then a short recap of the key constraints. For complex JSON use the structured output feature instead of describing the schema in prose. Use system instructions for the persona.

**Other or open models.** Markdown headers, explicit output format, short instructions, one or two examples, low ambiguity.

**Image, video, audio.** Subject, style, composition, lighting, camera or tempo, negative constraints, aspect ratio. Use a dedicated prompt skill if installed.

## Voice input

Transcripts contain errors. Echo back numbers, product names and homophones before acting on them.

## Quality check

The refined prompt has one goal, testable acceptance checks, no contradictions, and is shorter than a rambling original.

## Always-on intake with prompt-forge

Every request, whatever its quality, passes through `prompt-forge` before any other agent starts. People send one-word asks, long rambles, mixed languages, voice transcripts and contradictory instructions; the pipeline needs one clean brief so the AI can act without guessing.

Procedure:
1. Classify the prompt: clear, vague, overloaded (several tasks), contradictory, missing context, non-English or mixed language, voice transcript, pasted error or log, or a prompt written for another AI.
2. Repair by class:

| Class | Repair |
|---|---|
| vague ("make it better") | pick the most likely goal from context (repo, files, earlier turns), state it as an assumption, and list at most 3 questions that would change the result |
| overloaded | split into numbered tasks with an order and an owner field each; keep the owner's priorities |
| contradictory | name the conflict in one line, propose the resolution that keeps the owner's stated priority, ask only if both readings are costly |
| missing context | fetch it (read the repo, search, open the link) before asking; ask only for facts nobody else holds |
| mixed language | keep names, strings and code exact; write the brief in English; reply in the owner's language |
| voice transcript | echo back numbers, names and homophones |
| pasted error | extract the first real error, the command that produced it, and the environment |
| prompt for another AI | hand to `prompt-forge` fully: 5-part format adapted to that model |

3. Write `.ofa/brief.md` with these fields: goal, audience, inputs, constraints, acceptance checks (testable), non-goals, assumptions, open questions, target stack and market, deadline.
4. Pass the brief, not the raw message, to every later agent. Keep the raw message in `.ofa/raw-request.md` so nothing is lost.
5. Show the brief to the owner only when the assumptions change cost, scope or risk; otherwise proceed and list the assumptions in the delivery.
6. Never drop a constraint, name, number or deadline the owner wrote. Compression removes filler, not facts.
