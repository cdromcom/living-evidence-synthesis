#!/usr/bin/env python3
"""Re-cut every existing SRC table and figure crop with the current src_crops.py and replace the ones that changed (JP, 2026-12-07, Joel's fig-table grounding issue: EVD-223's 'Table 7, p. 18' showed only a caption and the next heading).
The PDF of each crop is found from its file name '<citekey>-src-<table|figure><N>-p<PAGE>.png': PDFs whose name starts with the author surname and contains the year, keeping the one whose caption for that table or figure is on that PDF page.
  python3 regen_src_crops.py            dry run: report old and new size of every crop that would change
  python3 regen_src_crops.py --apply    back up the old PNG to <att>/_old-crops/ and write the new one"""
import re, sys, shutil, tempfile
from pathlib import Path
import fitz
sys.path.insert(0, str(Path(__file__).resolve().parent))
import src_crops as K
VAULT = Path.home() / 'living-synthesis'
ATT = VAULT / 'sysrev' / 'dgraph' / 'source' / 'src-attachments'
PDFS = VAULT / 'sysrev' / 'dgraph' / 'source' / 'pdfs'
NAME = re.compile(r'^(?P<ck>.+)-src-(?P<kind>table|figure)(?P<num>\w+?)-p(?P<pg>\d+)\.png$')


def pdf_for(ck, kind, num, pg, pdfs):
    sur = re.match(r'[a-z]+', ck).group(0); y = int(re.search(r'(20\d\d)[a-z]?$', ck).group(1)); yrs = {str(y - 1), str(y), str(y + 1)}   # the citekey year can differ by one from the PDF's (preprint vs journal)
    for p in pdfs:
        n = p.name.lower()
        if not n.startswith(sur) or not any(yr in n for yr in yrs): continue
        try: doc = fitz.open(p)
        except Exception: continue
        c = K.find_caption(doc, kind, num)
        if c and c[0] == pg: return doc, p
    return None, None


def main():
    apply = '--apply' in sys.argv
    pdfs = [p for p in PDFS.rglob('*.pdf') if 'Archive' not in p.parts]
    changed = same = missing = 0; tmp = Path(tempfile.mkdtemp())
    for f in sorted(ATT.glob('*-src-*.png')):
        m = NAME.match(f.name)
        if not m: continue
        ck, kind, num, pg = m['ck'], m['kind'], m['num'], int(m['pg'])
        doc, p = pdf_for(ck, kind, num, pg, pdfs)
        if doc is None: missing += 1; print(f'NO PDF   {f.name}'); continue
        out = tmp / f.name; r = K.make_crop(doc, kind, num, out)
        if 'error' in r: print(f'ERROR    {f.name}: {r["error"]}'); continue
        from PIL import Image
        old = Image.open(f).size; new = tuple(r['pixels'])
        if old == new: same += 1; continue
        changed += 1; print(f'CHANGED  {f.name}  {old[0]}x{old[1]} -> {new[0]}x{new[1]}')
        if apply:
            bk = ATT / '_old-crops'; bk.mkdir(exist_ok=True); shutil.copy2(f, bk / f.name); shutil.copy2(out, f)
    print(f'{changed} changed, {same} same, {missing} without a PDF' + ('' if apply else ' (dry run)'))


if __name__ == '__main__': main()
