#!/usr/bin/env python3
"""No emoji / emoji-prone text symbols in any site output (Sultan 24/12/2026):
«لا رموز إيموجي أو أسهم نصية تتحول لإيموجي في أي موقع لنا — أيقونات SVG رفيعة فقط».

Characters like ↗ ← → ✓ © ™ ▶ ✉ render as coloured emoji boxes on iPhone. Use src/icons.py
(hairline SVG, currentColor) instead, or drop the symbol. Appending U+FE0E is NOT accepted.

Usage: python3 tools/no_emoji_check.py [dir-or-file ...]   (default: build/)
Exit 1 with file:line:col for every hit. Runs automatically at the end of src/build_all.py,
so a Cloudflare Pages build that contains one of these characters fails and never deploys.
"""
import os, re, sys

# Arrows, geometric shapes/triangles, misc symbols & dingbats, misc technical, supplemental arrows,
# letterlike (™ ℹ), © ®, variation selectors, and every pictographic emoji plane.
BAD = re.compile(
    '[\u00a9\u00ae\u203c\u2049\u2122\u2139\u2190-\u21ff\u2300-\u23ff\u24c2\u25a0-\u25ff'
    '\u2600-\u27bf\u2934\u2935\u2b00-\u2bff\u3030\u303d\u3297\u3299\ufe0e\ufe0f'
    '\U0001f000-\U0001faff]')
TEXT = ('.html', '.htm', '.css', '.js', '.mjs', '.json', '.xml', '.txt', '.svg', '.webmanifest', '.jinja', '.twig')
SKIP_DIRS = {'fonts', '.git', 'node_modules', 'build', 'test-results', 'playwright-report'}   # font licences (OFL.txt) are not page text


def scan(paths):
    hits = []
    for base in paths:
        files = [base] if os.path.isfile(base) else [
            os.path.join(r, f) for r, ds, fs in os.walk(base)
            for f in fs if not (set(r.replace(base, '', 1).split(os.sep)) & SKIP_DIRS)]
        for p in files:
            if not p.lower().endswith(TEXT):
                continue
            try:
                txt = open(p, encoding='utf-8').read()
            except (UnicodeDecodeError, OSError):
                continue
            for n, line in enumerate(txt.splitlines(), 1):
                for m in BAD.finditer(line):
                    hits.append(f'{p}:{n}:{m.start() + 1}: U+{ord(m.group()):04X} {m.group()!r}')
    return hits


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    targets = sys.argv[1:] or [os.path.join(root, 'build')]
    hits = scan(targets)
    if hits:
        print('\n'.join(hits[:200]))
        print(f'\nFAIL no_emoji_check: {len(hits)} emoji/text-arrow character(s). '
              'Use src/icons.py SVG icons or remove the symbol.', file=sys.stderr)
        sys.exit(1)
    print('no_emoji_check: OK (0 emoji/text-arrow characters)')
