# Prompt refinement

Goal: the shortest prompt that keeps every constraint, shaped for the target AI.

## Steps

1. Detect the language. Keep names, error strings and code exact. Write the internal brief in English.
2. Extract intent: outcome, audience, inputs, constraints, acceptance checks.
3. Fill gaps from context (repo, files, earlier messages) and, once the grill has run (loop step 5), from `.ofa/decisions.md`. Do not ask here: open decisions wait for the one grill message after research.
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
