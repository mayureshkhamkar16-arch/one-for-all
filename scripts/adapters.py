#!/usr/bin/env python3
"""One table of AI tools drives every per-tool copy: install, uninstall, dry-run, --list and doctor.

  adapters.py list                       every tool, its tier, whether it is found here and what it gets
  adapters.py plan [--tool X ...] [--src DIR]        print every file and folder an install would touch
  adapters.py install [--tool X ...] [--src DIR] [--dry-run]
  adapters.py uninstall [--tool X ...] [--dry-run]
  adapters.py doctor [--tool X ...]      pass/fail per tool, exit 1 on any fail, one-line fix each
  adapters.py --selftest

Rules: OFA owns only the `one-for-all` skill folder, `ofa-*` command files and the agent files it shipped.
A file at an OFA path that OFA did not write is moved to ~/.one-for-all/foreign/ first and put back on
uninstall. Rules and config files that belong to the user (AGENTS.md, CLAUDE.md, .aider.conf.yml, ...)
are never written; tools that only read those get a one-line manual step. Paths and tiers come from
references/69-tool-adapters.md (as_of and source per row); UNVERIFIED tools get no automatic writes.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parent.parent
AS_OF = "2026-12-18"
NAME = "one-for-all"

# skills/commands/agents are home-relative; "@claude" means CLAUDE_CONFIG_DIR or ~/.claude.
# status: VERIFIED (official doc or source read on AS_OF), PARTIAL, KEPT (path shipped since v3.x, not
# re-read on AS_OF), UNVERIFIED (no writes). Full rows with source URLs: references/69-tool-adapters.md.
ADAPTERS = [
    {"id": "claude-code", "name": "Claude Code", "tier": "A", "detect": ["@claude"], "always": True,
     "skills": "@claude/skills", "commands": ("@claude/commands", "md"), "agents": ("@claude/agents", "claude-agents"),
     "hooks": "install_hooks.py (settings.json, entries tagged __ofa__)", "status": "VERIFIED"},
    {"id": "codex", "name": "Codex CLI", "tier": "A", "detect": [".codex"], "skills": ".agents/skills",
     "agents": (".codex/agents", "codex-agents"), "status": "PARTIAL"},
    {"id": "gemini", "name": "Gemini CLI", "tier": "A", "detect": [".gemini"], "skills": ".agents/skills",
     "commands": (".gemini/commands", "toml"), "status": "VERIFIED"},
    {"id": "copilot", "name": "GitHub Copilot (VS Code agent, CLI)", "tier": "A", "detect": [".copilot"],
     "skills": ".copilot/skills", "status": "VERIFIED"},
    {"id": "qwen", "name": "Qwen Code", "tier": "A", "detect": [".qwen"], "skills": ".qwen/skills",
     "commands": (".qwen/commands", "md"), "status": "VERIFIED"},
    {"id": "kiro", "name": "Kiro", "tier": "A", "detect": [".kiro"], "status": "UNVERIFIED",
     "manual": "paths UNVERIFIED: upload the chat zip or point Kiro steering at <skill>/SKILL.md yourself"},
    {"id": "cline", "name": "Cline", "tier": "B", "detect": [".cline"], "skills": ".cline/skills", "status": "VERIFIED"},
    {"id": "zed", "name": "Zed", "tier": "B", "detect": [".config/zed"], "skills": ".agents/skills", "status": "VERIFIED"},
    {"id": "aider", "name": "Aider", "tier": "C", "detect": [".aider.conf.yml"], "status": "VERIFIED",
     "manual": "add `read: <skill>/SKILL.md` to your .aider.conf.yml (OFA never edits it)"},
    {"id": "cursor", "name": "Cursor", "tier": "?", "detect": [".cursor"], "skills": ".cursor/skills", "status": "KEPT"},
    {"id": "opencode", "name": "OpenCode", "tier": "?", "detect": [".config/opencode"],
     "skills": ".config/opencode/skills", "status": "KEPT"},
    {"id": "windsurf", "name": "Windsurf", "tier": "?", "detect": [".codeium/windsurf"], "status": "UNVERIFIED",
     "manual": "paths UNVERIFIED: paste <skill>/SKILL.md into a Windsurf rule yourself"},
    {"id": "trae", "name": "Trae", "tier": "?", "detect": [".trae"], "status": "UNVERIFIED",
     "manual": "paths UNVERIFIED: paste <skill>/SKILL.md into a Trae rule yourself"},
    {"id": "hermes", "name": "Hermes", "tier": "?", "detect": [".hermes"], "skills": ".hermes/skills", "status": "KEPT"},
    {"id": "agent-skills", "name": "Agent Skills shared folder (Kimi, OpenClaw, CodeBuddy, Qoder, ...)", "tier": "?",
     "detect": [".agents/skills", ".kimi-code", ".openclaw", ".codebuddy", ".qoder"], "skills": ".agents/skills",
     "status": "KEPT"},
]
IDS = [a["id"] for a in ADAPTERS]


def home():
    return Path(os.environ.get("HOME") or os.environ.get("USERPROFILE") or Path.home())


def claude_home():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or home() / ".claude").expanduser()


def at(rel):
    return claude_home() / rel[len("@claude/"):] if rel.startswith("@claude/") else (
        claude_home() if rel == "@claude" else home() / rel)


def found(a):
    return a.get("always", False) or any(at(d).exists() for d in a["detect"])


def pick(tools):
    bad = [t for t in tools or [] if t not in IDS]
    if bad:
        raise SystemExit(f"unknown tool(s): {', '.join(bad)}; known: {', '.join(IDS)}")
    return [a for a in ADAPTERS if (a["id"] in tools if tools else found(a))]


def to_toml(md, skill_dir):
    desc, body = "", md
    if md.startswith("---"):
        head, _, body = md[3:].partition("\n---")
        for line in head.splitlines():
            if line.startswith("description:"):
                desc = line.split(":", 1)[1].strip()
    body = (f"The one-for-all skill folder is {skill_dir}; run its scripts from there.\n\n"
            + body.lstrip("\n").replace("$ARGUMENTS", "{{args}}"))
    # A JSON string is a valid TOML basic string, which avoids hand-written escaping.
    return f"description = {json.dumps(desc, ensure_ascii=False)}\nprompt = {json.dumps(body, ensure_ascii=False)}\n"


def plan(src, adapters):
    """[(tool, kind, src, dest)] with each destination once; kind is skill, command, toml or agent."""
    src, out, seen = Path(src), [], set()
    skill_home = at("@claude/skills") / NAME

    def add(tool, kind, s, d):
        if str(d) not in seen:
            seen.add(str(d))
            out.append((tool, kind, s, d))
    for a in adapters:
        if a.get("skills"):
            add(a["id"], "skill", src, at(a["skills"]) / NAME)
        if a.get("commands"):
            d, fmt = a["commands"]
            for f in sorted((src / "commands").glob("ofa-*.md")):
                add(a["id"], "toml" if fmt == "toml" else "command", f,
                    at(d) / (f.stem + ".toml" if fmt == "toml" else f.name))
        if a.get("agents"):
            d, dist = a["agents"]
            for f in sorted((src / "dist" / dist).glob("*")):
                add(a["id"], "agent", f, at(d) / f.name)
    return out, skill_home


def state_path():
    return home() / ".one-for-all" / "adapters.json"


def load_state():
    try:
        return json.loads(state_path().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"files": {}, "skills": [], "foreign": {}}


def save_state(st):
    state_path().parent.mkdir(parents=True, exist_ok=True)
    tmp = state_path().with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(state_path())


def sha(b):
    return hashlib.sha256(b).hexdigest()


def skipped(rel):
    """Never ship VCS data, bytecode or local settings backups into a skills folder. Nor the Codex plugin's short entry
    skill (OpenCode loads it instead of the skill) or the Claude plugin manifest (Claude Code then loads it all twice)."""
    parts = Path(rel).parts
    return (any(x in (".git", "__pycache__") or ".bak-" in x for x in parts)
            or parts[:2] == (".codex-plugin", "skills") or parts[:2] == (".claude-plugin", "plugin.json"))


def count_files(d):
    d = Path(d)
    return sum(1 for p in d.rglob("*") if p.is_file() and not skipped(p.relative_to(d)))


def ignorer(src):
    return lambda dirpath, names: {n for n in names if skipped(Path(dirpath).relative_to(src) / n)}


def mkdirs(d, st):
    """mkdir -p that records each folder it creates, so uninstall can remove them again once empty."""
    d, new = Path(d), []
    while not d.exists() and d != d.parent:
        new.append(d)
        d = d.parent
    for x in reversed(new):
        x.mkdir()
        st.setdefault("dirs", []).append(str(x))


def put_skill(src, dest, dry, ours=False, st=None):
    if dest.is_dir() and dest.resolve() == Path(src).resolve():
        return "kept (checkout lives here)"
    if dry:
        return "would copy"
    if dest.is_symlink() or dest.is_file():
        raise SystemExit(f"refusing: {dest} is a link or file, not an OFA folder; move it and rerun")
    if dest.exists() and ours:
        shutil.rmtree(dest)  # our own earlier copy: replace, no backup to leave behind
    elif dest.exists():
        bak = home() / ".ofa-backup" / dest.parent.parent.name.lstrip(".") / NAME
        shutil.rmtree(bak, ignore_errors=True)
        bak.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(dest), str(bak))
    mkdirs(dest.parent, st if st is not None else {})
    tmp = Path(tempfile.mkdtemp(prefix=".ofa-", dir=dest.parent))
    try:
        shutil.copytree(src, tmp / NAME, ignore=ignorer(src))
        if count_files(tmp / NAME) != count_files(src):
            raise SystemExit(f"error: short copy into {dest}; rerun the installer")
        (tmp / NAME).replace(dest)  # a copy is never half visible in the skills folder
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return "copied"


def install(src, adapters, dry=False, quiet=False):
    items, _ = plan(src, adapters)
    st, skill_dir = load_state(), at("@claude/skills") / NAME
    foreign_dir = home() / ".one-for-all" / "foreign"
    for tool, kind, s, d in items:
        if kind == "skill":
            what = put_skill(s, d, dry, ours=str(d) in st["skills"], st=st)
            if not dry and str(d) not in st["skills"]:
                st["skills"].append(str(d))
        else:
            data = (to_toml(s.read_text(encoding="utf-8"), skill_dir).encode("utf-8") if kind == "toml"
                    else s.read_bytes())
            mine = st["files"].get(str(d))
            what = "would write" if dry else "wrote"
            if d.is_symlink():
                raise SystemExit(f"refusing: {d} is a link; OFA never writes through links")
            if d.is_file() and sha(d.read_bytes()) not in (mine, sha(data)):
                # Not ours: keep the user's file safe and put it back on uninstall.
                keep = foreign_dir / d.relative_to(home()) if str(d).startswith(str(home())) else foreign_dir / d.name
                what = f"{'would back up' if dry else 'backed up'} user file to {keep}, then {what}"
                if not dry:
                    keep.parent.mkdir(parents=True, exist_ok=True)  # inside ~/.one-for-all, removed with it
                    shutil.copy2(d, keep)
                    st["foreign"][str(d)] = str(keep)
            if not dry:
                mkdirs(d.parent, st)
                tmp = d.with_name(f".{d.name}.ofa-tmp")
                tmp.write_bytes(data)
                tmp.replace(d)
                st["files"][str(d)] = sha(data)
        if dry or os.environ.get("OFA_VERBOSE") == "1":
            print(f"[{tool}] {kind:7} {what}: {d}")
    for a in adapters:
        if a.get("manual"):
            print(f"[{a['id']}] manual: {a['manual'].replace('<skill>', str(skill_dir))}")
    if not dry:
        save_state(st)
    if not quiet:
        for a in adapters:
            n = sum(1 for t, *_ in items if t == a["id"])
            print(f"[{a['id']}] {n} piece(s) {'planned' if dry else 'in place'}" if n else "", end="\n" if n else "")
        print("tools: " + " ".join(a["id"] for a in adapters))
    return items


def uninstall(adapters=None, dry=False, remove_skills=True):
    """Removes what the state file says OFA wrote; adapters narrows it to those tools' paths."""
    st = load_state()
    keep_paths = None
    if adapters is not None:
        items, _ = plan(SKILL, adapters)
        keep_paths = {str(d) for *_, d in items}
    n = 0
    for p, digest in list(st["files"].items()):
        if keep_paths is not None and p not in keep_paths:
            continue
        f = Path(p)
        if f.is_file() and not f.is_symlink() and sha(f.read_bytes()) == digest:
            if not dry:
                f.unlink()
            n += 1
        back = st["foreign"].pop(p, None)
        if back and Path(back).is_file():
            print(f"{'would restore' if dry else 'restored'} your file {p}")
            if not dry:
                shutil.move(back, p)
        if not dry:
            st["files"].pop(p, None)
    for p in list(st["skills"]):
        if keep_paths is not None and p not in keep_paths:
            continue
        d = Path(p)
        if remove_skills and d.is_dir() and not d.is_symlink() and (d / "SKILL.md").is_file():
            if not dry:
                shutil.rmtree(d)
            n += 1
        if not dry:
            st["skills"].remove(p)
    if not dry and not st["files"] and not st["skills"]:
        for p in sorted(st.pop("dirs", []), key=len, reverse=True):
            try:
                Path(p).rmdir()  # only an empty folder goes
            except OSError:
                pass
        shutil.rmtree(home() / ".one-for-all" / "foreign", ignore_errors=True)
    print(f"adapters: {n} piece(s) {'would be removed' if dry else 'removed'}")
    if not dry:
        if st["files"] or st["skills"] or st["foreign"]:
            save_state(st)
        elif state_path().exists():
            state_path().unlink()
            try:
                state_path().parent.rmdir()
            except OSError:
                pass  # other OFA state still lives there
    return n


