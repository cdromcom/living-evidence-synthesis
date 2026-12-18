#!/usr/bin/env python3
"""Cell checks for the numbers of an EVD finding (JP, 2026-12-11; four changes to stage 2 and stage 9).

Neon gives every number of a finding a place: table_or_figure ('Table 2', 'Figure 4B', 'Supplement, Figure S14B'), row and column. Before this module stage 2
only asked whether the digits appear anywhere in the PDF text layer (or in the transformed copy). This module adds:

  label_kind(table_or_figure)    ('table' | 'figure' | None, 'Table 2' | 'Figure 4' | '')  - change 4: figure values get their own state in stage 2
  pdf_table(doc, page, label)    the named table read with PyMuPDF find_tables on the cited page, else the page before or after  - change 1
  copy_table(tc, label)          the table with the same label in the transformed copy (publisher XML / arXiv HTML)  - change 2
  locate(rows, row, column)      the cell at the fuzzy-matched row label and column header (both orientations tried)
  cell_check(doc, n, tc)         per number: {'match': True | False | 'not_located', 'cell', 'source', 'pdf_page', 'row_found', 'column_found', 'why'}
  read_image_table(png, model)   change 3: a vision model reads a cropped table image into rows of cells (Neon through llm_batch; see image_table_compare.py)

A cell matches when at least half of the value's numbers (two digits or more; all of them when none has two) are among the numbers of the cell, read as
pdf_pages._number_set reads them (commas, leading and trailing zeros, percent signs ignored); 89% and 0.89 count as the same number. A rounded value
(0.80 for a cell 0.795) is not a match. Rows and columns are matched by rapidfuzz on lower-case letters and digits; a label must score at least MIN_SCORE."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fitz
from rapidfuzz import fuzz
import pdf_pages as pp

LABEL = re.compile(r'\b(Tables?|Tab\.|Figures?|Figs?\.?)\s*([A-Z]?\d+|[IVX]+\b)', re.I)   # Table 2, Table S3, Table A2, Supplement Table C1, Table II, Figures 2, 3 (the first one)
MIN_SCORE = 62
_NUMCELL = re.compile(r'^\s*[-+−–~<>≤≥=]?\s*[(\[]?\s*[-−]?\.?\d')


def label_kind(tf):
    """('table' or 'figure', 'Table 2' or 'Figure 4') from a table_or_figure value; (None, '') when it names neither. The first label wins
    ('Table 2 and Figure 3' is a table). A panel letter is dropped (Figure 4B is Figure 4)."""
    m = LABEL.search(str(tf or ''))
    if not m: return None, ''
    kind = 'table' if m.group(1).lower().startswith('tab') else 'figure'
    return kind, ('Table ' if kind == 'table' else 'Figure ') + m.group(2).upper()


# Numbers that are not in a table cell (JP, 2026-12-12, numbers redo 2). The one list of the rule: a numbers entry whose table_or_figure names a caption,
# footnote or header, or whose row or column label is one of NON_CELL_LABELS, or that has no row and no column, is not looked up as a cell. Stage 2 skips
# the cell check for it (no table_cell_not_located flag) and stage 9 does not send it to the Neon image check; it goes to the statement check instead
# (numbers_on_pages.check: its value is looked for in the text of the cited pages, then by Liquid on the screenshots). Redo 1 sent 240 such numbers to the image check
# and 232 of them to JP (Koechli 2026 EVD F7: 95 in the Table 1 caption; Bougie 2024 EVD F4: 0.05 in the Table 3 caption).
NON_CELL_LABELS = ('caption', 'header', 'footnote', 'total', 'all rows', 'not reported')
NON_CELL_IN_TABLE_NAME = re.compile(r'\b(caption|footnote|header)s?\b', re.I)   # 'Table 3 caption', 'Table 4 footnote'
_EMPTY_LABELS = ('', 'none', 'not reported', 'n/a', 'na')


# Greek letters are spelled out before labels are compared, so a column printed 'Δ' matches 'Delta' and 'κ' matches 'kappa' (JP, 2026-12-12: Zhang 2026 EVD F12, Table 18).
GREEK = {'α': 'alpha', 'β': 'beta', 'γ': 'gamma', 'δ': 'delta', 'ε': 'epsilon', 'η': 'eta', 'θ': 'theta', 'κ': 'kappa', 'λ': 'lambda', 'μ': 'mu', 'ρ': 'rho', 'σ': 'sigma', 'τ': 'tau', 'φ': 'phi', 'χ': 'chi', 'ω': 'omega', '∆': 'delta', 'µ': 'mu'}   # ∆ (U+2206) and µ (U+00B5) are what many PDFs print for Δ and μ
def _greek(s): return ''.join(' ' + GREEK[ch] + ' ' if ch in GREEK else ch for ch in str(s or '').lower())   # 'Δ'.lower() is 'δ'
def _label_norm(s): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9/ ]+', ' ', _greek(s))).strip()   # digits kept: a row or column named '1' or '2019' is a real label


def non_cell_label(n):
    """Why a numbers entry is not a table cell ('row: caption', 'table_or_figure: Table 3 caption', 'no row and no column'), or None. A row or column label
    counts when it is exactly one of NON_CELL_LABELS, or 'Footnote' followed by one letter ('Footnote c'); a row or column 'Total' counts even when the other label is real
    (row 'Q5: Appropriate data collection', column 'Total'), as JP listed it. 'All' alone and real labels that contain one of the words ('Total / Papers', 'Header row of section 2') do not count."""
    tf = str(n.get('table_or_figure') or '')
    m = NON_CELL_IN_TABLE_NAME.search(tf)
    if m: return f'table_or_figure: {tf.strip()}'
    r, c = _label_norm(n.get('row')), _label_norm(n.get('column'))
    for k, v in (('row', r), ('column', c)):
        if v in NON_CELL_LABELS or re.fullmatch(r'footnotes? [a-z]', v): return f'{k}: {v}'
    if r in _EMPTY_LABELS and c in _EMPTY_LABELS: return 'no row and no column'
    return None


def _n(s): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9%.]+', ' ', _greek(s))).strip()


def score(a, b):
    a, b = _n(a), _n(b)
    if not a or not b: return 0
    return max(fuzz.ratio(a, b), 0.92 * fuzz.token_set_ratio(a, b) if len(a) >= 3 and len(b) >= 3 else 0)


def strong(a, b):
    """True when two labels agree closely enough to call a cell wrong: ratio 90 or more, or one label inside the other covering at least 80% of the longer one ('Oracle rationale' is not 'Open: Oracle rationale (4)')."""
    a, b = _n(a), _n(b)
    if not a or not b: return False
    short, long_ = sorted((a, b), key=len)
    if not {t for t in short.split() if len(t) <= 3} <= set(long_.split()): return False   # 'P' is not 'R', 'RoB 1' is not 'RoB 2', 'VF1' is not 'F1'
    return fuzz.ratio(a, b) >= 90 or (short in long_ and len(short) >= 0.8 * len(long_))


def _numeric(c): return bool(c and _NUMCELL.match(c))


def _first_is(value, cell):
    """True when the first number of the cell is the first number of the value."""
    f = lambda t: (lambda m: sorted(pp._number_set(m.group(0)))[0] if m else None)(re.search(r'\d[\d,]*(?:\.\d+)?|\.\d+', pp.repair_cell_text(str(t or ''))))
    a, b = f(value), f(cell)
    return a is not None and a == b


def _verdict(cells, value, rnames, cnames, rl, cl):
    """(match, i, j, cell, why). True when one candidate cell has the value. False only when exactly one cell is a candidate and both its row and its column
    label agree strongly with Neon's labels (strong()); otherwise 'not_located' (ambiguous): a fuzzy match is good enough to find a number, not to call one wrong."""
    hits = [(i, j, c) for i, j, c in cells if value_matches(value, c) is True]
    if hits:
        first = [h for h in hits if _first_is(value, h[2])]
        if first: return (True,) + first[0] + ('',)
        if len(cells) == 1: return (True,) + hits[0] + ('',)
        return 'not_located', hits[0][0], hits[0][1], hits[0][2], f'ambiguous: {len(cells)} tied cells and the value is only a secondary number (a CI bound or SD) in one of them'   # Woelfle 2024 F6: 0.68 is the AMSTAR kappa, not the lower CI bound of the PRISMA row
    if any(value_matches(value, c) is None for _, _, c in cells): return 'not_located', cells[0][0], cells[0][1], cells[0][2], 'cell not separated from its neighbours or value has no number'
    i, j, c = cells[0]
    if len(re.sub(r'\D', '', str(value or ''))) < 2: return 'not_located', i, j, c, 'one-digit value: not called wrong (a count or a label such as 5 models is often not a cell value)'
    if len(cells) == 1 and str(rnames[i][0] or '').strip() and any(strong(rl, x) for x in rnames[i] if x) and strong(cl, cnames[j]): return False, i, j, c, 'value not in the named cell'
    return 'not_located', i, j, c, f'ambiguous: value not in {len(cells)} candidate cell(s) and the row or column label match is not strong enough to call it wrong'



