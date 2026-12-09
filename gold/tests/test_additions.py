"""Hub tests: docs paths, gates, viewport matrix, router capabilities and agent exports."""
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class HubAndDocs(unittest.TestCase):
    PATH = re.compile(r"(?<![:\w/-])`?((?:references|scripts|agents|templates|knowledge)/[A-Za-z0-9_./-]+\.(?:md|py|json))")

    def test_paths_in_new_docs_exist(self):
        docs = ["references/24-review-jury-and-customers.md", "references/27-capability-hub.md",
                "references/28-ai-compatibility.md", "references/29-external-skills-register.md", "SKILL.md", "GEMINI.md"]
        missing = []
        for doc in docs:
            text = (ROOT / doc).read_text(encoding="utf-8")
            for m in self.PATH.finditer(text):
                p = m.group(1).rstrip(".")
                if "<" in p or "*" in p or p.endswith("/<"):
                    continue
                if not (ROOT / p).exists():
                    missing.append((doc, p))
        self.assertEqual(missing, [])

    def test_gates_and_stages_documented(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for token in ("G17 Jury", "G18 Customer panel", "G19 LLM feature security", "10 JURY", "11 CUSTOMER", "230", "prompt-forge", "Hackathon mode"):
            self.assertIn(token, text)

    def test_viewport_matrix(self):
        va = load("scripts/viewport_audit.py", "va")
        for w in (230, 280, 390, 3180, 3440, 3840, 5120):
            self.assertIn(w, va.WIDTHS)

    def test_router_picks_new_capabilities(self):
        route = load("scripts/route.py", "route")
        p = route.plan("check prompt injection and system prompt leak in our chatbot")
        self.assertIn("security-master", json.dumps(p))
        self.assertIn("prompt-forge", p["specialists"])
        q = route.plan("jury and customer reviews on every device including ultrawide")
        self.assertIn("qa-perf-a11y-master", json.dumps(q))


class AgentExports(unittest.TestCase):
    def test_gemini_and_copilot_targets(self):
        exp = load("scripts/export_agents.py", "exp")
        with tempfile.TemporaryDirectory() as d:
            args = ["--claude", f"{d}/c", "--codex", f"{d}/x", "--gemini", f"{d}/g", "--copilot", f"{d}/p"]
            self.assertEqual(exp.main(args), 0)
            self.assertEqual(exp.main(["--check", *args]), 0)
            g = (Path(d) / "g" / "architecture-master.md").read_text(encoding="utf-8")
            p = (Path(d) / "p" / "architecture-master.agent.md").read_text(encoding="utf-8")
            self.assertTrue(g.startswith("---\nname: architecture-master\n"))
            self.assertIn("kind: local", g.split("---")[1])
            self.assertTrue(p.startswith("---\ndescription: "))
            for f in (Path(d) / "p").glob("*.agent.md"):
                self.assertLessEqual(len(f.read_text(encoding="utf-8").split("\n---\n", 1)[1]), 30000, f.name)
            self.assertFalse(list((Path(d) / "g").glob("orchestrator*")))


if __name__ == "__main__":
    unittest.main()
