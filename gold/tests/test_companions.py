import hashlib, io, json, os, subprocess, sys, tarfile, tempfile, unittest, zipfile
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "companions.py"
sys.path.insert(0, str(SCRIPT.parent))
import companions  # noqa: E402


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
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills), OFA_NO_RTK="1").stdout, "")
            (skills / "caveman" / "SKILL.md").unlink()
            (Path(d) / ".ofa-companions-tried").touch()
            self.assertEqual(self.run_cmd("auto", "--dest", str(skills)).stdout, "")

    def test_skills_install_whole_without_git_and_reject_changed_files(self):
        def tarball(body):
            buf = io.BytesIO()
            with tarfile.open(fileobj=buf, mode="w:gz") as tar:
                for name, data in {"skills/ponytail/SKILL.md": body, "skills/ponytail/agents/a.toml": b"a", "LICENSE": b"MIT", "README.md": b"no"}.items():
                    info = tarfile.TarInfo("ponytail-abc/" + name)
                    info.size = len(data)
                    tar.addfile(info, io.BytesIO(data))
            return buf.getvalue()
        pin = ("o/ponytail", "abc", companions.digest({"SKILL.md": b"skill", "agents/a.toml": b"a"}), "MIT")
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(companions.COMPANIONS, ponytail=pin):
            target = Path(d, "skills", "ponytail")
            with mock.patch.object(companions, "download", return_value=tarball(b"changed")):
                self.assertIn("checksum", companions.fetch("ponytail", target))
            self.assertFalse(target.exists())
            with mock.patch.object(companions, "download", return_value=tarball(b"skill")):
                self.assertEqual(companions.fetch("ponytail", target), "")
            self.assertEqual(sorted(p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()), ["LICENSE", "SKILL.md", "agents/a.toml"])

    def test_download_retries_before_it_gives_up(self):
        answer = mock.MagicMock()
        answer.__enter__.return_value.read.return_value = b"ok"
        with mock.patch.object(companions.time, "sleep"), mock.patch.object(companions.urllib.request, "urlopen", side_effect=[OSError("reset"), answer]):
            self.assertEqual(companions.download("https://example.invalid/x"), b"ok")

    def test_skill_already_there_as_a_plugin_is_not_added_twice(self):
        with tempfile.TemporaryDirectory() as d:
            record = Path(d, "plugins", "installed_plugins.json")
            record.parent.mkdir()
            record.write_text(json.dumps({"version": 2, "plugins": {"caveman@caveman": []}}))
            self.assertTrue(companions.installed(Path(d, "skills"), "caveman"))
            self.assertFalse(companions.installed(Path(d, "skills"), "ponytail"))

    def test_rtk_outside_path_is_not_wired_in(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, HOME=d, USERPROFILE=d, OFA_BIN_DIR=d), \
                mock.patch.object(companions, "rtk_path", return_value=str(Path(d, "rtk"))), mock.patch.object(companions, "rtk_ok", return_value=True), \
                mock.patch.object(companions.shutil, "which", return_value=None), mock.patch.object(companions.subprocess, "run") as run:
            self.assertIn("not on PATH", companions.rtk_hook(True))
            run.assert_not_called()


class RtkTest(unittest.TestCase):
    """rtk never fails the install: tampered, truncated, unsupported or missing all fall back to token_saver."""

    def setUp(self):
        import importlib, sys as _s
        _s.path.insert(0, str(SCRIPT.parent))
        self.c = importlib.import_module("companions")
        self.home = tempfile.TemporaryDirectory()
        self.env = {k: os.environ.get(k) for k in ("HOME", "USERPROFILE", "PATH", "OFA_NO_RTK", "OFA_OFFLINE", "OFA_BIN_DIR")}
        os.environ.update(HOME=self.home.name, USERPROFILE=self.home.name, PATH="/nonexistent")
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
                           env={**os.environ, "HOME": self.home.name, "USERPROFILE": self.home.name, "PATH": "/nonexistent"})
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "[OFA] rtk missing (fallback: token_saver)"))


if __name__ == "__main__":
    unittest.main()