def split_table(rows):
    """(header rows, body rows). A body row has at least half of its cells after the first one numeric; the rows before the first body row are the
    header (at most 3). With no body row the first row is the header."""
    rows = [[(c or '').strip() for c in r] for r in rows if any((c or '').strip() for c in r)]
    first = next((i for i, r in enumerate(rows) if sum(_numeric(c) for c in r[1:] if c) * 2 >= max(1, sum(1 for c in r[1:] if c)) and any(_numeric(c) for c in r[1:])), None)
    if first is None: return rows[:1], rows[1:]
    h = rows[:first][-3:] if first else []
    return h, rows[first:] if first else rows


def _column_names(header, width):
    """Header text of each column: the header rows joined top to bottom; an empty header cell (a cell merged across columns) takes the text on its left."""
    names = [''] * width
    for r in header:
        last = ''
        for j in range(width):
            c = r[j] if j < len(r) else ''
            if c: last = c
            names[j] = (names[j] + ' ' + (c or last)).strip()
    return names


def _row_names(body):
    """Row label of each body row: its cells before the first numeric cell; a section row (only the first cell filled) is prefixed to the rows under it."""
    out = []; group = ''; first = ''
    for r in body:
        if r and r[0]: first = r[0]
        elif r and first and any(r[1:]): r = [first] + r[1:]   # CONSORT / SPIRIT written once for a block of rows (Chen 2025 Table 1)
        lab = []
        for c in r:
            if _numeric(c) and lab: break
            if c: lab.append(c)
        lab = ' '.join(lab)
        if r and r[0] and not any(c for c in r[1:]): group = r[0]
        out.append((lab, (group + ' ' + lab).strip() if group and group != lab else lab))
    return out


