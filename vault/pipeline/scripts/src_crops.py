#!/usr/bin/env python3
"""Grounding crops for SRC pages (JP, 2026-11-27): one PNG per table or figure that a page cites, cut from the source PDF with PyMuPDF, no model and no network.
Rules of Skill-templates.md ("Grounding rules for screenshots"): the table or figure and its caption only, every row, column and panel, no body text, no neighbouring table or figure.

  find_caption(doc, kind, num)            (PDF page, caption rect, caption text) of 'Table 2' or 'Figure 1' (a block that starts with the label followed by a period or colon), or None
  crop_region(doc, kind, num)             the rectangle to cut and how it was found; a table uses the PyMuPDF table box next to its caption (plus footnote lines under it), a figure uses the images and drawings next to its caption
  make_crop(doc, kind, num, out_png)      writes the PNG; returns the record {'file','pdf_page','bbox','caption','method'} or {'error': ...}
  embed_name(citekey, kind, num, page)    '<citekey>-src-table2-p5.png' (the 'src' keeps the name different from the EVD crops '<citekey>-table2-p5-1.png', because the vault resolves an embed by its bare file name)
  embeds_resolve(text, dirs)              [(embed name, found)] for every ![[...]] image embed of a page; found means a file of that name exists in one of the folders"""
import re
from pathlib import Path
import fitz
fitz.TOOLS.mupdf_display_errors(False)

LABEL = {'table': r'(?:Table|TABLE)', 'figure': r'(?:Figure|FIGURE|Fig\.|FIG\.)'}
DPI = 200; PAD = 6; TEXT_FALLBACK = set()   # (page index, caption y) of tables cut by the text fallback


def embed_name(citekey, kind, num, page):
    return f'{citekey}-src-{kind}{num}-p{page}.png'


def _blocks(page):
    return [b for b in page.get_text('blocks') if b[6] == 0 and b[4].strip()]


def find_caption(doc, kind, num):
    pat = re.compile(rf'^\s*{LABEL[kind]}\s+{re.escape(str(num))}\s*[.:]')
    for i, p in enumerate(doc):
        for b in _blocks(p):
            if pat.match(b[4]):
                r, text = _caption_lines(p, fitz.Rect(b[:4]))
                return i + 1, r or fitz.Rect(b[:4]), text or ' '.join(b[4].split())
    return None


def _caption_lines(page, block):
    """Some PDFs merge a caption and the body text after it into one text block. Keep the leading lines whose type size is within 0.6 point of the first line's and whose gap to the line before is under 1.5 line heights. (JP, 2026-12-07: the Table 2 crop of jiangSPIRITCONSORTTMCorpusAssessing2025 held 400 points of body text.)"""
    for bl in page.get_text('dict')['blocks']:
        if bl['type'] != 0 or fitz.Rect(bl['bbox']) != block: continue
        keep = []; prev = None
        for l in bl['lines']:
            sz = sum(sp['size'] * len(sp['text']) for sp in l['spans']) / max(sum(len(sp['text']) for sp in l['spans']), 1)
            if keep and (abs(sz - keep[0][1]) > 0.6 or (l['bbox'][1] - prev['bbox'][3]) > 1.5 * (prev['bbox'][3] - prev['bbox'][1])): break
            keep.append((l, sz)); prev = l
        r = fitz.Rect(keep[0][0]['bbox'])
        for l, _ in keep: r |= fitz.Rect(l['bbox'])
        return r, ' '.join(' '.join(sp['text'] for sp in l['spans']) for l, _ in keep).split() and ' '.join(' '.join(' '.join(sp['text'] for sp in l['spans']) for l, _ in keep).split())
    return None, None


