import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import profile_refresh as p


class ProfileRefreshTests(unittest.TestCase):
    def test_escaped_markup(self):
        svg = p.panel('<unsafe>', 'Text & context', [('<first>', '<second>')], 'ok')
        self.assertIn('&lt;unsafe&gt;', svg)
        self.assertNotIn('<unsafe>', svg)
        self.assertIn('&amp;', svg)

    def test_event_description_does_not_invent_commit_details(self):
        self.assertEqual(p.event_label({'type': 'PushEvent', 'payload': {}}), 'Pushed code')
        self.assertEqual(
            p.event_label({'type': 'IssuesEvent', 'payload': {'action': 'opened'}}),
            'Issue: opened',
        )

    def test_snapshot_filters_private_and_other_owners(self):
        user = {'followers': 5}
        repos = [
            {'name': 'Open', 'owner': {'login': 'Armanasq'}, 'private': False,
             'fork': False, 'language': 'Python', 'stargazers_count': 7,
             'html_url': 'https://github.com/Armanasq/Open', 'pushed_at': '2026-10-10T10:00:00Z',
             'full_name': 'Armanasq/Open', 'default_branch': 'main'},
            {'name': 'Secret', 'owner': {'login': 'Armanasq'}, 'private': True,
             'fork': False, 'language': 'Python', 'stargazers_count': 999},
            {'name': 'Other', 'owner': {'login': 'Another'}, 'private': False,
             'fork': False, 'language': 'Python', 'stargazers_count': 99},
        ]
        events = [{'type': 'PushEvent', 'created_at': '2026-10-11T10:00:00Z',
                   'repo': {'name': 'Armanasq/Open'}, 'payload': {}},
                  {'type': 'PushEvent', 'created_at': '2026-10-12T10:00:00Z',
                   'repo': {'name': 'Armanasq/Transferred'}, 'payload': {}}]
        tree = {'truncated': False, 'tree': [{'path': 'README.md', 'type': 'blob'}]}
        with patch.object(p, 'fetch_json', side_effect=[user, repos, events, tree]):
            snap = p.build_snapshot('Armanasq', [{'name': 'Open', 'area': 'Research', 'label': 'Open project'}])
        self.assertEqual(snap['statistics']['original_public_repositories'], 1)
        self.assertEqual(snap['statistics']['stars_on_original_public_repositories'], 7)
        self.assertNotIn('Secret', json.dumps(snap))
        self.assertEqual(len(snap['events']), 1)
        self.assertEqual(snap['featured'][0]['label'], 'Open project')
        self.assertNotIn('Transferred', json.dumps(snap))

    def test_public_file_markers_are_not_quality_scores(self):
        tree = {"truncated": False, "tree": [
            {"path": "README.md", "type": "blob"},
            {"path": "tests/test_app.py", "type": "blob"},
            {"path": ".github/workflows/build.yml", "type": "blob"},
            {"path": "CITATION.cff", "type": "blob"},
        ]}
        checks = p.file_marker_signals(tree)
        self.assertTrue(checks["readme"])
        self.assertTrue(checks["tests"])
        self.assertTrue(checks["workflows"])
        self.assertTrue(checks["citation"])
        self.assertFalse(checks["license"])
        self.assertIsNone(p.file_marker_signals({"truncated": True})["license"])

    def test_placeholder_panels_are_replaced_but_real_metrics_survive(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            panel = folder / 'metrics' / 'chronicle.svg'
            panel.parent.mkdir(parents=True)
            panel.write_text('<svg><desc>Live snapshot pending</desc></svg>')
            snap = {
                'statistics': {
                    'public_followers': 2, 'stars_on_original_public_repositories': 3,
                    'original_public_repositories': 1,
                },
                'language_repository_counts': {'Python': 1},
                'events': [], 'events_status': 'available', 'featured': [],
            }
            p.write_metric_fallbacks(snap, folder)
            self.assertIn('data-generator="public-github-fallback"', panel.read_text())
            panel.write_text('<svg><title>Actual upstream metrics</title></svg>')
            p.write_metric_fallbacks(snap, folder)
            self.assertIn('Actual upstream metrics', panel.read_text())

    def test_written_svgs_and_digest_are_valid(self):
        snap = {
            'schema_version': 1, 'generated_at_utc': '2026-11-09T12:00:00+00:00',
            'login': 'Armanasq', 'statistics': {
                'public_repositories': 1, 'original_public_repositories': 1,
                'stars_on_original_public_repositories': 4, 'public_followers': 3,
            }, 'events': [], 'events_status': 'unavailable',
            'featured': [{'name': 'Open', 'area': 'Robotics', 'pushed_at': None, 'stars': 4}],
            'recent_public_repository_pushes': [{'name': 'Open', 'date': None}],
        }
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            p.write_profile(snap, folder / 'assets', folder / 'data' / 'snapshot.json')
            for name in ['overview', 'activity', 'research-radar', 'lineage', 'readiness', 'constellation']:
                output = (folder / 'assets' / (name + '.svg')).read_text()
                self.assertTrue(output.startswith('<svg'))
                self.assertIn('</svg>', output)
            self.assertEqual(json.loads((folder / 'data' / 'snapshot.json').read_text())['login'], 'Armanasq')
            for name in ['engineering', 'chronicle', 'recognition', 'ecosystem']:
                self.assertIn('data-generator="public-github-fallback"',
                              (folder / 'metrics' / (name + '.svg')).read_text())


if __name__ == '__main__':
    unittest.main()