def _best(cands, label):
    sc = [(score(label, a) if not b or b == a else max(score(label, a), score(label, b)), i) for i, (a, b) in enumerate(cands)]
    if not sc: return [], 0
    top = max(s for s, _ in sc)
    return ([i for s, i in sc if s >= top - 3] if top >= MIN_SCORE else []), top


def value_matches(value, cell):
    vals = pp._number_set(pp.repair_cell_text(str(value or '')))
    long_ = {v for v in vals if len(re.sub(r'\D', '', v)) >= 2} or vals
    if not long_: return None
    ct = pp.repair_cell_text(cell or '')
    ct = re.sub(r'(?<![\d.])(\d+\.\d)(\d*?)(\d+\.\d+)(?![\d.])', lambda m: m.group(1) + m.group(2) + ' ' + m.group(3) if len(m.group(1) + m.group(2)) - m.group(1).index('.') - 1 == len(m.group(3).split('.')[1]) else m.group(0), ct)   # 36.42.2: 36.4 with its SD 2.2 printed small right after it (Wadden 2022 Table 5); split where both parts get the same number of decimals
    cs = pp._number_set(ct); extra = set()
    for v in cs:
        try:
            x = float(v); extra |= {_fmt(x / 100), _fmt(x * 100)}
        except ValueError: pass
    if len(cs) > 3 and len(long_) <= 2: return None   # four or more numbers in one 'cell': columns were not separated, so the cell proves nothing (Mostafa 2026)
    ok = [v in cs or v in extra or bool(re.search(r'(?<![\d])' + re.escape(v) + r'(?![\d])', ct)) for v in long_]   # the last test finds 1.29 in '3.45 (±.1.29)' (Wahle 2022 Table 5)
    m0 = re.search(r'\d[\d,]*(?:\.\d+)?|\.\d+', pp.repair_cell_text(str(value))); main = sorted(pp._number_set(m0.group(0)))[0] if m0 else None
    lst = list(long_)
    def neg(t):   # the first number is written with a minus sign (not the hyphen of a range); same rule as numbers_on_pages.strict_compare
        t = pp.repair_cell_text(str(t)).replace('\u2212', '-'); m = re.search(r'\d[\d,]*(?:\.\d+)?|\.\d+', t)
        return bool(m) and bool(re.search(r'(?<![\d.])-\s*$', t[:m.start()]))
    m1 = re.search(r'\d[\d,]*(?:\.\d+)?|\.\d+', ct); first = sorted(pp._number_set(m1.group(0)))[0] if m1 else None
    if main is not None and main == first and neg(value) != neg(ct): return False   # 20.6 is not -20.6 (Zhang 2026 EVD F12, Table 18; JP, 2026-12-12)
    if main in lst and not ok[lst.index(main)]: return False   # the main number must be there: 0.59±0.05 is not 0.58±0.05 (Bougie 2024 Table 9)
    return sum(ok) * 2 >= len(long_)


