"""Speed engine: scan rules, the PostToolUse hook, the behavior gate (record, check, fresh inputs, bench, restore),
profile, and the hook wiring that reads tool input from stdin."""
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
CLI = str(REPO / "scripts" / "speed.py")


def run(*args, cwd, stdin=None, env=None):
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **(env or {}))
    return subprocess.run([sys.executable, "-I", CLI, *args], capture_output=True, text=True, cwd=cwd, input=stdin, env=e, timeout=300)


JS = """const app = express();
app.get('/u', async (req, res) => {
  const cfg = fs.readFileSync('c.json');
  for (const id of ids) {
    const u = await db.user.findUnique({ where: { id } });
  }
  for (const id of ids)
    await fetch(`/x/${id}`);
  const all = await Promise.all(ids.map(async (id) => await fetch(id)));
  for (const x of xs) { await db.find(x) } // ofa-speed: ok rate limited API
  // ofa-speed: ok each call needs the previous token
  for (const p of pages) { token = await client.get(p, token); }
  const both = items.filter(i => selectedIds.includes(i.id));
  if ("abc".includes("a")) {}
});
const top = fs.readFileSync('x');
function C() { useEffect(() => { doIt(); }); useEffect(() => { a(); }, []); }
"""

PY = """import re, time, requests
async def handler(items):
    time.sleep(1)
    def inner():
        time.sleep(1)
    for it in items:
        r = requests.get(it)
        q = re.compile(it)
    items.pop(0)
"""

SLOW = "def dedupe(xs):\n    out = []\n    for x in xs:\n        if x not in out:\n            out.append(x)\n    return out\n"
FAST = "def dedupe(xs):\n    return list(dict.fromkeys(xs))\n"
WRONG = "def dedupe(xs):\n    return sorted(set(xs))\n"
# Right on every recorded size, wrong on any other: only fresh inputs can catch it.
MEMO = "def dedupe(xs):\n    r = list(dict.fromkeys(xs))\n    return r if len(xs) in (0, 1, 3, 5, 3000) else r[::-1]\n"


