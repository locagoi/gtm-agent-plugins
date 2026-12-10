"""Offline checks for every skill: valid frontmatter, generic, no ids, paths or secrets."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'gtm/skills'
UUID = re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b')


class EverySkill(unittest.TestCase):
    def skills(self):
        return sorted(p for p in ROOT.glob('*/SKILL.md'))

    def test_frontmatter_names_the_folder(self):
        for p in self.skills():
            text = p.read_text()
            self.assertTrue(text.startswith('---\n'), p)
            head = text.split('\n---', 1)[0] + '\n'
            self.assertIn(f'\nname: {p.parent.name}\n', head, p)
            self.assertIn('\ndescription: ', head, p)

    def test_no_ids_paths_or_secrets(self):
        for p in self.skills():
            text = p.read_text()
            self.assertIsNone(UUID.search(text), p)
            self.assertNotRegex(text, r'/home/|~/projects|mcp_[A-Za-z0-9]{16,}|sk-[A-Za-z0-9]{20,}', p)
            self.assertNotRegex(text, r'mcp__gtm-', p)

    def test_read_only_skills_say_so(self):
        for name in ['campaign-diagnosis']:
            text = ' '.join((ROOT / name / 'SKILL.md').read_text().lower().split())
            self.assertIn('changes nothing', text, name)
            self.assertIn('`closed-loop`', text, name)

    def test_wissen_is_proposed_never_activated(self):
        text = ' '.join((ROOT / 'wissen-from-evidence' / 'SKILL.md').read_text().lower().split())
        for rule in ['propose_wissen_change', 'never activate', 'verbatim', 'hypothesis']:
            self.assertIn(rule, text)

    def test_first_campaign_stays_a_draft(self):
        text = ' '.join((ROOT / 'first-campaign' / 'SKILL.md').read_text().lower().split())
        for rule in ['wissen_from_website', 'get_companies', 'create_sequence', 'draft',
                     'never enrolls, never sends, never releases', 'outreach_paused',
                     '`gtm-quickstart`, stage 4']:
            self.assertIn(rule, text)
        for banned in ['enroll_sequence', 'release_sequence', 'set_playbook_status', 'free', 'kostenlos', 'gratis']:
            self.assertNotIn(banned, text)


if __name__ == '__main__':
    unittest.main()