def _fmt(x):
    s = f'{x:.6f}'.rstrip('0').rstrip('.'); a, _, b = s.partition('.'); a = a.lstrip('0') or '0'
    return a + ('.' + b if b else '') if not a.startswith('-') else s


def locate(rows, row_label, col_label, value=None, can_fail=True):
    """{'match', 'cell', 'row_found', 'column_found', 'score', 'why'} for one number in one table (rows = list of lists of cell strings).
    Several rows or columns may tie (within 3 points); the number matches when one of the tied cells has it. The swapped reading (row label among the
    column headers) is tried when the normal one finds no row or no column."""
    if not rows: return {'match': 'not_located', 'why': 'no table rows'}
    if not str(row_label or '').strip() and not str(col_label or '').strip(): return {'match': 'not_located', 'why': 'no row and no column label'}
    header, body = split_table(rows); width = max(len(r) for r in rows)
    cols = _column_names(header, width); rnames = _row_names(body)

    def look(rl, cl):
        ri, rs = _best(rnames, rl) if str(rl or '').strip() else (list(range(len(body))) if len(body) == 1 else [], 0)
        ci, cs = _best([(c, '') for c in cols], cl) if str(cl or '').strip() else ([], 0)
        if not str(cl or '').strip():   # no column label: the row's numeric cells are the candidates
            ci = [j for j in range(width) if any(j < len(body[i]) and _numeric(body[i][j]) for i in ri)]; cs = 0
        return ri, ci, rs, cs
    ri, ci, rs, cs = look(row_label, col_label); swapped = False
    if not ri or not ci:
        ri2, ci2, rs2, cs2 = look(col_label, row_label)
        if ri2 and ci2: ri, ci, rs, cs, swapped = ri2, ci2, rs2, cs2, True
    if not ri or not ci:
        return {'match': 'not_located', 'why': ('row not found' if not ri else 'column not found') + f' (best row score {rs:.0f}, column {cs:.0f})',
                'rows': len(body), 'columns': width}
    cells = [(i, j, body[i][j]) for i in ri for j in ci if j < len(body[i])]
    if not cells: return {'match': 'not_located', 'why': 'the row is shorter than the column position'}
    rl, cl = (col_label, row_label) if swapped else (row_label, col_label)
    m, i, j, c, why = _verdict(cells, value, rnames, cols, rl, cl)
    if m is False and not can_fail: m, why = 'not_located', 'value not in the cell found, but this reading cannot call a cell wrong (transformed-copy rows lose the column spans of merged header cells, so columns can shift)'
    return {'match': m, 'cell': c, 'row_found': rnames[i][1], 'column_found': cols[j], 'score': [round(rs), round(cs)], 'swapped': swapped, 'why': why}