def cases(path):
    r = random.Random(1)
    with open(path, "w") as f:
        for n in (0, 1, 5, 3000):
            f.write(json.dumps([[r.randrange(n // 2 + 1) for _ in range(n)]]) + "\n")
        f.write(json.dumps([["b", "a", "b"]]) + "\n")


class ScanTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def scan(self, name, text, *extra):
        Path(self.d, name).write_text(text)
        r = run("scan", name, "--json", *extra, cwd=self.d)
        return {(f["line"], f["rule"]) for f in json.loads(r.stdout)["findings"]}, r

    def test_js_rules(self):
        got, r = self.scan("a.js", JS)
        self.assertEqual(r.returncode, 1)
        for want in [(3, "SP-03"), (5, "SP-01"), (8, "SP-01"), (13, "SP-06"), (17, "SP-07")]:
            self.assertIn(want, got)
        lines = {ln for ln, _ in got}
        self.assertNotIn(9, lines, "Promise.all over map is the fix, not the bug")
        self.assertNotIn(10, lines, "the escape comment silences its own line")
        self.assertNotIn(12, lines, "and the line below a comment-only escape line")
        self.assertNotIn(14, lines, "a string's includes is not a linear scan of items")
        self.assertNotIn(16, lines, "a top-level sync read at startup is fine")
        self.assertEqual(sum(1 for ln, rule in got if rule == "SP-07"), 1, "the effect with [] has deps")

    def test_python_rules(self):
        got, _ = self.scan("b.py", PY)
        for want in [(3, "SP-03"), (7, "SP-01"), (8, "SP-11"), (9, "SP-10")]:
            self.assertIn(want, got)
        self.assertNotIn((5, "SP-03"), got, "a sync helper inside an async def is not async code")

    def test_fix_lazy_loads_all_but_first_image(self):
        html = '<html><head><script src="a.js"></script></head><body><img src="hero.jpg"><img src="b.jpg"><iframe src="v"></iframe></body></html>'
        got, r = self.scan("p.html", html, "--fix")
        out = Path(self.d, "p.html").read_text()
        self.assertIn('<img src="hero.jpg">', out)
        self.assertIn('<img src="b.jpg" loading="lazy" decoding="async">', out)
        self.assertIn('<iframe src="v" loading="lazy">', out)
        self.assertIn((1, "SP-09"), got)
        self.assertEqual(r.returncode, 0, "advice alone does not fail a scan")


class HookTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def hook(self, path, env=None):
        return run("hook", cwd=self.d, stdin=json.dumps({"hook_event_name": "PostToolUse", "tool_name": "Write", "tool_input": {"file_path": path}}), env=env)

    def test_blocks_slow_code_with_a_reason(self):
        p = Path(self.d, "s.js")
        p.write_text("async function f(ids) {\n  for (const id of ids) {\n    await fetch(id);\n  }\n}\n")
        r = self.hook(str(p))
        out = json.loads(r.stdout)
        self.assertEqual(out["decision"], "block")
        self.assertIn("SP-01", out["reason"])
        self.assertIn("Promise.all", out["reason"])

    def test_clean_code_says_nothing(self):
        p = Path(self.d, "ok.js")
        p.write_text("export const add = (a, b) => a + b;\n")
        self.assertEqual(self.hook(str(p)).stdout, "")

    def test_text_rules_reach_the_model_without_blocking(self):
        p = Path(self.d, "n.md")
        p.write_text("Done \u2014 shipped \U0001F680\n", encoding="utf-8")
        out = json.loads(self.hook(str(p)).stdout)
        self.assertNotIn("decision", out)
        self.assertIn("OFA text rules", out["hookSpecificOutput"]["additionalContext"])

    def test_off_switch_and_bad_input(self):
        p = Path(self.d, "s.js")
        p.write_text("for (const id of ids) {\n  await fetch(id);\n}\n")
        self.assertEqual(self.hook(str(p), env={"OFA_SPEED": "off"}).stdout, "")
        r = run("hook", cwd=self.d, stdin="not json")
        self.assertEqual((r.returncode, r.stdout), (0, ""))


class GateTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        cases(os.path.join(self.d, "cases.jsonl"))

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_python_rewrite_is_proven_or_refused(self):
        src = Path(self.d, "slow.py")
        src.write_text(SLOW)
        r = run("record", "dd", "--fn", "slow.py:dedupe", "--inputs", "cases.jsonl", "--runs", "2", cwd=self.d)
        self.assertEqual(r.returncode, 0, r.stderr)
        src.write_text(FAST)
        r = run("gate", "dd", "--seed", "3", "--runs", "3", "--min-speedup", "2", cwd=self.d)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("5/5 match", r.stdout)
        self.assertIn("GATE PASS", r.stdout)
        rep = json.loads(Path(self.d, "reports", "harden-speed-dd.json").read_text())
        self.assertEqual(rep["gates"]["G-speed"], "pass")
        src.write_text(WRONG)
        r = run("gate", "dd", "--seed", "3", cwd=self.d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("GATE FAIL", r.stdout)
        src.write_text(MEMO)
        r = run("check", "dd", "--seed", "3", cwd=self.d)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("5/5 match", r.stdout, "the memorising rewrite passes the recording")
        self.assertRegex(r.stdout, r"fresh inputs vs the original: \d+/\d+ match", "and is caught by fresh inputs")
        self.assertEqual(run("restore", "dd", cwd=self.d).returncode, 0)
        self.assertEqual(src.read_text(), SLOW)
        self.assertFalse([f for f in os.listdir(self.d) if f.startswith(".ofa-speed-orig")], "the sibling copy is removed")

    def test_fresh_off_is_said_and_slower_code_fails(self):
        Path(self.d, "slow.py").write_text(FAST)
        run("record", "dd", "--fn", "slow.py:dedupe", "--inputs", "cases.jsonl", "--runs", "2", cwd=self.d)
        r = run("gate", "dd", "--fresh", "0", "--runs", "2", "--min-speedup", "5", cwd=self.d)
        self.assertIn("fresh inputs: off", r.stdout)
        self.assertEqual(r.returncode, 1, "unchanged code is not 5x faster")

    def test_nondeterministic_original_is_refused(self):
        Path(self.d, "r.py").write_text("import random\ndef f(x):\n    return random.random()\n")
        Path(self.d, "c.jsonl").write_text("[1]\n")
        r = run("record", "rr", "--fn", "r.py:f", "--inputs", "c.jsonl", cwd=self.d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("deterministic", r.stderr)

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_js_rewrite(self):
        src = Path(self.d, "d.mjs")
        src.write_text("export function dedupe(xs) { const out = []; for (const x of xs) if (!out.includes(x)) out.push(x); return out; }\n")
        r = run("record", "jd", "--fn", "d.mjs:dedupe", "--inputs", "cases.jsonl", "--runs", "2", cwd=self.d)
        self.assertEqual(r.returncode, 0, r.stderr)
        src.write_text("export function dedupe(xs) { return [...new Set(xs)]; }\n")
        r = run("gate", "jd", "--seed", "2", "--runs", "3", cwd=self.d)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        src.write_text("export function dedupe(xs) { return [...new Set(xs)].sort(); }\n")
        self.assertEqual(run("check", "jd", "--seed", "2", cwd=self.d).returncode, 1)

    def test_command_recording(self):
        Path(self.d, "add.py").write_text("import sys\nprint(sum(int(a) for a in sys.argv[1:]))\n")
        Path(self.d, "a.jsonl").write_text('["1", "2"]\n{"args": ["5"], "stdin": ""}\n')
        cmd = f'"{sys.executable}" add.py'
        self.assertEqual(run("record", "add", "--cmd", cmd, "--inputs", "a.jsonl", "--runs", "2", cwd=self.d).returncode, 0)
        self.assertEqual(run("check", "add", cwd=self.d).returncode, 0)
        Path(self.d, "add.py").write_text("import sys\nprint(sum(int(a) for a in sys.argv[1:]) + 1)\n")
        r = run("check", "add", cwd=self.d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("0/2 match", r.stdout)


class ProfileTests(unittest.TestCase):
    def test_python_hot_function_is_first(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "hot.py").write_text("def hot(n):\n    return sum(i * j % 7 for i in range(n) for j in range(300))\n\nprint(hot(2000))\n")
            r = run("profile", "--top", "5", "--", sys.executable, "hot.py", cwd=d)
            self.assertEqual(r.returncode, 0, r.stderr)
            hot = json.loads(Path(d, ".ofa", "speed", "profile.json").read_text())["hot"]
            self.assertTrue(any(h["own"] and "hot.py" in h["where"] for h in hot[:3]), hot)


class HookWiringTests(unittest.TestCase):
    def test_hooks_read_stdin_not_env(self):
        text = (REPO / "hooks" / "hooks.json").read_text()
        self.assertNotIn("CLAUDE_TOOL_INPUT", text, "Claude Code sends tool input on stdin; no such variable exists")
        hooks = json.loads(text)["hooks"]
        for entries in hooks.values():
            for e in entries:
                for h in e["hooks"]:
                    self.assertTrue(h["command"].startswith('[ "$OFA_HOOK_PROFILE" = off ] ||'), h["command"])
        self.assertIn("speed.py hook", json.dumps(hooks["PostToolUse"]))

    def test_guard_blocks_from_stdin_json(self):
        g = str(REPO / "scripts" / "guard_destructive.py")
        env = {k: v for k, v in os.environ.items() if k != "OFA_GUARD_ALLOW"}
        r = subprocess.run([sys.executable, g], input='{"tool_input": {"command": "git reset --hard HEAD"}}', capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 2, r.stderr)
        r = subprocess.run([sys.executable, g], input='{"tool_input": {"command": "ls -la"}}', capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