def _small_text_below(page, rect, body_size, gap=30):
    """Footnote lines directly under a table: text blocks within `gap` points below it that start with a note marker or are set in a smaller type size."""
    out = fitz.Rect(rect)
    for _ in range(4):
        grew = False
        for b in page.get_text('dict')['blocks']:
            if b['type'] != 0: continue
            r = fitz.Rect(b['bbox']); text = ' '.join(s['text'] for l in b['lines'] for s in l['spans']).strip()
            if not text or r.y0 < out.y1 - 1 or r.y0 - out.y1 > gap or r.x1 < out.x0 or r.x0 > out.x1: continue
            if re.match(rf'\s*(?:{LABEL["table"]}|{LABEL["figure"]})\s+\d+\s*[.:]', text) or re.match(r'\s*\d+(?:\.\d+)+\.?\s+\D', text): continue   # the caption of the next table or figure is never a footnote
            n = max(sum(len(s['text']) for l in b['lines'] for s in l['spans']), 1); size = sum(s['size'] * len(s['text']) for l in b['lines'] for s in l['spans']) / n
            norm = ' '.join(text.split())
            if re.match(r'[A-Z][A-Za-z0-9\-]{1,12},\s', norm) and ';' in norm: out |= r; grew = True; continue   # an abbreviation list under the table (AMSTAR, A MeaSurement Tool ...; LLM, large language model)
            if re.match(r'[*†‡§¶¹²³⁰-⁹]|[a-d]\s|(?:Note|Notes|Source|Abbreviations?)\b', text) or size <= body_size - 0.4:
                out |= r; grew = True
        if not grew: break
    return out


