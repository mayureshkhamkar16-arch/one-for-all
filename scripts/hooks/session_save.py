#!/usr/bin/env python3
"""Stop hook: save a short session record to .ofa/sessions/<session_id>.md.

On session stop, reads the event JSON, and (when a transcript path is present) summarises it
into counts: user turns, assistant turns, tool calls by name, and the last user request. This
gives a returning session something to read without re-deriving context. Never blocks: exit 0.

Self-test: session_save.py --selftest
"""
import json
import os
import sys
import time


def summarise(transcript_path):
    turns = {"user": 0, "assistant": 0}
    tools = {}
    last_user = ""
    try:
        with open(transcript_path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except Exception:
                    continue
                role = rec.get("role") or rec.get("type")
                if role in turns:
                    turns[role] += 1
                if role == "user" and isinstance(rec.get("content"), str):
                    last_user = rec["content"][:200]
                for block in rec.get("content", []) if isinstance(rec.get("content"), list) else []:
                    if isinstance(block, dict) and block.get("type") == "tool_use":
                        tools[block.get("name", "?")] = tools.get(block.get("name", "?"), 0) + 1
    except Exception:
        return None
    return {"turns": turns, "tools": tools, "last_user": last_user}


def render(session_id, summary):
    lines = [f"# session {session_id}", f"saved: {time.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    if summary:
        lines.append(f"- turns: user {summary['turns']['user']}, assistant {summary['turns']['assistant']}")
        if summary["tools"]:
            top = ", ".join(f"{k} x{v}" for k, v in sorted(summary["tools"].items(), key=lambda kv: -kv[1]))
            lines.append(f"- tool calls: {top}")
        if summary["last_user"]:
            lines.append(f"- last request: {summary['last_user']}")
    else:
        lines.append("- (no transcript available)")
    return "\n".join(lines) + "\n"


def main():
    try:
        event = json.load(sys.stdin)
        sid = event.get("session_id", "session")
        base = event.get("cwd") or event.get("project_dir") or "."
        d = os.path.join(base, ".ofa", "sessions")
        os.makedirs(d, exist_ok=True)
        summary = summarise(event["transcript_path"]) if event.get("transcript_path") else None
        with open(os.path.join(d, f"{sid}.md"), "w", encoding="utf-8") as fh:
            fh.write(render(sid, summary))
    except Exception:
        pass
    return 0


def _selftest():
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as fh:
        fh.write(json.dumps({"role": "user", "content": "build a landing page"}) + "\n")
        fh.write(json.dumps({"role": "assistant", "content": [{"type": "tool_use", "name": "Write"}]}) + "\n")
        path = fh.name
    s = summarise(path)
    os.unlink(path)
    ok = s and s["turns"]["user"] == 1 and s["tools"].get("Write") == 1
    print("session_save selftest:", "PASS" if ok else "FAIL", s)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(_selftest() if "--selftest" in sys.argv else main())
