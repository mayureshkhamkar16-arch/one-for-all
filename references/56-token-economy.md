# 56: Token economy (cut what the model reads, never what the user gets)

Entry: `python3 scripts/token_saver.py <detect|squeeze|plan>`. Command: `/ofa-squeeze`.

## Rule zero

Savings come from what enters the context window: logs, JSON, stack traces, agent handoffs, re-reads. Deliverables (plans, code, tests, legal text, security findings, public copy, final summary) are never compressed. If a saving would lower output quality, skip the saving.

## Stage map (`token_saver.py plan`)

| Stage or artifact | Style | Why |
|---|---|---|
| intake notes, research notes | compressed (caveman density) | only the model reads them |
| tool output: logs, test runs, JSON, traces | squeezed | the largest token sink in agent work |
| agent to agent handoffs | compressed, schema-shaped JSON | the next agent needs facts, not prose |
| plans, specs, ADRs | full | the user signs them |
| source code and tests | full, ponytail-sized | small diffs, never truncated code |
| legal text, security findings | full, verbatim | precision is the product |
| public copy and docs | full, impeccable style | readers outside the session |
| final delivery summary | combo style (reference 24) | answer first, skipped and risk lines |

## Auto-wire external savers

`token_saver.py detect` looks for caveman, ponytail, i-have-adhd and headroom under `~/.claude/skills`, `~/.claude/plugins` and `<project>/.claude/skills`. Installed ones are used as-is. Missing ones fall back to the bundled styles in reference 24, so the user never has to install anything.

## Squeeze contract

Pipe any large tool output through `token_saver.py squeeze - --stats` before reading it.

- Lines matching error, fail, exception, traceback, warn, denied, refused, fatal, panic, critical, vulnerab, CVE, S1, S2, assert, segfault, timeout, not found, undefined are kept verbatim and never folded.
- Exact repeats become `line  (xN)`. Runs of 4+ lines that differ only in numbers become first, `... N similar lines ...`, last.
- Tracebacks keep the first 2 and last 6 frames.
- JSON arrays keep the first N items plus `{"_omitted_items": n}`; long strings are cut unless they hold a keep word.
- Over the cap: head 30 percent, every kept line from the middle, tail 50 percent.

## Promises (from rtk-ai/rtk, Apache-2.0 CLI)

- Never worse than raw: when squeezing would not shrink the output, the raw text is returned.
- Nothing hidden: the full output is saved to `.ofa/raw/<hash>.log` and the squeezed view ends with its path. `--no-raw` opts out.
- Never blocks: on any parse failure, fall back to plain-text squeezing or raw output.
- If `rtk` is installed (`rtk init -g`), `token_saver.py detect` reports it; let it compress shell output at the hook level and use `squeeze` for everything else. Savings in command output are not savings in total cost; measure both.

## Budgets

| Work | Budget |
|---|---|
| quick fact | 1 search |
| design research | 5 to 8 sources |
| deep competitive research | 10 to 20 sources |
| any single tool output read raw | 200 lines, else squeeze |
| agent handoff | 40 lines of JSON |

## Do not

- Do not squeeze source files you are about to edit; read the exact lines instead.
- Do not squeeze security scanner output before triage writes the findings list.
- Do not summarize a legal clause; quote it.