# ---------------------------------------------------------------- tables of the PDF and of the transformed copy
_CACHE = {}


def _find(page, clip, strategy):
    rot = page.rotation; clip2 = clip * page.derotation_matrix if (rot and clip is not None) else clip
    try:
        if rot: page.set_rotation(0)
        kw = {'clip': clip2} if clip2 is not None else {}
        if strategy: kw['strategy'] = strategy
        return [[[pp.repair_cell_text((c or '').replace('\n', ' ')) for c in r] for r in t.extract()] for t in page.find_tables(**kw).tables]
    except Exception: return []
    finally:
        if rot: page.set_rotation(rot)


def _region(page, label):
    """(rect, 'block' | 'caption') of the table named `label` on a page: the visual block of pdf_pages.block_for_label; when the page has the caption but
    no block was formed (a table drawn without lines next to a long caption, 4 papers on 2026-12-11), the area from the caption down to the next caption or the
    page foot, cut to the caption's column on a two-column page. None when the page has no caption with that label."""
    blk = pp.block_for_label(page, label)
    if blk: return blk['rect'], 'block', blk
    caps = pp.caption_blocks(page); c = next((x for x in caps if x['label'] == label), None)
    if not c: return None
    nxt = min([x['rect'].y0 for x in caps if x['rect'].y0 > c['rect'].y1 + 2] + [page.rect.y1])
    x0, x1 = (page.rect.x0, page.rect.x1) if c['rect'].width >= 0.55 * page.rect.width else (c['rect'].x0 - 12, c['rect'].x1 + 12)
    return fitz.Rect(x0, c['rect'].y0, x1, nxt), 'caption', {'rect': fitz.Rect(x0, c['rect'].y0, x1, nxt), 'label': label, 'what': 'table'}


def pdf_table(doc, pdf_page, label):
    """{'page', 'rect', 'how', 'block', 'ruled': rows of find_tables (ruled lines only) or None, 'lines': word lines} for the table named `label` on
    `pdf_page`, else the page before, else the page after; None when no page has that caption. find_tables with its 'text' strategy was tried for tables
    without ruled lines and cut cells apart (".14 33.58 31.77 28." for one cell of Tu 2026 Table 13), so those tables are read from word positions (word_lines)."""
    k = (id(doc), pdf_page, label)
    if k in _CACHE: return _CACHE[k]
    res = None
    for pg in [pdf_page, pdf_page - 1, pdf_page + 1] if pdf_page else []:
        if not 1 <= pg <= len(doc): continue
        page = doc[pg - 1]; reg = _region(page, label)
        if not reg: continue
        rect, how, blk = reg; ruled = None
        for rows in _find(page, rect, None):
            if len(rows) >= 2 and (ruled is None or sum(1 for r in rows for c in r if c) > sum(1 for r in ruled for c in r if c)): ruled = rows
        col = fitz.Rect(rect.x0, page.rect.y0, rect.x1, page.rect.y1)   # the whole page height in the table's column: visual_blocks can give a caption under its table to the next table (Xi 2025 Tables 10 and 11)
        res = {'page': pg, 'rect': rect, 'how': how, 'block': blk, 'ruled': ruled, 'lines': own_lines(word_lines(page, col), label)}; break
    _CACHE[k] = res
    return res


