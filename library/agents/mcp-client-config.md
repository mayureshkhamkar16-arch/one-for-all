---
name: mcp-client-config
description: Configures MCP servers in an agent client per project or user, with secrets from env and verification; use when adding or debugging tool servers.
category: agents
triggers: [configure mcp, add mcp server, mcp json, mcp not connecting, mcp config, connect tool server, mcp scope]
agents: [mcp-server, integrations]
---
# Configure MCP Servers in a Client

Each project loads only the tool servers it needs, with credentials from the environment, and every server is verified to connect and list its tools.

## When to use
- Adding a database, browser, issue tracker or docs server to an agent client.
- A server shows as failed or its tools never appear.
- Too many servers are loaded and tool schemas crowd the context.
- A team needs the same server setup checked into the repo.

## Steps
1. Choose scope: project-level config checked into the repo for servers the whole team needs; user-level config for personal servers. Many clients read a project file such as `.mcp.json` with a top-level `mcpServers` object.
2. Add a local stdio server with a command, args and env:
   ```json
   {
     "mcpServers": {
       "issues": {
         "command": "npx",
         "args": ["-y", "<server-package>"],
         "env": { "ISSUES_TOKEN": "${ISSUES_TOKEN}" }
       }
     }
   }
   ```
   Use your client's documented syntax for environment variable expansion; never commit the real token.
3. Add a remote server by URL with the transport the server documents (Streamable HTTP is the current standard; older servers may use SSE). Prefer OAuth where supported over static tokens.
4. Some clients offer a CLI to manage this (for example `claude mcp add`, `claude mcp list`); use it to avoid JSON mistakes, then commit the resulting project file.
5. Pin versions for packages launched with `npx` or `uvx` so a server update cannot change behaviour silently.
6. Verify: restart the client, check the server status, and list its tools. Then run one real read-only call.
7. Debug failures in order: run the command by hand in a terminal to see startup errors; confirm the runtime (Node, Python) is on the client's PATH; confirm env vars are visible to the client process; check the server's stderr log.
8. Prune: disable servers not used in this project, and use per-tool allow or deny settings to block write tools you do not need.
9. Review third-party servers before enabling: source, maintainer, requested permissions, and network access.

## Checks (done when)
- Each needed server shows connected and lists its tools.
- No secret value appears in any committed config file.
- Server package versions are pinned.
- Unused servers are disabled for the project.
- One real tool call per server succeeded.

## Pitfalls
- Committing tokens in config: rotate immediately and switch to env expansion.
- GUI-launched clients not seeing shell env vars: set them where the client process can read them.
- Unpinned `npx` packages: a new release can break or change tools overnight.
- Loading every server everywhere: tool schemas eat context and confuse tool choice.
- Running unknown servers with broad file or network access: review them like any dependency.
