#!/usr/bin/env python3
"""EVD quote screenshots of a quote that sits in a table or figure (or is its caption) become the WHOLE table or figure with its caption, the quote
still highlighted (JP, 2026-12-14: "the original screenshots should include the full tables/figures with their captions if that's where the content
comes from"). Uses pdf_pages.crop_quote(..., whole_block=True), the stage 9 rule; quotes in ordinary body text keep their current crop.
Quote text and PDF lookup as in regen_quote_crops.py.
  python3 evd_block_crops.py                                dry run
  python3 evd_block_crops.py --apply --backup BACKUP_DIR    keep each original in BACKUP_DIR (outside the vault), write the new PNG
With --apply it also writes sysrev/dgraph/source/evd-quote-blocks.json ({png: 'Table 2, p. 5'}, PDF page); copy it to the site's lib/evd-quote-blocks.json,
which hides the separate screenshot of the same table or figure on the evidence page."""
import re, sys, shutil, tempfile
from pathlib import Path
import fitz
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_pages as pp
from regen_quote_crops import quote_for, VAULT, SRCD, ATT, PDFS

NAME = re.compile(r'^(?P<ck>.+?)-evd-.+-quote\.png$')


def main():
    args = sys.argv[1:]; apply = '--apply' in args
    backup = Path(args[args.index('--backup') + 1]) if '--backup' in args else None
    pages = list((VAULT / 'sysrev' / 'dgraph').glob('*/*.md')) + list(SRCD.glob('*.md'))
    pdfs = [p for p in PDFS.rglob('*.pdf') if 'Archive' not in p.parts]; cache = {}
    tmp = Path(tempfile.mkdtemp()); n_block = n_text = n_skip = 0; blocks = []
    for f in sorted(ATT.glob('*-evd-*-quote.png')):
        m = NAME.match(f.name)
        if not m: continue
        q = quote_for(f.name, pages)
        if not q: n_skip += 1; print(f'NO QUOTE {f.name}'); continue
        ck = m['ck']; sur = re.match(r'[a-z]+', ck).group(0); y = int(re.search(r'(20\d\d)[a-z]?$', ck).group(1)); yrs = {str(y - 1), str(y), str(y + 1)}
        out = tmp / f.name; res = None
        for p in pdfs:
            n = p.name.lower()
            if not n.startswith(sur) or not any(yy in n for yy in yrs): continue
            doc = cache.get(p) or cache.setdefault(p, fitz.open(p))
            if pp.find_quote(doc, q)['pages']:
                fresh = fitz.open(p)   # crop_quote draws the highlight on the page, so each crop gets its own copy of the PDF
                try: res = pp.crop_quote(fresh, q.strip('"'), str(out), kind='EVD', pad=0.5, tight_x=True, pad_x=3, max_aspect=8, whole_block=True)
                finally: fresh.close()
                break
        if not res or not res.get('ok'): n_skip += 1; print(f'NOT MADE {f.name}: {(res or {}).get("reason", "no PDF of this paper contains the quote")}'); continue
        if not res.get('block'): n_text += 1; continue
        n_block += 1; blocks.append((f.name, res['block'], res['pdf_page']))
        print(f'BLOCK    {f.name}  {res["block"]}, PDF page {res["pdf_page"]}')
        if apply:
            if backup:
                backup.mkdir(parents=True, exist_ok=True)
                if not (backup / f.name).exists(): shutil.copy2(f, backup / f.name)
            shutil.copy2(out, f)
    if apply:
        import json
        (SRCD / 'evd-quote-blocks.json').write_text(json.dumps({n: f'{b}, p. {pg}' for n, b, pg in sorted(blocks)}, indent=1))
    print(f'{n_block} {"replaced by" if apply else "would become"} the whole table or figure, {n_text} in body text (unchanged), {n_skip} skipped')


if __name__ == '__main__': main()