# ---------------------------------------------------------------- tables without ruled lines: rows and columns from word positions
def own_lines(lines, label):
    """The lines of one table out of the lines of a column of the page. Caption lines ('Table N', 'Figure N' at the start of a line) cut the column into
    pieces. Whether captions sit above or under their tables is decided per page: under, when for most captions a body line (a line with numbers in cells)
    is right above it (up to 2 lines up, skipping sub-captions such as '(b) ICLR 2026'). The table is then the piece above the caption, else the piece below.
    Caption lines are dropped (they are not header lines)."""
    def cap(l):
        t = ' '.join(x['text'] for x in l['segs']); m = pp._CAPTION_START.match(t)
        return label_kind(t[:m.end() + 3])[1] if m else None
    caps = [(i, cap(l)) for i, l in enumerate(lines)]; caps = [(i, c) for i, c in caps if c]
    me = next((i for i, c in caps if c == label), None)
    if me is None: return lines
    def body_above(i):
        up = [l for l in lines[max(0, i - 5):i] if not re.match(r'\s*(\([a-z]\)|Abbreviations?|Notes?|Source)', ' '.join(x['text'] for x in l['segs']))]
        return any(_is_body(l) for l in up[-2:])
    under = sum(body_above(i) for i, _ in caps) * 2 > len(caps)
    after = [i for i, _ in caps if i > me]; before = [i for i, _ in caps if i < me]
    down = lines[me + 1:(after[0] if after else len(lines))]; up = lines[(before[-1] + 1 if before else 0):me]
    if under and any(_is_body(l) for l in up): return up
    return down if any(_is_body(l) for l in down) else up


def word_lines(page, rect, gap=6.0, skip=None):
    """Text lines inside `rect` as [{'y': centre, 'segs': [{'x0', 'x1', 'text'}]}], top to bottom. Words are grouped into a line when their vertical centres
    are within 3 points, and into one segment (a cell) when the space between them is at most `gap` points."""
    words = page.get_text('words', clip=rect * page.derotation_matrix if page.rotation else rect)
    if page.rotation: words = [(*(fitz.Rect(w[:4]) * page.rotation_matrix), *w[4:]) for w in words]   # `rect` and the lines are as the page is shown (Spiero 2026 Table 2; JP, 2026-12-16)
    ws = sorted((w for w in words if not (skip and skip.contains(fitz.Rect(w[:4])))), key=lambda w: ((w[1] + w[3]) / 2, w[0])); lines = []
    for w in ws:
        c = (w[1] + w[3]) / 2
        if not lines or c - lines[-1]['y'] > 3: lines.append({'y': c, 'w': []})
        lines[-1]['w'].append(w)
    out = []
    for l in lines:
        segs = []
        for w in sorted(l['w'], key=lambda w: w[0]):
            two_numbers = segs and _NUMCELL.match(w[4]) and not re.match(r'[(\[±]', w[4]) and re.search(r'\d[%)\]]?$', segs[-1]['text']) and not segs[-1]['text'].endswith('±') and w[0] - segs[-1]['x1'] > 2.5
            if segs and w[0] - segs[-1]['x1'] <= gap and not two_numbers: segs[-1]['x1'] = w[2]; segs[-1]['text'] += ' ' + w[4]
            else: segs.append({'x0': w[0], 'x1': w[2], 'text': w[4]})
        for s_ in segs: s_['text'] = pp.repair_cell_text(s_['text'])
        out.append({'y': l['y'], 'segs': segs})
    return out


def _is_body(l):
    nums = sum(1 for s_ in l['segs'][1:] if _numeric(s_['text']))
    return nums >= 2 or (nums >= 1 and nums * 2 >= len(l['segs']) - 1)


def _leaves(head):
    """Columns named by header lines: a segment with no header segment under it, named by every header segment above it that overlaps it sideways."""
    out = []
    for i, l in enumerate(head):
        for s_ in l['segs']:
            if any(t['x0'] < s_['x1'] and t['x1'] > s_['x0'] for l2 in head[i + 1:] for t in l2['segs']): continue
            name = ' '.join(t['text'] for l2 in head[:i + 1] for t in l2['segs'] if t['x0'] < s_['x1'] + 2 and t['x1'] > s_['x0'] - 2)
            out.append({'x0': s_['x0'], 'x1': s_['x1'], 'name': name})
    return out


