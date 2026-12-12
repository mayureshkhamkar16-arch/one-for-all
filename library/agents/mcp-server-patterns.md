---
name: mcp-server-patterns
description: Designs and builds an MCP server with few well-scoped tools, typed inputs, safe errors and tests; use when exposing a system to agents via MCP.
category: agents
triggers: [mcp server, build mcp server, model context protocol, expose api to agent, mcp tools, fastmcp, mcp resources]
agents: [mcp-server, api-contract, security-master]
---
# Build an MCP Server

A Model Context Protocol server that exposes a small set of clear, typed tools (and optional resources), returns errors the model can act on, and is safe to connect to any client.

## When to use
- Agents need to query or act on an internal system (database, ticketing, deploys).
- The same integration is wanted across several agent clients.
- An existing tool server has dozens of overlapping tools and confuses the model.
- You need audit and permission control around agent access to a system.

## Steps
1. Design tools around user tasks, not API endpoints. Prefer `find_customer_orders(customer_email, since)` over exposing raw `GET /orders` plus `GET /customers`. Aim for under 15 tools per server.
2. For each tool write: a name in verb_noun form, a description saying when to use it and what it returns, and an input schema with types, enums, required fields and bounds (for example `limit` 1 to 100).
3. Decide primitives: tools for actions and queries the model chooses; resources for readable content addressed by URI; prompts for reusable templates the user picks.
4. Pick transport: stdio for a local process launched by the client; Streamable HTTP for a shared remote server. Remote servers need authentication (for example OAuth) and TLS.
5. Implement with an official SDK. Python example:
   ```python
   from mcp.server.fastmcp import FastMCP
   mcp = FastMCP("orders")

   @mcp.tool()
   def find_orders(customer_email: str, limit: int = 20) -> list[dict]:
       """Return recent orders for a customer, newest first."""
       return db.orders_for(customer_email, min(limit, 100))

   if __name__ == "__main__":
       mcp.run()
   ```
6. Return compact, useful output: only needed fields, paginated with a cursor, capped in size. Large blobs become resources or file references.
7. Handle errors as tool results the model can recover from ("customer not found; check the email or search by name") and mark them as errors, rather than crashing the server.
8. Secure it: read credentials from environment variables such as `<API_KEY>`, scope them to the minimum, separate read and write tools, and require confirmation or an allowlist for destructive actions. Treat tool inputs as untrusted (parameterized queries, path checks).
9. Test with the MCP Inspector (`npx @modelcontextprotocol/inspector`) and with unit tests calling handlers directly; then try real prompts in a client and fix tools the model misuses.

## Checks (done when)
- Every tool has a clear description and a strict input schema.
- Errors come back as tool results with a next-step hint.
- Outputs are capped and paginated.
- No secrets are hard-coded; write tools are separated and gated.
- The server passes Inspector checks and at least one real agent task end to end.

## Pitfalls
- One tool per API endpoint: the model chains many calls and picks wrong ones. Model tasks instead.
- Returning entire records: context fills fast. Select fields.
- Logging to stdout on stdio transport: it corrupts the protocol stream. Log to stderr or a file.
- Trusting tool arguments: injection and path traversal apply here too.
- Broad service credentials: an agent mistake becomes a big incident. Scope tokens per server.
