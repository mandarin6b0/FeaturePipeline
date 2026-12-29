"""Black-box installation checks. Never use the real global directory."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


INSTALLER = Path(__file__).resolve().parents[1] / "scripts/install.py"


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "skills"
        self.home.mkdir()
        self.setup_link = self.home / "feature-setup"
        self.feature_link = self.home / "feature"

    def install(self, revision="HEAD", *, fail=False, interrupt=None):
        command = [sys.executable]
        if interrupt:
            # Interrupt at the filesystem boundary while creating the second link.
            command += ["-c", """
import runpy, sys
from pathlib import Path
sys.argv.pop(0)
replace_link = sys.argv.pop(0) == "replace"
def interrupt(event, args):
    if event == 'os.symlink' and Path(args[1]).name == 'feature':
        if replace_link:
            link = Path(args[1]).with_name("feature-setup")
            link.unlink()
            link.write_text("replacement")
        raise KeyboardInterrupt
sys.addaudithook(interrupt)
runpy.run_path(sys.argv[0], run_name="__main__")
""", interrupt]
        result = subprocess.run(
            [*command, str(INSTALLER), revision, "--skills-dir", str(self.home)],
            text=True, capture_output=True, cwd=self.home,
        )
        if fail:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def test_repeat_preserves_links_and_resolves_the_shared_policy(self):
        self.install()
        before = {p: p.lstat().st_ino for p in self.home.iterdir()}
        self.install()
        self.assertEqual(set(before), {self.setup_link, self.feature_link})
        for path, inode in before.items():
            self.assertTrue(path.is_symlink())
            self.assertEqual(path.lstat().st_ino, inode)
            self.assertTrue((path / "SKILL.md").is_file())
            self.assertTrue((path.resolve().parents[1] / "knowledge/README.md").is_file())

    def test_foreign_entry_stops_both_links(self):
        self.feature_link.write_text("owned elsewhere")
        self.install(fail=True)
        self.assertEqual(list(self.home.iterdir()), [self.feature_link])
        self.assertEqual(self.feature_link.read_text(), "owned elsewhere")

    def test_dangling_link_is_a_collision(self):
        self.feature_link.symlink_to("missing")
        self.install(fail=True)
        self.assertEqual(list(self.home.iterdir()), [self.feature_link])
        self.assertEqual(self.feature_link.readlink(), Path("missing"))

    def test_interruption_removes_only_new_links(self):
        result = self.install(fail=True, interrupt="stop")
        self.assertIn("KeyboardInterrupt", result.stderr)
        self.assertEqual(list(self.home.iterdir()), [])
        self.install()
        self.feature_link.unlink()
        result = self.install(fail=True, interrupt="stop")
        self.assertIn("KeyboardInterrupt", result.stderr)
        self.assertEqual(list(self.home.iterdir()), [self.setup_link])
        self.assertTrue(self.setup_link.is_symlink())

    def test_invalid_revision_writes_nothing(self):
        self.install("deadbeefdeadbeefdeadbeefdeadbeefdeadbeef", fail=True)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_rollback_preserves_replacement(self):
        result = self.install(fail=True, interrupt="replace")
        self.assertIn("KeyboardInterrupt", result.stderr)
        self.assertEqual(self.setup_link.read_text(), "replacement")
        self.assertEqual(list(self.home.iterdir()), [self.setup_link])

    def test_indirect_target_is_a_collision_even_when_it_works(self):
        alias = self.home.parent / "foreign-alias"
        alias.symlink_to(INSTALLER.parents[1] / "skills" / "feature")
        self.feature_link.symlink_to(alias)
        self.assertTrue(self.feature_link.exists())
        self.install(fail=True)
        self.assertFalse(self.setup_link.is_symlink())
        self.assertEqual(self.feature_link.readlink(), alias)

    def test_untraversable_target_must_not_be_normalized(self):
        target = INSTALLER.parents[1] / "skills" / "missing" / ".." / "feature"
        self.feature_link.symlink_to(target)
        self.assertFalse(self.feature_link.exists())
        self.install(fail=True)
        self.assertFalse(self.setup_link.is_symlink())
        self.assertEqual(self.feature_link.readlink(), target)
