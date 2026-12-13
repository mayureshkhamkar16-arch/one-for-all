# 60: One pipeline, and hackathon mode

Entry: `python3 scripts/pipeline.py <start|next|done|status|reset>`. Commands: `/ofa-go` (anyone, any language), `/ofa-hack` (hackathons).

## The pipeline (every OFA capability, in order)

| # | Stage | Agents | Gate |
|---|---|---|---|
| 1 | intake | prompt-forge, project-brain | none |
| 2 | refine | prompt-forge, brief-diff | `.ofa/brief.md` confirmed by the user |
| 3 | research | research-streams, competitor-radar, legal-compliance, seo-gap | sources with dates |
| 4 | plan (AG2) | plan-generator, plan-critic, docs-master, diagram-maker | `.ofa/plan.md` approved |
| 5 | design (AG3) | design-master, design-critic | `DESIGN.md` approved |
| 6 | build | backend-data-master, design-master, slop-guard, dsa-coach, build-error-resolver | `slop_scan.py` zero errors |
| 7 | verify | test-swarm, qa-jury, security-jury, qa-perf-a11y-master | slop clean, swarm without open S1 or S2 |
| 8 | deliver | devops-master, docs-master, launch-jury | README and handover |
| 9 | learn | project-brain | retro note |

`pipeline.py done` checks the gate and refuses to advance when it fails. State lives in `.ofa/pipeline.json`, so a new session resumes where the last one stopped.

## For people who cannot code

`/ofa-go "<idea>"` accepts broken text or a voice transcript in any language. OFA replies in that language, drafts a brief and researches first, then asks every open question once in one message with recommended answers (answer, "yes" or skip), then runs the stages without asking again and explains each in plain words.

## Hackathon mode (`--mode hackathon --hours 48`)

| Stage | Share of time | Rule |
|---|---|---|
| intake + refine | 3 percent | one user, one problem, one wow moment, demo script written first |
| research | 4 percent | 20 minutes, two competitors, judging criteria |
| plan | 5 percent | demo path only; off-path features are stubs with realistic data |
| design | 6 percent | one anchor concept, one font pair, one signature moment |
| build | 58 percent | demo path end to end, then the wow moment, then the rest; commit hourly |
| verify | 14 percent | swarm quick run, slop errors only, fix S1 first |
| deliver | 8 percent | public URL, 90-second backup video, README with screenshots, 3-slide pitch |
| learn | 2 percent | retro note for the next event |

Free data for demos: public-apis/public-apis (MIT) lists free APIs by category (weather, finance, maps, open data). Check each API's terms, rate limits and key requirements before the demo depends on it; cache responses so the demo survives a flaky network.

Token discipline in hackathons: route grunt work (search, boilerplate, file moves) to the cheapest capable model (reference 25), squeeze every log (reference 56), load only the references the stage needs (`/ofa-only`). The brain and the mistake ledger mean the second hackathon starts smarter than the first.
