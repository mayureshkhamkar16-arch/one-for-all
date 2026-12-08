---
name: mcp-server
description: Exposes OFA's routing, plan, jury, lint, and bench capabilities as an MCP server so Cursor, Claude Desktop, VS Code, and any MCP-aware client can call them. Installs with `python3 scripts/mcp_server.py --install` and runs with `python3 scripts/mcp_server.py --stdio`.
tools: Read, Grep, Glob, Bash
---

# mcp-server

Read `references/44-mcp-server.md`. Entry point `scripts/mcp_server.py` (stdlib only, speaks JSON-RPC 2.0 over stdio per the MCP spec).

## Exposed tools

- `ofa.route` - input: `{request, stack?, market?}`; output: ordered stages + specialists.
- `ofa.plan` - input: `{goal, context?}`; output: plan markdown.
- `ofa.jury` - input: `{jury_name, target, audience?}`; output: scores + verdict.
- `ofa.lint` - input: `{text}`; output: pass/fail + findings.
- `ofa.bench` - input: `{suite?}`; output: numbers table.
- `ofa.ledger` - input: `{domain, action: "search"|"add"|"read"}`; output: entries.

## Install

Client-specific config written to the client's MCP manifest:

- Cursor: `~/.cursor/mcp.json`
- Claude Desktop: `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS), `%APPDATA%\Claude\claude_desktop_config.json` (Windows)
- VS Code Claude extension: `~/.vscode/mcp-config.json`

Install helper: `python3 scripts/mcp_server.py --install --client cursor|claude-desktop|vscode|all`.

## Transport

Default stdio. HTTP transport optional: `--http --port 7001` with token header `X-OFA-Token`. Never expose on `0.0.0.0` without auth.

## Hard rules

- No network calls from the server itself (OFA remains zero-deps and local).
- Secrets never flow through MCP responses; the server never reads `.env`.
- Rate limit: 60 calls per minute per client, hardcoded.
- Logging: redact file contents in trace output; keep only paths.

## Ledger domains

MCP handshake failures, tool-call schema mismatches, client-specific config quirks.
