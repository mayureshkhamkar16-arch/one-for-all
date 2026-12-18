import os, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "companions.py"


class CompanionsTest(unittest.TestCase):
    def run_cmd(self, *args, **env):
        e = {**os.environ, **env}
        return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, env=e)

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cmd("install", "--dry-run", "--dest", d)
            self.assertEqual(r.returncode, 0)
            self.assertIn("ponytail", r.stdout)
            self.assertEqual(os.listdir(d), [])

    def test_offline_skips_without_failing(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cmd("install", "--dest", d, OFA_OFFLINE="1")
            self.assertEqual(r.returncode, 0)
            self.assertEqual(os.listdir(d), [])

    def test_auto_is_silent_when_opted_out_installed_or_tried_today(self):
        with tempfile.TemporaryDirectory() as d:
            skills = Path(d) / "skills"
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills), OFA_NO_COMPANIONS="1").stdout, "")
            for name in ("ponytail", "caveman", "i-have-adhd"):
                (skills / name).mkdir(parents=True)
                (skills / name / "SKILL.md").write_text("x")
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills)).stdout, "")
            (skills / "caveman" / "SKILL.md").unlink()
            (Path(d) / ".ofa-companions-tried").touch()
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills)).stdout, "")


class RtkTest(unittest.TestCase):
    """rtk never fails the install: tampered, truncated, unsupported or missing all fall back to token_saver."""

    def setUp(self):
        import importlib, sys as _s
        _s.path.insert(0, str(SCRIPT.parent))
        self.c = importlib.import_module("companions")
        self.home = tempfile.TemporaryDirectory()
        self.env = {k: os.environ.get(k) for k in ("HOME", "PATH", "OFA_NO_RTK", "OFA_OFFLINE", "OFA_BIN_DIR")}
        os.environ.update(HOME=self.home.name, PATH="/nonexistent")
        for k in ("OFA_NO_RTK", "OFA_OFFLINE", "OFA_BIN_DIR"):
            os.environ.pop(k, None)

    def tearDown(self):
        for k, v in self.env.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        self.home.cleanup()

    def fake(self, body):
        import io as _io

        class R(_io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False
        return lambda url, timeout=60: R(body)

    def test_tampered_download_writes_nothing(self):
        if not self.c.rtk_target()[0]:
            self.skipTest("no pinned build for this platform")
        msg = self.c.install_rtk(fetch_url=self.fake(b"not the archive"))
        self.assertIn("checksum mismatch", msg)
        self.assertFalse((Path(self.home.name) / ".local" / "bin").exists())

    def test_download_error_falls_back(self):
        def boom(url, timeout=60):
            raise OSError("network unreachable")
        if not self.c.rtk_target()[0]:
            self.skipTest("no pinned build for this platform")
        self.assertIn("token_saver", self.c.install_rtk(fetch_url=boom))

    def test_unsupported_platform_and_opt_out(self):
        self.assertIsNone(self.c.rtk_target("win32", "ARM64")[0])
        os.environ["OFA_NO_RTK"] = "1"
        self.assertIn("token_saver", self.c.install_rtk())

    def test_archive_slip_and_links_are_ignored(self):
        import io as _io, tarfile, zipfile
        buf = _io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w:gz") as t:
            link = tarfile.TarInfo("rtk"); link.type = tarfile.SYMTYPE; link.linkname = "/etc/passwd"
            t.addfile(link)
            evil = tarfile.TarInfo("../../x/rtk"); data = b"evil"; evil.size = len(data)
            t.addfile(evil, _io.BytesIO(data))
        self.assertEqual(self.c.extract_binary("a.tar.gz", buf.getvalue(), "rtk"), b"evil")  # bytes only, never a path
        z = _io.BytesIO()
        with zipfile.ZipFile(z, "w") as zf:
            zf.writestr("a/rtk.exe", b"1"); zf.writestr("b/rtk.exe", b"2")
        self.assertIsNone(self.c.extract_binary("a.zip", z.getvalue(), "rtk.exe"))  # ambiguous -> refuse

    def test_hook_needs_consent_and_rtk(self):
        self.assertIn("not installed", self.c.rtk_hook(True))
        self.assertIn("nothing to undo", self.c.rtk_hook(False))
        self.assertFalse((Path(self.home.name) / ".claude").exists())

    def test_session_line_without_rtk(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "rtk-line"], capture_output=True, text=True,
                           env={**os.environ, "HOME": self.home.name, "PATH": "/nonexistent"})
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "[OFA] rtk missing (fallback: token_saver)"))


if __name__ == "__main__":
    unittest.main()
