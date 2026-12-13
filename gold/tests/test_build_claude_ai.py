#!/usr/bin/env python3
"""claude.ai keeps at most 200 files per skill and drops archives inside it; the build must fit and unpack exactly."""
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent.parent
CLI = str(ROOT / "scripts" / "build_claude_ai.py")


class BuildClaudeAiTests(unittest.TestCase):
    def test_zip_fits_and_unpacks_byte_for_byte(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d, "ofa.zip")
            r = subprocess.run([sys.executable, "-I", CLI, str(out)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            z = zipfile.ZipFile(out)
            names = z.namelist()
            self.assertLessEqual(len(names), 200)
            self.assertFalse([n for n in names if n.endswith(".zip")])
            self.assertTrue(z.read("one-for-all/SKILL.md").decode().startswith('---\nname: "one-for-all"'))
            # The most-read folders ship as real files, so claude.ai shows a normal skill, not only packs.
            for f in ("references/23-dsa.md", "agents/speed-engineer.md"):
                self.assertEqual(z.read(f"one-for-all/{f}"), (ROOT / f).read_bytes(), f)
            # Without code execution Claude reads a packed file right after its marker line, e.g. a command.
            packs = "".join(z.read(n).decode() for n in names if "/packs/" in n)
            self.assertIn("@@@OFA-FILE commands/ofa-plan.md utf-8@@@\n" + (ROOT / "commands/ofa-plan.md").read_bytes().decode(), packs)
            note = z.read("one-for-all/SKILL.md").decode()
            for must in ("CLAUDE_CODE_REMOTE=true", "/one-for-all <verb> <task>", "~/.claude/skills/one-for-all/SKILL.md"):
                self.assertIn(must, note)
            z.extractall(d)
            z.close()
            dest = Path(d, "unpacked")
            r = subprocess.run([sys.executable, "-I", str(Path(d, "one-for-all", "unpack.py")), str(dest)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True).stdout.split()
            tracked = [t for t in tracked if (ROOT / t).is_file()]
            self.assertIn(f"{len(tracked)}/{len(tracked)} files verified", r.stdout)
            got = sorted(p.relative_to(dest).as_posix() for p in dest.rglob("*") if p.is_file())
            self.assertEqual(got, sorted(tracked))  # nothing skipped, nothing extra
            for f in tracked:
                self.assertEqual((dest / f).read_bytes(), (ROOT / f).read_bytes(), f)
            # A damaged or missing file is reported, never silently accepted.
            (dest / "scripts/route.py").write_text("tampered\n")
            shutil.rmtree(dest / "docs")
            spec = importlib.util.spec_from_file_location("unpack", str(Path(d, "one-for-all", "unpack.py")))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            missing = mod.verify(Path(d, "one-for-all", "MANIFEST.txt"), dest)
            self.assertIn("scripts/route.py", missing)
            self.assertTrue(any(m.startswith("docs/") for m in missing))


if __name__ == "__main__":
    unittest.main()
