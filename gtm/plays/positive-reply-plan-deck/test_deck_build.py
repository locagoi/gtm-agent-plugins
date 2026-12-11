"""Tests for deck-build.py: run with `python3 -m unittest` in this folder."""
import contextlib, importlib.util, io, os, shutil, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('deck_build', os.path.join(HERE, 'deck-build.py'))
deck_build = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(deck_build)

# A template whose build.py checks that node_modules is the LINK to the template
# (not a copy) and then writes exactly one PDF to out/.
BUILD_OK = r'''
import os, sys
if not os.path.islink('node_modules'):
    print('node_modules is not a link', file=sys.stderr); sys.exit(5)
if not os.path.isfile(os.path.join('node_modules', 'pkg', 'index.js')):
    print('node_modules points nowhere', file=sys.stderr); sys.exit(6)
os.makedirs('out', exist_ok=True)
open(os.path.join('out', 'deck.pdf'), 'wb').write(b'%PDF-1.4 test')
'''

BUILD_WITHOUT_OUT = 'import sys\nsys.exit(0)\n'


def write(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)


class DeckBuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='deck-test-')
        self.template = os.path.join(self.tmp, 'template')
        self.brand = os.path.join(self.tmp, 'brand')
        os.makedirs(os.path.join(self.template, 'node_modules', 'pkg'))
        write(os.path.join(self.template, 'node_modules', 'pkg', 'index.js'), 'module.exports = 1;\n')
        write(os.path.join(self.template, 'base.css'), '/* base */\n')
        os.makedirs(self.brand)
        for c in ('tokens.css', 'theme-deck.css'):
            write(os.path.join(self.brand, c), '/* %s */\n' % c)
        self.deck_json = os.path.join(self.tmp, 'deck.json')
        write(self.deck_json, '{}')
        self.target = os.path.join(self.tmp, 'result.pdf')
        self._env = {k: os.environ.get(k) for k in ('DECK_TEMPLATE', 'DECK_BRAND')}
        os.environ['DECK_TEMPLATE'] = self.template
        os.environ['DECK_BRAND'] = self.brand

    def tearDown(self):
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _build(self, build_py):
        write(os.path.join(self.template, 'build.py'), build_py)
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = deck_build.main(self.deck_json, self.target)
        return code, err.getvalue()

    def test_template_with_installed_node_modules_builds_one_pdf(self):
        code, err = self._build(BUILD_OK)
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isfile(self.target))
        # The template itself stays untouched.
        self.assertFalse(os.path.islink(os.path.join(self.template, 'node_modules')))
        self.assertFalse(os.path.exists(os.path.join(self.template, 'out')))

    def test_template_with_node_modules_as_link_builds_one_pdf(self):
        real = os.path.join(self.tmp, 'real_modules')
        shutil.move(os.path.join(self.template, 'node_modules'), real)
        os.symlink(real, os.path.join(self.template, 'node_modules'))
        code, err = self._build(BUILD_OK)
        self.assertEqual(code, 0, err)
        self.assertTrue(os.path.isfile(self.target))

    def test_build_without_out_folder_reports_error_instead_of_crash(self):
        code, err = self._build(BUILD_WITHOUT_OUT)
        self.assertEqual(code, 3)
        self.assertIn('exactly ONE PDF', err)
        self.assertFalse(os.path.exists(self.target))


if __name__ == '__main__':
    unittest.main()
