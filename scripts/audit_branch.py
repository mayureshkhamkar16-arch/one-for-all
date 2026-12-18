#!/usr/bin/env python3
"""Branch audit: deterministic pre-push checks, so the audit agent reads findings instead of guessing.

  audit_branch.py [--base REF] [--repo DIR] [--test-cmd "CMD"] [--json]
  audit_branch.py --selftest

Compares the working tree (committed, staged, unstaged and untracked files) with the merge base of REF
(default: origin/HEAD, then main, then master) and checks eight categories: secrets and credentials,
unintended changes, debug artifacts, test coverage, build and test suite (only with --test-cmd), commit
hygiene, integration with the base, and merge-conflict or rebase state. A line carrying the marker
"audit: allow" (a reviewed fixture or pattern) is skipped for the line checks; reviewers see every marker in the diff.
Verdict: Clean (no findings), Minor (only minor findings), Blocking (any blocking finding).
Exit: 0 Clean or Minor, 1 Blocking, 2 usage error or not a git repository. Stdlib only.
"""
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ofa_hooks import SECRETS  # one list of secret patterns for the hooks and the audit

GENERIC_SECRET = re.compile(r"""(?i)\b(pass(word|wd)?|secret|api[_-]?key|access[_-]?token|auth[_-]?token|private[_-]?key)\b\s*[:=]\s*['"][^'"\s]{8,}['"]""")
SECRET_FILES = re.compile(r"(^|/)(\.env(\.[\w.-]+)?|id_rsa|id_ed25519|.*\.pem|.*\.p12|.*\.pfx|.*\.keystore|credentials\.json)$", re.I)
SAFE_ENV = re.compile(r"\.env\.(example|sample|template|dist)$", re.I)
CONFLICT = re.compile(r"^(<{7}|>{7})( |$)|^={7}$")
DEBUG = [("console.log", r"\bconsole\.(log|debug)\("), ("debugger", r"^\s*debugger;?\s*$"),
         ("var_dump/print_r/dd", r"\b(var_dump|print_r|dd)\("), ("pry/byebug", r"\b(binding\.pry|byebug)\b"),  # audit: allow
         ("dbg!", r"\bdbg!\("), ("breakpoint/pdb", r"\bbreakpoint\(\)|\bpdb\.set_trace\(\)|^\s*import pdb\b"),
         ("printStackTrace", r"\.printStackTrace\(\)"), ("shell trace", r"^\s*set -x\s*$|Set-PSDebug\s+-Trace\s+[12]"),
         ("FIXME", r"\bFIXME\b"), ("placeholder text", r"(?i)lorem ipsum")]  # audit: allow
CODE_EXT = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".py", ".rb", ".php", ".go", ".rs",
            ".java", ".kt", ".swift", ".dart", ".cs", ".sh", ".bash", ".ps1", ".psm1", ".c", ".cc", ".cpp", ".h"}
TEST_RX = re.compile(r"(^|/)(tests?|spec|__tests__)/|(_test|\.test|\.spec|_spec|Test|Tests)\.\w+$|(^|/)test_[^/]+$")
JUNK = re.compile(r"(^|/)(node_modules|__pycache__|\.pytest_cache|vendor/bundle)/|(^|/)\.DS_Store$|\.(pyc|log|swp)$|(^|/)Thumbs\.db$")
LOCK_PAIRS = {"package-lock.json": "package.json", "yarn.lock": "package.json", "pnpm-lock.yaml": "package.json",
              "poetry.lock": "pyproject.toml", "Cargo.lock": "Cargo.toml", "composer.lock": "composer.json",
              "Gemfile.lock": "Gemfile", "go.sum": "go.mod"}
WIP = re.compile(r"^(wip|tmp|temp|asdf|xxx|fixup!|squash!|amend!)\b", re.I)
BIG = 1024 * 1024
ALLOW = "audit: " + "allow"  # split so this line does not mark itself


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", "replace")


def pick_base(repo, base):
    for ref in ([base] if base else ["origin/HEAD", "main", "master", "origin/main", "origin/master"]):
        if git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}")[0] == 0:
            return ref
    return None


def added_lines(diff):
    """Yield (path, line_no, text) for every added line of a -U0 unified diff."""
    path, line = None, 0
    for raw in diff.splitlines():
        if raw.startswith("+++ "):
            path = None if raw[4:] == "/dev/null" else raw[6:] if raw[4:6] == "b/" else raw[4:]
        elif raw.startswith("@@"):
            m = re.search(r"\+(\d+)", raw)
            line = int(m.group(1)) if m else 0
        elif raw.startswith("+") and path is not None:
            yield path, line, raw[1:]
            line += 1


