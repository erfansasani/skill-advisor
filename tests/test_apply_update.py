import importlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "skill-advisor/scripts"
sys.path.insert(0, str(SCRIPTS))
updater = importlib.import_module("apply_update")


@unittest.skipUnless(sys.platform == "linux", "Atomic exchange is Linux-only")
class UpdateTest(unittest.TestCase):
    def setUp(self):
        fixture = TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        root = Path(fixture.name)
        self.installed, self.baseline, self.proposed = (
            root / name for name in ("installed", "baseline", "proposed")
        )
        for path, text in zip((self.installed, self.baseline, self.proposed), ("old", "old", "new")):
            path.mkdir()
            (path / "SKILL.md").write_text(text)
            (path / "receipt.json").write_text(text)
        self.args = SimpleNamespace(installed=self.installed, baseline=self.baseline,
                                    proposed=self.proposed, source="fixture/repo@abc", version="2.0")

    def run_cli(self, action, *args):
        return subprocess.run([sys.executable, SCRIPTS / "apply_update.py", action,
                               self.installed, self.baseline, self.proposed,
                               "--source", self.args.source, "--version", self.args.version, *args],
                              capture_output=True, text=True)

    def test_review_decline_approval_and_install(self):
        response = json.loads(self.run_cli("review").stdout)
        self.assertEqual(response["version"], "2.0")
        self.assertEqual((self.installed / "SKILL.md").read_text(), "old")
        self.assertEqual(json.loads(self.run_cli("apply", "--decision", "decline").stdout),
                         {"status": "declined"})
        self.assertEqual(self.run_cli("apply").returncode, 2)
        self.assertEqual(self.run_cli("apply", "--decision", "approve", "--approval", "wrong").returncode, 2)
        self.assertEqual((self.installed / "SKILL.md").read_text(), "old")
        result = json.loads(self.run_cli("apply", "--decision", "approve", "--approval",
                                         response["approval"]).stdout)
        self.assertEqual(result["status"], "installed")
        self.assertEqual((self.installed / "receipt.json").read_text(), "new")
        self.assertEqual((Path(result["backup"]) / "receipt.json").read_text(), "old")

    def test_modified_target_invalidates_review(self):
        approval = json.loads(self.run_cli("review").stdout)["approval"]
        (self.proposed / "SKILL.md").write_text("different")
        result = self.run_cli("apply", "--decision", "approve", "--approval", approval)
        self.assertEqual(result.returncode, 2)
        self.assertEqual((self.installed / "SKILL.md").read_text(), "old")

    def test_failed_verification_restores_files_and_receipt(self):
        self.args.approval = updater.review(self.args)["approval"]
        self.args.decision = "approve"
        verify = updater.verify

        def fail_on_new_install(path, digest):
            if path == self.installed and (path / "SKILL.md").read_text() == "new":
                raise ValueError("Injected post-exchange verification failure")
            verify(path, digest)

        with patch.object(updater, "verify", side_effect=fail_on_new_install):
            self.assertEqual(updater.apply(self.args)["status"], "rolled back")
        self.assertEqual(updater.manifest(self.installed), updater.manifest(self.baseline))
