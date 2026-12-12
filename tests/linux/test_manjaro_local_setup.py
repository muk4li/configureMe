import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "linux/manjaro"))
try:
    import local_setup as setup
finally:
    sys.path.pop(0)


class LocalSetupTests(unittest.TestCase):
    def execute(self, query, apply=False, confirm=True, result=0, ids=None):
        verify, run, approval = Mock(), Mock(return_value=result), Mock(return_value=confirm)
        with contextlib.redirect_stdout(io.StringIO()):
            status = setup.setup(ids or ["git", "node-24", "vscode"], "manjaro", "x86_64",
                                 query, verify, run, approval, apply)
        return status, verify, run, approval

    def test_dry_run_never_executes(self):
        status, verify, run, approval = self.execute(lambda: {})
        self.assertEqual(status, 0)
        for mock in (verify, run, approval):
            mock.assert_not_called()

    def test_no_changes_even_with_apply(self):
        status, verify, run, approval = self.execute(lambda: {"git": "2"}, True)
        self.assertEqual(status, 0)
        for mock in (verify, run, approval):
            mock.assert_not_called()

    def test_confirmation_required(self):
        status, verify, run, approval = self.execute(lambda: {}, True, False)
        self.assertEqual(status, 2)
        verify.assert_called_once()
        run.assert_not_called()
        approval.assert_called_once()

    def test_apply_and_verify_only_missing_official_candidate(self):
        query = Mock(side_effect=[{}, {}, {"git": "2"}])
        status, _, run, _ = self.execute(query, True)
        self.assertEqual(status, 0)
        run.assert_called_once_with(["/usr/bin/sudo", "/usr/bin/pacman", "-Syu", "--needed", "--", "git"])

    def test_changed_state_aborts(self):
        status, _, run, _ = self.execute(Mock(side_effect=[{}, {"git": "2"}]), True)
        self.assertEqual(status, 2)
        run.assert_not_called()

    def test_failed_install_or_verification(self):
        self.assertEqual(self.execute(lambda: {}, True, result=1)[0], 1)
        self.assertEqual(self.execute(lambda: {}, True)[0], 1)

    def test_repo_policy(self):
        for repos in ["core\nextra\ncustom\n", "core\n"]:
            with patch.object(setup.subprocess, "run", return_value=Mock(stdout=repos)):
                with self.assertRaises(ValueError):
                    setup.check_repositories()
        with patch.object(setup.subprocess, "run", side_effect=[Mock(stdout="core\nextra\nmultilib\n"), Mock(stdout=""), Mock(stdout="")]):
            setup.check_repositories()

    def test_node_only_apply_and_repeat(self):
        found = set()
        def probe(ids):
            return {f"node-{major}": {"state": "installed" if major in found else "missing", "matches": []}
                    for major in (24, 26)}
        def install(major):
            found.add(major)
            return True
        query, verify, run, approval = Mock(return_value={}), Mock(), Mock(), Mock(return_value=True)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(setup.setup(["node-24", "node-26"], "manjaro", "x86_64", query,
                                        verify, run, approval, True, probe, install), 0)
            approval.reset_mock()
            self.assertEqual(setup.setup(["node-24", "node-26"], "manjaro", "x86_64", query,
                                        verify, run, approval, True, probe, install), 0)
        self.assertEqual(found, {24, 26})
        approval.assert_not_called()
        run.assert_not_called()
        verify.assert_not_called()

    def test_node_probe_preserves_existing(self):
        result = setup.node_setup.probe(["node-24", "node-26", "npm"], Path("/tmp"),
            check=lambda path, home: {"package": "node/npm", "version": "v24.2.0 / npm 11.0.0"},
            paths=[Path("/usr/bin/node")])
        self.assertEqual(result["node-24"]["state"], "installed")
        self.assertEqual(result["node-26"]["state"], "missing")
        self.assertEqual(result["npm"]["state"], "review-version-manager")

    def test_pacman_repeat_is_idempotent(self):
        packages = {}
        def query():
            return dict(packages)
        def run(command):
            packages["git"] = "2"
            return 0
        runner = Mock(side_effect=run)
        approval, verify = Mock(return_value=True), Mock()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(setup.setup(["git"], "manjaro", "x86_64", query,
                                        verify, runner, approval, True), 0)
            self.assertEqual(setup.setup(["git"], "manjaro", "x86_64", query,
                                        verify, runner, approval, True), 0)
        runner.assert_called_once()
        verify.assert_called_once()
        approval.assert_called_once()
