#!/usr/bin/env python3
"""Turns the parenthetical citations in the body of dgnode pages into small numbered markers that open a rounded box with the citation when hovered (JP, 2026-12-05). "(Section 5.3, p. 11)" becomes <span class="cite" data-cite="Section 5.3, p. 11">1</span>; the style is in .obsidian/snippets/dg-cite-hover.css. Numbers run 1, 2, 3 down each page. Front matter, code blocks, wikilinks and the collapsed Properties table keep plain text. Safe to run again (existing markers are turned back into parentheses first, then renumbered). `--undo` restores every page to parentheses.
Usage: python3 cite_hover.py [--undo] [--dry] [PATH ...]   (no path: every SRC, QUE, CLM, EVD and CVT page and the overarching question page)"""
import html, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import config as C

DG = C.VAULT / 'sysrev/dgraph'
START = r'(?:Sections?|Tables?|Figures?|Fig\.|Appendix|Appendices|Algorithm|Equation|Page|printed|pp?\.)'
CITE = re.compile(r'( ?)\((?=[^()\n|]{0,120}\bpp?\. ?\d)((?:' + START + r'|[A-Z][^()\n|]{0,70}?, \d{4}[a-z]?, )[^()\n|]{0,120})\)')
SPAN = re.compile(r'<span class="cite" data-cite="([^"]*)">\d+</span>')
SKIP = re.compile(r'(\[\[[^\]]*\]\])')


def split(t):
    m = re.match(r'^---\n.*?\n---\n', t, re.S)
    return (t[:m.end()], t[m.end():]) if m else ('', t)


def undo_text(t):
    def back(m):
        pre = m.string[:m.start()]
        sp = '' if (not pre or pre[-1] in '\n([ ') else ' '
        return f'{sp}({html.unescape(m.group(1))})'
    return SPAN.sub(back, t)


def _convert(seg, n):
    out = []
    for part in SKIP.split(seg):
        if SKIP.fullmatch(part): out.append(part); continue
        def sub(m):
            n[0] += 1; pre = m.string[:m.start()]; keep = m.group(1) if (pre and pre[-1] in ',;:') else ''
            return f'{keep}<span class="cite" data-cite="{html.escape(m.group(2), quote=True)}">{n[0]}</span>'
        out.append(CITE.sub(sub, part))
    return ''.join(out)


def convert(t):
    fm, body = split(undo_text(t)); n = [0]
    blocks = re.split(r'(<!-- properties-table -->.*?</details>|^```.*?^```)', body, flags=re.S | re.M)   # the Properties table and code stay as written
    return fm + ''.join(b if (b.startswith('<!-- properties-table') or b.startswith('```')) else _convert(b, n) for b in blocks)


def pages(paths=None):
    if paths: return [Path(p) for p in paths]
    fs = [f for fol in ('source', 'questions', 'claims', 'evidence', 'caveats') for f in sorted((DG / fol).glob('*.md'))]
    return fs + sorted((C.VAULT / 'sysrev/indexes').glob('QUE - *.md'))


def apply(paths=None, undo=False, dry=False):
    n = 0; cites = 0
    for f in pages(paths):
        t = f.read_text(encoding='utf-8'); new = undo_text(t) if undo else convert(t)
        if new != t:
            n += 1; cites += len(SPAN.findall(new))
            if not dry: f.write_text(new, encoding='utf-8')
    return n, cites


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; print('pages changed, markers:', apply(a or None, '--undo' in sys.argv, '--dry' in sys.argv))
