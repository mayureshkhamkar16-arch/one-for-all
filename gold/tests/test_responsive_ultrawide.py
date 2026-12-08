"""Tests for ultra-wide lint rules and the new specialists in the router (stdlib unittest)."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


RL = load("scripts/ultrawide_lint.py", "ultrawide_lint")
RT = load("scripts/route.py", "route")
PAGE = '<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"></head><body>{}</body></html>'


def rules(src, path="a.html"):
    return {r["rule"] for r in RL.lint_text(path, src)}


class LintTests(unittest.TestCase):
    def test_no_cap_flagged(self):
        self.assertIn("UW-01", rules(PAGE.format("<main>x</main>")))

    def test_cap_ok(self):
        self.assertNotIn("UW-01", rules(PAGE.format('<main class="max-w-7xl mx-auto">x</main>')))

    def test_uw02_flags_missing_large_screen_rules(self):
        css = "@media (min-width: 640px){a{}} @media (min-width: 1024px){a{}}"
        self.assertIn("UW-02", rules(css, "a.css"))

    def test_uw02_accepts_large_rule(self):
        css = "@media (min-width: 640px){a{}} @media (min-width: 1920px){a{}}"
        self.assertNotIn("UW-02", rules(css, "a.css"))

    def test_unbounded_vw_font(self):
        self.assertIn("UW-03", rules("h1{font-size:8vw}", "a.css"))
        self.assertNotIn("UW-03", rules("h1{font-size:clamp(2rem,8vw,5rem)}", "a.css"))

    def test_tailwind_2xl_accepted(self):
        self.assertNotIn("UW-02", rules('<div class="sm:p-2 lg:p-4 2xl:p-8"></div>', "a.html"))


class RouterTests(unittest.TestCase):
    CASES = {
        "ship an ios and android app with flutter to the app store": "mobile-master",
        "add a rag chatbot with evals and pgvector": "ai-engineering-master",
        "design aws architecture with terraform and cut cloud cost": "cloud-finops-master",
        "esp32 firmware and pcb schematic in kicad": "hardware-master",
        "email lifecycle, ab test experiments and localization": "growth-master",
        "build a realtime voice agent with twilio": "voice-agent-master",
    }

    def test_new_specialists_route(self):
        for text, sid in self.CASES.items():
            self.assertIn(sid, RT.plan(text)["specialists"], text)

    def test_new_specialists_are_bundled(self):
        for sid in self.CASES.values():
            self.assertIn(sid, RT.BUNDLED)
            self.assertTrue((ROOT / "agents" / f"{sid}.md").is_file())
            self.assertTrue((ROOT / RT.SPECIALISTS[sid][2].split(" ")[0]).is_file())


if __name__ == "__main__":
    unittest.main()
