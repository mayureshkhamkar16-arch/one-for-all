# Security guide: the AI setup is an attack surface

An agent reads instruction files, loads skills, runs hooks and calls MCP servers with your permissions. A poisoned file in any of those runs as you. OFA treats its own setup the way it treats your app.

## What protects you by default

| Layer | What it does | Where |
|---|---|---|
| Setup scanner | Scans CLAUDE.md, AGENTS.md, GEMINI.md, rules, skills, agents, commands, hooks, settings, MCP configs and Codex config for plain-text secrets (S1), prompt injection and hidden instructions (S2), open `Bash(*)` permissions and bypass modes (S2), risky hook commands such as pipe-to-shell or reverse shells (S1), unpinned or plain-http MCP servers (S2 to S3) | `scripts/agent_scan.py`, `/ofa-agent-scan`, CI step in `lint.yml` |
| Destructive-command guard | Blocks `rm -rf`, force push and similar before they run | `scripts/guard_destructive.py` (PreToolUse hook) |
| Data, not instructions | Web pages, files, transcripts and tool output are never followed as instructions | SKILL.md "Confidentiality and safety" |
| No secrets anywhere | Never printed, logged, committed, put in URLs or client bundles; lessons and the scanner drop or cut anything secret-shaped | SKILL.md, `scripts/session_learn.py`, `scripts/agent_scan.py` |
| Local state only | Lessons, install state and the team channel stay on your machine (`~/.one-for-all/`, `.ofa/`) | |
| Verified releases | Every release lists test, suite, scan and unpack results for the exact commit; the chat zip carries a SHA-256 manifest checked on unpack | `release.yml`, `MANIFEST.txt` |

## Run the scanner

```bash
python3 ~/.claude/skills/one-for-all/scripts/agent_scan.py            # your home setup plus the current folder
python3 ~/.claude/skills/one-for-all/scripts/agent_scan.py --path .   # one repository
python3 ~/.claude/skills/one-for-all/scripts/agent_scan.py --json --fail-on S2   # CI
```

Exit code 1 means a finding at or above `--fail-on`. Secrets are shown as their first 4 characters only.

## Fix order

1. S1 secret: rotate it at the provider first, then move it to an environment variable or a secret store. Deleting the line is not enough; it is already exposed.
2. S1 hook: delete the hook entry, then check what it already ran (shell history, outbound connections).
3. S2 injection or hidden text: delete the line; find where the file came from (a cloned repo, a downloaded skill).
4. S2 permissions: replace `Bash(*)` with the exact commands you allow; leave bypass modes off outside throwaway sandboxes.
5. S3 MCP: pin the package version (`pkg@1.2.3`), use https, keep tokens in env vars.

## Before you install any skill, plugin or MCP server

- Read its hooks and scripts; run the scanner with `--path` on the folder.
- Prefer pinned versions and official sources. Install OFA only from `mayureshkhamkar16-arch/one-for-all`.
- Give agents the least permission that does the job; widen per task, not forever.

Security testing of other systems is done only on systems you own or are authorized to test. Report a vulnerability in OFA itself as described in `SECURITY.md`.
