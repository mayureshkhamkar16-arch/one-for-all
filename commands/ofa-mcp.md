---
description: Start the OFA MCP server (so Cursor / Claude Desktop / VS Code can call OFA tools). Installer writes the client config.
---

Load `agents/mcp-server.md` and `references/44-mcp-server.md`. Run `python3 scripts/mcp_server.py --install --client <name>` then `--stdio` on each start, or the client manages lifecycle.

Zero network calls, rate-limited, secrets never leave the box.