def audit(repo=".", base=None, test_cmd=None):
    repo = Path(repo)
    if git(repo, "rev-parse", "--git-dir")[0] != 0:
        return None
    findings, notes = [], []

    def add(sev, check, where, msg, fix):
        findings.append({"severity": sev, "check": check, "where": where, "finding": msg, "fix": fix})

    gitdir = Path(git(repo, "rev-parse", "--absolute-git-dir")[1].strip())
    for marker, what in (("MERGE_HEAD", "merge"), ("rebase-merge", "rebase"), ("rebase-apply", "rebase or am"),
                         ("CHERRY_PICK_HEAD", "cherry-pick"), ("REVERT_HEAD", "revert")):
        if (gitdir / marker).exists():
            add("Blocking", "merge-state", str(gitdir / marker), f"a {what} is in progress", f"finish or abort the {what} first")
    for f in git(repo, "diff", "--name-only", "--diff-filter=U")[1].split():
        add("Blocking", "merge-state", f, "unmerged path", "resolve the conflict and stage the file")

    ref = pick_base(repo, base)
    if not ref:
        notes.append("no base branch found; only the working tree was checked")
        mb = git(repo, "hash-object", "-t", "tree", "/dev/null")[1].strip() or "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
    else:
        mb = git(repo, "merge-base", ref, "HEAD")[1].strip() or ref
    diff = git(repo, "diff", "--no-color", "--no-ext-diff", "-U0", mb)[1]
    changed = [p for p in git(repo, "diff", "--name-only", mb)[1].splitlines() if p]
    untracked = [p for p in git(repo, "ls-files", "--others", "--exclude-standard")[1].splitlines() if p]
    lines = list(added_lines(diff))
    for p in untracked:
        fp = repo / p
        try:
            if fp.is_file() and fp.stat().st_size <= BIG:
                lines += [(p, i, t) for i, t in enumerate(fp.read_text("utf-8", "replace").splitlines(), 1)]
        except OSError:
            pass
    files = sorted(set(changed + untracked))

    for path, n, text in lines:
        if ALLOW in text:  # a reviewed fixture or pattern definition, marked on the same line
            continue
        where = f"{path}:{n}"
        for name, rx in SECRETS:
            if re.search(rx, text):
                add("Blocking", "secrets", where, f"{name} pattern in an added line", "remove it, rotate the credential, load it from the environment")
        if GENERIC_SECRET.search(text) and not TEST_RX.search(path):
            add("Blocking", "secrets", where, "hard-coded credential assignment", "move the value to an environment variable or secret store")
        if CONFLICT.search(text):
            add("Blocking", "merge-state", where, "conflict marker left in file", "resolve the conflict")
        if Path(path).suffix.lower() in CODE_EXT and not TEST_RX.search(path):
            for name, rx in DEBUG:
                if re.search(rx, text):
                    add("Minor", "debug-artifacts", where, f"{name} left in code", "remove before pushing")

    for p in files:
        fp = repo / p
        if SECRET_FILES.search(p) and not SAFE_ENV.search(p):
            add("Blocking", "secrets", p, "credential-type file in the change", "remove it and add it to .gitignore")
        if JUNK.search(p):
            add("Blocking" if "node_modules/" in p else "Minor", "unintended-changes", p, "generated or OS file in the change", "remove it and add it to .gitignore")
        try:
            if fp.is_file() and fp.stat().st_size > BIG:
                add("Minor", "unintended-changes", p, f"large file ({fp.stat().st_size // 1024} KB)", "confirm it belongs in the repo or use a release asset")
        except OSError:
            pass
    for lock, manifest in LOCK_PAIRS.items():
        locks = [p for p in files if p.split("/")[-1] == lock]
        for p in locks:
            if not any(q == str(Path(p).parent / manifest).lstrip("./") or q.endswith("/" + manifest) or q == manifest for q in files):
                add("Minor", "unintended-changes", p, f"{lock} changed without {manifest}", "confirm the lockfile change is intended")

    code = [p for p in files if Path(p).suffix.lower() in CODE_EXT and not TEST_RX.search(p)]
    tests = [p for p in files if TEST_RX.search(p)]
    if code and not tests:
        add("Minor", "test-coverage", ", ".join(code[:5]), f"{len(code)} code file(s) changed, no test changed", "add or update a test that proves the change")

    if ref:
        for line in git(repo, "log", "--format=%h %s", f"{mb}..HEAD")[1].splitlines():
            sha, _, subj = line.partition(" ")
            if not subj.strip() or WIP.search(subj.strip()):
                add("Minor", "commit-hygiene", sha, f"commit subject '{subj.strip()}'", "squash or reword before pushing")
        behind = git(repo, "rev-list", "--count", f"HEAD..{ref}")[1].strip()
        if behind.isdigit() and int(behind) > 0:
            add("Minor", "integration", ref, f"branch is {behind} commit(s) behind {ref}", f"merge or rebase onto {ref} and re-run the tests")

    if test_cmd:
        try:
            r = subprocess.run(shlex.split(test_cmd), cwd=repo, capture_output=True, text=True, timeout=1800)
            if r.returncode != 0:
                tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or ["no output"]
                add("Blocking", "build-and-suite", test_cmd, f"exit {r.returncode}: {tail[0][:200]}", "fix the failing build or tests")
        except (OSError, ValueError, subprocess.SubprocessError) as e:
            add("Blocking", "build-and-suite", test_cmd, f"could not run: {e}", "check the command")
    else:
        notes.append("build and test suite not run (pass --test-cmd); the agent must run them")

    stat = git(repo, "diff", "--shortstat", mb)[1].strip()
    verdict = "Blocking" if any(f["severity"] == "Blocking" for f in findings) else "Minor" if findings else "Clean"
    return {"verdict": verdict, "base": ref, "merge_base": mb[:12], "files": len(files), "diffstat": stat,
            "untracked": len(untracked), "findings": findings, "notes": notes}


