#!/usr/bin/env python3
"""Unit tests for the one-for-all orchestration layer (stdlib unittest).

Run from the skill root:  python3 -m unittest discover -s gold/tests -v
Suite-level checks run against SUITE_DIR (env) or the parent of this skill; they are skipped when sibling skills are absent.
"""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True  # keep skill folders free of __pycache__

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = os.path.join(ROOT, "scripts")
SUITE = os.environ.get("SUITE_DIR") or os.path.dirname(ROOT)


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(S, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run(*args):
    p = subprocess.run([sys.executable, "-B", "-I", *args], capture_output=True, text=True, timeout=120)
    return p.returncode, p.stdout + p.stderr


route = load("route")


class Router(unittest.TestCase):
    def ids(self, text, **kw):
        return route.plan(text, **kw)

    def test_incident_hinglish(self):
        for t in ("hacker ne site hack kar di", "my site got hacked", "website defaced with spam links"):
            p = self.ids(t)
            self.assertEqual(p["mode"], "INCIDENT", t)
            self.assertTrue({"security-master", "devops-master", "legal-master"} <= set(p["specialists"]), t)
            self.assertNotIn("prompt-forge", p["specialists"], t)
            disc = next(s for s in p["stages"] if s["stage"] == "discover")
            self.assertEqual([i["id"] for i in disc["items"]], ["security-master"])

    def test_harden_mode(self):
        p = self.ids("hacker se sites ko bachana hai, rate limiting bhi")
        self.assertEqual(p["mode"], "HARDEN")
        self.assertTrue({"security-master", "architecture-master", "devops-master", "qa-perf-a11y-master"} <= set(p["specialists"]))

    def test_store_pulls_dependencies(self):
        p = self.ids("build razorpay checkout store php", stack="php")
        self.assertTrue({"ecommerce-master", "architecture-master", "legal-master", "security-master", "prompt-forge"} <= set(p["specialists"]))

    def test_build_always_has_security_and_qa(self):
        p = self.ids("make a landing page website for my agency")
        self.assertIn("security-master", p["specialists"])
        self.assertIn("qa-perf-a11y-master", p["specialists"])

    def test_motion_stack(self):
        p = self.ids("premium site with gsap scrolltrigger and lenis smooth scroll")
        self.assertIn("design-master", p["specialists"])
        for gone in ("lenisap-bits", "motion-master", "creative-studio", "3d-master"):
            self.assertNotIn(gone, p["specialists"])

    def test_single_domain_requests(self):
        cases = {"seo audit traffic drop sitemap": "seo-playbook", "write a system prompt for chatbot": "prompt-forge",
                 "make instagram post thumbnail": "design-master", "promo reel video voice-over": "motion-director",
                 "dpdp privacy policy cookie consent": "legal-master", "write prd srs and erd diagram": "docs-master",
                 "write synopsis and uml diagrams for my mca project": "docs-master", "solve leetcode dynamic programming": "dsa-master"}
        for text, sid in cases.items():
            self.assertIn(sid, self.ids(text)["specialists"], text)

    def test_prompt_forge_always_first(self):
        for text in ("make a landing page", "solve leetcode dp", "write synopsis for mca project", "seo audit"):
            p = self.ids(text)
            self.assertIn("prompt-forge", p["specialists"], text)
            self.assertEqual(p["stages"][0]["stage"], "intake")
            self.assertEqual(p["stages"][0]["waves"][0], ["prompt-forge"], text)

    def test_non_code_fields_skip_security_gate(self):
        for text in ("solve leetcode dynamic programming", "write synopsis and uml diagrams for my mca project"):
            self.assertNotIn("security-master", self.ids(text)["specialists"], text)

    def test_voice_agent_removed(self):
        self.assertNotIn("voice-agent-master", route.SPECIALISTS)

    def test_deterministic(self):
        t = "revamp my store checkout and make it secure"
        self.assertEqual(json.dumps(route.plan(t), sort_keys=True), json.dumps(route.plan(t), sort_keys=True))

    def test_dependency_waves(self):
        p = self.ids("build ecommerce store with backend api and tests")
        for st in p["stages"]:
            order = [i for w in st["waves"] for i in w]
            if "ecommerce-master" in order and "architecture-master" in order:
                self.assertLess(order.index("architecture-master"), order.index("ecommerce-master"))

    def test_not_installed_fallback(self):
        p = self.ids("seo audit", installed=["security-master"])
        e = [i for s in p["stages"] for i in s["items"] if i.get("id") == "seo-playbook"][0]
        self.assertFalse(e["available"])
        self.assertTrue(e["fallback"])

    def test_cli(self):
        rc, out = run(os.path.join(S, "route.py"), "hacker ne hack kar diya")
        self.assertEqual(rc, 0)
        self.assertIn("INCIDENT", out)
        self.assertEqual(run(os.path.join(S, "route.py"))[0], 0)
        self.assertEqual(run(os.path.join(S, "route.py"), "x", "--stack", "cobol")[0], 2)


def report(agent, stage="harden", status="done", findings=None, gates=None, **kw):
    r = {"agent": agent, "stage": stage, "status": status, "findings": findings or [], "gates": gates or {}}
    r.update(kw)
    return r


class MergeReports(unittest.TestCase):
    def write(self, d, name, r):
        p = os.path.join(d, name)
        json.dump(r, open(p, "w"))
        return p

    def test_clean(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.write(d, "a.json", report("qa-perf-a11y-master", gates={"G4": "pass"}))
            rc, out = run(os.path.join(S, "merge_reports.py"), p)
            self.assertEqual(rc, 0, out)
            self.assertIn("CLEAR", out)

    def test_open_s2_blocks_but_waived_does_not(self):
        with tempfile.TemporaryDirectory() as d:
            f = {"id": "X1", "severity": "S2", "title": "Checkout focus lost", "status": "open"}
            p = self.write(d, "a.json", report("qa-perf-a11y-master", findings=[f]))
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p)[0], 1)
            f["status"] = "waived"
            p = self.write(d, "b.json", report("qa-perf-a11y-master", findings=[f]))
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p)[0], 0)
            f["status"] = "open"; f["severity"] = "S3"
            p = self.write(d, "c.json", report("qa-perf-a11y-master", findings=[f]))
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p)[0], 0)
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p, "--fail-on", "S3")[0], 1)

    def test_gate_fail_and_blocked_agent(self):
        with tempfile.TemporaryDirectory() as d:
            p1 = self.write(d, "a.json", report("security-master", gates={"G5": "fail"}))
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p1)[0], 1)
            p2 = self.write(d, "b.json", report("devops-master", stage="ship", status="blocked"))
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p2)[0], 1)

    def test_detects_conflicts_unmet_needs_duplicates_patches(self):
        with tempfile.TemporaryDirectory() as d:
            f = {"id": "A", "severity": "S3", "title": "Missing alt text", "evidence": "hero.png", "status": "open"}
            p1 = self.write(d, "a.json", report("design-master", findings=[f], decisions=["Scroll library: GSAP ScrollSmoother"],
                                                needs=["seo-playbook: add og image"], sources=[{"claim": "x", "tag": "UNVERIFIED"}]))
            g = dict(f, id="B")
            p2 = self.write(d, "b.json", report("qa-perf-a11y-master", findings=[g], decisions=["Scroll library: Lenis"],
                                                skill_patches=[{"skill": "x", "file": "y", "old": "1", "new": "2", "why": "z"}]))
            rc, out = run(os.path.join(S, "merge_reports.py"), p1, p2, "--json")
            m = json.loads(out)
            self.assertEqual(len(m["duplicates"]), 1)
            self.assertEqual(len(m["conflicts"]), 1)
            self.assertEqual(len(m["unmet_needs"]), 1)
            self.assertEqual(len(m["weak_claims"]), 1)
            self.assertEqual(len(m["skill_patches"]), 1)

    def test_invalid_input_exit_2(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.write(d, "a.json", {"agent": "x"})
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p)[0], 2)
            self.assertEqual(run(os.path.join(S, "merge_reports.py"))[0], 0)
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), "--bogus", p)[0], 2)

    def test_stage_filter(self):
        with tempfile.TemporaryDirectory() as d:
            p1 = self.write(d, "a.json", report("security-master", stage="discover", gates={"G5": "fail"}))
            p2 = self.write(d, "b.json", report("qa-perf-a11y-master", stage="harden"))
            self.assertEqual(run(os.path.join(S, "merge_reports.py"), p1, p2, "--stage", "harden")[0], 0)


