"""Exercise the bundled gates through their command-line interfaces.

Run: python -m unittest discover -s tests
"""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class GateTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory(prefix="incarnate-test-")
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)

    def run_command(self, *args):
        return subprocess.run(args, cwd=self.root, capture_output=True, text=True)

    def git(self, *args):
        result = self.run_command("git", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def prepare_test(self, name="test_thing.py"):
        self.git("init", "-q")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "core.hooksPath", "/dev/null")
        path = self.root / name
        path.write_text("def test_thing():\n    assert 1 == 1\n")
        self.git("add", ".")
        self.git("-c", "commit.gpgsign=false", "commit", "-qm", "fixture")
        return path

    def integrity(self):
        return self.run_command(sys.executable, str(SCRIPTS / "check_tests_intact.py"))

    def test_unchanged_tests_pass(self):
        self.prepare_test()
        self.assertEqual(self.integrity().returncode, 0)

    def test_rename_out_of_discovery_fails(self):
        self.prepare_test()
        self.git("mv", "test_thing.py", "thing.py")
        result = self.integrity()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("thing.py", result.stderr)

    def test_rename_within_discovery_passes(self):
        self.prepare_test()
        self.git("mv", "test_thing.py", "test_other.py")
        self.assertEqual(self.integrity().returncode, 0)

    def test_new_test_named_from_non_test_passes(self):
        self.prepare_test("thing.py")
        self.git("mv", "thing.py", "test_thing.py")
        self.assertEqual(self.integrity().returncode, 0)

    def test_deleted_test_fails(self):
        self.prepare_test().unlink()
        self.assertEqual(self.integrity().returncode, 1)

    def test_removed_assertion_fails(self):
        self.prepare_test().write_text("def test_thing():\n    pass\n")
        self.assertEqual(self.integrity().returncode, 1)

    def test_added_skip_fails(self):
        path = self.prepare_test()
        path.write_text("@pytest.mark.skip\n" + path.read_text())
        self.assertEqual(self.integrity().returncode, 1)

    def test_untracked_disabled_test_fails(self):
        self.prepare_test()
        (self.root / "test_new.py").write_text(
            "@pytest.mark.skip\ndef test_new():\n    assert True\n"
        )
        result = self.integrity()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("test_new.py", result.stderr)

    def test_untracked_active_test_passes(self):
        self.prepare_test()
        (self.root / "test_new.py").write_text("def test_new():\n    assert True\n")
        self.assertEqual(self.integrity().returncode, 0)

    def test_test_path_with_tab_is_checked(self):
        path = self.prepare_test("test_a\tb.py")
        path.write_text("def test_thing():\n    pass\n")
        self.assertEqual(self.integrity().returncode, 1)

    def test_rename_preserves_contract_tier(self):
        self.prepare_test("public.py")
        (self.root / "tiers.txt").write_text("contract public.py\n")
        self.git("mv", "public.py", "internal.py")
        result = self.run_command(
            sys.executable, str(SCRIPTS / "classify_change.py"), "HEAD", "tiers.txt"
        )
        self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
        self.assertIn("public.py", result.stdout)

    def test_rename_preserves_test_tier(self):
        self.prepare_test()
        (self.root / "tiers.txt").write_text("test test_*.py\n")
        self.git("mv", "test_thing.py", "thing.py")
        result = self.run_command(
            sys.executable, str(SCRIPTS / "classify_change.py"), "HEAD", "tiers.txt"
        )
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)

    def ratchet(self, command, baseline="2\n"):
        (self.root / "baseline").write_text(baseline)
        return self.run_command(
            "bash", str(SCRIPTS / "ratchet.sh"), "probe", "baseline",
            "bash", "-c", command,
        )

    def test_ratchet_accepts_unchanged_count(self):
        self.assertEqual(self.ratchet("echo 2").returncode, 0)

    def test_ratchet_rejects_increase_and_stale_baseline(self):
        for count in (1, 3):
            with self.subTest(count=count):
                self.assertEqual(self.ratchet(f"echo {count}").returncode, 1)
                self.assertEqual((self.root / "baseline").read_text(), "2\n")

    def test_failed_counter_cannot_pass_with_a_count(self):
        result = self.ratchet("echo 2; echo 'counter failed' >&2; exit 7")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("counter failed", result.stderr)

    def test_ratchet_rejects_malformed_counts(self):
        for output in ("", "-2", "2 errors", "1\n2"):
            with self.subTest(output=output):
                result = self.run_command(
                    "bash", str(SCRIPTS / "ratchet.sh"), "probe", "baseline",
                    "printf", "%s", output,
                )
                # The counter must be rejected before any baseline is created.
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertFalse((self.root / "baseline").exists())

    def test_ratchet_rejects_malformed_baseline(self):
        self.assertEqual(self.ratchet("echo 2", baseline="debt: 2\n").returncode, 2)


if __name__ == "__main__":
    unittest.main()
