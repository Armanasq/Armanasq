import json
import unittest
from pathlib import Path

from scripts.update_profile_readme import render, replace_section

ROOT = Path(__file__).resolve().parents[1]


class PortfolioRenderTests(unittest.TestCase):
    def setUp(self):
        self.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        featured = json.loads((ROOT / "config/featured.json").read_text(encoding="utf-8"))["featured"]
        self.snapshot = {"featured": [dict(r, url=f"https://github.com/Armanasq/{r['name']}", stars=i) for i, r in enumerate(featured)], "events": []}

    def test_real_readme_markers_and_editorial_order(self):
        rendered = render(self.readme, self.snapshot)
        self.assertEqual(render(rendered, self.snapshot), rendered)
        self.assertLess(rendered.index('>qnav</a>'), rendered.index('>Go2 navigation simulation</a>'))
        for item in self.snapshot["featured"]:
            self.assertIn(item["url"], rendered)
        for removed in ("phd_tracker", "Deep-VO", "3D-Attention-U-Net", "OpenSLAM"):
            self.assertNotIn(removed, rendered)

    def test_escaped_labels_and_unexpected_urls(self):
        item = self.snapshot["featured"][0]
        item["label"] = "<unsafe>&"
        self.assertIn("&lt;unsafe&gt;&amp;", render(self.readme, self.snapshot))
        item["url"] = "https://github.com/Armanasq/qnav/../../another"
        with self.assertRaises(ValueError):
            render(self.readme, self.snapshot)

    def test_duplicate_repositories_rejected(self):
        self.snapshot["featured"].insert(0, self.snapshot["featured"][0])
        with self.assertRaises(ValueError):
            render(self.readme, self.snapshot)

    def test_invalid_markers_rejected(self):
        with self.assertRaises(ValueError):
            replace_section("end start", "start", "end", "body")

    def test_activity_is_explicit_when_unavailable(self):
        self.snapshot["events"] = [{"repository": "ArmanAsgharpoor/old", "url": "https://github.com/ArmanAsgharpoor/old"}]
        rendered = render(self.readme, self.snapshot)
        self.assertIn("No recent owned public repository events", rendered)
        self.assertNotIn("ArmanAsgharpoor/old", rendered)


if __name__ == "__main__":
    unittest.main()
