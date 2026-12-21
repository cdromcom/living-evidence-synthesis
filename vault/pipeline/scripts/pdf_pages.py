#!/usr/bin/env python3
"""PDF backbone for the Skill (v2): page map, quote locator, verbatim check, quote crop, link extraction. Needs PyMuPDF.

  python3 pdf_pages.py map  <pdf>                 printed page label for every PDF page
  python3 pdf_pages.py find <pdf> "quote text"    where the quote appears (PDF page, printed page)
  python3 pdf_pages.py crop <pdf> "quote" out.png [--dpi 250] [--kind EVD|CLM|QUE|EP|CVT]   crop of the quote region, highlighted in that node type's pastel
  python3 pdf_pages.py links <pdf>                hyperlinks embedded in the PDF (code and data URLs)
  merge_regions(pdf, [(page, [rects]), ...], out)  one screenshot from pieces on several pages, stacked with a thin white gap (see its docstring)

Printed page = the number printed on the page (the journal page), NOT the position in the PDF file. If the file prints no page
numbers (preprints), the map falls back to the PDF position and marks it source='pdf-position'; record that in the locator."""
import json, os, re, sys, unicodedata
from pathlib import Path
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parent)); from pdf_dirs import task_dirs, all_pdfs, find_pdf
import fitz  # PyMuPDF
fitz.TOOLS.mupdf_display_errors(False)   # silence harmless MuPDF colour-space warnings

VAULT = Path(os.environ.get('LIVES_VAULT') or Path(__file__).resolve().parents[2])
PDF_DIR = VAULT / 'sysrev' / 'dgraph' / 'source' / 'pdfs' / 'seed-papers'
_FIX = {'¼': '=', '−': '-', '‐': '-', '‑': '-', '‒': '-', '–': '-', '—': '-', 'ﬁ': 'fi', 'ﬂ': 'fl', 'ﬀ': 'ff', 'ﬃ': 'ffi', 'ﬄ': 'ffl'}


_SUP_SUB = dict.fromkeys(map(ord, '\u00b9\u00b2\u00b3\u2070\u2074\u2075\u2076\u2077\u2078\u2079\u207a\u207b\u207c\u207d\u207e\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089\u208a\u208b\u208c\u208d\u208e\u2020\u2021'), None)


def norm(s: str) -> str:
    """Letters and digits only, lower case, so punctuation never decides a match: dashes, curly quotes, hyphenated line breaks, ligatures, footnote
    superscripts and subscripts are ignored. The one exception is the decimal point between digits (0.79 must not match 079): it becomes 'dot'."""
    s = re.sub(r'-\s*\n\s*', '', s)
    s = ''.join(_FIX.get(c, c) for c in s).translate(_SUP_SUB)   # superscript and subscript marks (footnote numbers, daggers) are dropped, not turned into digits
    s = unicodedata.normalize('NFKD', s)
    s = re.sub(r'(?<=[\d%)])e(?=\d)', '', s)   # some PDFs map an en dash between numbers to the letter e in the text layer ("0.78e0.83"); dropping it on both sides keeps a visible "0.78\u20130.83" matching
    s = re.sub(r'(?<=\d)\.(?=\d)', 'dot', s)
    return re.sub(r'[^a-z0-9]', '', s.lower())


def page_map(doc) -> list:
    """Printed label for each PDF page: PDF page labels if the file has them, else the page number printed in the header or footer,
    else inferred from a constant offset. Returns [{'pdf': 1-based, 'printed': str|None, 'source': 'label'|'text'|'offset'|None}]."""
    n = len(doc); out = []; offs = []
    for i, page in enumerate(doc):
        lab = (page.get_label() or '').strip()
        src = 'label' if lab else None
        if not lab:
            lines = [l.strip() for l in page.get_text().splitlines() if l.strip()]
            cand = lines[:3] + lines[-3:]
            nums = [l for l in cand if re.fullmatch(r'\d{1,4}', l)]
            if nums:
                lab, src = nums[-1], 'text'
        out.append({'pdf': i + 1, 'printed': lab or None, 'source': src})
        if lab.isdigit(): offs.append(int(lab) - (i + 1))
    if not offs:   # no printed numbers in the file (typical for preprints): the PDF position is the page reference; flag it
        for r in out: r['printed'] = str(r['pdf']); r['source'] = 'pdf-position'
    if offs:
        off = max(set(offs), key=offs.count)
        # A page number below 1 means the "printed" numbers were stray digits, not page numbers (Zhang et al. 2026 got
        # "p. -22"; JP, 2026-12-21): use the PDF position for every page instead.
        if any(r['pdf'] + off < 1 for r in out) or any(r['printed'] and r['printed'].isdigit() and int(r['printed']) < 1 for r in out):
            for r in out: r['printed'] = str(r['pdf']); r['source'] = 'pdf-position'
            return out
        for r in out:
            if r['printed'] is None and offs.count(off) >= 3:
                r['printed'] = str(r['pdf'] + off); r['source'] = 'offset'
    return out


