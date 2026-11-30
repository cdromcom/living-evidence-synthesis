#!/usr/bin/env python3
"""Page labels for papers that print no page numbers (JP, 2026-11-30).

A paper whose PDF prints no page numbers has no 'printed page'. A model that is told so may write 'p. unnumbered' (or code may write 'p. None') after a table, figure, section or appendix. Every writer of vault text calls
fix_unnumbered(text, doc) before saving: the label is replaced by the PDF page of that table's or figure's caption or of that section's or appendix's heading, which is the page the pipeline cites everywhere else.

  python3 page_labels.py PDF FILE [FILE ...]      patch files in place (for pages written before this rule); prints the replacements and any left over
  python3 page_labels.py --check FILE [FILE ...]  list files that still contain 'p. unnumbered' or 'p. None'

fix_unnumbered(text, doc) -> text. leftover(text) -> list of the labels still there (a writer reports them as flags for a human)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import src_crops as K

BAD = re.compile(r'p\. (?:unnumbered|None)\b')


def _heading_page(doc, n):
    """First PDF page with a numbered section or appendix heading n (a number or a letter): the label alone on a line followed by a title of two or more words, or 'n Title' in one line."""
    for i, pg in enumerate(doc):
        ls = pg.get_text().splitlines()
        for j, l in enumerate(ls):
            nxt = ls[j + 1].strip() if j + 1 < len(ls) else ''
            alone = re.match(rf'^\s*{re.escape(n)}\s*$', l) and re.match(r'^[A-Z][\w\-]*(\s+[\w\-,:]+)+$', nxt) and len(nxt) <= 70
            ws = l.split()[1:]
            inline = i > 0 and re.match(rf'^\s*{re.escape(n)}\.?\s+[A-Z][\w\-]*(\s+[\w\-,:]+){{1,8}}\s*$', l) and ':' not in l and len(l) <= 60 and sum(w[:1].isupper() for w in ws) >= 0.6 * len(ws)
            if alone or inline: return i + 1
    return None


def fix_unnumbered(text, doc):
    def cap(m):
        f = K.find_caption(doc, 'table' if m.group(1).lower().startswith('table') else 'figure', m.group(2))
        return f"{m.group(1)}{m.group(2)}{m.group(3)}, p. {f[0]}" if f else m.group(0)
    def sec(m):
        pg = _heading_page(doc, m.group(2)); return f"{m.group(1)} {m.group(2)}, p. {pg}" if pg else m.group(0)
    text = re.sub(r'(Tables?\s+|Figures?\s+)(\d+)((?:\s*(?:and|,|&)\s*\d+)*), p\. (?:unnumbered|None)', cap, text)
    return fix_quotes(re.sub(r'\b(Section|Appendix)\s+(\d+|[A-Z]), p\. (?:unnumbered|None)', sec, text), doc)


def _quote_pages(doc):
    norm = lambda x: re.sub(r'[^a-z0-9]+', ' ', x.lower()).strip()
    return norm, [norm(pg.get_text().replace('-\n', '')) for pg in doc]


def fix_quotes(text, doc):
    """A quoted passage followed by '(p. unnumbered' or '(p. None': the PDF page that holds the whole quote, else its last seven words, when exactly one page has them (an ambiguous quote is left for the leftover report)."""
    norm, pages = _quote_pages(doc)
    def sub(m):
        w = norm(m.group(2)).split(); hit = []
        for key in (' '.join(w), ' '.join(w[-7:])):   # the whole quote first: a sentence repeated in an appendix with one word changed is told apart; then its last seven words
            hit = [i + 1 for i, p in enumerate(pages) if key and key in p]
            if len(hit) == 1: break
        return m.group(0).rsplit('p. ', 1)[0] + f'p. {hit[0]}' if len(hit) == 1 else m.group(0)
    return re.sub(r'(\\?")([^"\\]{20,400})\\?"\s*\(p\. (?:unnumbered|None)', sub, text)


def leftover(text):
    return [text[max(0, m.start() - 40):m.end()].replace('\n', ' ') for m in BAD.finditer(text)]


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--check':
        bad = [(f, leftover(Path(f).read_text(encoding='utf-8'))) for f in a[1:]]; [print(f, len(b), b[:2]) for f, b in bad if b]; print(sum(1 for _, b in bad if b), 'of', len(bad), 'file(s) have an unnumbered or None page label'); sys.exit(0)
    import fitz
    doc = fitz.open(a[0])
    for f in a[1:]:
        p = Path(f); t = p.read_text(encoding='utf-8'); n = fix_unnumbered(t, doc)
        if n != t: p.write_text(n, encoding='utf-8')
        print(f'{p.name}: {len(BAD.findall(t))} -> {len(BAD.findall(n))} label(s) left')
