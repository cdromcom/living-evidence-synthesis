#!/usr/bin/env python3
"""Crop QUE, CLM and CVT quote screenshots to the highlighted text only (JP, 2026-12-14: "Just crop to the highlighted text"), replacing the
2026-12-11 rule of one context line above and below for these three types. EVD quote crops keep their context lines.
The crop is found from the highlight band itself (pdf_pages.HIGHLIGHT drawn at 35% opacity), so it needs no PDF and gives the same result as
pdf_pages.crop_quote(..., tight=True) on new runs.
  python3 crop_to_highlight.py DIR [DIR ...]            dry run: list what would change
  python3 crop_to_highlight.py DIR [DIR ...] --apply [--backup BACKUP_DIR]    write the cropped PNG; with --backup, keep each original there first
Keep backups outside the vault: an old copy with the same file name inside the vault could be picked up by Obsidian or the site's attachment sync."""
import re, sys, shutil
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_pages as pp

NAME = re.compile(r'^.+?-(que|clm|cvt)-.+-quote\.png$')
PAD = 6          # pixels kept around the highlight
TOL = 7          # colour tolerance per channel
GAP = 60         # rows further apart than this start a new highlighted piece
MIN_RUN = 12     # a row or column counts as highlighted when it has at least this many band pixels


def band_colour(kind):
    c = pp.HIGHLIGHT[kind.upper()]
    return tuple(round(255 * (1 - 0.35 * (1 - v))) for v in c)   # the band over white paper


def _hit(target):
    return lambda p: abs(p[0] - target[0]) <= TOL and abs(p[1] - target[1]) <= TOL and abs(p[2] - target[2]) <= TOL


def highlight_boxes(im, kind):
    """One box per highlighted piece. Rows count as highlighted where the band covers at least 4% of the width (stray anti-aliased text pixels
    in other lines stay far below that). Rows more than GAP pixels apart start a new piece: a quote that runs from the bottom of one column to
    the top of the next gives two pieces. Each piece's columns are those with band pixels in at least a tenth of its rows, which leaves out a
    neighbouring column's stray text pixels."""
    hit = _hit(band_colour(kind))
    rgb = im.convert('RGB'); w, h = rgb.size; px = rgb.load()
    rows = [sum(1 for x in range(w) if hit(px[x, y])) for y in range(h)]
    ys = [y for y, n in enumerate(rows) if n >= max(MIN_RUN, 0.04 * w)]
    pieces = []
    for y in ys:
        if pieces and y - pieces[-1][-1] <= GAP: pieces[-1].append(y)
        else: pieces.append([y])
    boxes = []
    for py in pieces:
        cols = [sum(1 for y in range(py[0], py[-1] + 1) if hit(px[x, y])) for x in range(w)]
        xs = [x for x, n in enumerate(cols) if n >= max(3, 0.1 * len(py))]
        if xs: boxes.append((max(0, xs[0] - PAD), max(0, py[0] - PAD), min(w, xs[-1] + 1 + PAD), min(h, py[-1] + 1 + PAD)))
    # reading order on a two-column page: the left column's piece comes first, then top to bottom
    return sorted(boxes, key=lambda b: ((b[0] + b[2]) / 2 >= w / 2, b[1]))


def crop_to_boxes(im, boxes):
    """The highlighted pieces, stacked top to bottom with a small white gap when there are several."""
    parts = [im.crop(b) for b in boxes]
    if len(parts) == 1: return parts[0]
    out = Image.new(im.mode, (max(p.width for p in parts), sum(p.height for p in parts) + 16 * (len(parts) - 1)), 'white')
    y = 0
    for p in parts: out.paste(p, (0, y)); y += p.height + 16
    return out


def main():
    apply = '--apply' in sys.argv
    args = sys.argv[1:]
    backup = Path(args[args.index('--backup') + 1]) if '--backup' in args else None
    dirs = [Path(a) for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--backup')]
    changed = same = missing = 0
    for d in dirs:
        for f in sorted(d.glob('*-quote.png')):
            m = NAME.match(f.name)
            if not m: continue
            im = Image.open(f); boxes = highlight_boxes(im, m[1])
            if not boxes: missing += 1; print(f'NO HIGHLIGHT FOUND {f}'); continue
            box = boxes[0]
            if len(boxes) == 1 and box[2] - box[0] >= im.width - 2 and box[3] - box[1] >= im.height - 2: same += 1; continue
            changed += 1
            if apply:
                if backup:
                    backup.mkdir(parents=True, exist_ok=True)
                    if not (backup / f.name).exists(): shutil.copy2(f, backup / f.name)
                crop_to_boxes(im, boxes).save(f)
    print(f'{"cropped" if apply else "would crop"} {changed}, already tight {same}, no highlight found {missing}')



def crop_file(path, kind):
    """Crop one new quote screenshot in place (write_nodes.crop calls this for QUE, CLM and CVT). Returns True when cropped."""
    im = Image.open(path); boxes = highlight_boxes(im, kind)
    if not boxes: return False
    crop_to_boxes(im, boxes).save(path); return True


if __name__ == '__main__':
    main()