def doctor(adapters):
    st, bad = load_state(), 0
    items, _ = plan(SKILL, adapters)
    for a in adapters:
        mine = [(k, d) for t, k, _, d in items if t == a["id"]]
        if not mine:
            print(f"[INFO] {a['id']}: no automatic files ({a['status']}); {a.get('manual', 'nothing to check')}")
            continue
        missing = [str(d) for k, d in mine if not (d / "SKILL.md" if k == "skill" else d).is_file()]
        changed = [p for k, d in mine if k != "skill" for p in [str(d)]
                   if Path(p).is_file() and st["files"].get(p) not in (None, sha(Path(p).read_bytes()))]
        ok = not missing and not changed
        bad += not ok
        fix = f"python3 {SKILL / 'scripts/adapters.py'} install --tool {a['id']}"
        detail = (f"{len(missing)} missing" if missing else "") + (f" {len(changed)} changed" if changed else "")
        print(f"[{'PASS' if ok else 'FAIL'}] {a['id']} ({a['name']}, tier {a['tier']}, {a['status']})"
              + ("" if ok else f": {detail.strip()}; fix: {fix}"))
    return 1 if bad else 0


def alive(pid):
    """False only when the lock's process is certainly gone (a killed install); unknown counts as alive."""
    if not pid.isdigit():
        return True
    if os.name == "nt":
        import ctypes
        k = ctypes.windll.kernel32
        h = k.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return k.GetLastError() == 5  # access denied means it exists
        code = ctypes.c_ulong()
        k.GetExitCodeProcess(h, ctypes.byref(code))
        k.CloseHandle(h)
        return code.value == 259  # STILL_ACTIVE
    try:
        os.kill(int(pid), 0)
        return True
    except ProcessLookupError:
        return False
    except OSError:
        return True


