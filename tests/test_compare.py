"""Run the bundled read-only helper through its public CLI."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skill-advisor/scripts/compare_contents.py"


class ComparisonTest(unittest.TestCase):
    def test_plain_tree_and_local_edits(self):
        with TemporaryDirectory() as folder:
            paths = [Path(folder) / name for name in ("installed", "baseline", "proposed")]
            for path in paths:
                path.mkdir()
                (path / "SKILL.md").write_text("sample")
            def report():
                return json.loads(subprocess.check_output([sys.executable, SCRIPT, *paths]))
            self.assertEqual(report()["status"], "current")
            (paths[2] / "notes.md").write_text("test")
            self.assertEqual(report(), {"status": "different", "changed": ["notes.md"]})
            self.assertFalse((paths[0] / "notes.md").exists())
            (paths[0] / "notes.md").write_text("my work")
            self.assertEqual(report()["status"], "local changes")
            (paths[0] / "link").symlink_to(paths[2])
            self.assertNotEqual(subprocess.run([sys.executable, SCRIPT, *paths]).returncode, 0)
