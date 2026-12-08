"""Tests for the mistake ledger CLI (stdlib unittest)."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CLI = str(ROOT / "scripts" / "mistakes.py")


def run(cwd, *args):
    return subprocess.run([sys.executable, "-I", CLI, *args], cwd=cwd, capture_output=True, text=True)


class MistakesTests(unittest.TestCase):
    def test_add_list_dedupe_search(self):
        with tempfile.TemporaryDirectory() as d:
            r = run(d, "add", "--domain", "security", "--title", "Brand new unique mistake zzz", "--avoid", "do x", "--check", "test y", "--source", "https://example.com")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(Path(d, ".ofa", "mistakes", "security.md").is_file())
            self.assertIn("duplicate", run(d, "add", "--domain", "security", "--title", "Brand new unique mistake zzz").stdout)
            self.assertIn("zzz", run(d, "list", "--domain", "security").stdout)
            self.assertIn("1 hits", run(d, "search", "zzz", "--days", "30").stdout)

    def test_curated_seed_present_and_searchable(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("IDOR", run(d, "search", "IDOR").stdout)

    def test_bad_domain_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(d, "add", "--domain", "../x", "--title", "t").returncode, 2)

    def test_every_agent_has_ledger_domains_and_seed_files(self):
        # Meta-agents (pure orchestration, routing, planning, consensus, reviewing)
        # do not own a domain ledger; only domain specialists do.
        META = {
            "README.md", "orchestrator.md", "model-router.md",
            "plan-generator.md", "plan-critic.md", "plan-evaluator.md", "council.md",
            "diagram-maker.md", "archify.md", "understand-anything.md",
            "build-error-resolver.md", "unslop.md", "brag.md", "dsa-coach.md",
            "design-critic.md", "design-jury.md",
            "legal-jury.md", "security-jury.md", "product-jury.md",
            "code-review-jury.md", "launch-jury.md", "translation-jury.md",
            "pricing-jury.md", "ux-research-jury.md",
            "qa-jury.md",
            "reverse-engineer.md", "benchmark-suite.md",
            "red-team-self.md", "mcp-server.md", "project-memory.md",
            "figma-export.md", "research-streams.md", "changelog-auto.md",
            "observability-watchdog.md", "brief-diff.md",
            "competitor-radar.md", "legal-change-alerts.md",
            "runbook-generator.md", "scaffold-from-screenshot.md",
            "migration-safety.md",
            "integrations.md", "offline-mode.md", "visual-receipts.md",
        }
        for f in (ROOT / "agents").glob("*.md"):
            if f.name in META:
                continue
            text = f.read_text(encoding="utf-8")
            self.assertIn("**Ledger domains:**", text, f.name)
            line = [l for l in text.splitlines() if l.startswith("**Ledger domains:**")][0]
            for dom in [x.strip(" `") for x in line.split("`")[1::2]][0].split(","):
                self.assertTrue((ROOT / "knowledge" / "mistakes" / f"{dom.strip()}.md").is_file(), f"{f.name}: {dom}")

    def test_exported_agents_embed_brain(self):
        for f in (ROOT / "dist" / "claude-agents").glob("*.md"):
            self.assertIn("MASTER BRAIN", f.read_text(encoding="utf-8"), f.name)


if __name__ == "__main__":
    unittest.main()
