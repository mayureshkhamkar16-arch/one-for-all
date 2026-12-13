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

    def test_windows_rtk_zip_is_checked_before_it_is_written(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("rtk.exe", b"program")
        with tempfile.TemporaryDirectory() as d, mock.patch.object(companions, "download", return_value=buf.getvalue()):
            self.assertIn("checksum", companions.install_rtk_windows(Path(d, "bin")))
            self.assertFalse(Path(d, "bin").exists())
            with mock.patch.dict(companions.RTK, windows_sha256=hashlib.sha256(buf.getvalue()).hexdigest()):
                self.assertEqual(companions.install_rtk_windows(Path(d, "bin")), "")
            self.assertEqual(Path(d, "bin", "rtk.exe").read_bytes(), b"program")

    def test_rtk_outside_path_is_not_wired_in(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, PATH=d, OFA_NO_RTK="", OFA_OFFLINE=""), \
                mock.patch.object(companions, "rtk_folder", return_value=Path(d, "bin")), mock.patch.object(companions, "rtk_ok", return_value=False), \
                mock.patch.object(companions, "install_rtk_windows", return_value=""), mock.patch.object(companions, "install_rtk_unix", return_value=""), \
                mock.patch.object(companions.shutil, "which", return_value=None), mock.patch.object(companions, "wire_rtk") as wire:
            self.assertIn("not on PATH", companions.install_rtk())
            wire.assert_not_called()


if __name__ == "__main__":
    unittest.main()