@contextmanager
def lock(wait=120):
    """One installer at a time per home folder; a lock older than 10 minutes is from a killed run."""
    p = home() / ".one-for-all" / ".lock"
    p.parent.mkdir(parents=True, exist_ok=True)
    end = time.time() + wait
    while True:
        try:
            fd = os.open(str(p), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            try:
                os.write(fd, str(os.getpid()).encode())
            except OSError:
                os.close(fd)
                p.unlink()
                try:
                    p.parent.rmdir()
                except OSError:
                    pass
                raise
            os.close(fd)
            break
        except FileExistsError:
            try:
                if time.time() - p.stat().st_mtime > 600 or not alive(p.read_text().strip()):
                    p.unlink()
                    continue
            except (OSError, ValueError):
                continue
            if time.time() > end:
                raise SystemExit(f"error: another install holds {p}; wait or delete it if no install is running")
            time.sleep(0.2)
    try:
        yield
    finally:
        try:
            p.unlink()
            p.parent.rmdir()  # only when empty: an uninstall leaves no folder behind
        except OSError:
            pass


def list_tools():
    print(f"{'tool':14} {'tier':4} {'found':5} {'status':10} gets")
    for a in ADAPTERS:
        gets = ", ".join(k for k in ("skills", "commands", "agents") if a.get(k)) or "manual step only"
        print(f"{a['id']:14} {a['tier']:4} {'yes' if found(a) else 'no':5} {a['status']:10} {gets}")
    print(f"as_of {AS_OF}; sources: references/69-tool-adapters.md")


def selftest():
    old = dict(os.environ)
    with tempfile.TemporaryDirectory() as h:
        os.environ.update(HOME=h, USERPROFILE=h)
        os.environ.pop("CLAUDE_CONFIG_DIR", None)
        try:
            for d in (".gemini", ".qwen", ".codex", ".aider.conf.yml"):
                Path(h, d).mkdir()
            Path(h, ".claude/agents").mkdir(parents=True)
            mine = Path(h, ".claude/agents/audit.md")
            mine.write_text("user's own agent\n")
            pre = sorted(str(p.relative_to(h)) for p in Path(h).rglob("*"))
            sel = pick([])
            assert {a["id"] for a in sel} >= {"claude-code", "gemini", "qwen", "codex", "aider"}, sel
            install(SKILL, sel, quiet=True)
            install(SKILL, sel, quiet=True)  # idempotent: second run backs up nothing new
            assert Path(h, ".gemini/commands/ofa-go.toml").read_text().count("prompt = ") == 1
            assert Path(h, ".agents/skills/one-for-all/SKILL.md").is_file()
            assert Path(h, ".one-for-all/foreign/.claude/agents/audit.md").read_text() == "user's own agent\n"
            assert doctor(sel) == 0
            uninstall()
            assert mine.read_text() == "user's own agent\n", "user file not restored"
            left = sorted(str(p.relative_to(h)) for p in Path(h).rglob("*"))
            assert left == pre, sorted(set(left) ^ set(pre))
        finally:
            os.environ.clear()
            os.environ.update(old)
    print("adapters selftest: PASS")
    return 0


def main(argv):
    if argv[:1] == ["--selftest"]:
        return selftest()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cmd", choices=["list", "plan", "install", "uninstall", "doctor"])
    ap.add_argument("--tool", action="append", default=[], help=f"one of: {', '.join(IDS)}")
    ap.add_argument("--src", default=str(SKILL))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        list_tools()
        return 0
    try:
        if a.cmd == "uninstall":
            with lock():
                uninstall(pick(a.tool) if a.tool else None, a.dry_run)
            return 0
        sel = pick(a.tool)
        if a.cmd == "doctor":
            return doctor(sel)
        sk = Path(a.src) / "SKILL.md"
        if not (sk.is_file() and re.search(r'^name:\s*"?one-for-all"?\s*$', sk.read_text(encoding="utf-8", errors="replace"), re.M)):
            # Copying an arbitrary folder (or "/") into every skills folder must never happen.
            print(f"error: {a.src} is not a one-for-all skill folder (no SKILL.md named one-for-all)", file=sys.stderr)
            return 2
        if a.dry_run or a.cmd == "plan":
            install(a.src, sel, dry=True)
            return 0
        with lock():
            install(a.src, sel)
        return 0
    except OSError as e:
        # Read-only folders, full disks and denied writes end in one line, not a traceback.
        if isinstance(e, shutil.Error) and e.args and isinstance(e.args[0], list) and e.args[0]:
            e = OSError(e.args[0][0][2])  # copytree lists every failed file; the first one says why
        print(f"error: {e.strerror or e} ({e.filename or ''}); each file is written whole or "
              "not at all. Fix: free space or allow writes there, then rerun.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
