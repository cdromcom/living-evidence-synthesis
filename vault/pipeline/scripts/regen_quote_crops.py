#!/usr/bin/env python3
"""Re-cut the quote crops that are too wide and thin to read (JP and Joel, 2026-12-07: many are one-line strips, e.g. tyserAIDrivenReviewSystems2024-evd-E-F13-quote.png at 1771 x 77 px) with whole lines of context added above and below the highlighted quote (pdf_pages.crop_quote, max_aspect=8).
Quote text comes from the node page that embeds the crop (the quoted line just above its '> [!grounding]' callout); the PDF is the one of that citekey (author surname, year within one) in which the quote is found. Only crops wider than 8 times their height are re-cut; the rest stay as they are.
  python3 regen_quote_crops.py            dry run: list the crops that would change
  python3 regen_quote_crops.py --apply    keep the old PNG in <attachments>/_old-quote-crops/ and write the new one"""
import re, sys, shutil, tempfile
from pathlib import Path
import fitz
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_pages as pp
VAULT = Path.home() / 'living-synthesis'; SRCD = VAULT / 'sysrev' / 'dgraph' / 'source'; ATT = SRCD / 'src-attachments'; PDFS = SRCD / 'pdfs'
KIND = {'evd': 'EVD', 'clm': 'CLM', 'cvt': 'CVT', 'que': 'QUE'}
NAME = re.compile(r'^(?P<ck>.+?)-(?P<t>evd|clm|cvt|que)-.+-quote\.png$')


def quote_for(png, pages):
    for md in pages:
        t = md.read_text(encoding='utf-8')
        i = t.find(f'![[{png}]]')
        if i < 0: continue
        before = t[:i].split('> [!grounding]')[-2] if '> [!grounding]' in t[:i] else t[:i]
        qs = re.findall(r'^>\s*["“](.+?)["”]\s*(?:<span.*)?$', before, re.M)
        if qs: return qs[-1].strip()
    return None


def main():
    apply = '--apply' in sys.argv
    pages = list((VAULT / 'sysrev' / 'dgraph').glob('*/*.md')) + list(SRCD.glob('*.md'))
    pdfs = [p for p in PDFS.rglob('*.pdf') if 'Archive' not in p.parts]; cache = {}
    tmp = Path(tempfile.mkdtemp()); n_changed = n_same = n_skip = 0
    for f in sorted(ATT.glob('*-quote.png')):
        m = NAME.match(f.name)
        if not m: continue
        w, h = Image.open(f).size
        if w / h <= 8: n_same += 1; continue
        q = quote_for(f.name, pages)
        if not q: n_skip += 1; print(f'NO QUOTE {f.name}'); continue
        ck = m['ck']; sur = re.match(r'[a-z]+', ck).group(0); y = int(re.search(r'(20\d\d)[a-z]?$', ck).group(1)); yrs = {str(y - 1), str(y), str(y + 1)}
        out = tmp / f.name; res = None
        for p in pdfs:
            n = p.name.lower()
            if not n.startswith(sur) or not any(yy in n for yy in yrs): continue
            doc = cache.get(p) or cache.setdefault(p, fitz.open(p))
            if pp.find_quote(doc, q)['pages']:
                res = pp.crop_quote(doc, q.strip('"'), str(out), kind=KIND[m['t']], pad=0.5, tight_x=True, pad_x=3, max_aspect=8)   # same call as write_nodes.crop
                break
        if not res or not res.get('ok'): n_skip += 1; print(f'NOT MADE {f.name}'); continue
        if m['t'] in ('que', 'clm', 'cvt'):   # highlighted text only (JP, 2026-12-14), as write_nodes.crop does
            import crop_to_highlight; crop_to_highlight.crop_file(out, KIND[m['t']])
        w2, h2 = Image.open(out).size
        if (w2, h2) == (w, h): n_same += 1; continue
        n_changed += 1; print(f'CHANGED  {f.name}  {w}x{h} -> {w2}x{h2} ({res["context_lines"]} context lines)')
        if apply:
            bk = ATT / '_old-quote-crops'; bk.mkdir(exist_ok=True)
            if not (bk / f.name).exists(): shutil.copy2(f, bk / f.name)
            shutil.copy2(out, f)
    print(f'{n_changed} changed, {n_same} unchanged, {n_skip} skipped' + ('' if apply else ' (dry run)'))


if __name__ == '__main__': main()
