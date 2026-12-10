---
description: Hackathon mode. Idea to judged demo inside a time limit (default 48h): timeboxed stages, demo path first, cheap models for grunt work, quick gates, pitch at the end.
---

Load `one-for-all` in HACKATHON mode (reference 60). Idea: $ARGUMENTS

1. `python3 scripts/pipeline.py start "$ARGUMENTS" --mode hackathon --hours 48` (change --hours to the event length).
2. Follow `pipeline.py next` for each stage; respect the timebox it prints. When a timebox ends, cut scope, do not extend.
3. Demo path first, wow moment second, polish last. Commit every hour.
4. Before the deadline: public URL, 90-second backup video, README with screenshots, 3-slide pitch via `/ofa-launch-jury`.
