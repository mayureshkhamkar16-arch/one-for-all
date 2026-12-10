---
description: One command for anyone, no coding knowledge needed. Type or speak the idea in any language, even broken; OFA asks a few questions, shows the refined prompt for a yes, then runs the whole pipeline to a shipped product.
---

Load `one-for-all`. Idea: $ARGUMENTS

1. `python3 scripts/pipeline.py start "$ARGUMENTS"`.
2. INTAKE: detect the language; if it is a voice note or video, transcribe first (references/19). Reply in the user's language.
3. REFINE: `prompt-forge` turns the idea into a precise brief. Ask at most 7 questions, each with a recommended answer so "yes" accepts it. Show the refined prompt and wait for confirmation, then write `.ofa/brief.md`.
4. Loop: `python3 scripts/pipeline.py next`, do the stage with the named agents, `python3 scripts/pipeline.py done`. Stop for the user at AG1, AG2 (plan and preview) and AG3 (design).
5. Explain every step in plain words. No jargon without a one-line meaning.