def render(rep):
    out = [f"Branch audit: {rep['verdict']}  (base {rep['base'] or 'none'}, {rep['files']} file(s); {rep['diffstat'] or 'no tracked diff'})"]
    if rep["findings"]:
        out += ["", "| Where | Severity | Check | Finding | Fix |", "|---|---|---|---|---|"]
        out += [f"| {f['where']} | {f['severity']} | {f['check']} | {f['finding']} | {f['fix']} |" for f in rep["findings"]]
    out += [f"note: {n}" for n in rep["notes"]]
    return "\n".join(out)


def selftest():
    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
                   GIT_COMMITTER_EMAIL="t@example.invalid", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")

        def sh(*a):
            subprocess.run(["git", "-C", d, *a], check=True, capture_output=True, env=env)
        sh("init", "-q", "-b", "main")
        Path(d, "app.py").write_text("def f():\n    return 1\n")
        sh("add", "."), sh("commit", "-qm", "init")
        rep = audit(d, "main")
        assert rep["verdict"] == "Clean", rep
        sh("checkout", "-qb", "feature")
        Path(d, "app.py").write_text("def f():\n    breakpoint()\n    return 2\n")  # audit: allow
        Path(d, "test_app.py").write_text("def test_f():\n    assert True\n")
        sh("add", "."), sh("commit", "-qm", "wip")
        rep = audit(d, "main")
        assert rep["verdict"] == "Minor" and {f["check"] for f in rep["findings"]} == {"debug-artifacts", "commit-hygiene"}, rep
        fake = "abcd1234" + "efgh5678"  # built at runtime so no scanner reads this file as holding a key
        Path(d, "cfg.py").write_text(f'API_KEY = "{fake}"\n' + "<" * 7 + " HEAD\n")
        rep = audit(d, "main")
        assert rep["verdict"] == "Blocking", rep
        assert {"secrets", "merge-state"} <= {f["check"] for f in rep["findings"]}, rep
        assert audit(d + "/missing") is None
    print("audit_branch selftest: PASS")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    opts = {}
    it = iter(argv)
    for a in it:
        if a in ("--base", "--repo", "--test-cmd"):
            opts[a] = next(it, None)
            if opts[a] is None:
                print(f"error: {a} needs a value", file=sys.stderr)
                return 2
        elif a != "--json":
            print(f"error: unknown argument {a}", file=sys.stderr)
            return 2
    rep = audit(opts.get("--repo", "."), opts.get("--base"), opts.get("--test-cmd"))
    if rep is None:
        print("error: not a git repository", file=sys.stderr)
        return 2
    print(json.dumps(rep, indent=1) if "--json" in argv else render(rep))
    return 1 if rep["verdict"] == "Blocking" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
