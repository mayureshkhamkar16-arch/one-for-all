---
description: One command for anyone, no coding knowledge needed. Type or speak the idea in any language, even broken; OFA researches first, asks every open question once in one message, then runs the whole pipeline to a shipped product.
---

Load `one-for-all`. Idea: $ARGUMENTS

1. `python3 scripts/pipeline.py start "$ARGUMENTS"`.
2. INTAKE: detect the language; if it is a voice note or video, transcribe first (references/19). Reply in the user's language.
3. REFINE: `prompt-forge` turns the idea into a draft `.ofa/brief.md`. No questions yet.
3b. RESEARCH, then GRILL (AG1): one message with every open decision, numbered and grouped by stage, each with a recommended answer. The user answers any, says "yes" to accept the rest, or skips one until the stage that needs it. Save the answers to `.ofa/decisions.md`, finalise the brief, and never ask a settled question again.
4. Loop: `python3 scripts/pipeline.py next`, do the stage with the named agents, `python3 scripts/pipeline.py done`. Stop for the user at AG1, AG2 (plan and preview) and AG3 (design).
5. Explain every step in plain words. No jargon without a one-line meaning.