def geo_locate(lines, row_label, col_label, value=None):
    """locate() on word lines (tables without ruled lines). A row is a body line (two or more numeric cells after the first, see _is_body) whose leading
    non-numeric cells match the row label (also with the line above or below joined, for a wrapped label). Its header is the up to 3 non-body lines right
    above the run of body lines it belongs to, so a table with sub-tables (Wadden 2022 Table 2a to 2c) takes the header of its own part. A column is a
    leaf of that header (_leaves). The cell is the segment of the row line that overlaps the column sideways, else the nearest one."""
    if not lines or not (str(row_label or '').strip() and str(col_label or '').strip()): return {'match': 'not_located', 'why': 'no word lines or a label is missing'}
    isb = [_is_body(l) for l in lines]
    if not any(isb): return {'match': 'not_located', 'why': 'no body line with numbers'}
    def rlab(l):
        lab = []
        for s_ in l['segs']:
            if _numeric(s_['text']) and lab: break
            lab.append(s_['text'])
        return ' '.join(lab)
    def header_of(i):
        k = i
        while k > 0 and isb[k - 1]: k -= 1
        h = []
        while k > 0 and not isb[k - 1] and len(h) < 3: k -= 1; h.insert(0, lines[k])
        return h
    sect = [''] * len(lines); cur = ''
    for i, l in enumerate(lines):   # a section line (one cell, no number) between body lines names the rows under it: '(3) Combined LLMs' under AMSTAR (Woelfle 2024 Table 2)
        if not isb[i] and len(l['segs']) == 1 and not _numeric(l['segs'][0]['text']) and any(isb[i + 1:i + 3]): cur = l['segs'][0]['text']
        sect[i] = cur
    def look(rl, cl):
        cand = []
        for i, l in enumerate(lines):
            if not isb[i]: continue
            names = [rlab(l)] + ([sect[i] + ' ' + rlab(l)] if sect[i] else []) + ([rlab(lines[i - 1]) + ' ' + rlab(l)] if i and not isb[i - 1] else []) + ([rlab(l) + ' ' + rlab(lines[i + 1])] if i + 1 < len(lines) and not isb[i + 1] else [])
            cand.append((i, max(score(rl, x) for x in names), names))
        top = max((c[1] for c in cand), default=0)
        rows = [c for c in cand if c[1] >= MIN_SCORE and c[1] >= top - 3]
        out = []; ctop = 0
        for i, rs, names in rows:
            lv = _leaves(header_of(i))
            if not lv: continue
            sc = [(score(cl, x['name']), x) for x in lv]; best = max(v for v, _ in sc); ctop = max(ctop, best)
            if best >= MIN_SCORE: out += [(i, names, x, v) for v, x in sc if v >= best - 3]
        return out, top, ctop
    hits, rs, cs = look(row_label, col_label)
    if not hits: return {'match': 'not_located', 'why': ('row not found' if rs < MIN_SCORE else 'column not found') + f' (best row score {rs:.0f}, column {cs:.0f})'}
    cells = []
    for i, names, L_, v in hits:
        for k in (i, i + 1, i + 2):   # a row label set once for several lines (Sarol 2024 Table 4: ACC, N_ACC, IRR under 'Top 5 sentences'): the next lines are tried
            if k >= len(lines) or (k > i and not isb[k]): break
            ov = [s_ for s_ in lines[k]['segs'][1:] if s_['x0'] < L_['x1'] and s_['x1'] > L_['x0']]
            if ov: cells.append((len(cells), ' '.join(s_['text'] for s_ in ov), names, L_['name'])); break
    if not cells: return {'match': 'not_located', 'why': 'no cell under the column in the row'}
    m, i, j, c, why = _verdict([(k, k, c) for k, c, _, _ in cells], value, [cells[k][2] for k in range(len(cells))], [cells[k][3] for k in range(len(cells))], row_label, col_label)
    return {'match': m, 'cell': c, 'row_found': cells[i][2][0], 'column_found': cells[i][3], 'score': [round(rs), round(cs)], 'swapped': False, 'why': why}


def copy_table(tc, label):
    """Rows of the transformed-copy table with this label ('Table 2'; the copy's 'Table S2', 'Supplementary Table 2' and 'TABLE 2' also match), or None."""
    if not tc or not label: return None
    for t in tc.get('tables') or []:
        if label_kind(t.get('label') or t.get('caption', '')[:40])[1] == label and t.get('rows'): return t['rows']
    return None


