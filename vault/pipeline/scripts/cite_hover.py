#!/usr/bin/env python3
"""Turns the parenthetical citations in the body of dgnode pages into small numbered markers (since 2026-12-21 the same citations the site converts, lib/citations.ts: author-year with or without a page, and Table/Figure/Section/page locators; never inside a quotation, a link, code or HTML; run it last, after every stage that writes page text) that open a rounded box with the citation when hovered (JP, 2026-12-05). "(Section 5.3, p. 11)" becomes <span class="cite" data-cite="Section 5.3, p. 11">1</span>; the style is in .obsidian/snippets/dg-cite-hover.css. Numbers run 1, 2, 3 down each page. Front matter, code blocks, wikilinks and the collapsed Properties table keep plain text. Safe to run again (existing markers are turned back into parentheses first, then renumbered). `--undo` restores every page to parentheses.
Usage: python3 cite_hover.py [--undo] [--dry] [PATH ...]   (no path: every SRC, QUE, CLM, EVD and CVT page and the overarching question page)"""
import html, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import config as C

DG = C.VAULT / 'sysrev/dgraph'
# The same citations the site converts (lib/citations.ts, JP 2026-12-21): an author-year citation, with or without a
# page ("Smith et al. 2020", "Smith & Lee, 2020, p. 4"), or a locator ("Table 2, p. 4", "Section 3.1", "p. 8").
_MONTHS = r'(?!(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec|January|February|March|April|June|July|August|September|October|November|December|Spring|Summer|Fall|Autumn|Winter)\b)'
_NAME = _MONTHS + r"(?:[A-Z][A-Za-z'’\-]+|[A-Z]{2,})"
_AY = r'(?:' + _NAME + r'(?: et al\.| (?:&|and) ' + _NAME + r'),?|' + _NAME + r',) (?:19|20)\d{2}[a-z]?(?:, [^()\n;|]{1,80})?'
_LOC = r'(?:(?:Tables?|Figures?|Fig\.|Sections?|Sec\.|Appendix|Box|Supplementary (?:Table|Figure|Material|Appendix))\s[^()\n|]{1,60}?|pp?\. \d+(?:[–-]\d+)?)'
CITE = re.compile(r'( ?)\(((?:' + _AY + '|' + _LOC + r')(?:; (?:' + _AY + '|' + _LOC + r'))*)\)')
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


def _protected(line):
    """Spans of a line that are not running text: markdown link targets and titles, inline code, HTML tags, and the
    words inside a quotation, where brackets are the paper's own text (the same rule as the site's converter)."""
    spans = [m.span() for rx in (r'\]\([^()\s]*(?:\s+"(?:[^"\\\n]|\\.)*")?\)', r'\]\([^)\n]*\)', r'`[^`\n]*`', r'<[^>\n]*>')
             for m in re.finditer(rx, line)]
    masked = ''.join(' ' if any(a <= i < b for a, b in spans) else ch for i, ch in enumerate(line))
    spans += [m.span() for m in re.finditer(r'“[^”\n]*”', masked)]
    spans += [(m.start() + len(m.group(1)), m.end()) for m in re.finditer(r'(^|[\s(\[*_>:])"[^"\n]{3,}?"(?=$|[\s).,;:!?\]*_<])', masked)]
    return spans


def _convert(seg, n):
    out = []
    for part in SKIP.split(seg):
        if SKIP.fullmatch(part): out.append(part); continue
        lines = []
        for line in part.split('\n'):
            if re.match(r'\s*#', line): lines.append(line); continue
            guard = _protected(line)
            def sub(m):
                if any(m.start() < b and m.end() > a for a, b in guard): return m.group(0)
                n[0] += 1; pre = m.string[:m.start()]; keep = m.group(1) if (pre and pre[-1] in ',;:') else ''
                return f'{keep}<span class="cite" data-cite="{html.escape(m.group(2), quote=True)}">{n[0]}</span>'
            lines.append(CITE.sub(sub, line))
        out.append('\n'.join(lines))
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