def _body_size(page):
    sizes = sorted(s['size'] for b in page.get_text('dict')['blocks'] if b['type'] == 0 for l in b['lines'] for s in l['spans'] for _ in range(max(len(s['text'].strip()), 0)))
    return sizes[len(sizes) // 2] if sizes else 10.0


def _table_region_text(page, cap):
    """Fallback for a table with no ruling lines (PyMuPDF finds no table box): the text blocks next to the caption in its column while they look like table cells (lines of 32 characters or fewer on average) and lie within 16 points of the block before; footnote lines are added after. The scan runs both below the caption (caption on top) and above it (caption under the table, as medRxiv and several journals set it); the side with more cell blocks wins, a tie goes to below. (JP, 2026-11-28; caption-below side added 2026-12-07 after EVD-223, whose crop showed only the caption and the next heading.)"""
    W = page.rect.width; wide = cap.width > 0.55 * W
    lo, hi = (0, W) if wide else ((0, W / 2 + 6) if cap.x0 < W / 2 else (W / 2 - 6, W))
    blocks = sorted((fitz.Rect(b[:4]) for b in _blocks(page)), key=lambda r: r.y0); texts = {tuple(fitz.Rect(b[:4])): b[4] for b in _blocks(page)}

    def cell_like(r):
        t = texts[tuple(r)]
        if re.match(rf'\s*(?:{LABEL["table"]}|{LABEL["figure"]})\s+\d+\s*[.:]', t) or re.match(r'\s*\d+(?:\.\d+)*\.?\s+[A-Z][a-z]', t): return False   # another caption or a numbered heading such as '5.1 Results' (a cell such as '0.822 (0.79' is not one)
        lines = [x for x in t.split('\n') if x.strip()]
        return bool(lines) and sum(len(x) for x in lines) / len(lines) <= 32

    below = fitz.Rect(cap); nb = 0
    for r in blocks:
        if r.y0 < cap.y1 - 2 or r == cap or r.x0 < lo - 2 or r.x1 > hi + 2: continue
        if r.y0 - below.y1 > 16 or not cell_like(r): break
        below |= r; nb += 1
    above = fitz.Rect(cap); na = 0
    for r in sorted((r for r in blocks if r.y1 <= cap.y0 + 2 and r != cap and r.x0 >= lo - 2 and r.x1 <= hi + 2), key=lambda r: -r.y1):
        if above.y0 - r.y1 > 16 or not cell_like(r): break
        above |= r; na += 1
    if na > nb: return above      # the caption sits under its table; footnotes below the caption are not added
    return _small_text_below(page, below, _body_size(page)) if nb else None


def _grow(page, cap, direction, lo, hi, text=True, gap=30):
    """Grow a table region from its caption, downward (caption on top) or upward (caption under the table). Ruling lines and filled cells in the caption's column join while each lies within `gap` points of the region; with text=True text blocks join too. The growth stops at another caption, a numbered heading, a heading set larger than body text, or a body paragraph (three or more lines averaging 38 characters or more); a bare manuscript line number is skipped. Returns (rect, number of items added). (JP, 2026-12-07: tables with broken-up boxes, no ruling lines, or the caption under the table.)"""
    body = _body_size(page); items = []
    if text:
        for bl in page.get_text('dict')['blocks']:
            if bl['type'] != 0: continue
            r = fitz.Rect(bl['bbox']); t = ' '.join(sp['text'] for l in bl['lines'] for sp in l['spans']).strip()
            if not t or r == cap or abs(r.y0 - cap.y0) < 1 and abs(r.y1 - cap.y1) < 1 or r.x0 < lo - 2 or r.x1 > hi + 2: continue
            if re.fullmatch(r'\d{1,4}', t) and r.width < 25: continue   # a manuscript line number in the margin
            lines = [' '.join(sp['text'] for sp in l['spans']).strip() for l in bl['lines']]; lines = [x for x in lines if x]
            n = max(sum(len(sp['text']) for l in bl['lines'] for sp in l['spans']), 1); size = sum(sp['size'] * len(sp['text']) for l in bl['lines'] for sp in l['spans']) / n
            stop = (re.match(rf'(?:{LABEL["table"]}|{LABEL["figure"]})\s+\d+\s*[.:]', t) or re.match(r'\d+(?:\.\d+)*\.?\s+[A-Z][a-z]', t)
                    or size > body + 1.0 or (len(lines) >= 3 and sum(len(x) for x in lines) / len(lines) >= 38))
            items.append((r, 'stop' if stop else 'item'))
    frags = [fitz.Rect(t.bbox) for t in page.find_tables().tables]
    for d in page.get_drawings():
        r = fitz.Rect(d['rect'])
        if r.x0 < lo - 2 or r.x1 > hi + 2 or (r.width < 3 and r.height < 3): continue
        touches = any(r.intersects(f) for f in frags)   # a tall box over table fragments is the table's own background
        items.append((r, 'big' if r.height > 45 and not touches else 'item'))   # a tall drawing is a plot or diagram, not a table rule
    for t in page.find_tables().tables:
        r = fitz.Rect(t.bbox)
        if r.x0 >= lo - 2 and r.x1 <= hi + 2: items.append((r, 'item'))
    reg = fitz.Rect(cap); n = 0
    key = (lambda x: x[0].y0) if direction == 'below' else (lambda x: -x[0].y1)
    for r, kind in sorted((x for x in items if (x[0].y0 >= cap.y1 - 2 if direction == 'below' else x[0].y1 <= cap.y0 + 2 or (x[1] in ('item', 'big') and x[0].y0 < cap.y0 and x[0].y1 <= cap.y1 + 15 and x[0].height > 30))), key=key):   # a frame drawn around table and caption may end a little under the caption
        g = (r.y0 - reg.y1) if direction == 'below' else (reg.y0 - r.y1)
        if g > gap: break
        if kind == 'stop' or (kind == 'big' and g > 6): break
        reg |= r; n += 1
    return reg, n


def _table_region_grown(page, cap, text, gap, direction=None, box=None):
    W = page.rect.width; wide = cap.width > 0.55 * W or (box is not None and box.width > 0.55 * W)   # a short caption can sit under a table that spans the page
    lo, hi = (0, W) if wide else ((0, W / 2 + 6) if cap.x0 < W / 2 else (W / 2 - 6, W))
    if direction == 'above': return _grow(page, cap, 'above', lo, hi, text, gap)[0]
    if direction == 'below': return _small_text_below(page, _grow(page, cap, 'below', lo, hi, text, gap)[0], _body_size(page))
    below, nb = _grow(page, cap, 'below', lo, hi, text, gap); above, na = _grow(page, cap, 'above', lo, hi, text, gap)
    if na > nb: return above
    return _small_text_below(page, below, _body_size(page)) if nb else None


def _table_region(page, cap):
    tabs = [fitz.Rect(t.bbox) for t in page.find_tables().tables]
    if not tabs:
        reg = _table_region_text(page, cap)
        if reg is not None: TEXT_FALLBACK.add((page.number, round(cap.y0)))
        if reg is None or reg.height < 60:   # caption plus a line or two only: grow over text and rules with a wider gap
            g = _table_region_grown(page, cap, True, 45)
            if g is not None and (reg is None or g.height > reg.height): reg = g; TEXT_FALLBACK.add((page.number, round(cap.y0)))
        return reg
    below = [t for t in tabs if t.y0 >= cap.y0 - 2]; above = [t for t in tabs if t.y1 <= cap.y1 + 2]
    t = min(below, key=lambda r: r.y0 - cap.y1) if below and (not above or min(r.y0 - cap.y1 for r in below) <= 60) else (max(above, key=lambda r: r.y1) if above else None)
    if t is None: return None
    reg = cap | t
    reg = _small_text_below(page, reg, _body_size(page)) if cap.y1 <= t.y0 + 2 else reg
    g = _table_region_grown(page, cap, True, 18, 'below' if cap.y1 <= t.y0 + 2 else 'above', t)   # the table box may be only a fragment (one row of a ruled table): rules, boxes and cell text within 18 points, on the side of the caption where the table box is, join it, up to a heading or body paragraph
    if g is not None and g.height > reg.height + 8:
        gg = fitz.Rect(g)
        for bl in _blocks(page):   # cell text lying inside the grown rules
            br = fitz.Rect(bl[:4])
            if br.intersects(gg) and br.y0 >= gg.y0 - 2 and br.y1 <= gg.y1 + 2: gg |= br
        reg = gg | reg
    return reg


def _figure_region(page, cap, other_tables):
    """The images and drawings next to the caption (above it, or below it for a caption on top), grown while the next one lies within 24 points; text blocks inside the grown box are included."""
    items = []
    for img in page.get_images(full=True):
        for r in page.get_image_rects(img[0]): items.append(fitz.Rect(r))
    for d in page.get_drawings():
        r = fitz.Rect(d['rect'])
        if r.width < 3 and r.height < 3: continue
        if any(r.intersects(t) for t in other_tables): continue
        items.append(r)
    items = [r for r in items if r.width > 4 or r.height > 4]
    if not items: return None
    for direction in ('above', 'below'):
        cand = [r for r in items if (r.y1 <= cap.y0 + 4 if direction == 'above' else r.y0 >= cap.y1 - 4)]
        if not cand: continue
        reg = fitz.Rect(cap); added = True; used = set()
        while added:
            added = False
            for i, r in enumerate(cand):
                if i in used: continue
                gap = (reg.y0 - r.y1) if direction == 'above' else (r.y0 - reg.y1)
                inside_y = r.y1 >= reg.y0 - 24 and r.y0 <= reg.y1 + 24
                if inside_y and gap <= 24 and r.x1 > reg.x0 - 5 and r.x0 < reg.x1 + 5: reg |= r; used.add(i); added = True
            for b in _blocks(page):
                br = fitz.Rect(b[:4])
                if br.intersects(reg) and not br.contains(reg) and br not in (cap,): reg |= br
        if len(used) >= 1: return reg
    return None


def crop_region(doc, kind, num):
    c = find_caption(doc, kind, num)
    if not c: return None, 'caption not found in the PDF text'
    pg, cap, text = c; page = doc[pg - 1]
    try:
        if kind == 'table':
            reg = _table_region(page, cap)
            if reg is not None: return (pg, reg, text, 'text blocks after the caption (no table box found), plus footnote lines' if (page.number, round(cap.y0)) in TEXT_FALLBACK else 'PyMuPDF table box next to the caption, plus footnote lines'), None
            return None, 'no table box found next to the caption'
        others = [fitz.Rect(t.bbox) for t in page.find_tables().tables]
        reg = _figure_region(page, cap, others)
        if others and (reg is None or reg.height < 120):   # a plot can be mistaken for a table box, which hid its drawings: grow again without that exclusion and keep the taller result
            alt = _figure_region(page, cap, [])
            if alt is not None and (reg is None or alt.height > reg.height + 20): reg = alt
        if reg is not None: return (pg, reg, text, 'images and drawings next to the caption'), None
        return None, 'no image or drawing found next to the caption'
    except Exception as e:
        return None, f'{type(e).__name__}: {str(e)[:120]}'


def make_crop(doc, kind, num, out_png):
    r, err = crop_region(doc, kind, num)
    if r is None: return {'error': err}
    pg, reg, text, how = r; page = doc[pg - 1]
    clip = (reg + (-PAD, -PAD, PAD, PAD)) & page.rect
    pix = page.get_pixmap(dpi=DPI, clip=clip)
    if pix.width < 40 or pix.height < 20: return {'error': f'crop too small ({pix.width}x{pix.height})'}
    Path(out_png).parent.mkdir(parents=True, exist_ok=True); pix.save(str(out_png))
    return {'file': Path(out_png).name, 'pdf_page': pg, 'bbox': [round(x, 1) for x in clip], 'caption': text, 'method': how, 'pixels': [pix.width, pix.height]}


EMBED = re.compile(r'!\[\[([^\]|\n]+\.(?:png|jpg|jpeg|gif|webp))(?:\|[^\]]*)?\]\]', re.I)


def embeds_resolve(text, dirs):
    names = []
    for m in EMBED.finditer(text):
        n = m.group(1).strip()
        if n not in names: names.append(n)
    return [(n, any((Path(d) / n).exists() or (Path(d) / Path(n).name).exists() for d in dirs)) for n in names]
