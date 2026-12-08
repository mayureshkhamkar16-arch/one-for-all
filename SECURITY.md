# Security Policy

## Supported Versions

| Version       | Supported            |
| ------------- | -------------------- |
| 2.4.x         | Full support         |
| 2.3.x         | Critical fixes only  |
| < 2.3         | Not supported        |

Security fixes land on `main` first. Backports are best-effort and only for currently supported release lines.

## Reporting a Vulnerability

Use GitHub private vulnerability reporting whenever possible. It reaches the maintainer directly:

https://github.com/mayureshkhamkar16-arch/one-for-all/security/advisories/new

You can also email `mayureshkhamkar16@gmail.com` with the subject starting `[OFA security]`.

Do not open a public GitHub issue for security vulnerabilities.

Include:

- affected file, package, version, commit, and install path
- steps to reproduce from a clean install
- expected impact and affected trust boundary
- whether exploitation requires local shell access, a malicious repo, a malicious package, a remote unauthenticated actor, or maintainer credentials
- any PoC logs with tokens, keys, local paths, and private data redacted

Expected response:

- Acknowledgment: within 72 hours
- Initial assessment: within 7 days
- Critical fix or mitigation target: within 14 days when the report affects a supported release and crosses a real trust boundary
- Coordinated disclosure: before public advisory publication

If a report is declined, you will get an explanation whether it is not reproducible, out of scope, already fixed, or needs a stronger attack path.

## Scope

This policy covers:

- the `mayureshkhamkar16-arch/one-for-all` repository
- the one-for-all Claude Code plugin
- OFA agents, commands, hooks, scripts, references, and plugin surfaces shipped from this repository
- GitHub Actions workflows and release automation in this repository
- the install flows documented in `README.md` (plugin marketplace, zip, tarball)

## Official Distribution Surfaces

Official OFA surfaces are:

- GitHub repo: https://github.com/mayureshkhamkar16-arch/one-for-all
- Plugin marketplace slug: `one-for-all@one-for-all`
- Release tarballs on the repository's Releases page

Treat any package or install source not listed here as unofficial until verified. Do not install mirrors with similar names unless this repository explicitly documents them as official.

## Out of Scope

Reports are usually out of scope when they only show:

- local command execution where the user already controls the local shell and no higher-privilege trust boundary is crossed
- screenshots, stale line numbers, or reports that do not reproduce on the current `main`
- self-XSS or social engineering with no repository-controlled exploit path
- vulnerabilities in third-party packages unless OFA pins, installs, or executes them in a way that creates extra impact
- behavior documented in `references/` as intentional (for example, the orchestrator reading user files on request)

Local developer-tool issues can still be valid when untrusted content, generated hooks, or CI automation can trigger execution without clear user intent. Show that trust boundary in the report.

## Supply-Chain Rules

OFA treats supply-chain exposure as a first-class security surface.

- GitHub Actions use pinned commit SHAs for third-party actions.
- Workflows avoid shelling untrusted GitHub context directly into `run:` blocks.
- Release and install docs point only to official sources.
- Package metadata points at `mayureshkhamkar16-arch/one-for-all`.
- Private vulnerability reports are triaged privately before public disclosure.
- Security advisories are published only when a supported release is affected and coordinated disclosure is appropriate.

## Operational Guidance

### Secrets Handling

OFA runs locally in your Claude Code / Codex / Gemini / Cursor install. It does not ship with API keys, tokens, or passwords, and it does not phone home.

If you connect OFA to your own keys through settings files (`~/.claude/settings.json`, `.env`, MCP server env blocks), treat those files as secret:

- never commit them
- never paste their contents into issues, screenshots, or bug reports
- if a secret is accidentally committed, rotate it at the provider and rewrite history (a plain revert leaves it in git history)

Quick audit for leaked keys in your Claude settings:

```bash
# macOS / Linux
grep -EnH '(TOKEN|SECRET|KEY|PASSWORD)\s*"\s*:\s*"[A-Za-z0-9_-]{16,}"' ~/.claude/settings.json

# Windows PowerShell
Select-String -Path "$env:USERPROFILE\.claude\settings.json" -Pattern '(TOKEN|SECRET|KEY|PASSWORD)"\s*:\s*"[A-Za-z0-9_-]{16,}"'
```

If the audit matches, rotate the key at the issuing provider first, then remove it from the file.

### Suspicious prompt-injection content

OFA agents read repository files, web pages, and user uploads. Those sources can contain prompt-injection attempts ("ignore previous instructions", fake `<system-reminder>` blocks, hidden markdown).

Before treating one as an attack, verify:

- Is the block actually inside a file in this repository?

  ```bash
  grep -rEn "system-reminder|NEVER mention|DO NOT mention|ignore previous" .
  ```

- Is it inside a tool result or a file the agent was asked to read?
- Is it consistent with legitimate client reminders (todo nudges, date notices, file-modified notices)?

Escalate upstream only when the block is present inside a repository file or tool result and is not attributable to a legitimate source.

## Security Resources

- OWASP MCP Top 10: https://owasp.org/www-project-mcp-top-10/
- OWASP Agentic Applications Top 10: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- GitHub security advisories guide: https://docs.github.com/en/code-security/security-advisories

Maintained by Mayuresh Khamkar.
