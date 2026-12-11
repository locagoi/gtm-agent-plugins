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
            text = p.read_text()
            for key in ['description', 'source']:
                self.assertIn(f'\n{key}: ', head, (p, key))
            # catalog plays carry source_version, play library ports carry source_hash
            self.assertRegex(head, r'\nsource_(version|hash): ', p)
            # KPI header either in frontmatter (catalog ports) or as a "## KPI" section (play library ports)
            if '\nmain_kpi: ' in head:
                for key in ['efficiency_kpi', 'expected_range', 'min_n', 'stop_criterion']:
                    self.assertIn(f'\n{key}: ', head, (p, key))
                if '\nsource_version: ' in head:  # catalog skills declare their tools up front
                    self.assertIn('\ntools: ', head, p)
                self.assertIn('\nevidence_level: hypothesis\n', head, p)
            else:
                for label in ['## KPI', 'Main KPI:', 'Efficiency KPI:', 'Expected range:', 'Minimum n:',
                              'Stop criterion:', 'Evidence level: hypothesis']:
                    self.assertIn(label, text, (p, label))

    def test_runs_natively_and_composition(self):
        for p in self.plays():
            text = p.read_text()
            self.assertRegex(text, r'Runs natively in GTM GOAT( \(`get_play [a-z_]+`\))?; with any agent via the GTM GOAT MCP\.', p)
            self.assertIn('utm_content=', text, p)
            self.assertIn('## Composition', text, p)
            links = re.findall(r'\.\./\.\./modules/([0-9a-z-]+)\.md', text)
            self.assertTrue(links, p)
            for name in links:
                self.assertIn(name, MODULES, (p, name))

    def mirrored_files(self):
        files = sorted(PLAYS.glob('**/*.md')) + sorted(PLAYS.glob('**/*.json')) + sorted((ROOT / 'modules').glob('*.md'))
        self.assertTrue(files)
        return files

    def test_no_ids_paths_secrets_or_banned_words(self):
        for p in self.mirrored_files():
            text = p.read_text()
            self.assertIsNone(UUID.search(text), p)
            self.assertNotRegex(text, r'/home/|~/projects|mcp_[A-Za-z0-9]{16,}|sk-[A-Za-z0-9]{20,}|mcp__gtm-', p)
            self.assertNotRegex(text.lower(), r'\bfree\b|kostenlos|gratis', p)

    def test_no_concrete_cost_or_rate_numbers(self):
        # measured rates and credit prices belong in your own data, not in mirrored text
        banned = re.compile(r'\b\d+(?:[.,]\d+)? ?(?:credits?|Cr)\b|\b\d+(?:[.,]\d+)? ?%', re.I)
        for p in self.mirrored_files():
            for i, line in enumerate(p.read_text().splitlines(), 1):
                self.assertIsNone(banned.search(line), (p, i, line))


if __name__ == '__main__':
    unittest.main()
