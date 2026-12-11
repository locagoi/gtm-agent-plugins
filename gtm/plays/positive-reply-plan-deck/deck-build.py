#!/usr/bin/env python3
"""Build the plan deck with the workspace DECK TEMPLATE. No own layout.

    DECK_TEMPLATE=<folder with build.py, base.css, assets, fonts> \
    DECK_BRAND=<folder with theme-deck.css and tokens.css> \
    python3 deck-build.py <deck.json> <output.pdf>

What it does:
  1. copies the template into a work folder (the template itself stays untouched),
  2. merges the brand CSS: base.css + tokens.css + theme-deck.css (in this order,
     the brand wins),
  3. runs the template's build.py (HTML and PDF through the template's renderer),
  4. stores EXACTLY ONE PDF at <output.pdf>.

The deck rules (mandatory sections, approved logos only, no offer, one attachment)
are checked by the platform; this script only builds. It runs locally (Python plus
the template's Node renderer); the production process has no browser.
"""
import os, shutil, subprocess, sys, tempfile

BRAND_CSS = ('tokens.css', 'theme-deck.css')
DO_NOT_COPY = ('out', 'data', '*.bak*', '__pycache__', 'tests', 'node_modules')


def main(deck_json: str, target_pdf: str) -> int:
    template = os.environ.get('DECK_TEMPLATE')
    brand = os.environ.get('DECK_BRAND')
    if not template or not os.path.isfile(os.path.join(template, 'build.py')):
        print('DECK_TEMPLATE missing or has no build.py', file=sys.stderr)
        return 2
    if not brand or not all(os.path.isfile(os.path.join(brand, c)) for c in BRAND_CSS):
        print('DECK_BRAND missing or lacks tokens.css and theme-deck.css', file=sys.stderr)
        return 2
    work = tempfile.mkdtemp(prefix='deck-')
    try:
        folder = os.path.join(work, 'template')
        # node_modules is linked, not copied: a copy would be the whole dependency
        # tree, and the link afterwards would fail with FileExistsError.
        shutil.copytree(template, folder, ignore=shutil.ignore_patterns(*DO_NOT_COPY))
        node_modules = os.path.join(template, 'node_modules')
        if os.path.isdir(node_modules):
            os.symlink(os.path.realpath(node_modules), os.path.join(folder, 'node_modules'))
        base = os.path.join(folder, 'base.css')
        css = open(base, encoding='utf-8').read()
        for c in BRAND_CSS:
            css += '\n/* --- brand: %s --- */\n' % c + open(os.path.join(brand, c), encoding='utf-8').read()
        open(base, 'w', encoding='utf-8').write(css)
        os.makedirs(os.path.join(folder, 'data'), exist_ok=True)
        target_json = os.path.join(folder, 'data', os.path.basename(deck_json))
        shutil.copy(deck_json, target_json)
        r = subprocess.run([sys.executable, os.path.join(folder, 'build.py'), target_json], cwd=folder)
        if r.returncode:
            return r.returncode
        out = os.path.join(folder, 'out')
        pdfs = [f for f in os.listdir(out) if f.endswith('.pdf')] if os.path.isdir(out) else []
        if len(pdfs) != 1:
            print('expected exactly ONE PDF, found %d' % len(pdfs), file=sys.stderr)
            return 3
        shutil.copy(os.path.join(folder, 'out', pdfs[0]), target_pdf)
        print('pdf', target_pdf)
        return 0
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