class FreshnessScan(unittest.TestCase):
    def test_flags_old_dates(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "skill-a"))
            open(os.path.join(d, "skill-a", "a.md"), "w").write("as_of 2026-01-01\nand as_of: 2026-10-20\n")
            rc, out = run(os.path.join(S, "freshness_scan.py"), d, "--today", "2026-10-24", "--max-days", "60", "--fail")
            self.assertEqual(rc, 1)
            self.assertIn("2026-01-01", out)
            self.assertNotIn("STALE   4d", out)
            rc, _ = run(os.path.join(S, "freshness_scan.py"), d, "--today", "2026-10-24", "--max-days", "400", "--fail")
            self.assertEqual(rc, 0)

    def test_errors(self):
        self.assertEqual(run(os.path.join(S, "freshness_scan.py"), "/nonexistent-dir")[0], 2)
        self.assertEqual(run(os.path.join(S, "freshness_scan.py"), "--bogus")[0], 2)


class ResponsiveLintSmoke(unittest.TestCase):
    def test_flags_and_clean(self):
        with tempfile.TemporaryDirectory() as d:
            bad = os.path.join(d, "bad.html")
            open(bad, "w").write('<!doctype html><html lang="en"><head><title>t</title></head><body><img src="a.png"></body></html>')
            rc, out = run(os.path.join(S, "responsive_lint.py"), bad)
            self.assertEqual(rc, 1)
            self.assertIn("RL-01", out)
            good = os.path.join(d, "good.html")
            open(good, "w").write('<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>t</title></head><body><img src="a.png" width="10" height="10" alt=""></body></html>')
            self.assertEqual(run(os.path.join(S, "responsive_lint.py"), good)[0], 0)

    def test_usage(self):
        self.assertEqual(run(os.path.join(S, "responsive_lint.py"), "/nonexistent")[0], 2)
        self.assertEqual(run(os.path.join(S, "responsive_lint.py"), "--x", ".")[0], 2)


