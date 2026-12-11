"""Offline checks for the plays mirrored from GTM GOAT: frontmatter, KPI header, composition, no leaks."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'gtm'
PLAYS = ROOT / 'plays'
MODULES = ('01-knowledge-from-customer-data', '02-playbook-and-workspace-map', '03-find-sources',
           '04-qualify-companies', '05-find-and-link-contacts', '06-qualify-and-enrich-contacts',
           '07-copy-and-sequence', '08-enrollment', '09-reply-handling', '10-measure-and-scale-winners')
UUID = re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b')


class MirroredPlays(unittest.TestCase):
    def plays(self):
        found = sorted(PLAYS.glob('*/SKILL.md'))
        self.assertTrue(found)
        return found

    def test_frontmatter_and_kpi_header(self):
        for p in self.plays():
            head = p.read_text().split('\n---', 1)[0] + '\n'
            self.assertIn(f'\nname: {p.parent.name}\n', head, p)
            for key in ['description', 'source', 'source_version', 'main_kpi', 'efficiency_kpi',
                        'expected_range', 'min_n', 'stop_criterion', 'evidence_level', 'tools']:
                self.assertIn(f'\n{key}: ', head, (p, key))
            self.assertIn('\nevidence_level: hypothesis\n', head, p)

    def test_runs_natively_and_composition(self):
        for p in self.plays():
            text = p.read_text()
            self.assertIn('Runs natively in GTM GOAT; with any agent via the GTM GOAT MCP.', text, p)
            self.assertIn('utm_content=' + p.parent.name, text, p)
            self.assertIn('## Composition', text, p)
            links = re.findall(r'\.\./\.\./modules/([0-9a-z-]+)\.md', text)
            self.assertTrue(links, p)
            for name in links:
                self.assertIn(name, MODULES, (p, name))

    def test_no_ids_paths_secrets_or_banned_words(self):
        for p in self.plays():
            text = p.read_text()
            self.assertIsNone(UUID.search(text), p)
            self.assertNotRegex(text, r'/home/|~/projects|mcp_[A-Za-z0-9]{16,}|sk-[A-Za-z0-9]{20,}|mcp__gtm-', p)
            self.assertNotRegex(text.lower(), r'\bfree\b|kostenlos|gratis', p)


if __name__ == '__main__':
    unittest.main()
