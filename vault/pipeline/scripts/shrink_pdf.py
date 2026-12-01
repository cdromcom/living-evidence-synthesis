#!/usr/bin/env python3
"""Make a PDF small enough for the Google Drive connector (about 7 MB limit) without touching the original (JP, 2026-12-01).

  python3 shrink_pdf.py FILE [FILE ...] [--max-mb 6.5] [--out DIR]
        For each file larger than the limit: first a lossless clean-up (unused objects removed, streams recompressed); if it is still too large, the images are resampled step by step
        (150, 120, 100, 72 dpi, JPEG quality 70 down to 40) until it fits. The text layer is kept; the number of pages and the amount of text are checked. The smaller copy is saved in DIR
        (default: ~/.cache/lives-bench/for-drive, a local folder that is not synced) under the same name; the original is never changed. Prints one line per file and a JSON list of the copies to upload.
Used when a Drive upload says the file is too large: run this, then upload the copy it prints (the original stays in the local pdfs folder for the vault)."""
import json, sys, os
from pathlib import Path
import fitz


def text_len(p):
    d = fitz.open(p); n = sum(len(pg.get_text()) for pg in d); k = len(d); d.close(); return k, n


def shrink(src, limit, outdir):
    src = Path(src); out = Path(outdir) / src.name; Path(outdir).mkdir(parents=True, exist_ok=True)
    if src.stat().st_size <= limit: return str(src), 'already small enough', src.stat().st_size
    pages, chars = text_len(src); steps = [None, (150, 110, 70), (120, 100, 60), (100, 90, 50), (80, 60, 40)]
    for st in steps:
        d = fitz.open(src)
        if st: d.rewrite_images(dpi_threshold=st[0], dpi_target=st[1], quality=st[2])
        d.save(out, garbage=4, deflate=True, clean=True); d.close()
        if out.stat().st_size <= limit:
            p2, c2 = text_len(out)
            if p2 != pages or c2 < 0.98 * chars: out.unlink(); return None, f'check failed (pages {pages}->{p2}, text {chars}->{c2})', 0
            return str(out), ('lossless clean-up' if st is None else f'images resampled to {st[1]} dpi, JPEG quality {st[2]}'), out.stat().st_size
    # last resort: split into parts (lossless; vector figures cannot be compressed without damage)
    best = Path(out); k = 2
    while k <= 8:
        d = fitz.open(src); n = len(d); per = -(-n // k); parts = []
        for i in range(k):
            lo, hi = i * per, min(n, (i + 1) * per) - 1
            if lo > hi: break
            e = fitz.open(); e.insert_pdf(d, from_page=lo, to_page=hi); pn = Path(outdir) / f'{src.stem} (part {i + 1} of {k}).pdf'; e.save(pn, garbage=4, deflate=True, clean=True); e.close(); parts.append(pn)
        d.close()
        if all(x.stat().st_size <= limit for x in parts):
            if best.exists(): best.unlink()
            return [str(x) for x in parts], f'split into {k} parts (pages are unchanged; the original stays whole locally)', sum(x.stat().st_size for x in parts)
        for x in parts: x.unlink()
        k += 1
    return None, 'could not get below the limit', 0


def main(a):
    if not a or a[0] in ('-h', '--help'): print(__doc__); return
    lim = float(a[a.index('--max-mb') + 1]) * 1e6 if '--max-mb' in a else 6.5e6; od = a[a.index('--out') + 1] if '--out' in a else None
    skip = {a[i + 1] for i in range(len(a) - 1) if a[i] in ('--max-mb', '--out')}; files = [x for x in a if not x.startswith('--') and x not in skip]; res = []
    for f in files:
        p, how, size = shrink(f, lim, od or str(Path.home() / '.cache/lives-bench/for-drive'))
        print(f'{Path(f).name}: {Path(f).stat().st_size / 1e6:.1f} MB -> {size / 1e6:.1f} MB ({how})'); 
        if p: res += p if isinstance(p, list) else [p]
    print(json.dumps(res))


if __name__ == '__main__': main(sys.argv[1:])
