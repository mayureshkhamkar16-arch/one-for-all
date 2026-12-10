# Launch copy for one-for-all 3.0

## Single post (X, Threads, Bluesky)

I built one Claude Code skill that takes a broken idea, in any language, to a tested, deployable product.

It refines the prompt, plans with UML, designs without the AI look, writes reusable code, then sends 200 simulated users at it (bug bounty hunters, pentesters, load bots) and fixes what breaks.

Zero dependencies. MIT.
github.com/mayureshkhamkar16-arch/one-for-all

## Thread

1/ Vibe coders do not test. So I made the skill test for them.

one-for-all 3.0: one command, `/ofa-go <idea>`, from a rough idea (Hindi, broken English, a voice note) to a shipped product. Every stage is gated.

2/ The 200-persona swarm. Customers, screen-reader users, phones on 3G, RTL readers, QA testers, bug bounty hunters, pentesters, load bots, chaos agents.

Headers, exposed .env, CORS, XSS, SQLi, SSTI, traversal, open redirect, rate limits, p95 latency, a11y, SEO. Scored report, fix queue, auto-fix, re-run.

3/ A slop gate that needs no AI to judge AI slop. Purple gradients, gradient headlines, eyebrow-label spam, `transition: all`, blocked zoom, swallowed errors, hardcoded secrets, pass-through wrappers, and a copy-paste detector that forces code reuse.

First run on its own repo: it found a real swallowed exception and a duplicated parser. Both fixed.

4/ One project brain. An Obsidian-ready vault with a code import graph and the preferences you state. A new session loads 30 lines, not your whole history.

5/ Token economy without quality loss. Logs and JSON are squeezed before the model reads them; errors and security lines stay verbatim; deliverables are never compressed. If you use caveman, ponytail or headroom, it wires them in.

6/ Hackathon mode. `/ofa-hack <idea>` timeboxes the whole pipeline to 48 hours: demo path first, wow moment second, pitch at the end.

7/ Proof you can run: 138 tests, 474/474 suite checks, routing recall 1.0. Markdown plus the Python standard library. Works in Claude Code, Codex, Gemini CLI, Cursor and more.

github.com/mayureshkhamkar16-arch/one-for-all

## Show HN title

Show HN: One Claude Code skill from idea to tested product, with a 200-persona test swarm
