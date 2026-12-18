#!/usr/bin/env python3
"""Manage what the installers put on this machine: record, list, repair, uninstall, agent profile, consult.

  ofa_manage.py record                    write ~/.one-for-all/install-state.json (the installers call this last)
  ofa_manage.py list                      every installed piece: present, missing or changed since install
  ofa_manage.py repair [--force] [--dry-run]
                                          restore missing pieces; --force also restores changed ones (old copy backed up)
  ofa_manage.py uninstall [--keep-skill] [--dry-run] [--purge]
                                          move every OFA piece to ~/.ofa-backup/uninstall-<time>/, remove the hooks;
                                          --purge deletes instead and leaves zero files behind (companions, rtk,
                                          OFA's own backups and state, the chat zip, folders the installer created)
  ofa_manage.py profile core|full [--dry-run]
                                          core keeps the agents most tasks need (agents/profiles.json); full installs all
  ofa_manage.py consult "<task>"          which mode, specialists, commands and references fit a task
  ofa_manage.py --selftest

Ownership is exact: a file counts as OFA's only when its name is one this skill ships (commands/ofa-*.md,
dist/claude-agents, dist/codex-agents) or it is a one-for-all skill folder. Without --purge nothing is deleted:
removed pieces are moved to a backup folder. A user file OFA backed up before writing is put back either way. HOME comes from the environment, so tests run against a fake home. Stdlib only.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parent.parent
SKILL_DIRS = {"claude": ".claude/skills", "agents": ".agents/skills", "cursor": ".cursor/skills",
              "copilot": ".copilot/skills", "opencode": ".config/opencode/skills", "qwen": ".qwen/skills",
              "hermes": ".hermes/skills"}


def home():
    return Path(os.environ.get("HOME") or os.environ.get("USERPROFILE") or Path.home())


def claude_home():
    # Claude Code reads its user config from CLAUDE_CONFIG_DIR when set; installing elsewhere loads nothing.
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or home() / ".claude").expanduser()


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def shipped():
    """(kind, source file, destination) for every single file OFA installs outside its skill folders."""
    h = home()
    out = [("command", f, claude_home() / "commands" / f.name) for f in sorted((SKILL / "commands").glob("ofa-*.md"))]
    out += [("agent", f, claude_home() / "agents" / f.name) for f in sorted((SKILL / "dist/claude-agents").glob("*.md"))]
    if (h / ".codex").is_dir():
        out += [("codex-agent", f, h / ".codex/agents" / f.name)
                for f in sorted((SKILL / "dist/codex-agents").glob("*.toml"))]
    if (h / ".qwen").is_dir():
        out += [("qwen-command", f, h / ".qwen/commands" / f.name) for f in sorted((SKILL / "commands").glob("ofa-*.md"))]
    return out


def skill_folders():
    found = []
    for tool, rel in SKILL_DIRS.items():
        d = (claude_home() / "skills" if tool == "claude" else home() / rel) / "one-for-all"
        if (d / "SKILL.md").is_file() and re.search(r'^name:\s*"?one-for-all"?\s*$', (d / "SKILL.md").read_text(
                encoding="utf-8", errors="replace"), re.M):
            found.append((tool, d))
    return found


def state_file():
    return home() / ".one-for-all" / "install-state.json"


def load_state():
    try:
        return json.loads(state_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def core_agents():
    return set(json.loads((SKILL / "agents/profiles.json").read_text(encoding="utf-8"))["core"])


def record(args):
    # --created lists folders that did not exist before this install, so --purge can remove them when empty.
    created = args[args.index("--created") + 1].split() if "--created" in args else load_state().get("created", [])
    # Claude Code also loads a skills folder with this manifest as a plugin: every command, agent and hook twice.
    (claude_home() / "skills/one-for-all/.claude-plugin/plugin.json").unlink(missing_ok=True)
    # The Codex plugin's short entry skill; OpenCode finds it in any of these folders and loads it instead of the skill.
    for _, d in skill_folders():
        shutil.rmtree(d / ".codex-plugin/skills", ignore_errors=True)
    items = [{"kind": k, "path": str(d)} for k, _, d in shipped() if d.is_file()]
    skills = [{"tool": t, "path": str(d), "files": sum(1 for p in d.rglob("*") if p.is_file())}
              for t, d in skill_folders()]
    version = json.loads((SKILL / ".codex-plugin/plugin.json").read_text(encoding="utf-8")).get("version", "?")
    data = {"version": version, "skill": str(SKILL), "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "profile": load_state().get("profile", "full"), "skills": skills, "items": items,
            "created": sorted(set(created) | set(load_state().get("created", [])))}
    state_file().parent.mkdir(parents=True, exist_ok=True)
    state_file().write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(f"recorded {len(items)} files and {len(skills)} skill folders in {state_file()}")
    return 0


def hooks_installed():
    p = claude_home() / "settings.json"
    try:
        hooks = json.loads(p.read_text(encoding="utf-8")).get("hooks", {})
    except (OSError, ValueError):
        return False
    return any(isinstance(e, dict) and e.get("__ofa__") for v in hooks.values() for e in v)


def status():
    """Yield (kind, path, state, source) for every piece, where state is ok, missing, changed or skipped."""
    st = load_state()
    skip = set() if st.get("profile", "full") == "full" else {
        f"{n}{ext}" for n in {p.stem for p in (SKILL / "dist/claude-agents").glob("*.md")} - core_agents()
        for ext in (".md", ".toml")}
    for kind, src, dest in shipped():
        if kind != "command" and dest.name in skip:
            yield kind, dest, "skipped", src
        elif not dest.is_file():
            yield kind, dest, "missing", src
        elif sha(dest) != sha(src):  # differs from the version this skill ships
            yield kind, dest, "changed", src
        else:
            yield kind, dest, "ok", src
    for s in st.get("skills", []):
        d = Path(s["path"])
        n = sum(1 for p in d.rglob("*") if p.is_file()) if d.is_dir() else 0
        yield "skill", d, "ok" if n >= s["files"] else ("missing" if n == 0 else "changed"), None


def list_(_args):
    st = load_state()
    if not st:
        print("no install record yet; run the installer, or `ofa_manage.py record` after a manual install")
    rows = list(status())
    counts = {}
    for kind, _, state, _ in rows:
        counts.setdefault(kind, {}).setdefault(state, 0)
        counts[kind][state] += 1
    print(f"one-for-all {st.get('version', '?')} (profile {st.get('profile', 'full')}), skill at {SKILL}")
    for kind, c in counts.items():
        print(f"  {kind:<12} " + ", ".join(f"{v} {k}" for k, v in sorted(c.items())))
    print(f"  hooks        {'installed' if hooks_installed() else 'not installed'}")
    for kind, path, state, _ in rows:
        if state in ("missing", "changed"):
            print(f"  {state:<8} {kind}: {path}")
    return 1 if any(s in ("missing", "changed") for _, _, s, _ in rows) else 0


def backup_dir(tag):
    d = home() / ".ofa-backup" / f"{tag}-{time.strftime('%Y%m%d-%H%M%S')}"
    return d


def move(src, bdir, dry):
    rel = Path(str(src).replace(str(home()), "").lstrip("/\\"))
    if dry:
        print(f"would move {src} -> {bdir / rel}")
        return
    (bdir / rel).parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(bdir / rel))


def repair(args):
    dry, force = "--dry-run" in args, "--force" in args
    bdir, fixed = backup_dir("repair"), 0
    for kind, dest, state, src in status():
        if state == "missing" and src is not None or (state == "changed" and force and src is not None):
            if state == "changed":
                move(dest, bdir, dry)
            print(("would restore " if dry else "restored ") + str(dest))
            if not dry:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dest)
            fixed += 1
        elif kind == "skill" and state != "ok":
            print(("would recopy " if dry else "recopied ") + f"skill folder {dest}")
            if not dry:
                if dest.exists():
                    move(dest, bdir, dry)
                shutil.copytree(SKILL, dest, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            fixed += 1
        elif state == "changed":
            print(f"changed since install (kept; --force restores it): {dest}")
    if load_state() and not hooks_installed() and load_state().get("hooks", True):
        print(("would reinstall" if dry else "reinstalling") + " hooks")
        if not dry:
            subprocess.run([sys.executable, str(SKILL / "scripts/install_hooks.py")], check=False)
        fixed += 1
    if not dry and fixed:
        record([])
    print(f"repair: {fixed} piece(s) {'to fix' if dry else 'fixed'}")
    return 0


def chat_zips():
    out = []
    for d in (home() / "Downloads", home()):
        z = d / "one-for-all.zip"
        try:
            import zipfile
            with zipfile.ZipFile(z) as f:
                if "one-for-all/MANIFEST.txt" in f.namelist():
                    out.append(z)
        except (OSError, ValueError, Exception):  # absent or not our zip: leave it
            pass
    return out


def purge(dry):
    """Delete every OFA piece; only files OFA wrote and folders it created (when empty) go."""
    st = load_state()
    run = lambda *a: subprocess.run([sys.executable, *map(str, a)] + (["--dry-run"] if dry else []), check=False)
    # Hooks first: the script that removes them can sit in a skill folder that is deleted below.
    if run(SKILL / "scripts/install_hooks.py", "--uninstall").returncode:
        print("purge: the hooks could not be removed (see above), so nothing was deleted", file=sys.stderr)
        return 1
    run(SKILL / "scripts/companions.py", "uninstall")
    sys.path.insert(0, str(SKILL / "scripts"))
    import adapters
    adapters.uninstall(None, dry)
    gem = [home() / ".gemini/commands" / (f.stem + ".toml") for f in (SKILL / "commands").glob("ofa-*.md")]
    n = 0
    for kind, src, dest in shipped():
        if dest.is_file() and sha(dest) == sha(src):  # an edited copy is the user's now: keep it
            n += 1
            None if dry else dest.unlink()
    for dest in gem:
        if dest.is_file():
            n += 1
            None if dry else dest.unlink()
    for z in chat_zips():
        n += 1
        None if dry else z.unlink()
    for _, d in skill_folders():
        n += 1
        None if dry else shutil.rmtree(d, ignore_errors=True)
    # The private Python goes only when this install fetched it (recorded as created), never one the user had.
    for d in [home() / ".ofa-backup", home() / ".one-for-all"] + ([home() / ".ofa-python"] if ".ofa-python" in st.get("created", []) else []):
        if d.is_dir() and not d.is_symlink():
            print(f"{'would delete' if dry else 'delete'} {d}")
            None if dry else shutil.rmtree(d, ignore_errors=True)
    for rel in sorted(st.get("created", []), key=lambda r: -r.count("/")):
        d = home() / rel
        try:
            None if dry else d.rmdir()  # only an empty folder goes
        except OSError:
            pass
    print(f"purge: {n} piece(s) {'would be deleted' if dry else 'deleted'}; hooks removed; state and backups gone")
    return 0


def uninstall(args):
    dry, keep = "--dry-run" in args, "--keep-skill" in args
    if "--purge" in args and not keep:
        return purge(dry)
    sys.path.insert(0, str(SKILL / "scripts"))
    import adapters
    adapters.uninstall(None, dry, remove_skills=False)  # skill folders are moved to the backup below
    bdir, moved = backup_dir("uninstall"), 0
    # Hooks first: the script that removes them can sit in a skill folder that is moved away below.
    cmd = [sys.executable, str(SKILL / "scripts/install_hooks.py"), "--uninstall"] + (["--dry-run"] if dry else [])
    if subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL).returncode:
        print("uninstall: the hooks could not be removed (see above), so nothing was moved", file=sys.stderr)
        return 1
    # Gemini CLI copies are generated (TOML), so they are matched by the shipped command names, not by hash.
    gem = [home() / ".gemini/commands" / (f.stem + ".toml") for f in (SKILL / "commands").glob("ofa-*.md")]
    for dest in [d for _, _, d in shipped()] + gem:
        if dest.is_file():
            move(dest, bdir, dry)
            moved += 1
    if not keep:
        for _, d in skill_folders():
            move(d, bdir, dry)
            moved += 1
    if not dry and state_file().exists():
        state_file().unlink()
    print(f"uninstall: {moved} piece(s) {'would be moved' if dry else 'moved'} to {bdir}; hooks "
          f"{'would be removed' if dry else 'removed'}. Restore by moving them back.")
    if (home() / ".ofa-python").is_dir():
        print(f"The private Python (or `python3` launcher) that one-for-all added stays in {home() / '.ofa-python'}; delete that folder if you no longer need it.")
    return 0


def profile(args):
    want = next((a for a in args if a in ("core", "full")), None)
    if not want:
        print("usage: ofa_manage.py profile core|full", file=sys.stderr)
        return 2
    dry, core, h = "--dry-run" in args, core_agents(), home()
    bdir = backup_dir("profile")
    pairs = [(SKILL / "dist/claude-agents", claude_home() / "agents", ".md")]
    if (h / ".codex").is_dir():
        pairs.append((SKILL / "dist/codex-agents", h / ".codex/agents", ".toml"))
    changed = 0
    for src_dir, dest_dir, ext in pairs:
        for src in sorted(src_dir.glob(f"*{ext}")):
            dest = dest_dir / src.name
            if want == "core" and src.stem not in core and dest.is_file():
                move(dest, bdir, dry)
                changed += 1
            elif (want == "full" or src.stem in core) and not dest.is_file():
                if not dry:
                    dest_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dest)
                changed += 1
    if not dry:
        st = load_state()
        st["profile"] = want
        state_file().parent.mkdir(parents=True, exist_ok=True)
        state_file().write_text(json.dumps(st, indent=1), encoding="utf-8")
    print(f"profile {want}: {changed} agent file(s) {'would change' if dry else 'changed'}. "
          "Every agent still runs from the skill's agents/ folder when a task needs it.")
    return 0


def consult(args):
    task = " ".join(a for a in args if not a.startswith("--")).strip()
    if not task:
        print('usage: ofa_manage.py consult "<task>"', file=sys.stderr)
        return 2
    subprocess.run([sys.executable, str(SKILL / "scripts/route.py"), task], check=False)
    words = {w for w in re.findall(r"[a-z0-9]{3,}", task.lower())}
    scored = []
    for f in sorted((SKILL / "commands").glob("ofa-*.md")):
        m = re.search(r"^description:\s*(.*)$", f.read_text(encoding="utf-8"), re.M)
        desc = m.group(1) if m else ""
        hits = len(words & set(re.findall(r"[a-z0-9]{3,}", (f.stem + " " + desc).lower())))
        if hits:
            scored.append((hits, f.stem, desc[:110]))
    if scored:
        print("COMMANDS:")
        for _, name, desc in sorted(scored, key=lambda x: -x[0])[:5]:
            print(f"  /{name}  {desc}")
    return 0


def selftest():
    with tempfile.TemporaryDirectory() as h:
        os.environ["HOME"] = os.environ["USERPROFILE"] = h  # Windows reads USERPROFILE: without it this uninstalls the real hooks
        os.environ.pop("CLAUDE_CONFIG_DIR", None)
        for d in (".claude/commands", ".claude/agents", ".codex"):
            Path(h, d).mkdir(parents=True)
        for _, src, dest in shipped():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
        Path(h, ".claude/skills/one-for-all").mkdir(parents=True)
        shutil.copy2(SKILL / "SKILL.md", Path(h, ".claude/skills/one-for-all/SKILL.md"))
        Path(h, ".claude/commands/my-own.md").write_text("mine\n", encoding="utf-8")
        assert record([]) == 0 and list_([]) == 0
        cmd = Path(h, ".claude/commands/ofa-go.md")
        cmd.unlink()
        Path(h, ".claude/agents/speed-engineer.md").write_text("edited\n", encoding="utf-8")
        assert list_([]) == 1
        repair([])
        assert cmd.is_file() and Path(h, ".claude/agents/speed-engineer.md").read_text(encoding="utf-8") == "edited\n"
        repair(["--force"])
        assert Path(h, ".claude/agents/speed-engineer.md").read_text(encoding="utf-8") != "edited\n"
        profile(["core"])
        names = {p.stem for p in Path(h, ".claude/agents").glob("*.md")}
        assert names == core_agents(), names - core_agents()
        assert list_([]) == 0  # agents left out by the core profile are skipped, not missing
        profile(["full"])
        assert len(list(Path(h, ".claude/agents").glob("*.md"))) == len(list((SKILL / "dist/claude-agents").glob("*.md")))
        uninstall([])
        assert not list(Path(h, ".claude/commands").glob("ofa-*.md"))
        assert Path(h, ".claude/commands/my-own.md").is_file()  # never touch files OFA does not ship
        assert not Path(h, ".claude/skills/one-for-all").exists()
        assert list(Path(h, ".ofa-backup").glob("uninstall-*/.claude/skills/one-for-all/SKILL.md"))
    print("ofa_manage selftest: ok")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    cmds = {"record": record, "list": list_, "repair": repair, "uninstall": uninstall, "profile": profile,
            "consult": consult}
    if not argv or argv[0] not in cmds:
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    return cmds[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
