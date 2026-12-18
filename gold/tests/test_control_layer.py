"""Control layer: preferences, skill picker, skill finder, library, rules, hooks wiring, relaxed gates.

Every playbook and every rule file gets its own contract test, so a broken file names itself in CI.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPTS = ROOT / "scripts"
sys.path[:0] = [str(SCRIPTS), str(Path(__file__).resolve().parent)]
import library  # noqa: E402
from fake_home import fake_env  # noqa: E402

TEMP_HOME = tempfile.mkdtemp()


def run(script, *args, cwd=None, stdin=None):
    env = fake_env(TEMP_HOME, OFA_PREFS_HOME=TEMP_HOME, OFA_OFFLINE="1")
    return subprocess.run([sys.executable, "-I", str(SCRIPTS / script), *args], cwd=cwd or TEMP_HOME, env=env,
                          input=stdin, capture_output=True, text=True, timeout=120)


class SelfTests(unittest.TestCase):
    def test_selftests_pass(self):
        for script in ("prefs.py", "library.py", "suggest.py", "ofa_hooks.py", "skill_finder.py", "rules_pick.py", "handoff.py"):
            with self.subTest(script=script):
                r = run(script, "--selftest")
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("PASS", r.stdout)


class PrefsTests(unittest.TestCase):
    def test_no_prefs_means_normal_path(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run("prefs.py", "gate", "verify", cwd=d).stdout.strip(), "block")

    def test_project_prefs_override_and_reset(self):
        with tempfile.TemporaryDirectory() as d:
            run("prefs.py", "from-text", "no gates please", cwd=d)
            self.assertEqual(run("prefs.py", "gate", "verify", cwd=d).stdout.strip(), "off")
            run("prefs.py", "set", "gate.verify", "warn", cwd=d)
            self.assertEqual(run("prefs.py", "gate", "verify", cwd=d).stdout.strip(), "warn")
            run("prefs.py", "reset", cwd=d)
            self.assertEqual(run("prefs.py", "gate", "verify", cwd=d).stdout.strip(), "block")

    def test_presets(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run("prefs.py", "preset", "vibe", cwd=d).returncode, 0)
            eff = json.loads(run("prefs.py", "show", cwd=d).stdout)
            self.assertEqual((eff["suggest"], eff["approvals"], eff["gates"], eff["safety"]), ("show", "auto", "block", "on"))
            self.assertTrue(Path(d, ".ofa/prefs.json").is_file())  # team presets live in the project file

    def test_bad_value_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run("prefs.py", "set", "gates", "maybe", cwd=d).returncode, 2)


class RelaxedGateTests(unittest.TestCase):
    def report(self, d, **extra):
        r = {"agent": "qa", "stage": "verify", "status": "done", "gates": {"tests": "fail"}}
        r.update(extra)
        p = Path(d, "r.json")
        p.write_text(json.dumps(r))
        return str(p)

    def test_failed_gate_blocks_by_default(self):
        with tempfile.TemporaryDirectory() as d:
            out = json.loads(run("merge_reports.py", self.report(d), "--json", cwd=d).stdout)
            self.assertTrue(out["blocking"])

    def test_failed_gate_relaxed_by_preference(self):
        with tempfile.TemporaryDirectory() as d:
            run("prefs.py", "set", "gates", "warn", cwd=d)
            out = json.loads(run("merge_reports.py", self.report(d), "--json", cwd=d).stdout)
            self.assertFalse(out["blocking"])
            self.assertEqual(out["relaxed"][0]["mode"], "warn")

    def test_pipeline_records_waiver_when_gates_off(self):
        with tempfile.TemporaryDirectory() as d:
            run("pipeline.py", "start", "an app that splits bills", cwd=d)
            run("pipeline.py", "done", cwd=d)
            run("prefs.py", "set", "gates", "off", cwd=d)
            self.assertEqual(run("pipeline.py", "done", cwd=d).returncode, 0)
            st = json.loads(run("pipeline.py", "status", "--json", cwd=d).stdout)
            self.assertIn("user preference gates=off", st["waivers"][0]["reason"])


class PickerTests(unittest.TestCase):
    def hook(self, prompt, d):
        return run("suggest.py", "hook", cwd=d, stdin=json.dumps({"prompt": prompt})).stdout

    def test_offers_options_then_stays_quiet_on_repeat_and_followups(self):
        with tempfile.TemporaryDirectory() as d:
            first = self.hook("speed up my slow postgres query on the orders table", d)
            self.assertIn("postgres", first.lower())
            self.assertEqual(self.hook("speed up my slow postgres query on the orders table", d), "")
            self.assertEqual(self.hook("yes", d), "")
            self.assertEqual(self.hook("/ofa-build a store", d), "")

    def test_install_line_and_app_messages_are_not_tasks(self):
        with tempfile.TemporaryDirectory() as d:
            task = "speed up my slow postgres query on the orders table"
            for prompt in ("install this skill https://github.com/mayureshkhamkar16-arch/one-for-all and test the hooks",
                           f"<task-notification>\n<summary>{task}</summary>\n</task-notification>",
                           f"[SYSTEM NOTIFICATION - NOT USER INPUT]\n{task}"):
                self.assertEqual(self.hook(prompt, d), "", prompt)

    def test_suggest_off_is_silent(self):
        with tempfile.TemporaryDirectory() as d:
            run("prefs.py", "set", "suggest", "off", cwd=d)
            self.assertEqual(self.hook("speed up my slow postgres query on the orders table", d), "")


class FinderTests(unittest.TestCase):
    def test_offline_finder_uses_local_sources_only(self):
        out = json.loads(run("skill_finder.py", "make a remotion product video", "--json").stdout)
        self.assertNotIn("github", out)
        self.assertTrue(any("remotion" in i["name"] for i in out["one-for-all"]))


    def test_github_search_reads_cache_without_network(self):
        code = ("import sys, json, hashlib, os; sys.path.insert(0, %r); import skill_finder as f; q = 'x topic:claude-skills';"
                "f.CACHE.mkdir(parents=True, exist_ok=True);"
                "(f.CACHE / ('github-' + hashlib.sha256(q.encode()).hexdigest()[:16] + '.json')).write_text(json.dumps([{'full_name': 'a/b'}]));"
                "f.urllib.request.urlopen = None; print(f.gh_search(q)[0]['full_name'])") % str(SCRIPTS)
        r = subprocess.run([sys.executable, "-I", "-c", code], env=dict(os.environ, OFA_PREFS_HOME=TEMP_HOME),
                           capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "a/b", r.stderr)


class HooksWiringTests(unittest.TestCase):
    def test_every_ofa_hook_is_wired_and_can_be_disabled(self):
        text = (ROOT / "hooks/hooks.json").read_text()
        ids = [ln.split()[0] for ln in run("ofa_hooks.py", "list").stdout.splitlines()]
        self.assertGreaterEqual(len(ids), 22)
        for hid in ids + ["prefs", "suggest"]:
            self.assertIn(f"*,{hid},*", text, hid)

    def test_every_hook_command_points_at_a_real_script(self):
        # A missing script exits 2, which Claude Code reads as "block", so one bad quote stops every tool call.
        for name in ("hooks/hooks.json", ".codex-plugin/hooks.json"):
            for groups in json.loads((ROOT / name).read_text())["hooks"].values():
                for cmd in (h["command"] for g in groups for h in g["hooks"]):
                    scripts = re.findall(r'sh "\$\{CLAUDE_PLUGIN_ROOT:-\$OFA_SKILL_DIR\}/hooks/py\.sh" (\S+\.py)', cmd)
                    self.assertTrue(scripts, cmd)
                    self.assertEqual(len(scripts), cmd.count(".py"), cmd)
                    for script in scripts:
                        self.assertTrue((ROOT / "scripts" / script).is_file(), f"{name}: {script}")

    def test_codex_gets_only_supported_events(self):
        codex = json.loads((ROOT / ".codex-plugin/hooks.json").read_text())["hooks"]
        self.assertTrue(set(codex) <= {"SessionStart", "PreToolUse", "PostToolUse", "UserPromptSubmit", "Stop"})
        self.assertEqual(json.loads((ROOT / ".codex-plugin/plugin.json").read_text())["hooks"], "./.codex-plugin/hooks.json")

    def test_disabled_hook_does_not_run(self):
        cmd = next(h["command"] for g in json.loads((ROOT / "hooks/hooks.json").read_text())["hooks"]["PreToolUse"]
                   for h in g["hooks"] if "no-verify" in h["command"])
        env = dict(os.environ, OFA_SKILL_DIR=str(ROOT), OFA_DISABLED_HOOKS="no-verify", OFA_PREFS_HOME=TEMP_HOME)
        payload = json.dumps({"tool_input": {"command": "git commit --no-verify -m x"}})
        r = subprocess.run(["sh", "-c", cmd], input=payload, env=env, capture_output=True, text=True, cwd=TEMP_HOME)
        self.assertEqual(r.returncode, 0)
        env.pop("OFA_DISABLED_HOOKS")
        r = subprocess.run(["sh", "-c", cmd], input=payload, env=env, capture_output=True, text=True, cwd=TEMP_HOME)
        self.assertEqual(r.returncode, 2)
        self.assertIn("[OFA no-verify]", r.stderr)  # blocked by the hook itself, not by a script that failed to start


class CompanionTests(unittest.TestCase):
    def test_rtk_is_pinned_and_skippable(self):
        import companions
        self.assertRegex(companions.RTK["version"], r"^v\d+\.\d+\.\d+$")
        for name, digest in companions.RTK["assets"].values():
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertTrue(name.startswith("rtk-oss-"), name)  # Apache-2.0 edition only
        env = fake_env(TEMP_HOME, OFA_NO_RTK="1")
        code = "import sys; sys.path.insert(0, %r); import companions; print(companions.install_rtk(dry=True))" % str(SCRIPTS)
        r = subprocess.run([sys.executable, "-I", "-c", code], env=env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


class LibraryCatalogueTests(unittest.TestCase):
    def test_check_and_index_are_clean(self):
        r = run("library.py", "check")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_router_loads_matching_playbooks(self):
        sys.path.insert(0, str(SCRIPTS))
        import route
        plan = route.plan("speed up my slow postgres query")
        self.assertTrue(any("library/data/postgres" in f for f in plan["load"]))


class PlaybookContracts(unittest.TestCase):
    """One generated test per playbook."""


class RuleContracts(unittest.TestCase):
    """One generated test per rule file."""


AGENT_IDS = {p.stem for p in (ROOT / "agents").glob("*.md")}


def _playbook_test(path):
    def test(self):
        k = library.load(path)
        self.assertEqual(k.get("name"), path.stem)
        self.assertEqual(k.get("category"), path.parent.name)
        self.assertTrue(3 <= len(k["triggers"]) <= 15, k["triggers"])
        self.assertTrue(set(k["agents"]) <= AGENT_IDS, set(k["agents"]) - AGENT_IDS)
        self.assertTrue(0 < len(k.get("description", "")) <= 220)
        for section in ("## When to use", "## Steps"):
            self.assertIn(section, k["body"])
        self.assertTrue(k["body"].isascii())
        self.assertTrue(library.search(" ".join(k["triggers"][:2]), top=40), "its own triggers find nothing")
    return test


def _rule_test(path):
    def test(self):
        text = path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# "), "needs a title")
        self.assertGreater(len(text.split()), 30)
        self.assertNotIn(chr(0x2014), text)
    return test


for _p in sorted((ROOT / "library").glob("*/*.md")):
    setattr(PlaybookContracts, f"test_{_p.parent.name}_{_p.stem}".replace("-", "_"), _playbook_test(_p))
for _p in sorted((ROOT / "rules").glob("*/*.md")):
    setattr(RuleContracts, f"test_{_p.parent.name}_{_p.stem}".replace("-", "_"), _rule_test(_p))


if __name__ == "__main__":
    unittest.main()
