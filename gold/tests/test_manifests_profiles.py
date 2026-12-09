"""Tests for the install manifests. Hub-only."""
import json
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def man(n):
    return json.load(open(os.path.join(ROOT, "manifests", n), encoding="utf-8"))


class Manifests(unittest.TestCase):
    def setUp(self):
        self.sk = man("skills.json")
        self.prof = man("profiles.json")
        self.comp = man("components.json")

    def test_default_profile_exists(self):
        self.assertIn(self.prof["default"], self.prof["profiles"])

    def test_every_profile_skill_is_known(self):
        known = {s["id"] for s in self.sk["skills"]}
        for name, p in self.prof["profiles"].items():
            for sid in p["skills"]:
                self.assertIn(sid, known, f"{name}: {sid}")

    def test_every_profile_component_is_known(self):
        comps = set(self.comp["components"])
        for name, p in self.prof["profiles"].items():
            for c in p["components"]:
                self.assertIn(c, comps, f"{name}: {c}")

    def test_bundled_refs_and_agents_exist(self):
        for b in self.sk["bundled"]:
            self.assertTrue(os.path.isfile(os.path.join(ROOT, b["ref"])), b["ref"])
            self.assertTrue(os.path.isfile(os.path.join(ROOT, b["agent"])), b["agent"])

    def test_component_sources_exist(self):
        for cid, c in self.comp["components"].items():
            if c.get("optional"):
                continue  # generated on demand
            self.assertTrue(os.path.exists(os.path.join(ROOT, c["source"])), cid)

    def test_hub_components_listed(self):
        for c in self.sk["hub"]["components"]:
            self.assertIn(c, self.comp["components"], c)

    def test_profiles_order_is_nested(self):
        mn = set(self.prof["profiles"]["minimal"]["skills"])
        co = set(self.prof["profiles"]["core"]["skills"])
        fl = set(self.prof["profiles"]["full"]["skills"])
        self.assertTrue(mn.issubset(co))
        self.assertTrue(co.issubset(fl))


if __name__ == "__main__":
    unittest.main(verbosity=2)
