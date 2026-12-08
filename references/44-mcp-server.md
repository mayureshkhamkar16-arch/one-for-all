# 44: MCP server (Model Context Protocol)

Entry: `python3 scripts/mcp_server.py --stdio` to run, `--install --client cursor|claude-desktop|vscode|all` to register. Agent: `agents/mcp-server.md`.

## Why

Cursor, Claude Desktop, VS Code and other MCP-aware clients can call tools from OFA without a user context switch. The user types a question in the IDE; OFA routes, plans, juries, lints or benches without leaving the editor.

## Protocol

JSON-RPC 2.0 over stdio per the MCP specification (2024 and 2025 wire formats both supported; the server negotiates on `initialize`). HTTP transport optional with `--http --port 7001` and a required header `X-OFA-Token`.

The server implements:

- `initialize` (handshake, capabilities).
- `tools/list` (enumerate exposed tools).
- `tools/call` (invoke a tool by name with arguments).
- `shutdown` (clean exit).

## Exposed tools

| Tool | Input | Output |
|---|---|---|
| `ofa.route` | `{request: string, stack?: string, market?: string}` | `{mode, incident, stages, specialists, rules}` |
| `ofa.plan` | `{goal: string, context?: string}` | `{plan_markdown}` |
| `ofa.jury` | `{jury_name: string, target: string, audience?: string}` | `{scores: [...], verdict: ship|revise|rethink, dissent}` |
| `ofa.lint` | `{text: string}` | `{pass: bool, findings: [{line, col, kind}]}` |
| `ofa.bench` | `{suite?: string}` | `{route_p50_ms, route_p95_ms, lint_ms, repo_kb, gate_pass_rate}` |
| `ofa.ledger` | `{domain: string, action: "search"\|"add"\|"read", args?: object}` | `{entries: [...]}` |

Each tool declares a JSON Schema at registration so clients can present a typed form.

## Install

Writes a block into the client's MCP manifest:

- **Cursor**: `~/.cursor/mcp.json`. The server appears as `one-for-all` under `mcpServers`.
- **Claude Desktop**: `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS), `%APPDATA%\Claude\claude_desktop_config.json` (Windows).
- **VS Code Claude extension**: `~/.vscode/mcp-config.json`.

A single `--client all` flag writes to every present manifest. The install is idempotent; running it twice leaves the manifest unchanged.

## Example session (stdio)

```
-> {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{}}}
<- {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05","capabilities":{"tools":{}}}}
-> {"jsonrpc":"2.0","id":2,"method":"tools/list"}
<- {"jsonrpc":"2.0","id":2,"result":{"tools":[{"name":"ofa.route", ...}]}}
-> {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ofa.route","arguments":{"request":"hacker ne site hack kar di"}}}
<- {"jsonrpc":"2.0","id":3,"result":{"content":[{"type":"text","text":"MODE: INCIDENT..."}]}}
```

## Hard rules

- **No network calls** from the server. OFA stays local; the point is that clients bring the LLM, OFA brings the deterministic routing and gates.
- **No secrets** flow through MCP responses. The server never reads `.env`, never returns environment values, never logs the user's token.
- **Rate limit**: 60 calls per minute per client, hardcoded. Prevents a runaway client from pegging a laptop CPU.
- **Logging**: redact file contents in trace output; keep only paths and byte counts.
- **No long-running tools** over MCP. Anything over 10 seconds splits into a `prepare` plus `fetch` pair so the client does not hang.

## Failure modes

- Handshake mismatch: the client requested a protocol version the server does not implement; respond with the error in the spec and exit.
- Tool call schema mismatch: respond with `invalid_params` and a hint naming the field that was wrong.
- Rate limited: respond with a `429`-shaped error carrying `retry_after_seconds`.

## Debugging

- `--log-level debug` sends line-delimited JSON logs to stderr.
- `--dry-run` enumerates what would be written during `--install` without touching any file.
- `scripts/mcp_server.py --self-test` runs the handshake and every tool once against the local server, prints pass/fail.
