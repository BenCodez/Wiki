import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync_command_reference as sync

SHA = "a" * 40


class SyncTest(unittest.TestCase):
    def test_jenkins_pins_only_a_completed_success_with_one_revision(self):
        data = {"number": 42, "result": "SUCCESS", "building": False,
                "actions": [{}, {"lastBuiltRevision": {"SHA1": SHA}}]}
        self.assertEqual(sync.parse_build(data), {"build": 42, "commit": SHA})
        with self.assertRaises(ValueError):
            sync.parse_build(dict(data, result="UNSTABLE"))
        data["actions"].append({"lastBuiltRevision": {"SHA1": "b" * 40}})
        with self.assertRaises(ValueError):
            sync.parse_build(data)

    def test_release_verification_rejects_a_mismatched_pinned_commit(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            manifest = root / ".github/command-reference/release.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text(json.dumps({"version": "7.1.1", "commit": SHA}))
            public = {"tag_name": "7.1.1", "draft": False, "prerelease": False}
            with patch.object(sync, "resolve_release", return_value="b" * 40):
                with self.assertRaisesRegex(ValueError, "does not match"):
                    sync.verify("release", root, lambda _: json.dumps(public))

    def test_development_ignores_a_new_build_with_identical_commands(self):
        content = "\n## Administrator commands\n| Command |\n"
        self.assertTrue(sync.compare_development("Build 42" + content, "Build 43" + content))
        self.assertFalse(sync.compare_development("Build 42" + content, "Build 43" + content + "New row\n"))

    def test_command_only_development_requires_explicit_migration(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            manifest = root / ".github/command-reference/development.json"
            manifest.parent.mkdir(parents=True)
            manifest.write_text(json.dumps({"build": 42, "commit": SHA}))
            page = root / sync.PAGES["development"]
            page.parent.mkdir()
            page.write_text("Existing command snapshot")
            with patch.object(sync, "render_page", return_value=page.read_text()):
                sync.verify("development", root, allow_legacy_development=True)
                with self.assertRaises(FileNotFoundError):
                    sync.verify("development", root)
            manifest.unlink()
            page.unlink()
            with self.assertRaisesRegex(ValueError, "snapshot was removed"):
                sync.verify("development", root, check_build=True)