class AgentFiles(unittest.TestCase):
    def test_every_specialist_has_an_agent(self):
        for sid in route.SPECIALISTS:
            self.assertTrue(os.path.isfile(os.path.join(ROOT, "agents", f"{sid}.md")), sid)
        self.assertTrue(os.path.isfile(os.path.join(ROOT, "agents", "orchestrator.md")))

    def test_agent_frontmatter(self):
        for fn in os.listdir(os.path.join(ROOT, "agents")):
            if fn == "README.md" or not fn.endswith(".md"):
                continue
            t = open(os.path.join(ROOT, "agents", fn), encoding="utf-8").read()
            self.assertTrue(t.startswith("---\n"), fn)
            self.assertIn(f"name: {fn[:-3]}\n", t, fn)
            self.assertIn("description:", t)
            self.assertIn("tools:", t)

    def test_agents_reference_contracts(self):
        readme = open(os.path.join(ROOT, "agents", "README.md"), encoding="utf-8").read()
        self.assertIn("references/15-universal-contracts.md", readme)
        self.assertIn("UC-03", readme)

    def test_skill_md_description_limit(self):
        t = open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8").read()
        import re
        d = re.search(r'^description: "(.*)"$', t, re.M).group(1)
        self.assertLessEqual(len(d), 1024)


@unittest.skipUnless(os.path.isdir(os.path.join(SUITE, "security-master")), "sibling skills not present")
class WholeSuite(unittest.TestCase):
    def test_check_suite_passes(self):
        # Suite-level checks need the sibling field skills; skip when the hub is checked out alone.
        if not os.path.isdir(os.path.join(SUITE, "design-master")):
            self.skipTest("field skills not present next to the hub")
        rc, out = run(os.path.join(S, "check_suite.py"), "--skills-dir", SUITE)
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
