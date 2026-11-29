from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import generate_placeholder_reference as papi


class PlaceholderTest(unittest.TestCase):
    def setUp(self):
        fixtures = '\n'.join(f'placeholders.add(new PlaceHolder<User>("Base_{i}") {{}});' for i in range(30))
        self.source = fixtures + """
          // placeholders.add(new PlaceHolder<User>("LineComment") {});
          /* placeholders.add(new PlaceHolder<User>("Commented") {}); */
          placeholders.add(new PlaceHolder<User>("Points") {}.withDescription("Points | coins <script>"));
          placeholders.add(new PlaceHolder<User>("Last_" + voteSite.getKey()) {});
          placeholders.add(new CalculatingPlaceholder<User>("Next_" + voteSite.getKey()) {});
          placeholders.add(new PlaceHolder<User>("Total_" + top.toString()) {});
          placeholders.add(platformOwnedWithOfflineWorkerFallback(new PlaceHolder<User>("SitesAvailable") {}.withDescription("Site count")));
          nonPlayerPlaceholders.add(new NonPlayerPlaceHolder<User>("Top_All_") {}.useStartsWith());
          placeholders.add(new PlaceHolder<User>("Unknown_" + resolve()) {});
        """

    def test_inventory_uses_registered_literals_and_does_not_invent_prefix_suffixes(self):
        output = papi.generate(self.source, {"version": "7.1.1"})
        self.assertIn("`%votingplugin_points%`", output)
        self.assertIn("`%votingplugin_last_<site>%`", output)
        self.assertIn("`%votingplugin_next_<site>%`", output)
        self.assertIn("`%votingplugin_total_<period>%` | Period family", output)
        self.assertIn("`%votingplugin_sitesavailable%` | Exact identifier | Site count", output)
        self.assertIn("`votingplugin_top_all_` | Prefix", output)
        self.assertNotIn("%votingplugin_top_all_%", output)
        self.assertNotIn("commented", output.lower())
        self.assertNotIn("linecomment", output.lower())
        self.assertNotIn("unknown_", output.lower())
        self.assertIn("omitted 1 registration", output)
        self.assertIn("Points &#124; coins &lt;script&gt;", output)

    def test_development_is_marked_and_links_to_existing_guide(self):
        output = papi.generate(self.source, {"build": 42, "commit": "a" * 40})
        self.assertIn("Development only", output)
        self.assertIn("/job/VotingPlugin/42/", output)
        self.assertIn("/VotingPlugin/PlaceHolderAPI-placeholders", output)
        self.assertIn("published: false", output)