def cell_check(doc, n, tc=None):
    """Changes 1 and 2 for one numbers entry whose table_or_figure names a table. Up to three readings of the named table, each looked up by row and column:
    'pdf_ruled' (find_tables, ruled lines), 'pdf_words' (word positions, for tables without lines) and 'transformed_copy' (the copy's table with the same
    label; used when the PDF table cannot be read or its row or column is not found, change 2). match is True when one reading finds the number in the named
    cell, False when a reading located the cell and none found the number there, else 'not_located'. image_table is True when the PDF has the caption but
    no words in the table area and the copy has no rows (change 3: a vision model has to read it)."""
    kind, label = label_kind(n.get('table_or_figure'))
    if kind != 'table': return None
    t = pdf_table(doc, n.get('pdf_page'), label) if n.get('pdf_page') else None
    out = {'label': label, 'pdf_page': t['page'] if t else None, 'region': t['how'] if t else None}; reads = {}
    if t and t['ruled']: reads['pdf_ruled'] = locate(t['ruled'], n.get('row'), n.get('column'), n.get('value'))
    if t and t['lines'] and not (reads.get('pdf_ruled') or {}).get('match') is True: reads['pdf_words'] = geo_locate(t['lines'], n.get('row'), n.get('column'), n.get('value'))
    if not any(r['match'] is True for r in reads.values()) and all(r['match'] == 'not_located' for r in reads.values()):
        crow = copy_table(tc, label)
        if crow: reads['transformed_copy'] = locate(crow, n.get('row'), n.get('column'), n.get('value'), can_fail=False)
        elif t and not any(_numeric(s_['text']) for l in t['lines'] for s_ in l['segs']): out['image_table'] = True
    pick = next((k for k, r in reads.items() if r['match'] is True), None) or next((k for k, r in reads.items() if r['match'] is False), None)
    out['match'] = reads[pick]['match'] if pick else 'not_located'; out['source'] = pick
    if pick: out.update({k: reads[pick].get(k) for k in ('cell', 'row_found', 'column_found', 'score', 'swapped')})
    out['why'] = (reads[pick]['why'] if pick else '; '.join(f"{k}: {r['why']}" for k, r in reads.items()) or ('no caption with this label on the cited page or its neighbours' if not t else 'table not read'))
    out['reads'] = {k: r['match'] for k, r in reads.items()}
    return out


# ---------------------------------------------------------------- change 3: image tables read by a vision model
READ_PROMPT = ('The image shows one table of a research paper, with its caption. Transcribe the table cell by cell. Return JSON only: '
               '{"label": "Table N", "rows": [["cell", "cell", ...], ...]} with one list per printed row, header rows first, every cell as printed '
               '(numbers exactly as written, with their signs, brackets, percent signs and decimals). Repeat a merged header cell in every column it spans. '
               'Leave a cell empty ("") when it is empty in the table. Do not add, round or correct anything.')


def read_image_table(png, model='gemini-4-neon', effort='low'):
    """(rows or None, llm_batch.Res) for a table image read by a vision model through llm_batch (standard call, not batch)."""
    import json, llm_batch as L
    r = L.run_standard([L.Req('table_read', model, READ_PROMPT, '', None, effort, 16000, images=[str(png)])])['table_read']
    try:
        t = r.text.strip(); t = t[t.index('{'): t.rindex('}') + 1]; rows = json.loads(t).get('rows')
        return ([[str(c) for c in row] for row in rows] if isinstance(rows, list) else None), r
    except (ValueError, AttributeError): return None, r


def block_for(doc, pdf_page, table_or_figure):
    """(page, visual block) of the table or figure named in table_or_figure on pdf_page, else the page before, else the page after (stage 9 crops, JP
    2026-12-11): pdf_pages.block_for_label, or for a table whose caption has no block, the caption-down area of _region. (None, None) when not found."""
    kind, label = label_kind(table_or_figure)
    if not kind or not pdf_page: return None, None
    for pg in (pdf_page, pdf_page - 1, pdf_page + 1):
        if not 1 <= pg <= len(doc): continue
        r = _region(doc[pg - 1], label) if kind == 'table' else None
        blk = r[2] if r else pp.block_for_label(doc[pg - 1], label)
        if blk: return pg, blk
    return None, None
