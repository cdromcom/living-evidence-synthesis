#!/usr/bin/env python3
"""Make a PDF small enough for the Google Drive connector (about 7 MB limit) without touching the original (JP, 2026-12-01).

  python3 shrink_pdf.py FILE [FILE ...] [--max-mb 6.5] [--out DIR]
        For each file larger than the limit: first a lossless clean-up (unused objects removed, streams recompressed); if it is still too large, the images are resampled step by step
        (150 down to 80 dpi, JPEG quality 70 down to 40); for files that are heavy because of vector plots, the heaviest pages are turned into JPEG pictures with an invisible text layer. A file is never split. The text layer is kept; the number of pages and the amount of text are checked. The smaller copy is saved in DIR
        (default: ~/.cache/lives-bench/for-drive, a local folder that is not synced) under the same name; the original is never changed. Prints one line per file and a JSON list of the copies to upload.
Used when a Drive upload says the file is too large: run this, then upload the copy it prints (the original stays in the local pdfs folder for the vault)."""
import json, sys, os
from pathlib import Path
import fitz


def text_len(p):
    d = fitz.open(p); n = sum(len(pg.get_text()) for pg in d); k = len(d); d.close(); return k, n


def rasterize_page(d, pg, dpi, q):
    words = pg.get_text('words'); img = pg.get_pixmap(dpi=dpi).tobytes('jpeg', jpg_quality=q); rect = pg.rect
    for x in pg.get_contents(): d.update_stream(x, b'')
    pg.insert_image(rect, stream=img)
    tw = fitz.TextWriter(rect); font = fitz.Font('helv')
    for (x0, y0, x1, y1, t, *_r) in words:
        try: tw.append((x0, y1 - 1), t, font=font, fontsize=max(1, (y1 - y0) * 0.8))
        except Exception: pass
    tw.write_text(pg, render_mode=3)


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
    # last resort for vector-heavy files (big plots): the heaviest pages become JPEG pictures with an invisible text layer on top, so that search and copy still work; the file is never split
    for dpi, q in ((150, 70), (120, 60), (100, 50), (80, 45), (60, 40)):
        d = fitz.open(src); d.rewrite_images(dpi_threshold=100, dpi_target=80, quality=50)
        weights = sorted(((sum(len(d.xref_stream_raw(x)) for x in pg.get_contents()), pg.number) for pg in d), reverse=True)
        for w, n in weights:
            if w >= 150_000: rasterize_page(d, d[n], dpi, q)
        d.save(str(out) + '.tmp', garbage=4, deflate=True, clean=True); d.close()
        if Path(str(out) + '.tmp').stat().st_size <= limit:
            Path(str(out) + '.tmp').replace(out); p2, c2 = text_len(out)
            if p2 != pages or c2 < 0.9 * chars: out.unlink(); return None, f'check failed (pages {pages}->{p2}, text {chars}->{c2})', 0
            return str(out), f'pages with heavy plots turned into pictures at {dpi} dpi (JPEG quality {q}) with an invisible text layer', out.stat().st_size
        Path(str(out) + '.tmp').unlink(missing_ok=True)
    return None, 'could not get below the limit; the original stays as it is (never split)', 0


def main(a):
    if not a or a[0] in ('-h', '--help'): print(__doc__); return
    lim = float(a[a.index('--max-mb') + 1]) * 1e6 if '--max-mb' in a else 6.5e6; od = a[a.index('--out') + 1] if '--out' in a else None
    skip = {a[i + 1] for i in range(len(a) - 1) if a[i] in ('--max-mb', '--out')}; files = [x for x in a if not x.startswith('--') and x not in skip]; res = []
    for f in files:
        p, how, size = shrink(f, lim, od or str(Path.home() / '.cache/lives-bench/for-drive'))
        print(f'{Path(f).name}: {Path(f).stat().st_size / 1e6:.1f} MB -> {size / 1e6:.1f} MB ({how})'); 
        if p: res.append(p)
    print(json.dumps(res))


if __name__ == '__main__': main(sys.argv[1:])
