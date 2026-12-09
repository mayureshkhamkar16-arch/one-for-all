"""Extra router behaviour tests (distinct prompts from test_suite). Hub-only."""
import importlib.util
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load():
    spec = importlib.util.spec_from_file_location("route", os.path.join(ROOT, "scripts", "route.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


route = load()


def spec(text):
    return set(route.plan(text)["specialists"])


class Modes(unittest.TestCase):
    def test_incident_mode(self):
        self.assertEqual(route.plan("my site got hacked, malware found")["mode"], "INCIDENT")

    def test_harden_mode(self):
        self.assertEqual(route.plan("secure my site, add rate limiting")["mode"], "HARDEN")

    def test_guide_mode(self):
        self.assertEqual(route.plan("i am a beginner, where to start")["mode"], "GUIDE")

    def test_audit_mode(self):
        self.assertEqual(route.plan("audit my repo and find issues")["mode"], "AUDIT")

    def test_build_mode(self):
        self.assertEqual(route.plan("build me a landing page")["mode"], "BUILD")


class Routing(unittest.TestCase):
    def test_prompt_forge_always_present(self):
        for t in ("build a store", "fix seo", "write a poem about rice", "design a logo"):
            self.assertIn("prompt-forge", spec(t), t)

    def test_security_on_every_build(self):
        self.assertIn("security-master", spec("build a user login and dashboard"))

    def test_ecommerce_pulls_architecture(self):
        s = spec("add razorpay checkout with inventory")
        self.assertIn("ecommerce-master", s)
        self.assertIn("architecture-master", s)

    def test_hinglish_harden(self):
        self.assertIn("security-master", spec("hacker se site bachana hai rate limiting lagao"))

    def test_hinglish_design(self):
        self.assertIn("design-master", spec("landing page ka design banao gen z ke liye"))

    def test_bundled_mobile(self):
        self.assertIn("mobile-master", spec("build an ios app with swiftui"))

    def test_bundled_hardware(self):
        self.assertIn("hardware-master", spec("esp32 firmware with an i2c sensor"))

    def test_bundled_ai(self):
        self.assertIn("ai-engineering-master", spec("build a rag chatbot with evals"))

    def test_architecture_scale(self):
        self.assertIn("architecture-master", spec("design a system that scales to a million users"))

    def test_seo_geo(self):
        self.assertIn("seo-playbook", spec("make my brand show up in chatgpt and perplexity answers"))

    def test_deterministic(self):
        a = route.plan("build a secure store")
        b = route.plan("build a secure store")
        self.assertEqual(a["specialists"], b["specialists"])

    def test_non_code_skips_security(self):
        self.assertNotIn("security-master", spec("solve this leetcode dp problem"))

    def test_render_no_crash(self):
        self.assertTrue(route.render(route.plan("build a store"), explain=True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