def page_text(page) -> str:
    """Page text without superscript spans (footnote numbers, daggers) and without tiny-font marks, so 'OpenReview5 we' reads 'OpenReview we'."""
    d = page.get_text('dict'); sizes = [sp['size'] for b in d['blocks'] if b.get('type') == 0 for l in b['lines'] for sp in l['spans'] if sp['text'].strip()]
    med = sorted(sizes)[len(sizes) // 2] if sizes else 10; out = []
    for b in d['blocks']:
        if b.get('type') != 0: continue
        for l in b['lines']:
            out.append(''.join(sp['text'] for sp in l['spans'] if not (sp['flags'] & 1) and not (sp['size'] < 0.72 * med and sp['text'].strip().isdigit())))
            out.append('\n')
    return ''.join(out)


_NORM_CACHE = {}


def _norms(doc):
    k = id(doc)
    if k not in _NORM_CACHE:
        _NORM_CACHE.clear(); _NORM_CACHE[k] = ([norm(page_text(p)) for p in doc], [norm(p.get_text()) for p in doc])
    return _NORM_CACHE[k]


def _page_texts(doc):
    return [page_text(p) for p in doc]


def find_quote(doc, quote: str, min_frag: int = 18) -> dict:
    """Locate a quote. Quotes with '...' are checked fragment by fragment. A fragment is on the page whose own text contains it;
    only if no page does, it may run across a page break (then the page where it starts is reported).
    Returns {'found': bool, 'fragments': [{'text','pages':[pdf pages],'ok':bool}], 'pages': sorted pdf pages}."""
    frags = [f.strip() for f in re.split(r'\.{3}|\u2026|\[\.\.\.\]', quote) if len(norm(f)) >= min_frag]
    if not frags: frags = [quote]
    nc, nr = _norms(doc)   # cleaned text (no footnote marks) and raw text, computed once per document: a quote may or may not include the marks
    nt = [a + '\x00' + b for a, b in zip(nc, nr)]
    res = []
    for f in frags:
        k = norm(f)
        pages = [i + 1 for i, t in enumerate(nt) if k and k in t]
        if not pages:   # across a page break: tail of page i plus head of page i+1
            pages = [i + 1 for i in range(len(nc) - 1) if k and (k in (nc[i][-600:] + nc[i + 1][:600]) or k in (nr[i][-600:] + nr[i + 1][:600]))]
        if not pages and len(f.split()) >= 16:   # a float (figure or table caption) can sit inside a sentence in the text layer: match the sentence in 2 or 3 pieces on one page
            w = f.split()
            for k in (2, 3):
                step = len(w) // k; chunks = [norm(' '.join(w[i * step:(i + 1) * step if i < k - 1 else len(w)])) for i in range(k)]
                pages = [i + 1 for i, t in enumerate(nt) if all(c and c in t for c in chunks)]
                if pages: break
        res.append({'text': f[:80], 'pages': pages, 'ok': bool(pages)})
    allp = sorted({p for r in res for p in r['pages']})
    return {'found': all(r['ok'] for r in res), 'fragments': res, 'pages': allp}


def repair_quote(doc, quote: str, hint_page: int = None, min_cov: float = 0.9):
    """A quote that is not verbatim in the PDF text (a dropped word, a changed symbol, a different hyphenation) is replaced by the PDF's own words when at
    least min_cov of its letters and digits (compared with norm) match one stretch of one page. Looks at the cited page first, then every page. Returns
    {'text', 'page', 'coverage'} or None. Never changes a quote that is found; never invents words (the replacement is copied from the page)."""
    import difflib
    qn = norm(quote)
    if len(qn) < 40: return None
    order = ([hint_page] if hint_page and 1 <= hint_page <= len(doc) else []) + [i for i in range(1, len(doc) + 1) if i != hint_page]; best = None
    for pg in order:
        words = page_text(doc[pg - 1]).split(); parts = [norm(w) for w in words]
        if not any(parts): continue
        txt = ''.join(parts); owner = [wi for wi, part in enumerate(parts) for _ in part]
        sm = difflib.SequenceMatcher(None, txt, qn, autojunk=False); blocks = [b for b in sm.get_matching_blocks() if b.size >= 5]
        for i, b in enumerate(blocks):   # a run of blocks that fits inside one quote-length stretch of the page
            j = i; matched = b.size; end_a = b.a + b.size; end_b = b.b + b.size
            while j + 1 < len(blocks) and blocks[j + 1].a + blocks[j + 1].size - b.a <= len(qn) + 20 and blocks[j + 1].b >= end_b - 3: j += 1; matched += blocks[j].size; end_a = blocks[j].a + blocks[j].size; end_b = blocks[j].b + blocks[j].size
            cov = matched / len(qn)
            if cov >= min_cov and (best is None or cov > best['coverage']):
                a0 = max(0, b.a - b.b); a1 = min(len(txt), end_a + (len(qn) - end_b))
                best = {'text': ' '.join(words[owner[a0]:owner[a1 - 1] + 1]), 'page': pg, 'coverage': round(cov, 3)}
        if best and best['coverage'] >= 0.97: break   # a near-perfect match on the cited page is enough
    return best


def _light(s: str) -> str:
    """Gentle normalization for judging whether a quote is character-for-character the PDF's text: ligatures, curly quotes and dashes, line-break hyphens and spacing only."""
    s = re.sub(r'-\s*\n\s*', '', s); s = unicodedata.normalize('NFKC', s)
    for a_, b_ in (('\u2018', "'"), ('\u2019', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u2013', '-'), ('\u2014', '-'), ('\u2212', '-'), ('\u00ad', '')): s = s.replace(a_, b_)
    return re.sub(r'\s+', ' ', s).strip().lower()


def match_level(doc, quote: str, pages) -> str:
    """'exact' when the quote is the PDF's text apart from spacing, line-break hyphens, ligatures and curly quotes or dashes; otherwise 'letters_digits' (the same letters and digits, but a symbol or punctuation differs, for example an equals sign or an en dash). Call it for a quote that find_quote found."""
    q = _light(quote)
    for pg in pages or []:
        if q and q in _light(page_text(doc[pg - 1])): return 'exact'
    return 'letters_digits'


def clean_text(raw: str) -> str:
    """The PDF text with its extraction artifacts undone where that is certain: ligatures (NFKC), soft hyphens, a hyphen plus space inside a word broken at a line end ('previ- ous'), and the glyph for one quarter used as an equals sign ('P ¼ .0085')."""
    s = unicodedata.normalize('NFKC', raw).replace('\u00ad', '')
    s = re.sub(r'(?<=[a-z])-\s+(?=[a-z])', '', s)
    s = re.sub(r'\s¼\s', ' = ', s)
    return re.sub(r'\s+', ' ', s).strip()


def text_between(doc, start: str, end: str, hint_page: int = None, max_chars: int = 1200):
    """JP, 2026-11-26: the exact PDF text from where `start` begins to where `end` ends (both are a few words a model copied from the page). The quote is taken from the PDF itself, so it is the PDF's own words by construction. Looks on the hinted page first, then all pages. Returns {'raw', 'text', 'page'} (raw = the text layer as is, text = clean_text of it) or None."""
    sn, en = norm(start), norm(end)
    if len(sn) < 10 or len(en) < 10: return None
    order = ([hint_page] if hint_page and 1 <= hint_page <= len(doc) else []) + [i for i in range(1, len(doc) + 1) if i != hint_page]
    for pg in order:
        words = page_text(doc[pg - 1]).split(); parts = [norm(w) for w in words]; txt = ''.join(parts)
        i = txt.find(sn)
        if i < 0: continue
        owner = [wi for wi, part in enumerate(parts) for _ in part]; j = txt.find(en, i); endlen = len(en); how = 'anchors'
        if j < 0:   # the end anchor has a wrong word: try its last 5, 4 and 3 words, then fall back to the end of the sentence that holds the start
            ew = end.split()
            for k in (5, 4, 3):
                tail = norm(' '.join(ew[-k:]))
                if len(tail) >= 10 and txt.find(tail, i) >= 0: j = txt.find(tail, i); endlen = len(tail); how = 'anchors (end repaired)'; break
        if j < 0:
            w0 = owner[i]; wi = w0
            while wi < len(words) - 1 and not (re.search(r'[.?!]$', words[wi]) and wi - w0 >= 3 and (wi + 1 >= len(words) or words[wi + 1][:1].isupper())): wi += 1
            raw = ' '.join(words[w0:wi + 1]); how = 'anchors (start only: sentence end)'
        else: raw = ' '.join(words[owner[i]:owner[j + endlen - 1] + 1])
        if len(raw) <= max_chars: return {'raw': raw, 'text': clean_text(raw), 'page': pg, 'how': how}
    return None


def locate_rects(page, quote: str):
    """Exact word rectangles of a quote on one page: match the quote's normalized text inside the page's normalized word stream
    (robust to hyphenated line breaks and ligatures), then return the boxes of the covered words."""
    words = page.get_text('words')   # (x0, y0, x1, y1, word, block, line, wordno)
    stream, spans = '', []
    for w in words:
        t = norm(w[4])
        if t: spans.append((len(stream), len(stream) + len(t), fitz.Rect(w[:4]))); stream += t
    k = norm(quote); i = stream.find(k)
    if i < 0 or not k: return []
    return [r for (s0, s1, r) in spans if s1 > i and s0 < i + len(k)]


# Highlight colors by node type (JP, 2026-11-25): light pastels, easy on the eyes. RGB 0-1.
HIGHLIGHT = {'QUE': (1.0, 0.86, 0.68),   # light orange
             'EVD': (1.0, 0.80, 0.80),   # light red
             'CLM': (0.80, 0.93, 0.82),  # light green (mint, not lime)
             'EP': (0.80, 0.88, 1.0),    # light blue
             'CVT': (0.86, 0.86, 0.87)}  # soft gray


def crop_quote(doc, quote: str, out: str, dpi: int = 250, pad: float = 14, kind: str = 'EVD', box_outline: bool = False, tight_x: bool = False, pad_x: float = 24, max_aspect: float = 0, max_context: int = 3, whole_block: bool = False) -> dict:   # box_outline draws a thin blue rectangle around the whole quote (JP, 2026-11-26)
    """Highlighted screenshot of a quote. Crop rule (JP, 2026-12-11), the same for every caller: the crop shows the quote's own lines plus at least one
    full text line above and one below, in the quote's column, and never cuts a line in half (the crop is widened to the full width of every line it shows).
    `pad` is used only on a side with no text line within 40 points (top of a column, or a figure or table next to the quote), and then never reaches into a line.
    `max_aspect` adds more whole lines (up to `max_context` per side) while the crop is wider than `max_aspect` times its height.
    whole_block=True (JP, 2026-12-11, stage 9 screenshot checks): when the quote sits in a table or figure (or is its caption), the crop is the WHOLE table or
    figure with its caption (see visual_blocks), the quote still highlighted, at a DPI chosen by block_dpi; with no table or figure there, the ordinary quote crop is made."""
    hit = find_quote(doc, quote)
    if not hit['pages']: return {'ok': False, 'reason': 'quote not found'}
    page = doc[hit['pages'][0] - 1]
    rects = locate_rects(page, quote.split('...')[0].split('…')[0])
    if not rects: return {'ok': False, 'reason': 'found in text but no word coordinates (scanned or odd encoding)'}
    box = fitz.Rect(rects[0])
    for r in rects[1:]: box |= r
    blk = block_for_rects(page, rects) if whole_block else None   # found before the highlight is drawn: the highlight is itself a drawing and would count as a graphic
    _highlight(page, rects, kind)
    if box_outline: page.draw_rect(fitz.Rect(box.x0 - 3, box.y0 - 2, box.x1 + 3, box.y1 + 2), color=(0.1, 0.3, 0.75), fill=None, width=1.3, overlay=True)
    if whole_block:
        if blk:
            d = block_dpi(blk['rect']); page.get_pixmap(dpi=d, clip=blk['rect']).save(out)
            return {'ok': True, 'pdf_page': hit['pages'][0], 'out': out, 'size_px': Path(out).stat().st_size, 'context_lines': 0, 'block': blk['label'] or blk['what'], 'dpi': d}
    x0, x1 = page.rect.x0, page.rect.x1
    if tight_x:   # only the width of the quote's own column or table, so the text stays large enough to read in a spreadsheet cell
        x0 = max(page.rect.x0, box.x0 - pad_x); x1 = min(page.rect.x1, box.x1 + pad_x)
        if x1 - x0 < 260: mid = (x0 + x1) / 2; x0 = max(page.rect.x0, mid - 130); x1 = min(page.rect.x1, mid + 130)
    clip, ctx = _line_context(page, fitz.Rect(x0, box.y0, x1, box.y1), box, pad, max_aspect, max_context)
    page.get_pixmap(dpi=dpi, clip=clip).save(out)
    return {'ok': True, 'pdf_page': hit['pages'][0], 'out': out, 'size_px': Path(out).stat().st_size, 'context_lines': ctx}


def _highlight(page, rects, kind):
    lines = {}   # one band per text line, drawn over the text at 35% opacity so it shows on shaded table rows too
    for r in rects: lines.setdefault(round(r.y0 / 3), fitz.Rect(r)).include_rect(r)
    for r in lines.values(): page.draw_rect(fitz.Rect(r.x0 - 1, r.y0 - 0.5, r.x1 + 1, r.y1 + 0.5), color=None, fill=HIGHLIGHT.get(kind, HIGHLIGHT['EVD']), fill_opacity=0.35, overlay=True)   # drawn over the page, see-through: a band behind the text vanished under shaded table rows (Bougie Table 5), which made the wrong row look highlighted


def _column_lines(page, box):
    """Horizontal text lines (PyMuPDF 'dict' lines, full line boxes) that overlap the quote box sideways, i.e. lines of the quote's own column, top to bottom.
    Lines in the same row band are joined into one (a table row split into cells reads as one line), so a row is never shown in part."""
    out = []
    for b in page.get_text('dict')['blocks']:
        if b.get('type') != 0: continue
        for l in b['lines']:
            if abs(l['dir'][1]) > 0.1 or not ''.join(s['text'] for s in l['spans']).strip(): continue
            r = fitz.Rect(l['bbox'])
            if r.x1 < box.x0 or r.x0 > box.x1 or r.height < 2: continue
            out.append(r)
    out.sort(key=lambda r: (r.y0, r.x0)); rows = []
    for r in out:
        if rows and min(rows[-1].y1, r.y1) - max(rows[-1].y0, r.y0) > 0.5 * min(rows[-1].height, r.height): rows[-1] |= r
        else: rows.append(fitz.Rect(r))
    return rows


def _line_context(page, clip, box, pad, max_aspect=0, max_context=3):
    """Vertical extent of a quote crop (JP, 2026-12-11): one whole line above and one below the quote in its column (nearest line within 40 points), more whole lines
    while the crop is wider than `max_aspect` times its height (JP and Joel, 2026-12-07: 1771 x 77 px strips; a gap of more than 14 points is a figure, a table or a
    new section, so those extra lines stop there). A side without a line gets `pad` points, cut short so it never reaches into a line. The crop is widened to
    the full extent of the quote's own lines and every added line, so no line is cut sideways either. Returns (clip, number of context lines added)."""
    rows = _column_lines(page, box)
    own = [r for r in rows if r.y1 > box.y0 + 1 and r.y0 < box.y1 - 1]
    above = [r for r in rows if r.y1 <= box.y0 + 1][::-1]; below = [r for r in rows if r.y0 >= box.y1 - 1]
    out = fitz.Rect(clip)
    for r in own: out.x0 = min(out.x0, r.x0 - 2); out.x1 = max(out.x1, r.x1 + 2); out.y0 = min(out.y0, r.y0 - 0.5); out.y1 = max(out.y1, r.y1 + 0.5)
    n_a = n_b = 0
    def take(r, up):
        if up: out.y0 = min(out.y0, r.y0 - 0.5)
        else: out.y1 = max(out.y1, r.y1 + 0.5)
        out.x0 = min(out.x0, r.x0 - 2); out.x1 = max(out.x1, r.x1 + 2)
    if above and out.y0 - above[0].y1 <= 40: take(above[0], True); n_a = 1
    else: out.y0 = max(out.y0 - pad, (above[0].y1 + 0.5) if above else page.rect.y0)
    if below and below[0].y0 - out.y1 <= 40: take(below[0], False); n_b = 1
    else: out.y1 = min(out.y1 + pad, (below[0].y0 - 0.5) if below else page.rect.y1)
    while max_aspect and out.width / max(out.height, 1) > max_aspect and (n_a < max_context or n_b < max_context):
        can_a = 0 < n_a < max_context and n_a < len(above) and out.y0 - above[n_a].y1 <= 14
        can_b = 0 < n_b < max_context and n_b < len(below) and below[n_b].y0 - out.y1 <= 14
        if can_a and (n_a <= n_b or not can_b): take(above[n_a], True); n_a += 1
        elif can_b: take(below[n_b], False); n_b += 1
        else: break
    for b in page.get_text('dict')['blocks']:   # a line that the crop's left or right edge would cut: take it whole when at least half of it is inside, else leave it out
        if b.get('type') != 0: continue
        for l in b['lines']:
            r = fitz.Rect(l['bbox'])
            if not ''.join(s_['text'] for s_ in l['spans']).strip() or r.y1 <= out.y0 + 1 or r.y0 >= out.y1 - 1 or (r.x0 >= out.x0 and r.x1 <= out.x1) or r.x1 <= out.x0 or r.x0 >= out.x1: continue
            if (r & out).width >= 0.5 * r.width: out.x0 = min(out.x0, r.x0 - 2); out.x1 = max(out.x1, r.x1 + 2)
            elif r.x0 < out.x0 < r.x1 and r.x1 < box.x0: out.x0 = r.x1 + 1
            elif r.x0 < out.x1 < r.x1 and r.x0 > box.x1: out.x1 = r.x0 - 1
    return out & page.rect, n_a + n_b


# ---------------------------------------------------------------- whole tables and figures for screenshot checks (JP, 2026-12-11)
_CAPTION = re.compile(r'^\s*(?:Supplementa(?:ry|l)\s+|Suppl\.\s+)?(Table|TABLE|Figure|FIGURE|Fig\.|FIG\.|Fig)(?:\s+shell)?\s*([A-Z]?\d+)', re.I)   # also Table S2, Table A1 (appendix), and Table shell 1 (a planned table)
_CAPTION_START = re.compile(_CAPTION.pattern + r'[A-Za-z]?(?:\s*[.:|—–-]|\s+(?-i:[A-Z(\d])|\s*$)', re.I)   # a real caption: 'Table 1.', 'Figure 4:', 'Figure 1 Flow chart'; not a sentence such as 'Table 3 presents' or 'Figure 4(A), the' (JP, 2026-12-11)


def _label(kind, num):
    return ('Table ' if kind.lower().startswith('tab') else 'Figure ') + num.upper()


def _shown_text(page):
    """Text blocks of page.get_text('dict') with every box and line direction as the page is SHOWN. PyMuPDF gives text positions for the page before its rotation,
    while a picture of the page is cut in shown positions, so on a rotated page captions were missed and the crop showed the wrong area (Spiero 2026 Table 2,
    PDF page 7; JP, 2026-12-16). Kept on the open document, so a page is read once per save (callers only read it; the checking page saved slowly, JP 2026-12-17)."""
    memo = page.parent.__dict__.setdefault('_shown', {})
    if page.number in memo: return memo[page.number]
    bl = memo[page.number] = [b for b in page.get_text('dict')['blocks'] if b.get('type') == 0]
    if page.rotation:
        m = page.rotation_matrix; turn = fitz.Matrix(m.a, m.b, m.c, m.d, 0, 0)
        for b in bl:
            b['bbox'] = tuple(fitz.Rect(b['bbox']) * m)
            for l in b['lines']: l['bbox'] = tuple(fitz.Rect(l['bbox']) * m); l['dir'] = tuple(fitz.Point(l['dir']) * turn)
    return bl


def _text_blocks(page):
    """Non-empty horizontal text blocks of a page as (Rect, text), top to bottom."""
    out = []
    for b in _shown_text(page):
        t = ' '.join(s['text'] for l in b['lines'] for s in l['spans']).strip()
        if t: out.append((fitz.Rect(b['bbox']), t, len(b['lines'])))
    return sorted(out, key=lambda x: (x[0].y0, x[0].x0))


def caption_blocks(page):
    """Captions that start with 'Table N', 'Figure N', 'Fig. N' (optionally 'Supplementary'): [{'label': 'Figure 4', 'rect': Rect, 'text'}]. Built from text
    lines, not blocks, because a text layer may store a caption and the next paragraph as one block (Jiang 2025 p4). The caption runs on while the next line
    starts within 3 points of the caption's left edge or inside its width, is at most 14 points lower, has the same type size (within 0.6 points), and the gap
    is not more than 1.6 times the caption's first line gap. A body sentence such as 'Table 4 shows' also starts that way; visual_blocks only uses a caption
    that sits next to a table or graphic, which filters most of those out."""
    lines = []
    for bl in _shown_text(page):
        for l in bl['lines']:
            t = ''.join(sp['text'] for sp in l['spans']).strip()
            if not t or abs(l['dir'][1]) > 0.1: continue
            sizes = sorted(sp['size'] for sp in l['spans'] if sp['text'].strip())
            lines.append((fitz.Rect(l['bbox']), t, round(sizes[len(sizes) // 2], 1)))   # median span size of the line
    lines.sort(key=lambda x: (x[0].y0, x[0].x0)); out = []; rules = None
    for i, (r, t, sz) in enumerate(lines):
        m = _CAPTION.match(t)
        if not m or not _CAPTION_START.match(t) or any(min(q.y1, r.y1) - max(q.y0, r.y0) > 0.5 * r.height and -2 < r.x0 - q.x1 < 8 for q, _, _ in lines): continue   # text right before it on the same line: not the start of a line. Text further left is the other column (JP, 2026-12-16)
        if any(abs(q.x0 - r.x0) <= 2 and abs(z - sz) < 0.3 and -0.6 * r.height < r.y0 - q.y1 < 0.3 * r.height and not re.search(r'[.:?!]$', u) and len(u) < 60 for q, u, z in lines[:i]) and re.match(_CAPTION.pattern + r'\s*(\(|$)', t): continue   # the second line of a table cell: 'Results and' / 'Table 2 (p. 5)' (Shereefdeen 2025; from JP's boxes, 2026-12-16)
        rect = fitz.Rect(r); last = r; gap0 = None; lt = t   # lt: text of the line above; a caption can end in a line 'Table 3.' (Zhang 2026 Figure 3)
        if rules is None: rules = _rules(page)
        for r2, t2, sz2 in lines[i + 1:]:
            if r2.y0 < last.y1 - 0.3 * last.height or r2.x1 <= rect.x0 or r2.x0 >= rect.x1: continue   # same row, or another column. A raised mark makes a line taller, so some overlap with the line above is normal (Wahle 2022 Table 3)
            gap = r2.y0 - last.y1
            if gap > 14 or (gap0 is not None and gap > 1.6 * gap0 + 2) or abs(sz2 - sz) > 0.6 or (_CAPTION.match(t2) and not (re.fullmatch(_CAPTION.pattern + r'[a-z]?\.', t2, re.I) and not lt.endswith('.'))) or not (abs(r2.x0 - rect.x0) <= (12 if gap0 is None else 3) or (r2.x0 >= rect.x0 - 3 and r2.x1 <= rect.x1 + 3)): break
            if any(last.y1 - 3 <= (q.y0 + q.y1) / 2 <= r2.y0 + 3 and q.x0 < rect.x1 and q.x1 > rect.x0 for q in rules): break   # a ruled line ends the caption: the table starts (Pitre 2023 Table 3; JP, 2026-12-16)
            if gap0 is None: gap0 = max(gap, 0)
            rect |= r2; last = r2; lt = t2
        if re.fullmatch(_CAPTION.pattern + r'\s*', t):   # 'FIGURE 1' in a coloured box, its title to the right on the same row (Okeke 2026; from JP's boxes, 2026-12-16)
            for q, _, _ in lines:
                if min(q.y1, r.y1) - max(q.y0, r.y0) > 0.5 * r.height and 0 <= q.x0 - rect.x1 < 60: rect |= q
        abc = re.match(_CAPTION.pattern + r'([a-z])(?=\s*[.:|\u2014\u2013-]|\s|$)', t) if m.group(1).lower().startswith('tab') else None   # 'Table 4b | False positive...' stays Table 4b, apart from Table 4a (Kataoka 2025; JP, 2026-12-17)
        out.append({'label': _label(m.group(1), m.group(2)) + (abc.group(3) if abc else ''), 'rect': rect, 'text': t[:120]})
    return out


_SIZES = {}


def _body_size(page):
    """The type size of the body text around a page: the size of most characters on this page and the 3 pages before and after it."""
    d = page.parent; key = (d.name, len(d)); n = {}
    for i in range(max(0, page.number - 3), min(len(d), page.number + 4)):
        k = (*key, i)
        if not d.name or k not in _SIZES:
            c = {}
            for b in d[i].get_text('dict')['blocks']:
                for l in b.get('lines', ()):
                    for s in l['spans']: z = round(s['size'] * 2) / 2; c[z] = c.get(z, 0) + len(s['text'].strip())
            _SIZES[k] = c
        for z, v in _SIZES[k].items(): n[z] = n.get(z, 0) + v
    return max(n, key=n.get) if n else 0


_EDGES = {}


def _edge_rows(page):
    k = (page.parent.name, len(page.parent), page.number)
    if not k[0]: return _find_edge_rows(page)
    if k not in _EDGES: _EDGES[k] = _find_edge_rows(page)
    return _EDGES[k]


def _find_edge_rows(page):
    """The first and the last row of text on a page: [(text without digits, Rect)]."""
    rows = []
    for b in _shown_text(page):
        for l in b['lines']:
            t = ''.join(s['text'] for s in l['spans']).strip(); r = fitz.Rect(l['bbox'])
            if t and abs(l['dir'][1]) <= 0.1: rows.append((r, t))
    if not rows: return []
    out = []
    for e in (min(rows, key=lambda q: q[0].y0)[0], max(rows, key=lambda q: q[0].y1)[0]):
        row = sorted((q for q in rows if min(q[0].y1, e.y1) - max(q[0].y0, e.y0) > 0.4 * min(q[0].height, e.height)), key=lambda q: q[0].x0); u = fitz.Rect(row[0][0])
        for q in row[1:]: u |= q[0]
        out.append((re.sub(r'[\d\s]+', '', ''.join(q[1] for q in row)), u))
    return out


def _running_heads(page):
    """The page's header and footer: its first or last row of text when that is only a page number or is also the first or last row 1 or 2 pages away."""
    d = page.parent; near = {t for j in (-2, -1, 1, 2) if 0 <= page.number + j < len(d) for t, _ in _edge_rows(d[page.number + j])}
    return [r for t, r in _edge_rows(page) if not t or t in near]


def _small_items(page):
    """What can belong to a table or figure and is surely not body text: text blocks set at least 0.8 points smaller than the body text or in a typewriter font, pictures and drawings of any
    size: [(Rect, is_text)]. And the rest of the text (body text and headings): [Rect]."""
    z0 = _body_size(page); small = []; body = []; heads = _running_heads(page)
    for b in _shown_text(page):
        ls = [l for l in b['lines'] if ''.join(s['text'] for s in l['spans']).strip()]
        if not ls: continue
        if abs(ls[0]['dir'][1]) > 0.1: continue
        sp = [(s['size'], len(s['text'].strip()), bool(re.search(r'mono|courier|consol|typewriter|cmtt|lmtt', s['font'], re.I))) for l in ls for s in l['spans'] if s['text'].strip()]
        n = sum(q[1] for q in sp); is_small = sum(q[1] for q in sp if q[0] > z0 - 0.8) < 0.2 * n or sum(q[1] for q in sp if q[2]) > 0.6 * n   # small capitals do not make a body line small (Jiang 2026 Table 4)
        r = fitz.Rect(ls[0]['bbox'])
        for l in ls[1:]: r |= fitz.Rect(l['bbox'])
        if any((r & h).get_area() > 0.5 * r.get_area() for h in heads): (small.append((r, True, 'edge')) if re.search(r'[A-Za-z]', ''.join(s['text'] for l in ls for s in l['spans'])) else body.append(r)); continue   # first or last row of the page: only when it touches the table (see _grow)
        (small.append((r, True)) if is_small else body.append(r))
    m = page.rotation_matrix if page.rotation else fitz.Matrix(1, 1); rot = page.rotation
    if rot: page.set_rotation(0)
    g = [fitz.Rect(i['bbox']) for i in page.get_image_info()] + [fitz.Rect(q) for q in page.cluster_drawings()]
    if rot: page.set_rotation(rot)
    g = [q * m for q in g if q.width >= 8 and q.height >= 8 and q.get_area() < 0.9 * page.rect.get_area()]; caps = [c['rect'] for c in caption_blocks(page)]
    small += [(q, False) for q in g if not any((q & c).get_area() > 0.6 * c.get_area() for c in caps) and not (q.height < 40 and any(q.intersects(h) for h in heads))]   # not an unseen outline around a caption (Wu 2026 Figure 15), not the coloured band of a header (Hasan 2024)
    return small, body


def _grow(box, side, small, stops, first, step, width, edge=5):
    """The box with the small items that follow it above (side -1) or below (1): at most `first` points away for the first one and `step` for the next; they must lie inside
    `width` (x0, x1). Ends at a stop (body text, a caption, another table or figure). Returns (Rect, items added)."""
    box = fitz.Rect(box); got = []; rest = [q for q in small if not box.contains(q[0])]; again = True
    while again:
        again = False
        for q in sorted(rest, key=lambda q: side * (q[0].y1 if side < 0 else q[0].y0)):
            r = q[0]; gap = box.y0 - r.y1 if side < 0 else r.y0 - box.y1
            if r.x0 < width[0] - 12 or r.x1 > width[1] + 12 or (r.y0 >= box.y0 - 1 if side < 0 else r.y1 <= box.y1 + 1): continue
            if gap > (edge if len(q) > 2 else step if got else first): continue   # a header or footer is further away than a table's own first or last row
            u = box | r
            if any((s & u).get_area() > 0.15 * s.get_area() and not (s & box).get_area() > 0.15 * s.get_area() for s in stops): continue
            box = u; got.append(q); rest.remove(q); again = True; break
    return box, got


def _rules(page):
    """Horizontal ruled lines of a page at least 60 points wide (lines and thin boxes; pieces on the same height are joined), top to bottom, as shown."""
    m = page.rotation_matrix if page.rotation else None; seg = []
    for d in page.get_drawings():
        for it in d['items']:
            q = fitz.Rect(min(it[1].x, it[2].x), min(it[1].y, it[2].y), max(it[1].x, it[2].x), max(it[1].y, it[2].y)) if it[0] == 'l' else fitz.Rect(it[1]) if it[0] == 're' else None
            if q is None: continue
            if m: q = q * m
            if q.height < 2 and q.width > 3: seg.append([q.x0, q.y0, q.x1, q.y1])
    out = []
    for q in sorted(seg, key=lambda q: (round(q[1]), q[0])):
        if out and abs(out[-1][1] - q[1]) < 1.5 and q[0] <= out[-1][2] + 6: out[-1][2] = max(out[-1][2], q[2])
        else: out.append(q)
    return [fitz.Rect(q) for q in out if q[2] - q[0] >= 60]


def _bold(page, r):
    """Whether the text in a rectangle is bold, apart from line numbers."""
    sp = [s for b in _shown_text(page) if fitz.Rect(b['bbox']).intersects(r) for l in b['lines'] if (fitz.Rect(l['bbox']) & r).get_area() > 0.5 * fitz.Rect(l['bbox']).get_area() for s in l['spans'] if re.search(r'[A-Za-z]', s['text'])]
    return bool(sp) and all(s['flags'] & 16 or 'bold' in s['font'].lower() for s in sp)


def _rows(page, box, side, first):
    """The run of text blocks right above (side -1) or below (1) a box, nearest first, while the gap is at most `first` points to the box and 22 points between
    rows. A body paragraph (2 or more stacked lines, at least 180 points wide and 18 points tall, under 10% digits) or another caption ends it: (Rect or None, digits, characters)."""
    bl = [b for b in _text_blocks(page) if b[0].x1 > box.x0 - 40 and b[0].x0 < box.x1 + 40 and not b[0].intersects(box)]
    bl = [b for b in bl if (b[0].y1 <= box.y0 + 1 if side < 0 else b[0].y0 >= box.y1 - 1)]
    bl.sort(key=lambda b: -b[0].y1 if side < 0 else b[0].y0); rect = None; digits = chars = 0; runs = []
    for w in sorted(page.get_text('words'), key=lambda w: w[5:8]):   # unbroken runs of words; one at least 300 points long is a line of body text, also when a line number stands before it (Cummins 2026 Tables 2 and 3)
        q = fitz.Rect(w[:4]) * page.rotation_matrix if page.rotation else fitz.Rect(w[:4])
        if runs and abs(runs[-1][0].y0 - q.y0) < 2 and -1 < q.x0 - runs[-1][0].x1 < 8: runs[-1][0] |= q; runs[-1][1] += w[4]
        else: runs.append([q, w[4]])
    prose = [q for q, t in runs if q.width >= 300 and sum(c.isdigit() for c in t) < 0.2 * len(t)]
    for r, t, n in bl:
        edge = (box.y0 if rect is None else rect.y0) if side < 0 else (box.y1 if rect is None else rect.y1)
        gap = edge - r.y1 if side < 0 else r.y0 - edge
        if gap > (first if rect is None else 22) or _CAPTION_START.match(t): break
        if any((q & r).get_area() > 0.5 * q.get_area() for q in prose): break
        if side > 0 and n == 1 and rect is not None and r.width >= 100 and _bold(page, r) and not any(q is not r and q.width > 20 and min(q.y1, r.y1) - max(q.y0, r.y0) > 0.5 * r.height for q, _, _ in bl): break   # a heading under the table (Cummins 2026 Table 3)
        if n >= 2 and r.width >= 180 and r.height >= 18 and sum(c.isdigit() for c in t) < 0.1 * len(t): break   # a paragraph of body text (two-column lines are short, so line length is no test)
        rect = fitz.Rect(r) if rect is None else rect | r; digits += sum(c.isdigit() for c in t); chars += len(t.replace(' ', ''))
    return rect, digits, chars


def _ruled_tables(page, cap, others, figures=()):
    """Tables drawn with horizontal rules only (the usual LaTeX style; find_tables finds nothing) next to a 'Table N' caption: {side: (gap, Rect)}, side -1 above
    and 1 below. From the rule nearest to the caption (at most 40 points away; sub-captions such as '(b) Evidence counts' count as caption) to the last rule with
    the same edges (or the same centre, at most 60 points on) before the next caption. Needs 2 rules at least 20 points apart. Rows that go on below the last rule are added (a table
    without a closing rule, Cheng 2026 Table S8). JP, 2026-12-16."""
    rules = [q for q in _rules(page) if not any(q.x0 >= f.x0 - 1 and q.x1 <= f.x1 + 1 and f.y0 < q.y0 < f.y1 for f in figures)]; found = {}; cap = fitz.Rect(cap)   # not the axis lines of a figure
    for r, t, n in reversed(_text_blocks(page)):
        if re.match(r'\([a-e]\)\s', t) and 0 <= cap.y0 - r.y1 <= 16 and r.x0 < cap.x1 and r.x1 > cap.x0: cap |= r
    for side in (-1, 1):
        rs = [q for q in rules if q.x0 < cap.x1 and q.x1 > cap.x0 and (q.y1 <= cap.y0 + 2 if side < 0 else q.y0 >= cap.y1 - 2)]
        rs.sort(key=lambda q: side * q.y0); box = None
        stop = [o for o in others if o.x0 < cap.x1 and o.x1 > cap.x0 and (o.y0 < cap.y0 if side < 0 else o.y0 > cap.y0)]
        lim = max((o.y1 for o in stop), default=page.rect.y0) if side < 0 else min((o.y0 for o in stop), default=page.rect.y1)
        for q in rs:
            if q.y0 < lim - 1 if side < 0 else q.y1 > lim + 1: break
            if box is None:
                gap = cap.y0 - q.y1 if side < 0 else q.y0 - cap.y1
                if gap > 40: break
                box = fitz.Rect(q); e = fitz.Rect(q); n = 1
            elif (abs(q.x0 - e.x0) <= 6 and abs(q.x1 - e.x1) <= 6) or (abs(q.x0 + q.x1 - e.x0 - e.x1) <= 24 and max(box.y0 - q.y1, q.y0 - box.y1) <= 60): n += 1; box = fitz.Rect(min(box.x0, q.x0), min(box.y0, q.y0), max(box.x1, q.x1), max(box.y1, q.y1))
        if box is None or box.height < 20: continue
        if side > 0 and n == 2:   # two rules only: they may both belong to the header row
            more, dg, _ = _rows(page, box, 1, 22)
            if dg >= 6 and more.y1 < lim: box |= more
        found[side] = (gap, box)
    return found


def _text_table(page, cap):
    """A table drawn without ruled lines (find_tables finds nothing): the run of text blocks right above or right below its 'Table N' caption (_rows). The side
    with more digits is the table; a run taller than 70% of the page is refused unless at least 10% of its characters are digits. Returns the Rect or None."""
    a, b = _rows(page, cap, -1, 36), _rows(page, cap, 1, 36)
    best, dg, ch = a if a[1] >= b[1] else b
    if best is None or dg < 6 or (best.height > 0.7 * page.rect.height and dg < 0.1 * ch): return None   # most of a page is not a table found this way: use the ordinary crop
    return best


def _graphics(page, caps=()):
    """With `caps` (caption rectangles) two graphics are not joined across a caption, and a found 'table' or drawing with a caption in its middle is dropped or cut
    there: it holds two figures (Tyser 2024 Figures 1 and 2, PDF page 3; JP, 2026-12-16).
    Rectangles of tables (find_tables), raster images and clusters of vector drawings on a page, overlapping or touching ones merged. Tiny marks
    (rules under a heading, bullets, logos under 40 x 25 points) are dropped."""
    rs = []
    rot = page.rotation; m = page.rotation_matrix
    if rot: page.set_rotation(0)
    try: rs += [('table', fitz.Rect(t.bbox)) for t in page.find_tables().tables]
    except Exception: pass
    try: rs += [('image', fitz.Rect(i['bbox'])) for i in page.get_image_info()]
    except Exception: pass
    try: rs += [('drawing', fitz.Rect(r)) for r in page.cluster_drawings()]
    except Exception: pass
    if rot: page.set_rotation(rot); rs = [(k, r * m) for k, r in rs]   # positions as shown, like the captions and the crop
    pr = page.rect; rs = [(k, r & pr) for k, r in rs if not r.is_empty]
    inside = lambda c, r: (c & r).get_area() > 0.6 * c.get_area() and c.y0 > r.y0 + 20 and c.y1 < r.y1 - 20
    if any(k != 'image' and any(inside(c, r) for c in caps) for k, r in rs):
        parts = [fitz.Rect(d['rect']) for d in page.get_drawings()] if any(k == 'drawing' and any(inside(c, r) for c in caps) for k, r in rs) else []
        if rot: parts = [q * m for q in parts]
        new = []
        for k, r in rs:
            cut = [c for c in caps if inside(c, r)]
            if not cut or k == 'image': new.append((k, r)); continue
            if k == 'drawing':   # the drawing's own pieces, grouped by being above or below each caption; a piece that reaches into a caption is an unseen (clipped) outline
                grp = {}
                for q in parts:
                    q = q & r
                    if (q.width < 1 and q.height < 1) or any(q.x0 < c.x1 and q.x1 > c.x0 and min(q.y1, c.y1) - max(q.y0, c.y0) > 3 for c in cut): continue
                    key = tuple(0 if q.x1 <= c.x0 or q.x0 >= c.x1 else 1 if (q.y0 + q.y1) < (c.y0 + c.y1) else 2 for c in cut)
                    grp[key] = grp[key] | q if key in grp else fitz.Rect(q)
                if not any(q.width >= 40 and q.height >= 25 for q in grp.values()):   # nothing but the outline: its larger side of the caption (Wu 2026 Figure 15)
                    c = cut[0]; grp = {0: fitz.Rect(r.x0, r.y0, r.x1, c.y0) if c.y0 - r.y0 >= r.y1 - c.y1 else fitz.Rect(r.x0, c.y1, r.x1, r.y1)}
                new += [('drawing', q) for q in grp.values()]
        rs = new
    rs = [(k, r) for k, r in rs if r.width >= 40 and r.height >= 25 and r.width * r.height < 0.97 * pr.width * pr.height]   # a full-page background box is not a figure
    merged = True
    while merged:
        merged = False
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                a, b = rs[i][1], rs[j][1]
                if fitz.Rect(a.x0 - 6, a.y0 - 6, a.x1 + 6, a.y1 + 6).intersects(b) and not any(inside(c, a | b) and not inside(c, a) and not inside(c, b) for c in caps):
                    k = 'table' if 'table' in (rs[i][0], rs[j][0]) else rs[i][0]; rs[i] = (k, a | b); rs.pop(j); merged = True; break
            if merged: break
    out = []
    for k, r in rs:   # two captions side by side that both reach into one graphic: two figures, cut halfway between the captions
        cs = sorted((c for c in caps if c.intersects(r)), key=lambda c: c.x0)
        if k != 'image' and len(cs) == 2 and cs[0].x1 < cs[1].x0:
            x = (cs[0].x1 + cs[1].x0) / 2; out += [(k, fitz.Rect(r.x0, r.y0, x, r.y1)), (k, fitz.Rect(x, r.y0, r.x1, r.y1))]
        else: out.append((k, r))
    return out


def _with_notes(page, rect):
    """A table's rectangle with the note blocks right under it."""
    for b in _shown_text(page):   # notes under a table: 'Note', 'Abbreviations', a footnote symbol or a small letter marker
        r = fitz.Rect(b['bbox']); t = ' '.join(s['text'] for l in b['lines'] for s in l['spans']).strip()
        if 0 <= r.y0 - rect.y1 <= 12 and r.x0 < rect.x1 and r.x1 > rect.x0 and re.match(r'(Notes?|Abbreviations?|Source)\b|[*†‡§¶]|[a-e]\s', t): rect |= r
    return rect


CORRECTIONS = Path(__file__).resolve().parent.parent / 'provenance' / 'crop-corrections.json'
_CORR = {'at': None, 'pages': {}}


def page_key(page):
    """A name for a page that follows its content, not its file or page number, so it is the same when a paper is joined with its supplements."""
    import hashlib
    t = norm(page.get_text()); b = t.encode() if len(t) > 80 else page.get_pixmap(dpi=40).samples
    return hashlib.sha1(b + str([round(x) for x in page.rect]).encode()).hexdigest()[:20]


def corrections():
    """JP's marks from the checking page (tables_and_figures.py serve): {page_key: {'Table 2#1': {'status', 'label', 'rect', ...}}}."""
    at = CORRECTIONS.stat().st_mtime_ns if CORRECTIONS.exists() else None
    if at != _CORR['at']: _CORR.update(at=at, pages=json.loads(CORRECTIONS.read_text(encoding='utf-8'))['pages'] if at else {})
    return _CORR['pages']


def visual_blocks(page):
    """Whole tables and figures of a page, each with its caption (see found_blocks), with JP's marks applied: a box JP approved or drew is used as it is, and a
    box JP rejected is left out (JP, 2026-12-16). Every block has an 'id': its label and its order among blocks with that label on the page, 'Table 2#1'."""
    out = found_blocks(page); n = {}
    for b in out: n[b['label']] = n.get(b['label'], 0) + 1; b['id'] = f"{b['label']}#{n[b['label']]}"
    all_ = corrections(); marks = all_.get(page_key(page), {}) if all_ else {}
    for id_, m in marks.items():
        at = next((i for i, b in enumerate(out) if b['id'] == id_), len(out))   # the order on the page is kept, so block_for_label still returns the first
        out[at:at + 1] = [{'rect': fitz.Rect(m['rect']), 'label': m['label'], 'what': 'table' if m['label'].startswith('Table') else 'image', 'id': id_}] if m['status'] in ('correct', 'redrawn') else []
    return out


def found_blocks(page):
    """Whole tables and figures of a page, each with its caption: [{'rect', 'label' ('Table 2', 'Figure 4' or ''), 'what' ('table', 'image', 'drawing')}].
    A graphic (see _graphics) takes the caption block that starts with Table/Figure/Fig. N and lies within 40 points above or below it (60 for a table caption above its table), overlapping it sideways
    (nearest first); a caption is used once. Text blocks that lie mostly inside the graphic (axis labels, legends) are inside the rectangle already; footnote
    blocks right under a table that start with a note marker are added. The rectangle gets a 4-point margin."""
    caps = caption_blocks(page); used = set(); out = []
    found = [(k, g) for k, g in _graphics(page, [c['rect'] for c in caps]) if not any((g & c['rect']).get_area() > 0.8 * g.get_area() for c in caps)]   # not coloured words inside a caption (Wahle 2022 Table 2)
    for what, g in sorted(found, key=lambda k: k[1].y0):   # top to bottom, so that a figure between two captions does not take the upper one's
        best = None
        for i, c in enumerate(caps):
            if i in used: continue
            r = c['rect']
            if r.x1 <= g.x0 or r.x0 >= g.x1: continue
            gap = r.y0 - g.y1 if r.y0 >= g.y1 - 2 else (g.y0 - r.y1 if r.y1 <= g.y0 + 2 else (0 if r.intersects(g) else 99))
            if what == 'table' and c['label'][0] == 'T' and r.y0 >= g.y1 - 2 and any(k == 'table' and q is not g and -2 <= q.y0 - r.y1 < gap - 8 and q.x0 < r.x1 and q.x1 > r.x0 for k, q in found): continue   # the caption stands on top of the next table, which is closer (Jiang 2024 Tables S2 to S4)
            far = 60 if what == 'table' and c['label'][0] == 'T' and r.y1 <= g.y0 else 40   # a line that describes the table may stand between its caption and the table (Okeke 2026 Tables A1 and A2)
            if gap <= far and (best is None or gap < best[0]): best = (gap, i)
        rect = fitz.Rect(g); label = ''
        if best: used.add(best[1]); rect |= caps[best[1]]['rect']; label = caps[best[1]]['label']
        rect = _with_notes(page, rect)
        out.append({'rect': fitz.Rect(rect.x0 - 4, rect.y0 - 4, rect.x1 + 4, rect.y1 + 4) & page.rect, 'label': label, 'what': what})
    for i, c in enumerate(caps):   # a figure further from its caption (a double-spaced caption or sub-captions between, up to 110 points), with all its parts on that side (Cheng 2026 Figure S6, Wadden 2022 Figure 5; JP, 2026-12-16)
        if i in used or not c['label'].startswith('Figure'): continue
        free = [b for b in out if not b['label'] and b['what'] != 'table' and b['rect'].width >= 90 and b['rect'].height >= 40 and b['rect'].x0 < c['rect'].x1 and b['rect'].x1 > c['rect'].x0]; best = None
        for side in (-1, 1):
            box = fitz.Rect(c['rect']); got = []
            for b in sorted(free, key=lambda b: side * b['rect'].y0):
                gap = box.y0 - b['rect'].y1 if side < 0 else b['rect'].y0 - box.y1
                if gap < -8 or gap > (45 if got else 110): continue
                u = box | b['rect']
                if any(o is not c and (o['rect'] & u).get_area() > 0.5 * o['rect'].get_area() for o in caps): break
                box = u; got.append(b)
            if got and (best is None or got[0]['rect'].get_area() > best[1][0]['rect'].get_area()): best = (box, got)
        if best:
            used.add(i); out = [b for b in out if not any(b is g for g in best[1])]
            out.append({'rect': fitz.Rect(best[0].x0 - 4, best[0].y0 - 4, best[0].x1 + 4, best[0].y1 + 4) & page.rect, 'label': c['label'], 'what': best[1][0]['what']})
    left = [i for i, c in enumerate(caps) if i not in used and c['label'].startswith('Table')]   # tables find_tables does not see: between horizontal rules, else the text rows next to the caption
    cand = {i: _ruled_tables(page, caps[i]['rect'], [x['rect'] for x in caps if x is not caps[i]], [b['rect'] for b in out if b['label'].startswith('Figure')]) for i in left}; pick = {}
    taken = [b['rect'] for b in out if b['label']]; side = 0
    for i in sorted(left, key=lambda i: len(cand[i])):   # captions with a table on one side only come first; they show on which side this page puts its captions (Zhang 2026 Tables 15 and 16)
        c = {k: v for k, v in cand[i].items() if not any((v[1] & t).get_area() > 0.3 * v[1].get_area() for t in taken)}
        if not c: continue
        if len(c) == 2:
            if side: k = -1 if side < 0 else 1
            elif abs(c[-1][0] - c[1][0]) >= 8: k = min(c, key=lambda k: c[k][0])
            else: k = max(c, key=lambda k: sum(x.isdigit() for w in _text_blocks(page) if (w[0] & c[k][1]).get_area() > 0.5 * w[0].get_area() for x in w[1]))
        else: k = next(iter(c)); side += k
        pick[i] = c[k][1]; taken.append(c[k][1])
    for i in left:
        c = caps[i]; t = pick.get(i) or _text_table(page, c['rect'])
        if t: rect = _with_notes(page, t | c['rect']); out.append({'rect': fitz.Rect(rect.x0 - 4, rect.y0 - 4, rect.x1 + 4, rect.y1 + 4) & page.rect, 'label': c['label'], 'what': 'table'})
    small, body = _small_items(page); mg = lambda r: fitz.Rect(r.x0 - 4, r.y0 - 4, r.x1 + 4, r.y1 + 4) & page.rect   # the rules below come from the boxes JP drew on the checking page (2026-12-16)
    for b in [b for b in out if b['label'].startswith('Table')]:   # one table found in pieces, such as its shaded bands: joined when the edges are the same (Pitre 2023 Table 2)
        for q in sorted((q for q in out if not q['label'] and q['what'] == 'table'), key=lambda q: q['rect'].y0):
            a, r = b['rect'], q['rect']; u = a | r
            c = next((x['rect'] for x in caps if x['label'] == b['label'] and x['rect'].intersects(a)), None)
            if c is not None and c.y0 - a.y0 > a.y1 - c.y1: break   # the caption stands under this table: the next one is another table (Jiang 2024 Table S3)
            if abs(a.x0 - r.x0) <= 6 and abs(a.x1 - r.x1) <= 6 and -8 <= r.y0 - a.y1 <= 60 and not any((x['rect'] & u).get_area() > 0.1 * x['rect'].get_area() for x in caps if x['label'] != b['label']): b['rect'] = u; out = [x for x in out if x is not q]
    for i, c in enumerate(caps):   # a caption with nothing found: the small type or small pictures next to it, such as a code listing or a figure made of icons (Tu 2026 Table 11, Idahl 2025 Figure 8, Abdalla 2023 Figure 3)
        if any(b['label'] == c['label'] and (b['rect'] & c['rect']).get_area() > 0.5 * c['rect'].get_area() for b in out): continue
        stops = body + [x['rect'] for x in caps if x is not c] + [b['rect'] for b in out if b['label']]; stops = [x for x in stops if not (x & c['rect']).get_area() > 0.3 * x.get_area()]; best = None
        free = [q for q in small if not any((q[0] & x['rect']).get_area() > 0.5 * q[0].get_area() for x in caps)]
        for side in (-1, 1):
            u, got = _grow(c['rect'], side, free, stops, 24, 20, (c['rect'].x0 - 20, c['rect'].x1 + 20))
            if got and u.height - c['rect'].height >= 40 and (best is None or u.get_area() > best.get_area()): best = u
        if best: out.append({'rect': mg(best), 'label': c['label'], 'what': 'table' if c['label'].startswith('Table') else 'drawing'})
    for f in [b for b in out if b['label'].startswith('Figure')]:   # a figure box that runs into another caption took body text with it: cut at the last body text before its own caption (Abdalla 2023 Figure 6)
        c = next((x['rect'] for x in caps if x['label'] == f['label'] and x['rect'].intersects(f['rect'])), None)
        if c is None or not any(x['rect'] is not c and (x['rect'] & f['rect']).get_area() > 0.2 * x['rect'].get_area() for x in caps): continue
        mid = [q for q in body if q.width > 0.5 * f['rect'].width and q.height > 18 and (q & f['rect']).get_area() > 0.5 * q.get_area() and not q.intersects(c)]
        if mid and c.y0 - f['rect'].y0 > f['rect'].y1 - c.y1: f['rect'].y0 = max(q.y1 for q in mid if q.y1 <= c.y0 + 2) if any(q.y1 <= c.y0 + 2 for q in mid) else f['rect'].y0
        elif mid and any(q.y0 >= c.y1 - 2 for q in mid): f['rect'].y1 = min(q.y0 for q in mid if q.y0 >= c.y1 - 2)
    for f in [b for b in out if b['label'].startswith('Figure')]:   # the other panels of a figure: unlabelled pictures above or beside it with no other caption between (Wadden 2022 Figure 6, Goldberg 2024 Figure 4; JP, 2026-12-16)
        c = next(x['rect'] for x in caps if x['label'] == f['label'] and x['rect'].intersects(f['rect'])); up = c.y0 - f['rect'].y0 > f['rect'].y1 - c.y1; again = True
        while again:
            again = False
            for b in out:
                a, q = f['rect'], b['rect']; u = a | q
                if b['label'] or (b['what'] == 'table' and f['what'] != 'table') or q.width < 60 or q.height < 30 or (q.y1 > c.y0 + 8 if up else q.y0 < c.y1 - 8): continue
                ox = min(a.x1, q.x1) - max(a.x0, q.x0); oy = min(a.y1, q.y1) - max(a.y0, q.y0)
                if not ((ox > 0.5 * min(a.width, q.width) and oy > -45) or (oy > 0.5 * q.height and ox > -30)): continue
                if any(x['rect'] is not c and not (x['rect'] & u).is_empty for x in caps) or any(x is not f and x['label'] and (x['rect'] & u).get_area() > 0.1 * x['rect'].get_area() for x in out): continue
                f['rect'] = u; out = [x for x in out if x is not b]; again = True; break
    for b in sorted((b for b in out if b['label']), key=lambda b: b['label'][0] != 'T'):   # tables first, so that a figure under a table does not take its last rows (Bougie 2024 Figure 3). Rows and notes in small type right next to it (notes: Cheng 2026 Table 1, Forero 2025 Table 1, Spiero 2026 Table 2; upper rows: Jiang 2026 Table 1)
        c = next((x['rect'] for x in caps if x['label'] == b['label'] and x['rect'].intersects(b['rect'])), None)
        if c is None: continue
        a = b['rect']; stops = body + [x['rect'] for x in caps if x['rect'] is not c] + [x['rect'] for x in out if x is not b and x['label']]; n = 0
        for side in (1, -1):
            if side < 0 and c.y0 - a.y0 < a.y1 - c.y1: continue   # nothing above a caption that stands on top
            far = lambda r, z: max(r.y0 - z.y1, z.y0 - r.y1, 0)
            mine = [q for q in small if not any(x is not b and x['label'] and q[0].x0 < x['rect'].x1 and q[0].x1 > x['rect'].x0 and far(q[0], x['rect']) < far(q[0], a) for x in out)]   # a row nearer to another table is that table's row (Zhang 2026 Figure 7)
            u, got = _grow(a, side, mine, stops, 18 if side > 0 and b['label'][0] == 'F' else 12, 12 if side > 0 and b['label'][0] == 'T' else 16, (a.x0, a.x1), 7 if b['label'][0] == 'T' else 5); a = u; n += len(got)
        if b['label'][0] == 'T' and c.y0 - a.y0 < a.y1 - c.y1:   # notes in body type as wide as the table, on a page with narrower columns (Spiero 2026 Table 3)
            for q in body:
                if 0 <= q.y0 - a.y1 + 4 <= 14 and abs(q.x0 - a.x0) <= 12 and q.width > 0.85 * a.width and sorted(x.width for x in body)[len(body) // 2] < 0.7 * a.width: a |= q; n += 1; break
        if n: b['rect'] = mg(a)
    out = [b for b in out if b['label'] or not any(o['label'] and (o['rect'] & b['rect']).get_area() > 0.8 * b['rect'].get_area() for o in out)]   # the shaded rows of a table are not a block of their own: a quote in them gets the whole table (Spiero 2026 Table 2)
    return out


sys.setrecursionlimit(max(sys.getrecursionlimit(), 20000))   # continued_table calls itself once per page of a long supplement


def continued_table(doc, i, blocks, _from=0):
    """See _continued_table. Each page is worked out once per `blocks` function (a long supplement without captions is followed page by page)."""
    memo = blocks.__dict__.setdefault('memo', {}); k = (i, _from)
    if k not in memo: memo[k] = _continued_table(doc, i, blocks, _from)
    return memo[k]


def _continued_table(doc, i, blocks, _from=0):
    """The part on page i (0-based) of a table whose caption is on the page before or after: {'label', 'rect', 'of' (PDF page of the caption)} or None. It is a table without a
    caption, with the same left and right edges (within 8 points), first on its page when the table began before, last when the table ends on the next page with its caption below.
    blocks(i) gives visual_blocks of page i (JP, 2026-12-16: 'some pages included parts of a table that ran into other pages')."""
    page = doc[i]; free = [b['rect'] for b in blocks(i) if not b['label'] and b['what'] == 'table']; caps = [c['rect'] for c in caption_blocks(page)]
    same = lambda a, b: abs(a.x0 - b.x0) <= 12 and abs(a.x1 - b.x1) <= 12

    def text_of(k):
        hs = _running_heads(doc[k]); return [r for r, _, _ in _text_blocks(doc[k]) if not any(r.intersects(h) for h in hs) and 45 < r.y0 and r.y1 < doc[k].rect.y1 - 30]
    text = text_of(i)
    if not text: return None
    for side in (-1, 1):
        j = i + side
        if not 0 <= j < len(doc) or (_from and side != _from): continue
        tj = text_of(j); ends = lambda r: not any(q.y0 > r.y1 - 2 if side < 0 else q.y1 < r.y0 + 2 for q in tj)   # the table on the other page reaches the page break
        prev = [(b['label'], b['rect'], j + 1) for b in blocks(j) if b['label'].startswith('Table') and ends(b['rect']) and any(x['label'] == b['label'] and x['rect'].intersects(b['rect']) and (x['rect'].y0 - b['rect'].y0 > b['rect'].y1 - x['rect'].y1) == (side > 0) for x in caption_blocks(doc[j]))]
        if not prev and len([x for x in text if x.y0 < 200]) and not caption_blocks(doc[j]):
            k = continued_table(doc, j, blocks, side) if 0 <= j + side < len(doc) else None
            if k and ends(k['rect']): prev = [(k['label'], k['rect'], k['of'])]
        for label, a, of in prev:
            t = next((r for r in free if same(a, r)), None) if side > 0 else next((r for r in sorted(free, key=lambda r: r.y0) if same(a, r)), None)
            if t is None and side < 0:   # no grid: the ruled lines with the edges of the table's own lines, or a first row of at least 3 cells, and the rows that follow; no caption before it
                own = [q for q in _rules(doc[j]) if a.contains(q)]; w = max(own, key=lambda q: q.width) if own else a; top = min(x.y0 for x in text); lim = min((c.y0 for c in caps), default=page.rect.y1)
                qs = [q for q in _rules(page) if abs(q.x0 - w.x0) <= 8 and abs(q.x1 - w.x1) <= 8 and top - 12 < q.y0 < lim and not (q.y0 > top + 12 and any(x.y1 < q.y0 and x.height > 30 and sum(c.isdigit() for c in tx) < 0.03 * len(tx) for x, tx, _ in _text_blocks(page) if x.y0 >= top - 1))]
                row = min(((x, n) for x, _, n in _text_blocks(page) if x.y0 >= top - 1), key=lambda z: z[0].y0, default=None)
                if qs and qs[-1].y1 - top >= 15: t = fitz.Rect(w.x0, min(top, qs[0].y0), w.x1, qs[-1].y1)
                elif row and row[1] >= 3 and row[0].height < 20 and row[0].x0 > w.x0 - 8 and row[0].x1 < w.x1 + 8 and row[0].width > 0.5 * w.width: t = fitz.Rect(w.x0, row[0].y0, w.x1, row[0].y1)
                if t is not None:
                    more = _rows(page, t, 1, 22); t |= more[0] if more[1] >= 6 and more[0].y1 < lim else t; t = fitz.Rect(t.x0 - 4, t.y0 - 4, t.x1 + 4, t.y1 + 4)
            if t is not None and any(re.match(r'(Box|Algorithm|Listing|Prompt)\s*\d', tx) for x, tx, _ in _text_blocks(page) if x.intersects(t)): t = None   # a box with its own title (Woelfle 2024 Box 1)
            if t is None or any(q.y1 < t.y0 + 2 if side < 0 else q.y0 > t.y1 - 2 for q in text): continue
            if side < 0:   # with its notes
                small, body = _small_items(page); t, _ = _grow(t, 1, small, body + caps, 12, 12, (t.x0, t.x1))
            return {'label': label, 'rect': t & page.rect, 'of': of}
    return None


def _painted(page):
    """Everything drawn on a page except its running heads and a background that fills the page, with a 4-point margin."""
    hs = _running_heads(page); u = fitz.Rect()
    for _, r in page.get_bboxlog():
        r = fitz.Rect(r) & page.rect
        if not r.is_empty and r.get_area() <= 0.98 * page.rect.get_area() and not any(r.intersects(h) for h in hs): u |= r
    return fitz.Rect(u.x0 - 4, u.y0 - 4, u.x1 + 4, u.y1 + 4) & page.rect


def legend_figures(doc, blocks):
    """Figures printed on pages of their own, without captions, after a page that lists only their captions (a 'Figures' or 'Figure legends' page; Chen 2025, Ying 2026;
    JP, 2026-12-17): {page index: {'label', 'rect', 'of' (PDF page of the legends)}}. The figure pages are the first later pages with a graphic and no caption that have
    a page size of their own or under 40 words (so not a page of text or the rest of a table), labelled in the order of the legends. The order can be wrong: Ying 2026
    prints Figure 2 before Figure 1, and the words on the pages do not tell them apart, so these pictures go on the first list. blocks(i) gives visual_blocks of page i."""
    out = {}
    for L, page in enumerate(doc):
        caps = [c for c in caption_blocks(page) if c['label'].startswith('Figure')]
        if len(caps) < 2 or any(b['label'].startswith('Figure') for b in blocks(L)): continue
        pages = [k for k in range(L + 1, min(len(doc), L + 3 * len(caps) + 6)) if k not in out and not caption_blocks(doc[k]) and (doc[k].rect != page.rect or len(doc[k].get_text().split()) < 40) and any(not b['label'] and b['what'] in ('image', 'drawing', 'table') for b in blocks(k))]
        for c, k in zip(caps, pages): out[k] = {'label': c['label'], 'rect': _painted(doc[k]), 'of': L + 1}
    return out


def caption_after_table(doc, i, blocks):
    """A table that fills page i without a caption, when the next page starts with that table's caption and has no table under it (Koechli 2026 Table 2; JP, 2026-12-17):
    {'label', 'rect', 'of'} or None. blocks(i) gives visual_blocks of page i."""
    page = doc[i]
    if i + 1 >= len(doc) or caption_blocks(page): return None
    t = max((b['rect'] for b in blocks(i) if not b['label'] and b['what'] == 'table'), key=lambda r: r.height, default=None)
    if t is None or t.height < 0.5 * page.rect.height: return None
    nxt = doc[i + 1]; hs = _running_heads(nxt); text = [r for r, _, _ in _text_blocks(nxt) if not any(r.intersects(h) for h in hs)]
    c = next((c for c in caption_blocks(nxt) if c['label'].startswith('Table')), None)
    if c is None or any(r.y1 < c['rect'].y0 - 2 and r.y0 > 40 for r in text) or any(b['label'] == c['label'] for b in blocks(i + 1)): return None
    return {'label': c['label'], 'rect': t, 'of': i + 2}


def block_for_rects(page, rects):
    """The table or figure (with caption) that holds a quote: the visual block that contains at least half of the quote's word boxes (the quote is in the
    table or figure, or is its caption). None when the quote is ordinary body text."""
    if not rects: return None
    if page.rotation: rects = [fitz.Rect(r) * page.rotation_matrix for r in rects]
    best = None
    for blk in visual_blocks(page):
        n = sum(1 for r in rects if blk['rect'].contains(fitz.Rect(r)) or (blk['rect'] & fitz.Rect(r)).get_area() >= 0.5 * fitz.Rect(r).get_area())
        if n * 2 >= len(rects) and (best is None or blk['rect'].get_area() < best['rect'].get_area()): best = blk
    return best


def block_for_label(page, label):
    """The table or figure on a page whose caption label matches 'Table 2', 'Figure 4B', 'Fig. 3(a)' and the like (the panel letter is ignored: the whole
    figure is returned). None when there is no such caption next to a table or graphic on the page."""
    m = _CAPTION.match(label or '')
    if not m: return None
    want = _label(m.group(1), m.group(2))
    return next((b for b in visual_blocks(page) if b['label'] == want), None)


def block_dpi(rect, target_px: int = 2400, lo: int = 150, hi: int = 300):
    """DPI for a whole-block crop (JP, 2026-12-11): the longer side comes out near `target_px` pixels, between `lo` and `hi` DPI. A tall table gets more pixels
    than a quote crop so its rows stay readable; a small figure is not blown up past 300 DPI. Files stay about 0.3 to 1.5 MB."""
    return int(max(lo, min(hi, target_px * 72 / max(rect.width, rect.height, 1))))


def crop_block(doc, pdf_page: int, blk: dict, out: str, rects=(), kind: str = 'EVD') -> dict:
    """Render one whole table or figure (a visual_blocks entry) of `pdf_page` to `out`, with the word boxes in `rects` highlighted. Draws on the page, so pass a
    freshly opened document (JP, 2026-12-11)."""
    page = doc[pdf_page - 1]
    if rects: _highlight(page, [fitz.Rect(r) for r in rects], kind)
    d = block_dpi(blk['rect']); page.get_pixmap(dpi=d, clip=blk['rect']).save(out)
    return {'ok': True, 'pdf_page': pdf_page, 'out': out, 'block': blk['label'] or blk['what'], 'dpi': d}


def merge_regions(pdf, regions, out, dpi: int = 200, pad: float = 6, gap_px: int = 10, kind: str = 'EVD', max_height_px: int = 0) -> dict:
    """One screenshot from pieces on several pages (a table, figure or quote that runs over a page break) (JP, 2026-11-25).
    regions = [(pdf_page, [(x0, y0, x1, y1), ...]), ...] in reading order (the rectangles are the word boxes of the highlighted text, e.g. spans' 'bbox').
    Each piece is the full page width and the band from the first to the last rectangle on that page plus `pad` points, with the text lines highlighted
    in the node type's pastel; the pieces are stacked top to bottom with `gap_px` pixels of white between them, so the join looks like one continuous page.
    A fresh copy of the PDF is opened, so the caller's document is not marked."""
    from PIL import Image
    d = fitz.open(pdf if isinstance(pdf, (str, Path)) else pdf.name); pieces = []
    for pg, rects in regions:
        page = d[pg - 1]; rs = [fitz.Rect(*r) for r in rects]
        if not rs: return {'ok': False, 'reason': f'no rectangles for page {pg}'}
        lines = {}
        for r in rs: lines.setdefault(round(r.y0 / 3), fitz.Rect(r)).include_rect(r)
        for r in lines.values(): page.draw_rect(fitz.Rect(r.x0 - 1, r.y0 - 0.5, r.x1 + 1, r.y1 + 0.5), color=None, fill=HIGHLIGHT.get(kind, HIGHLIGHT['EVD']), fill_opacity=0.35, overlay=True)   # drawn over the page, see-through: a band behind the text vanished under shaded table rows (Bougie Table 5), which made the wrong row look highlighted
        box = fitz.Rect(rs[0]);
        for r in rs[1:]: box |= r
        allw = [fitz.Rect(w[:4]) for w in page.get_text('words')]   # snap the band to the gap between text lines, so no sliver of the neighbouring line shows at the join
        below = [w.y0 for w in allw if w.y0 > box.y1 - 0.5 and not any(abs(w.y0 - r.y0) < 1 and w.x0 >= r.x0 - 1 and w.x1 <= r.x1 + 1 for r in rs)]; above = [w.y1 for w in allw if w.y1 < box.y0 + 0.5 and not any(abs(w.y0 - r.y0) < 1 and w.x0 >= r.x0 - 1 and w.x1 <= r.x1 + 1 for r in rs)]
        y_bot = min([box.y1 + pad] + [y - 0.5 for y in below if y >= box.y1 - 0.5]); y_top = max([box.y0 - pad] + [y + 0.5 for y in above if y <= box.y0 + 0.5])
        clip = fitz.Rect(page.rect.x0, max(page.rect.y0, min(y_top, box.y0)), page.rect.x1, min(page.rect.y1, max(y_bot, box.y1)))
        pm = page.get_pixmap(dpi=dpi, clip=clip); pieces.append(Image.frombytes('RGB', (pm.width, pm.height), pm.samples))
    d.close()
    W = max(i.width for i in pieces); H = sum(i.height for i in pieces) + gap_px * (len(pieces) - 1); img = Image.new('RGB', (W, H), 'white'); y = 0
    for i in pieces: img.paste(i, (0, y)); y += i.height + gap_px
    if max_height_px and H > max_height_px: img = img.resize((round(W * max_height_px / H), max_height_px))
    img.save(out); return {'ok': True, 'pages': [pg for pg, _ in regions], 'out': str(out), 'size_px': img.size}


def links(doc) -> list:
    out = []
    for i, page in enumerate(doc):
        for l in page.get_links():
            if l.get('uri'): out.append({'pdf_page': i + 1, 'uri': l['uri']})
    return out


def resolve_pdf(citekey: str):
    """Top-level PDF in the vault's pdf folder for a citekey like @akyonEvaluatingCapabilitiesGenerative2024."""
    ck = citekey.lstrip('@'); m = re.match(r'([a-z\-]+)', ck)
    if not m: return None
    author = m.group(1).replace('-', '').lower(); ym = re.search(r'(20\d\d)', ck); year = ym.group(1) if ym else '@@'
    words = {w.lower() for w in re.findall(r'[A-Z][a-z]+', ck)}
    best, score = None, -1
    for p in all_pdfs(PDF_DIR):
        name = p.stem; first = re.sub(r'[^a-z]', '', re.split(r' et al| and |_| - ', name)[0].lower())
        if not (first.startswith(author) or author.startswith(first)): continue
        sc = (3 if year in name else 0) + 0.2 * sum(w in name.lower() for w in words)
        if sc > score: best, score = p, sc
    return best


if __name__ == '__main__':
    if len(sys.argv) < 3: print(__doc__); sys.exit(1)
    cmd, pdf = sys.argv[1], sys.argv[2]
    doc = fitz.open(pdf)
    if cmd == 'map':
        for r in page_map(doc): print(r['pdf'], r['printed'], r['source'])
    elif cmd == 'find':
        pm = {r['pdf']: r['printed'] for r in page_map(doc)}; h = find_quote(doc, sys.argv[3])
        print('found' if h['found'] else 'NOT FOUND', [(p, pm.get(p)) for p in h['pages']])
    elif cmd == 'crop':
        print(crop_quote(doc, sys.argv[3], sys.argv[4], int(sys.argv[sys.argv.index('--dpi') + 1]) if '--dpi' in sys.argv else 250,
                         kind=sys.argv[sys.argv.index('--kind') + 1] if '--kind' in sys.argv else 'EVD'))
    elif cmd == 'links':
        for l in links(doc): print(l['pdf_page'], l['uri'])

# ---------------------------------------------------------------- table cells and symbol repair (JP, 2026-11-26)
_NUMCH = r'[\d\s.,%\u00b1+\-\u2212\u2013()\[\]/:=<>\u2265\u2264\u00d7]'
_NUMLIKE = re.compile(r'^' + _NUMCH + r'*(?:\bto\b' + _NUMCH + r'*)*$')   # an otherwise numeric cell: digits, signs, brackets, percent, 'to'
_SUPCH = '\u00b9\u00b2\u00b3\u2070\u2074\u2075\u2076\u2077\u2078\u2079\u207a\u207b'
_SUPMAP = str.maketrans(_SUPCH, '1230456789+-')


def repair_cell_text_notes(text):
    """Repair symbol problems that some publisher fonts leave in the text layer (table-parser test, 124 table pages; table-parsers/RESULTS.md). Returns (repaired text, notes); notes may hold
    'footnotes' (footnote letters removed), 'superscripts' (superscript footnote markers removed) and 'unreadable' (True when unreadable script was marked). Rules:
    1 en dash stored as the letter e between digits (0.37e0.44, 62%e66%) -> en dash; a whole-cell scientific number (1e-5) is left alone.
    2 control character U+0004 for the minus sign -> U+2212; U+0003 for the times sign -> x; thorn (U+00FE) for plus -> +; quarter sign (U+00BC) for equals -> =; private-use digits
      U+F130..U+F139 -> 0..9; soft hyphen removed; ff, fi, fl, ffi, ffl ligature code points expanded.
    3 a lone 5 standing for equals in 'A x B 5 C' when A times B equals C -> =.
    4 Khmer-script characters (OCR noise) -> '[unreadable]'; nothing is guessed.
    5 a vertical bar standing for a tilde before a number ('(|24k)') -> '~'; a bar before letters is left alone.
    6 power of ten with a superscript exponent ('x10' plus a superscript 2) -> 'x10^2'; a flattened negative power ('10' U+2212 '3', a token with no letters in the cell) -> '10^' U+2212 '3'.
    7 footnote markers glued to numbers: a letter a to d or a Unicode superscript digit or sign after a number, only when the whole cell is otherwise numeric and the number is a bracket,
      percent, interval or fraction (a to d) or a decimal (a to c). The marker is removed and returned in notes. Units and words are never touched ('3d', '2b', 'ChatGPT4o', 'cm2' stay)."""
    t = text; notes = {}
    if not re.match(r'^\s*[-+]?\d+(\.\d+)?e[-+]?\d+\s*$', t): t = re.sub(r'(?<=[\d%)\]])e(?=[\d.])', '\u2013', t)
    for ch, rep in (('\x04', '\u2212'), ('\x03', ' \u00d7 '), ('\u00fe', '+'), ('\u00bc', '='), ('\u00ad', '')): t = t.replace(ch, rep)
    t = re.sub('[\uf130-\uf139]', lambda m: str(ord(m.group()) - 0xf130), t)
    for lig, rep in (('\ufb00', 'ff'), ('\ufb01', 'fi'), ('\ufb02', 'fl'), ('\ufb03', 'ffi'), ('\ufb04', 'ffl')): t = t.replace(lig, rep)
    m = re.search(r'(\d+)\D*\u00d7\s*(\d+)\D+?\s(5)\s(?:up to\s)?(\d+)', t)
    if m and int(m.group(1)) * int(m.group(2)) == int(m.group(4)): t = t[:m.start(3)] + '=' + t[m.end(3):]
    if re.search('[\u1780-\u17ff]', t): notes['unreadable'] = True; t = re.sub(r'[\u1780-\u17ff]+(?:\s+[\u1780-\u17ff]+)*', '[unreadable]', t)
    t = re.sub(r'(?<=[\s(])\|\s?(?=\d)', '~', t)
    t = re.sub(r'(\u00d7\s?10|(?<![\w.,])10)([' + _SUPCH + r']+)(?![\w])', lambda m: m.group(1) + '^' + m.group(2).translate(_SUPMAP), t)
    if not re.search('[A-Za-z]', t): t = re.sub(r'(?<![\w.,\^])10\u2212(\d{1,2})(?![\d\w])', '10^\u2212\\1', t)
    out = []
    for tok in t.split(' '):
        m = re.match(r'^(.*[\d)%\]])([a-d\u00aa]|[' + _SUPCH + r'])$', tok)
        if m and _NUMLIKE.match(m.group(1)) and (re.search(r'[)%\u00b1/]', m.group(1)) and m.group(2) not in 'e' or (re.search(r'\d\.\d', m.group(1)) and m.group(2) in 'abc\u00aa' + _SUPCH)): out.append((m.group(1), m.group(2)))
        else: out.append((tok, ''))
    stripped = ' '.join(a for a, _ in out)
    if any(b for _, b in out) and _NUMLIKE.match(stripped.replace('^', '')):
        fn = [('a' if b == '\u00aa' else b) for _, b in out if b and b not in _SUPCH]; sp = [b.translate(_SUPMAP) for _, b in out if b and b in _SUPCH]
        if fn: notes['footnotes'] = fn
        if sp: notes['superscripts'] = sp
        t = stripped
    return (re.sub(r'\s{2,}', ' ', t).strip() if t != text else t), notes


def repair_cell_text(text):
    """Cell text with the symbol repairs of repair_cell_text_notes applied; returns only the text."""
    return repair_cell_text_notes(text)[0]


def table_cells(page):
    """Tables of one page as lists of rows of repaired cell strings, from PyMuPDF find_tables() (no model, no network). PyMuPDF is the preferred reader (JP, 2026-11-26): on 463 verified table numbers it found 91.6% as read and 92.9% with the repair."""
    out = []; rot = page.rotation
    try:
        if rot: page.set_rotation(0)   # find_tables found no table on pages with a rotation set (0 of 463 values at 90 and 270 degrees); the content is upright in unrotated page space
        tabs = page.find_tables().tables
    except Exception: return out
    finally:
        if rot: page.set_rotation(rot)
    for tb in tabs:
        rows = [[repair_cell_text((c or '').replace('\n', ' ')) for c in row] for row in tb.extract()]
        if any(any(c for c in r) for r in rows): out.append(rows)
    return out

# ---------------------------------------------------------------- numbers in table cells and in table captions and footnotes (JP, 2026-11-27)
def _number_set(text):
    """Normalized numbers in a text: commas removed, leading zeros and trailing decimal zeros dropped (0.90 -> 0.9, 007 -> 7), plus-minus and percent signs ignored.
    A number with a minus sign is returned with and without the sign (the unsigned form lets '0-5' and 'p < -0.05' match 5 and 0.05); a hyphen between two numbers is not a sign."""
    out = set(); t = text.replace('−', '-').replace('±', ' ').replace('%', ' ')
    for m in re.finditer(r'(?<![A-Za-z0-9.])(-?)(\d[\d,]*(?:\.\d+)?|\.\d+)', t):
        s = m.group(2).replace(',', '')
        if '.' in s: a, b = s.split('.', 1); s = (a.lstrip('0') or '0') + ('.' + b.rstrip('0') if b.rstrip('0') else '')
        else: s = s.lstrip('0') or '0'
        out.add(s)
        if m.group(1) and s != '0': out.add('-' + s)
    return out

def caption_footnote_text(page):
    """Caption and footnote text that belongs to tables on one page, as a list of strings (no model, no network). A text block counts when it
    (1) starts with 'Table N' or 'Supplementary Table N' followed by a period or colon (a table caption; a body sentence such as 'Table 4 shows' is not),
    (2) starts with Note, Notes, Source, Sources or Abbreviations, or
    (3) lies directly below a table (find_tables box, gap of at most 40 points, overlapping it sideways) and starts with a footnote symbol (* dagger double-dagger section sign, a superscript digit)
        or a lowercase letter marker followed by a space ('a Rater 1 ...'), or is set in a smaller type size than the page body text (a footnote without a marker)."""
    blocks = [b for b in page.get_text('dict')['blocks'] if b['type'] == 0]
    sizes = sorted(s['size'] for b in blocks for l in b['lines'] for s in l['spans'] for _ in range(max(len(s['text'].strip()), 0)))
    body = sizes[len(sizes) // 2] if sizes else 10.0
    try: boxes = [fitz.Rect(t.bbox) for t in page.find_tables().tables]
    except Exception: boxes = []
    out = []
    for b in blocks:
        text = ' '.join(s['text'] for l in b['lines'] for s in l['spans']).strip()
        if not text: continue
        r = fitz.Rect(b['bbox']); n = max(sum(len(s['text']) for l in b['lines'] for s in l['spans']), 1)
        size = sum(s['size'] * len(s['text']) for l in b['lines'] for s in l['spans']) / n
        if re.match(r'(Supplementary\s+)?(Table|TABLE)\s+S?\d+\s*[.:]', text) or re.match(r'(Notes?|NOTES?|Source|Sources|Abbreviations?)\b', text): out.append(text); continue
        below = any(0 <= r.y0 - t.y1 <= 40 and r.x0 < t.x1 and r.x1 > t.x0 for t in boxes)
        if below and (re.match(r'[*†‡§¶¹²³⁰-⁹]', text) or re.match(r'[a-d]\s', text) or size <= body - 0.4): out.append(text)
    return out

def table_numbers(page):
    """Set of normalized numbers on one PDF page that a verifier may match a table value against (strings such as '0.9', '1000', '-0.05'; see _number_set).
    It is the union of (1) the numbers inside ANY cell of the tables PyMuPDF finds on the page (table_cells, cells repaired with repair_cell_text), including mixed text cells such as
    '$ 1.15 (0.65-1.98) ~2 mins' and label cells such as 'Top 5 sentences', and (2) the numbers in the captions and footnotes of tables on the page (caption_footnote_text).
    A match is therefore a hint that the value is on the page in a table or its caption, not proof that it sits in the right cell: a short number such as 5 or 9 can match by accident
    (the 5 in a header 'Recall@5'). Use a cell-level check (row and column label) when the cell matters."""
    out = set()
    for rows in table_cells(page):
        for row in rows:
            for c in row: out |= _number_set(c)
    for t in caption_footnote_text(page): out |= _number_set(repair_cell_text(t))
    return out

# ---------------------------------------------------------------- Word tables (JP, 2026-11-27)
def docx_tables(path):
    """Tables of a .docx file as a list of tables, each a list of rows of repaired cell strings (python-docx, no network, no model).
    Merged cells: a cell spanning several columns (gridSpan) or rows (vMerge) repeats its text in every grid position it covers, so every row has the same number of columns.
    Nested tables and tables inside text boxes are returned as extra tables after the table that holds them (the outer cell keeps the text of the nested table, joined with spaces).
    Not read: tables in headers, footers, footnotes and comments; text inside pictures. Old .doc files must first be saved as .docx (Word, or LibreOffice / macOS textutil when installed).
    Cell text: the text runs of all paragraphs of the cell, tabs and line breaks as spaces, whitespace collapsed; then repair_cell_text."""
    import docx
    from docx.oxml.ns import qn
    d = docx.Document(path); found = []
    def cell_text(tc):
        parts = []
        for p in tc.iter(qn('w:p')):
            parts.append(''.join((' ' if e.tag in (qn('w:tab'), qn('w:br')) else (e.text or '')) for e in p.iter() if e.tag in (qn('w:t'), qn('w:tab'), qn('w:br'))))
        return repair_cell_text(' '.join(' '.join(parts).split()))
    def read(tbl):
        grid = {}; r = 0
        for tr in tbl.findall(qn('w:tr')):
            c = 0
            for tc in tr.findall(qn('w:tc')):
                pr = tc.find(qn('w:tcPr')); span = 1; vm = None
                if pr is not None:
                    gs = pr.find(qn('w:gridSpan')); span = int(gs.get(qn('w:val'))) if gs is not None else 1
                    v = pr.find(qn('w:vMerge')); vm = None if v is None else (v.get(qn('w:val')) or 'continue')
                while (r, c) in grid: c += 1
                txt = grid[(r - 1, c)] if vm == 'continue' and (r - 1, c) in grid else cell_text(tc)
                for k in range(span): grid[(r, c + k)] = txt
                c += span
            r += 1
        if not grid: return []
        R = max(k[0] for k in grid) + 1; C = max(k[1] for k in grid) + 1
        return [[grid.get((i, j), '') for j in range(C)] for i in range(R)]
    seen = set()
    for tbl in d.element.body.iter(qn('w:tbl')):   # document order: outer table first, then nested tables and text-box tables
        if id(tbl) in seen: continue
        seen.add(id(tbl)); rows = read(tbl)
        if rows: found.append(rows)
    return found
