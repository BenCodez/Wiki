"""Focused tests for the wiki source validator."""
import shutil
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_wiki import validate, without_fences

HEADER = "---\ntitle: Test\npublished: true\neditor: markdown\n---\n\n"


class WikiValidationTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name)
        (self.root / ".wikijs").mkdir()
        (self.root / "VotingPlugin").mkdir()
        (self.root / "home.md").write_text(HEADER + "# Home\n")
        self.page = self.root / "VotingPlugin" / "Guide.md"
        self.page.write_text(HEADER + "[Home](/)\n")
        schema = Path(__file__).resolve().parents[3] / ".wikijs/navigation-v3.schema.json"
        shutil.copy(schema, self.root / ".wikijs")
        self.nav = self.root / ".wikijs" / "navigation-v3.json"
        self.nav.write_text(json.dumps({"schemaVersion": 3, "locales": [{"locale": "en", "items": [
            {"id": "a", "type": "link", "target": "/en/VotingPlugin/Guide"}
        ]}]}))

    def test_valid_page_and_navigation(self):
        self.assertEqual([], validate(self.root, [self.page]))

    def test_missing_local_page(self):
        self.page.write_text(HEADER + "[Missing](/VotingPlugin/Missing)\n")
        self.assertTrue(any("broken internal link" in e for e in validate(self.root, [self.page])))

    def test_fenced_examples_are_ignored(self):
        self.page.write_text(HEADER + "~~~yaml\n[NotLink](/missing)\n~~~\n[Home](/)\n")
        self.assertEqual([], validate(self.root, [self.page]))
        self.assertNotIn("NotLink", without_fences(self.page.read_text()))

    def test_external_links_are_not_fetched(self):
        self.page.write_text(HEADER + "[External](https://example.org/a)\n[Anchor](#part)\n")
        self.assertEqual([], validate(self.root, [self.page]))

    def test_missing_nav_target(self):
        content = json.loads(self.nav.read_text())
        content["locales"][0]["items"][0]["target"] = "/en/VotingPlugin/Gone"
        self.nav.write_text(json.dumps(content))
        self.assertTrue(any("missing navigation page" in e for e in validate(self.root, [self.page])))

    def test_nested_v3_links_are_checked(self):
        data = json.loads(self.nav.read_text())
        link = {"type": "link", "id": "child", "target": "/en/Missing"}
        data["locales"][0]["items"][0]["children"] = [link]
        self.nav.write_text(json.dumps(data))
        self.assertTrue(any("missing navigation page" in e for e in validate(self.root, [])))

    def test_legacy_url_resolves_to_new_filename(self):
        target = self.root / "votingplugin" / "commands-permissions.md"
        target.parent.mkdir()
        target.write_text(HEADER + "# Commands")
        self.page.write_text(HEADER + "[Commands](/VotingPlugin/Commands-&-Permissions)")
        self.assertEqual([], validate(self.root, [self.page]))

    def test_missing_frontmatter(self):
        self.page.write_text("# No metadata\n")
        self.assertTrue(any("missing YAML front matter" in e for e in validate(self.root, [self.page])))

    def test_inline_code_link_example_is_not_validated(self):
        self.page.write_text(HEADER + "[Home](/) and `[sample](/missing)` as literal syntax\n")
        self.assertEqual([], validate(self.root, [self.page]))

    def test_reference_link_destination_is_checked(self):
        self.page.write_text(HEADER + "[Missing][target]\n\n[target]: /VotingPlugin/Does-Not-Exist\n")
        self.assertTrue(any("broken internal link" in e for e in validate(self.root, [self.page])))

    def test_valid_reference_link_and_code_span_definition(self):
        self.page.write_text(HEADER + "[Home][home]\n\n[home]: /\n" +
                             "Syntax: `[x]: /VotingPlugin/Does-Not-Exist`\n")
        self.assertEqual([], validate(self.root, [self.page]))

    def test_reject_outside_repository(self):
        self.page.write_text(HEADER + "[Escape](../../../etc/passwd)\n")
        self.assertTrue(any("escapes repository" in e for e in validate(self.root, [self.page])))


if __name__ == "__main__":
    unittest.main()
