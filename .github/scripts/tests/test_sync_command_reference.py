import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync_command_reference as sync

SHA = "a" * 40
BUILD = {"number": 42, "result": "SUCCESS", "building": False,
         "actions": [{}, {"lastBuiltRevision": {"SHA1": SHA}}]}


class SyncTest(unittest.TestCase):
    def test_jenkins_pins_only_completed_successful_builds_with_one_revision(self):
        self.assertEqual(sync.parse_build(BUILD), {"build": 42, "commit": SHA})
        with self.assertRaises(ValueError):
            sync.parse_build(dict(BUILD, result="UNSTABLE"))
        with self.assertRaises(ValueError):
            sync.parse_build(dict(BUILD, actions=BUILD["actions"] + [
                {"lastBuiltRevision": {"SHA1": "b" * 40}}]))

    def test_advertised_build_must_match_numbered_build(self):
        alternate = dict(BUILD, number=41)
        with self.assertRaisesRegex(ValueError, "advertised"):
            sync.latest_build(lambda url: json.dumps(BUILD if "/lastStableBuild/" in url else alternate))

    def test_snapshot_uses_one_pinned_commit_and_writes_only_artifacts(self):
        command = 'new CommandHandler(plugin, new String[] { "Help" }, "VotingPlugin.Player", "Help");'
        urls = []
        def getter(url):
            urls.append(url)
            if url.startswith(sync.JENKINS):
                return json.dumps(BUILD)
            if url.endswith("/placeholders/PlaceHolders.java"):
                return "\n".join(f'placeholders.add(new PlaceHolder<User>("P{i}") {{}});' for i in range(30))
            return "private void loadVoteCommand() {\n" + command * 100 + "\n}"

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            page = root / "VotingPlugin.md"
            page.write_text("existing wiki page")
            output = root / "artifact"
            self.assertEqual(sync.snapshot(output, getter), 42)
            self.assertEqual(sorted(p.name for p in output.iterdir()),
                             ["Commands-Development.md", "PlaceholderAPI-Development.md", "development.json"])
            self.assertIn("Development only", (output / "Commands-Development.md").read_text())
            self.assertIn("%votingplugin_p0%", (output / "PlaceholderAPI-Development.md").read_text())
            self.assertEqual(page.read_text(), "existing wiki page")
        self.assertTrue(all(SHA in url for url in urls[2:]))

    def test_stage_replaces_exactly_two_development_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            wiki, artifact = root / "wiki", root / "artifact"
            wiki.mkdir()
            artifact.mkdir()
            page = "---\ntitle: Development\npublished: false\n---\n> **Development only:** build 42\n"
            (artifact / "Commands-Development.md").write_text(page)
            (artifact / "PlaceholderAPI-Development.md").write_text(page)
            (artifact / "Commands-&-Permissions.md").write_text("unexpected replacement")
            regular = wiki / "Commands-&-Permissions.md"
            regular.write_text("regular guide")
            sync.stage_pages(artifact, wiki)
            self.assertEqual(regular.read_text(), "regular guide")
            self.assertEqual((wiki / "Commands-Development.md").read_text(), page.replace("false", "true"))
            self.assertEqual((wiki / "PlaceholderAPI-Development.md").read_text(), page.replace("false", "true"))
            self.assertEqual(len(list(wiki.iterdir())), 3)

            (artifact / "Commands-Development.md").write_text(page.replace("42", "43"))
            (artifact / "PlaceholderAPI-Development.md").unlink()
            with self.assertRaises(FileNotFoundError):
                sync.stage_pages(artifact, wiki)
            self.assertIn("build 42", (wiki / "Commands-Development.md").read_text())
