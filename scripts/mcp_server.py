#!/usr/bin/env python3
"""OFA MCP server: speak JSON-RPC 2.0 over stdio, expose route, lint, bench, doctor, plan.

Usage:
  python3 scripts/mcp_server.py --stdio
  python3 scripts/mcp_server.py --install --client cursor|claude-desktop|vscode

Stdlib only. Minimal MCP handshake (initialize, tools/list, tools/call).
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TOOLS = [
    {
        "name": "ofa.route",
        "description": "Route a request to specialists and stages.",
        "inputSchema": {"type": "object", "properties": {"request": {"type": "string"}}, "required": ["request"]},
    },
    {
        "name": "ofa.lint",
        "description": "Run OFA text lint on a path.",
        "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]},
    },
    {
        "name": "ofa.bench",
        "description": "Run OFA self-measurement benchmarks.",
        "inputSchema": {"type": "object", "properties": {"suite": {"type": "string"}}},
    },
    {
        "name": "ofa.doctor",
        "description": "Health check for the OFA install.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def call_script(script, args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / script), *args],
                       capture_output=True, text=True, timeout=60)
    return r.stdout + (("\nSTDERR:\n" + r.stderr) if r.stderr else "")


def handle(req):
    method = req.get("method")
    rid = req.get("id")
    params = req.get("params", {})
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": rid, "result": {
            "protocolVersion": "2024-11-05",
            "serverInfo": {"name": "one-for-all", "version": "2.8.0"},
            "capabilities": {"tools": {}},
        }}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments", {})
        text = ""
        if name == "ofa.route":
            text = call_script("route.py", [args.get("request", ""), "--json"])
        elif name == "ofa.lint":
            text = call_script("lint_text.py", [args.get("path", ".")])
        elif name == "ofa.bench":
            text = call_script("bench.py", ["--suite", args.get("suite", "all")])
        elif name == "ofa.doctor":
            text = call_script("doctor.py", [])
        else:
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"unknown tool: {name}"}}
        return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": text}]}}
    return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"unknown method: {method}"}}


def serve_stdio():
    while True:
        line = sys.stdin.readline()
        if not line:
            break
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception as e:
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}), flush=True)
            continue
        resp = handle(req)
        print(json.dumps(resp), flush=True)


def install(client):
    bin_path = sys.executable
    entry = str(ROOT / "scripts" / "mcp_server.py")
    config = {"mcpServers": {"one-for-all": {"command": bin_path, "args": [entry, "--stdio"]}}}
    home = Path.home()
    targets = {
        "cursor": home / ".cursor" / "mcp.json",
        "claude-desktop": home / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json" if sys.platform == "darwin"
                          else home / "AppData" / "Roaming" / "Claude" / "claude_desktop_config.json",
        "vscode": home / ".vscode" / "mcp-config.json",
    }
    path = targets.get(client)
    if not path:
        print(f"unknown client: {client}", file=sys.stderr)
        return 2
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = {}
    if path.exists():
        try:
            existing = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            existing = {}
    existing.setdefault("mcpServers", {})["one-for-all"] = config["mcpServers"]["one-for-all"]
    path.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    print(f"wrote MCP config for {client} at {path}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="OFA MCP server.")
    parser.add_argument("--stdio", action="store_true")
    parser.add_argument("--install", action="store_true")
    parser.add_argument("--client", choices=["cursor", "claude-desktop", "vscode"])
    args = parser.parse_args()
    if args.install:
        if not args.client:
            print("--install requires --client", file=sys.stderr); return 2
        return install(args.client)
    if args.stdio:
        serve_stdio()
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
