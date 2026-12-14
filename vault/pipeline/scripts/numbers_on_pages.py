#!/usr/bin/env python3
"""Test (JP, 2026-11-26): a simpler replacement for the numbers-list check. Every number written in a finding's statement should appear in the text of the PDF pages the finding cites (spans and numbers entries). No separate list to keep in sync. Numbers that do not appear are either derived (an average the authors did not print) or wrong, and go to a person. Usage: numbers_on_pages.py RUN [RUN...]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fitz, lives_run as LR, lives_stages as S, pdf_pages as pp

NUM = LR.NUM_IN_TEXT


def norm(t): return re.sub(r'(?<=\d),(?=\d{3})', '', pp.repair_cell_text(t).replace('\u00a0', ' ').replace('\u2212', '-').replace('\u2009', ' '))   # repair: symbol problems of the text layer (en dash stored as e, private-use digits, and so on)


def variants(tok):
    t = norm(tok).rstrip('%'); out = {t}
    if t.startswith('0.'): out.add(t[1:])          # .58 for 0.58
    if t.startswith('.'): out.add('0' + t)
    if '%' in tok:
        try: out.add(str(round(float(t) / 100, 4)).rstrip('0').rstrip('.'))
        except ValueError: pass
    return out


def check(M, ck, p):
    f_ = M.dir / ck / 'picost.json'
    if p.get('failed') or not f_.exists(): return []
    ps = json.loads(f_.read_text(encoding='utf-8')); doc = fitz.open(S.ex(p['pdf'])); res = []
    for f in ps.get('findings', []):
        pgs = sorted({s.get('pdf_page') for s in f.get('spans', []) if s.get('pdf_page')} | {n.get('pdf_page') for n in f.get('numbers', []) if n.get('pdf_page')})
        text = norm(' '.join(pp.page_text(doc[i - 1]) for i in pgs if 1 <= i <= len(doc)))
        toks = [t for t in NUM.findall(f.get('statement', ''))]; miss = []; tn = None
        rer = [{'value': n.get('value'), 'why': n['statement_check'], 'table_or_figure': n.get('table_or_figure'), 'row': n.get('row'), 'column': n.get('column'), 'pdf_page': n.get('pdf_page'), 'tokens': NUM.findall(str(n.get('value', '')))}
               for n in f.get('numbers', []) if n.get('statement_check')]   # numbers stage 2 found not to be table cells (table_cells_check.non_cell_label, JP 2026-12-12): checked here instead of by the image check
        for x in rer:
            x['in_statement'] = [t for t in x['tokens'] if t in toks]; toks += [t for t in x['tokens'] if t not in toks]
        for t in toks:
            if any(re.search(r'(?<![\d.])' + re.escape(v) + r'(?![\d])', text) for v in variants(t)): continue
            if tn is None: tn = set().union(*[pp.table_numbers(doc[i - 1]) for i in pgs if 1 <= i <= len(doc)])   # numbers in table cells and in table captions and footnotes of the cited pages (JP, 2026-11-27)
            if not any(pp._number_set(v) & tn for v in variants(t)): miss.append(t)
        for x in rer: x['not_on_cited_pages'] = [t for t in x['tokens'] if t in miss]
        res.append({'paper': ck, 'id': f['id'], 'pages': pgs, 'numbers': toks, 'not_on_cited_pages': miss, 'statement_check_numbers': rer, 'old_flag': 'number_not_in_numbers_list' in f.get('flags', []), 'old_gaps': (f.get('numbers_list_gaps') or {}).get('missing', []), 'statement': f.get('statement', '')[:200]})
    doc.close(); return res


if __name__ == '__main__':
    allr = []
    for run in sys.argv[1:]:
        M = LR.Manifest(run)
        for ck, p in M.m['papers'].items(): allr += check(M, ck, p)
    n = len(allr); old = sum(r['old_flag'] for r in allr); new = sum(bool(r['not_on_cited_pages']) for r in allr)
    print(f'{n} findings; old numbers-list check flags {old}; numbers-on-cited-pages check flags {new}; both {sum(r["old_flag"] and bool(r["not_on_cited_pages"]) for r in allr)}')
    for r in allr:
        if r['not_on_cited_pages']: print(' NEW', r['paper'][:7], r['id'], 'pages', r['pages'], 'missing', r['not_on_cited_pages'], '| old gaps', r['old_gaps'], '|', r['statement'][:110])
    for r in allr[:200]:
        if r['old_flag'] and not r['not_on_cited_pages']: print(' OLD-ONLY', r['paper'][:7], r['id'], 'old gaps', r['old_gaps'])
    pass   # results are printed; nothing is saved


# ---- numbers that are not in the PDF text layer: ask Liquid d1.2-ultra to look for them on the screenshots (JP, 2026-11-26)
import decision_models as dm, random as _rnd, table_cells_check as TCC


def block_images(M, ck, f, tokens=(), out_dir=None):
    """Whole tables and figures, each with its caption, for a finding's numbers (JP, 2026-12-11). A tight quote crop misses a number printed elsewhere in the
    same table or figure (Cheng 2026 E-F10: 954.4 and 956.1 are in Figure 4B on page 10, the quote is body text on page 9). Blocks are taken from
    (1) the finding's numbers entries for the missing tokens: the table or figure they name ('Figure 4B', 'Table 2') on their pdf_page;
    (2) spans whose words sit inside a table or figure (or are its caption), with the quote highlighted;
    (3) 'Table N' / 'Figure N' / 'Fig. N' named in the spans or the statement, looked up on the cited pages.
    Written to <paper>/number_crops/ (or out_dir). Returns up to 3 PNG paths; [] when no table or figure is found (the caller then uses the quote crops)."""
    p = M.m['papers'][ck]; pdf = S.ex(p['pdf']); out = Path(out_dir) if out_dir else M.dir / ck / 'number_crops'
    doc = fitz.open(pdf); want = {}
    def add(pg, blk, rects=()):
        if not blk: return
        k = (pg, tuple(round(v) for v in blk['rect'])); want.setdefault(k, [pg, blk, []])[2].extend(rects)
    toks = set().union(*[pp._number_set(v) for t in tokens for v in variants(t)]) if tokens else None
    for n in f.get('numbers', []):
        pg = n.get('pdf_page')
        if not pg or not 1 <= pg <= len(doc) or (toks is not None and not (pp._number_set(norm(str(n.get('value', '')))) & toks)): continue
        bp, blk = TCC.block_for(doc, pg, n.get('table_or_figure') or '')   # 'Supplement, Figure S14B' and 'Table 4a' are understood, and the page before and after are tried (JP, 2026-12-11)
        if not blk and n.get('image_check'):   # no caption block found (a figure that is one picture with its caption inside, Ying 2026 p38; Cheng 2026 Figure S14 on p68): the whole cited page, or the neighbouring page with that caption
            lab = TCC.label_kind(n.get('table_or_figure'))[1]
            bp = next((q for q in (pg, pg - 1, pg + 1) if 1 <= q <= len(doc) and any(c['label'] == lab for c in pp.caption_blocks(doc[q - 1]))), pg)
            blk = {'rect': doc[bp - 1].rect, 'label': (lab + ' page') if lab else 'page', 'what': 'page'}
        add(bp or pg, blk)
    for s in f.get('spans', []):
        if s.get('bbox') and s.get('pages_found'):
            pg = s['pages_found'][0]; rs = [fitz.Rect(r) for r in s['bbox']]; add(pg, pp.block_for_rects(doc[pg - 1], rs), rs)
    pgs = sorted({s.get('pdf_page') for s in f.get('spans', []) if s.get('pdf_page')} | {n.get('pdf_page') for n in f.get('numbers', []) if n.get('pdf_page')})
    named = ' '.join([s.get('text', '') for s in f.get('spans', [])] + [f.get('statement', '')])
    for lab in dict.fromkeys(m.group(0) for m in re.finditer(r'\b(?:Table|Figure|Fig\.?)\s*S?\d+', named)):
        for pg in pgs:
            if 1 <= pg <= len(doc): add(pg, pp.block_for_label(doc[pg - 1], lab))
    doc.close(); paths = []
    for pg, blk, rects in list(want.values())[:3]:
        out.mkdir(parents=True, exist_ok=True); name = re.sub(r'[^A-Za-z0-9]+', '-', blk['label'] or blk['what']).strip('-')
        path = out / f"{f['id']}_p{pg}_{name}.png"; d = fitz.open(pdf)
        try: r = pp.crop_block(d, pg, blk, str(path), rects)
        finally: d.close()
        if r.get('ok'): paths.append(str(path))
    return paths


def images_for(M, ck, f, tokens=()):
    """Screenshots Liquid looks at for a finding's missing numbers: the whole tables and figures (block_images, JP 2026-12-11) when the numbers or quotes sit
    in one, followed by the quote crop and the highlight screenshots as before (at most 3 images)."""
    try: blocks = block_images(M, ck, f, tokens)
    except (FileNotFoundError, RuntimeError): blocks = []   # the paper's PDF has moved or does not open: the stored crops are still used
    d = M.dir / ck; out = []
    for c in (d / 'crops' / f"{f['id']}.png",):
        if c.exists(): out.append(str(c))
    mg = f.get('merged_screenshot'); hl = sorted((d / 'highlights').glob(f"{f['id']}_s*_p*.png"))
    if mg and (d / 'highlights' / mg).exists(): out.append(str(d / 'highlights' / mg))
    else: out += [str(x) for x in hl[:2]]
    return (blocks + out)[:3]   # whole tables and figures first; the quote crops stay, for a number that sits in body text


LIQUID_USAGE = {'calls': 0, 'usd': 0.0}


def ask_numbers(imgs, tokens, alter=False):
    qs = {}
    for i, t in enumerate(tokens):
        shown = t
        if alter:
            ds = [m for m in re.finditer(r'\d', t)]
            if ds: m = _rnd.choice(ds); shown = t[:m.start()] + str((int(m.group()) + 3) % 10) + t[m.end():]
        qs[f'n{i}'] = dm.noul(f'Does the number {shown} appear, exactly as written, in the table, figure or text shown in the images?')
    r, e = dm.decide('liquid', 'Page images of a research paper; a table or figure may hold the numbers.', qs, images=imgs)
    LIQUID_USAGE['calls'] += 1; LIQUID_USAGE['usd'] += float(((r or {}).get('usage') or {}).get('cost') or 0)   # the Liquid API returns usage.cost per call (2026-12-12: recorded in the manifest)
    return [((r or {}).get('answers') or {}).get(f'n{i}', {}).get('noul') for i in range(len(tokens))]


def screenshot_check(M, results):
    """For findings whose statement numbers are not in the cited pages' text, look for each number on the screenshots; also run each flagged number with one digit changed as a control (should score low)."""
    out = []
    byck = {ck: json.loads((M.dir / ck / 'picost.json').read_text(encoding='utf-8')) for ck, p in M.m['papers'].items() if (M.dir / ck / 'picost.json').exists() and not p.get('failed')}
    old = {}   # Liquid answers of an earlier run (manifest reuse_reads_from, numbers redo 2): a finding asked about the same numbers on the same screenshots is not asked again
    src = M.m.get('reuse_reads_from')
    if src and (LR.RUNS / src / 'numbers_check_screenshots.json').exists():
        for x in json.loads((LR.RUNS / src / 'numbers_check_screenshots.json').read_text(encoding='utf-8')): old[(x['paper'], x['id'], tuple(x['tokens']))] = x
    for r in results:
        if not r['not_on_cited_pages']: continue
        f = next(x for x in byck[r['paper']]['findings'] if x['id'] == r['id']); toks = list(dict.fromkeys(r['not_on_cited_pages'])); imgs = images_for(M, r['paper'], f, toks)
        if not imgs: out.append({**r, 'tokens': toks, 'found': [None] * len(toks), 'control': [None] * len(toks), 'images': []}); continue
        o = old.get((r['paper'], r['id'], tuple(toks)))
        if o and same_images(imgs, o.get('images') or []):
            out.append({**r, 'tokens': toks, 'found': o['found'], 'control': o['control'], 'images': imgs, 'reused_from': src}); continue
        out.append({**r, 'tokens': toks, 'found': ask_numbers(imgs, toks), 'control': ask_numbers(imgs, toks, alter=True), 'images': imgs})
    return out


def same_images(new, old):
    """True when two lists of image files have the same names, in order, and the same bytes (a crop that did not change)."""
    return len(new) == len(old) and all(Path(a).name == Path(b).name and Path(b).exists() and Path(a).read_bytes() == Path(b).read_bytes() for a, b in zip(new, old))


def classify(tok, found, control):
    if found is None: return 'no screenshot'
    if len(re.sub(r'\D', '', tok)) < 2: return 'too short to check by image'
    if found >= 0.5 and (control or 0) < 0.5: return 'seen on screenshot'
    if found >= 0.5: return 'unclear (a changed number also scored high)'
    return 'not found: JP check'


def _q(n, shown):
    """Liquid question for one numbers entry on a whole-table or whole-figure crop."""
    where = ' / '.join(x for x in (str(n.get('row') or '').strip(), str(n.get('column') or '').strip()) if x)
    if n.get('image_check') == 'table':
        return dm.noul(f'Does the table shown have the value {shown}, exactly as written, in the cell of row "{n.get("row", "")}" and column "{n.get("column", "")}"?')
    return dm.noul(f'Does the figure shown show the value {shown}, exactly as written (as a data label, a printed number or an axis value){" for " + where if where else ""}?')


def _alter(t):
    ds = list(re.finditer(r'\d', t))
    if not ds: return t
    m = _rnd.choice(ds); return t[:m.start()] + str((int(m.group()) + 3) % 10) + t[m.end():]


def _alter_last(t):
    '''Neon control: the last digit changed by 5 (0.90 to 0.95), the same on every run; a random digit (_alter) made the result change between runs (review 2026-12-12).'''
    ds = list(re.finditer(r'\d', t))
    if not ds: return t
    m = ds[-1]; return t[:m.start()] + str((int(m.group()) + 5) % 10) + t[m.end():]


def liquid_image_check(M, papers=None, out_dir=None):
    """Liquid reader (numbers_check.image_reader 'liquid' in config/pipeline.json; the default until 2026-12-12, now kept for comparison). Checks 4, 1 and 2 (JP, 2026-12-11): every numbers entry that stage 2 marked image_check ('figure': a figure value not in the text layer;
    'table': a table value whose cell lookup did not confirm it, cell_match False or not_located) is looked for by Liquid on the whole table or figure
    with its caption (block_images), one call per finding with one question per number, plus a control call with one digit of each number changed.
    Each answer is also written onto its numbers entry in picost.json (image_check_result, next to cell_match). A table that has no text layer
    (cell_check.image_table) is also read by Neon (table_cells_check.read_image_table; image_table_read). Liquid's usage.cost of the two calls is in cost_usd
    of the finding's first row (liquid_calls 2).
    Returns [{paper, finding, value, kind, row, column, cell_match, cell_text, images, found, control, result, liquid_calls, cost_usd}]."""
    out = []
    for ck, p in M.m['papers'].items():
        if papers and ck not in papers: continue
        f_ = M.dir / ck / 'picost.json'
        if p.get('failed') or not f_.exists(): continue
        ps = json.loads(f_.read_text(encoding='utf-8')); changed = False
        for f in ps.get('findings', []):
            ns = [n for n in f.get('numbers', []) if n.get('image_check')]
            if not ns: continue
            toks = [str(n.get('value', '')) for n in ns]
            try: imgs = block_images(M, ck, {**f, 'numbers': ns, 'spans': []}, toks, out_dir=(Path(out_dir) / ck) if out_dir else None)
            except (FileNotFoundError, RuntimeError): imgs = []
            rows = [{'paper': ck, 'finding': f['id'], 'value': n.get('value'), 'kind': n['image_check'], 'table_or_figure': n.get('table_or_figure'), 'row': n.get('row'), 'column': n.get('column'),
                     'pdf_page': n.get('pdf_page'), 'cell_match': n.get('cell_match'), 'cell_text': n.get('cell_text'), 'images': imgs} for n in ns]
            if not imgs:
                for r in rows: r.update(found=None, control=None, result='no screenshot')
                out += rows; continue
            st = 'A whole table or figure of a research paper, with its caption.'
            a, ea = dm.decide('liquid', st, {f'n{i}': _q(n, str(n.get('value'))) for i, n in enumerate(ns)}, images=imgs)
            b, eb = dm.decide('liquid', st, {f'n{i}': _q(n, _alter_last(str(n.get('value')))) for i, n in enumerate(ns)}, images=imgs)
            for i, (r, n) in enumerate(zip(rows, ns)):
                fv = (((a or {}).get('answers') or {}).get(f'n{i}') or {}).get('noul'); cv = (((b or {}).get('answers') or {}).get(f'n{i}') or {}).get('noul')
                r.update(found=fv, control=cv, error=ea or eb, result=classify(str(r['value']), fv, cv) if fv is not None else 'no answer', liquid_calls=2 if i == 0 else 0,
                         cost_usd=round(sum(float(((x or {}).get('usage') or {}).get('cost') or 0) for x in (a, b)), 6) if i == 0 else 0)   # the Liquid API returns usage.cost per call; counted once per finding
                n['image_check_result'] = {'model': 'liquid ' + dm.MODELS['liquid'], 'found': fv, 'control': cv, 'result': r['result'], 'images': [Path(x).name for x in imgs]}; changed = True   # next to cell_match in picost.json (JP, 2026-12-11)
                if (n.get('cell_check') or {}).get('image_table'):   # change 3: a table with no text layer; Neon reads the crop into cells and the same row/column lookup runs (Neon read 66 of 70 test cells right, Liquid 47 of 70; 2026-12-11)
                    rows_, res_ = TCC.read_image_table(imgs[0]); lk = TCC.locate(rows_, n.get('row'), n.get('column'), n.get('value'), can_fail=False) if rows_ else {'match': 'not_located', 'why': 'no rows read'}
                    n['image_table_read'] = {'model': 'gemini-4-neon', 'match': lk['match'], 'cell': lk.get('cell'), 'why': lk.get('why'), 'tin': res_.tin, 'tout': res_.tout}; r['image_table_read'] = n['image_table_read']
            out += rows
        if changed: f_.write_text(json.dumps(ps, indent=1, ensure_ascii=False), encoding='utf-8')
    return out


# ---- Neon reader for the stage 9 image check (JP, 2026-12-12; config/pipeline.json numbers_check)
# Each distinct table or figure (paper, page, label) is cropped once, with the next page added when the table continues there, and sent once to Neon
# (Batch API through llm_batch). Neon transcribes a table into rows and columns, or lists the numbers printed on a figure with their labels; code then looks
# each number up by row and column (table_lookup, with the row and column names of table_cells_check) or by label (figures), and compares the main number strictly (strict_compare). A number
# that Neon's reading does not confirm goes to JP. Test on 2026-12-11: Neon's transcription plus lookup got 66 of 70 known cells right and 0 wrong; Liquid 47.
import time, shutil, config as C, llm_batch as L

NCFG = C.PIPE.get('numbers_check', {})


def image_reader(): return NCFG.get('image_reader', 'neon')


TABLE_READ = ('The image{s} show{v} {label} of a research paper, with its caption{cont}. Transcribe {label} cell by cell. Return JSON only: '
              '{{"label": "{label}", "rows": [["cell", "cell", ...], ...]}} with one list per printed row, header rows first, every cell as printed '
              '(numbers exactly as written, with their signs, brackets, percent signs and decimals). Repeat a merged header cell in every column it spans; '
              'a row label printed once for several rows is repeated in each of them. Leave a cell empty ("") when it is empty in the table. Do not add, '
              'round or correct anything. Leave out other tables, figures and body text that are in the image{s}.')
FIGURE_READ = ('The image{s} show{v} {label} of a research paper, with its caption{cont}. List every number that is printed as text on {label}: data labels on '
               'bars, points, lines or cells, numbers in annotations, insets, legends or tables drawn inside the figure, and axis tick values. Return JSON only: '
               '{{"label": "{label}", "values": [{{"value": "as printed", "panel": "panel letter or empty", "series": "legend entry, group or model the number belongs to", '
               '"category": "x-axis category, row or item the number belongs to", "measure": "y-axis title or what the number measures", '
               '"kind": "data label | annotation | table in figure | legend | axis tick"}}]}}. Copy each number exactly as printed (signs, decimals, percent signs). '
               'Do not estimate values from bar heights, point positions or colours: list only numbers printed as text. Give an empty list when there are none.')


def _first_numbers(t): return [m.group(0) for m in re.finditer(r'\d[\d,]*(?:\.\d+)?|\.\d+', pp.repair_cell_text(str(t or '')).replace('−', '-'))]


def _forms(x):
    """A number's normalized forms plus its value times and divided by 100 (89% and 0.89 are the same number)."""
    out = set(pp._number_set(x))
    for v in list(out):
        try:   # only between a fraction and a percent: 0.89 and 89 (5 is not 500%, review 2026-12-12)
            f = float(v)
            if 0 < f <= 1: out.add(TCC._fmt(f * 100))
            if 1 <= f <= 100: out.add(TCC._fmt(f / 100))
        except ValueError: pass
    return out


def _norm_part(t):
    t = pp.repair_cell_text(str(t or '')).replace('−', '-').replace('–', '-').replace('—', '-')
    return re.sub(r'[\s%]', '', t).strip('±').replace(',', ';') if re.search(r'\d', t) else ''


def _parts(cell):
    '''The bracketed parts of a cell, each bound of a bracketed range or list, and what follows a ± sign.'''
    c = pp.repair_cell_text(str(cell or '')).replace('−', '-')
    out = re.findall(r'[\(\[]\s*([^\(\)\[\]]+?)\s*[\)\]]', c) + re.findall(r'±\s*(\d[\d.,]*)', c)
    return out + [y for x in list(out) for y in re.split(r'\s*[;,]\s*', x)]


def strict_compare(value, cell, pct_column=False, role=None):
    """'match' when the value's main (first) number is the cell's first number, or a percent of the cell ('12 (35.9%)' has 35.9%), and every other number of two or
    more digits in the value is also in the cell (the first percent of the cell counts as its main number: '12 (35.9%)' has 35.9); 'secondary differs' when the main number is right but an SD, CI bound or other number is not in the cell
    (the 2026-12-11 test accepted 10 of 70 controls where only that part was changed); 'main differs' otherwise; 'no number' when either side has none."""
    vn, cn = _first_numbers(value), _first_numbers(cell)
    if not vn or not cn: return 'no number'
    pc = '%' in str(value) or '%' in str(cell) or pct_column; fm = _forms if pc else (lambda x: set(pp._number_set(x)))   # 89% and 0.89 are the same number only when a percent sign or a percent column says so (0.05 is not a printed 5)
    main = set(pp._number_set(vn[0])); first = fm(cn[0])
    def neg(t):   # the first number is written with a minus sign (not a hyphen of a range: a digit before the sign)
        t = pp.repair_cell_text(str(t)).replace('\u2212', '-'); m = re.search(r'\d[\d,]*(?:\.\d+)?|\.\d+', t)
        return bool(m) and bool(re.search(r'(?<![\d.])-\s*$', t[:m.start()]))
    if main & first and neg(value) != neg(cell) and not pct_column: return 'sign differs'   # 0.16 is not -0.16 (Cheng 2026 Figure S13B)
    pm = re.search(r'(\d[\d,]*(?:\.\d+)?|\.\d+)\s*%', pp.repair_cell_text(str(cell))); pct = bool(pm) and bool(main & pp._number_set(pm.group(1)))   # the first percent of the cell: '2686/3024 (89%, 87%-90%)' has 89 (not the CI bound 87)
    if pct_column and not pct:   # a column headed '%' or 'n/N (%)': the first number in brackets is the percent ('26/85 (30.6)' has 30.6; Adam 2026 Table 3)
        pb = re.search(r'\(\s*(\d[\d,]*(?:\.\d+)?|\.\d+)', pp.repair_cell_text(str(cell))); pct = bool(pb) and bool(main & pp._number_set(pb.group(1)))
    if role and not (main & first or pct) and len(vn) == 1:   # a value the extractor names as a CI bound or SD of the cell ('ICC 95% CI lower' 0.470 in '0.556 (0.470-0.632)', Cheng 2026 Table 1): the second number for lower and SD, the last for upper
        k = {'lower': 1, 'sd': 1, 'upper': len(cn) - 1}[role]
        return 'match' if 0 < k < len(cn) and main & fm(cn[k]) else 'main differs'   # fm: scaled by 100 only with a percent sign or percent column (47 is not 0.470)
    if not (main & first or pct):
        nv = _norm_part(value)   # the value is one whole bracketed or ± part of the cell, written the same: the range '0.68–0.96' of '0.85 (0.68–0.96)', the percent 90.5 of '19 (90.5)', the SD 0.14 of '2.76(±0.14)' (Spiero 2026 Table 1, Shereefdeen 2025 Table 2, Xi 2025 Table 6)
        if nv and any(nv == _norm_part(x) for x in _parts(cell)): return 'match'
        return 'main differs'
    cs = set().union(*[fm(x) for x in cn])
    if any(len(re.sub(r'\D', '', x)) >= 2 and not (pp._number_set(x) & cs) for x in vn[1:]): return 'secondary differs'
    return 'match'


def _cont_region(page, label):
    """Area of a following page where a table continues: the 'Table N (continued)' region when the page has that caption, else from the top of the page to the
    first caption of another table or figure (the whole page when there is none)."""
    caps = pp.caption_blocks(page)
    if label and any(c['label'] == label for c in caps):
        r = TCC._region(page, label)
        if r: return {'rect': r[0], 'label': label + ' continued', 'what': 'table'}
    other = [c['rect'].y0 for c in caps if c['label'] != label and c['rect'].y0 > page.rect.y0 + 40]
    return {'rect': fitz.Rect(page.rect.x0, page.rect.y0, page.rect.x1, min(other + [page.rect.y1])), 'label': (label + ' continued') if label else 'page', 'what': 'page'}


def _caption_back(doc, pg, lab, back=5):
    """The page, from pg - 1 back to pg - back, on which a line starts with the table's label ('Table S4.', 'Table S4:', or 'S4.' when the word Table is lost
    in the text layer); None when there is none."""
    num = lab.split(' ', 1)[1] if ' ' in lab else ''
    if not num: return None
    rx = re.compile(r'^\s*(?:(?:Supplementary\s+)?Table\s*)?' + re.escape(num) + r'\s*[.:]', re.I | re.M)
    for q in range(pg - 1, max(0, pg - back - 1), -1):
        if rx.search(doc[q - 1].get_text()): return q
    return None


def crop_spec(doc, n):
    """(key, kind, label, {page: block}) of the table or figure a numbers entry names; key = (block page, label). The block is found by table_cells_check.block_for
    (cited page, then the page before and after); with no block, the whole page that has the caption (else the cited page). The next page is added when the
    table continues there: the number is cited on that page, the page has the same caption ('Table 2 (continued)'), or the table runs to the foot of its page
    and the next page does not start with a caption. None when the entry has no page."""
    kind, lab = TCC.label_kind(n.get('table_or_figure')); pg = n.get('pdf_page')
    if not pg or not 1 <= pg <= len(doc): return None
    bp, blk = TCC.block_for(doc, pg, n.get('table_or_figure') or '')
    if kind == 'table' and blk:
        r = TCC._region(doc[bp - 1], lab)
        if r and r[1] == 'caption':   # a table with no visual block, cut to its caption's column; a wide table under a narrow caption was cut off (Cheng 2026 Table 2 p8): the full page width is used
            pr = doc[bp - 1].rect; blk = {**blk, 'rect': fitz.Rect(pr.x0, blk['rect'].y0, pr.x1, blk['rect'].y1)}
    parts = {}
    if not blk:
        bp = next((q for q in (pg, pg - 1, pg + 1) if 1 <= q <= len(doc) and lab and any(c['label'] == lab for c in pp.caption_blocks(doc[q - 1]))), None)
        if bp is None and kind == 'table':   # a long table over several pages with no caption block near the cited page (Cheng 2026 Table S4: caption 'S4. Methodological ...' on p46, rows to p50): the page where it starts, and every page up to the cited one, so the header rows are seen
            bp = _caption_back(doc, pg, lab)
            if bp: parts.update({q: {'rect': doc[q - 1].rect, 'label': lab + ' continued', 'what': 'page'} for q in range(bp + 1, pg + 1)})
        bp = bp or pg
        blk = {'rect': doc[bp - 1].rect, 'label': (lab + ' page') if lab else 'page', 'what': 'page'}
    parts[bp] = blk
    if pg != bp and 1 <= pg <= len(doc): parts[pg] = _cont_region(doc[pg - 1], lab)
    q = bp + 1
    if kind == 'table' and q <= len(doc) and q not in parts and blk.get('what') != 'page':
        page, nxt = doc[bp - 1], doc[q - 1]; caps = pp.caption_blocks(nxt)
        same = any(c['label'] == lab for c in caps)
        foot = blk['rect'].y1 >= page.rect.y0 + 0.85 * page.rect.height and not any(c['rect'].y0 < nxt.rect.y0 + 0.15 * nxt.rect.height for c in caps)
        if same or foot: parts[q] = _cont_region(nxt, lab)
    return (bp, lab or f'page {bp}'), kind or 'figure', lab, parts


def collect_reads(M, papers=None, out_dir=None):
    """{read id: {paper, key, kind, label, pages, images, numbers: [(finding id, index in numbers)]}} for every numbers entry with image_check; each distinct
    (paper, page, label) is cropped once into <paper>/number_crops/ (or out_dir/<paper>). Entries whose table or figure has no page are listed under read id None."""
    reads = {}; none = []
    for ck, p in M.m['papers'].items():
        if (papers and ck not in papers) or p.get('failed'): continue
        f_ = M.dir / ck / 'picost.json'
        if not f_.exists(): continue
        ps = json.loads(f_.read_text(encoding='utf-8')); todo = [(f['id'], i, n) for f in ps.get('findings', []) for i, n in enumerate(f.get('numbers', [])) if n.get('image_check')]
        if not todo: continue
        pdf = S.ex(p['pdf']); doc = fitz.open(pdf); byk = {}
        memo = {}   # crop_spec once per (page, table or figure): finding the block runs find_tables on the page, which took about 20 minutes for 2,363 numbers of 39 papers when it ran per number (2026-12-12)
        for fid, i, n in todo:
            mk = (n.get('pdf_page'), n.get('table_or_figure'))
            if mk not in memo: memo[mk] = crop_spec(doc, n)
            sp = memo[mk]
            if not sp: none.append((ck, fid, i)); continue
            key, kind, lab, parts = sp; e = byk.setdefault(key, {'paper': ck, 'key': list(key), 'kind': kind, 'label': lab, 'parts': {}, 'numbers': []})
            for q, b in parts.items(): e['parts'].setdefault(q, b)
            e['numbers'].append((fid, i))
        doc.close(); out = (Path(out_dir) / ck) if out_dir else M.dir / ck / 'number_crops'; out.mkdir(parents=True, exist_ok=True)
        for (bp, lab), e in byk.items():
            rid = f"{ck[:40]}__p{bp}_{re.sub(r'[^A-Za-z0-9]+', '', lab)}"; imgs = []
            for q in sorted(e['parts'], key=lambda q: (q != bp, q)):
                b = e['parts'][q]; path = out / f"{re.sub(r'[^A-Za-z0-9]+', '-', lab).strip('-')}_p{q}{'' if q == bp else '_continued'}.png"
                if not path.exists():
                    d = fitz.open(pdf)
                    try: pp.crop_block(d, q, b, str(path))
                    finally: d.close()
                imgs.append(str(path))
            e['pages'] = sorted(e.pop('parts'), key=lambda q: (q != bp, q)); e['images'] = imgs; reads[rid] = e
    if none: reads[None] = {'numbers_without_page': none}
    return reads


def _prompt(e):
    k = len(e['images']); fill = dict(label=e['label'] or 'the table or figure', s='s' if k > 1 else '', v='' if k > 1 else 's',
                                      cont=('; the image(s) after the first are the following page(s), where it may continue (add those rows only when they belong to it)' if k > 1 else ''))
    return (TABLE_READ if e['kind'] == 'table' else FIGURE_READ).format(**fill)


def _parse_read(text, kind):
    try:
        t = text.strip(); j = json.loads(t[t.index('{'): t.rindex('}') + 1])
    except (ValueError, AttributeError): return None
    if kind == 'table':
        rows = j.get('rows'); return [[str(c) for c in r] for r in rows if isinstance(r, list)] if isinstance(rows, list) else None
    vals = j.get('values'); return [v for v in vals if isinstance(v, dict) and str(v.get('value', '')).strip()] if isinstance(vals, list) else None


def _jobs(reqs, batch, limit_mb=14):
    """Batch jobs for the reads: an inline Gemini batch must stay under about 19 MB, so the requests are split by the size of their images (base64 adds a third)."""
    if not batch:
        return [{'provider': L.provider_of(reqs[0].model), 'id': 'standard', 'ids': {r.id: r.id for r in reqs}, 'results': {k: vars(v) for k, v in L.run_standard(reqs).items()}}]
    out, cur, size = [], [], 0
    for r in reqs:
        b = sum(Path(x).stat().st_size for x in r.images) * 4 / 3
        if cur and size + b > limit_mb * 1e6: out.append(L.submit_batch(cur)); cur, size = [], 0
        cur.append(r); size += b
    if cur: out.append(L.submit_batch(cur))
    return out


def _results(M, jobs):
    """{request id: llm_batch.Res} of finished jobs (waits for batch jobs)."""
    live = [j for j in jobs if j['id'] != 'standard']
    if live: S.wait_jobs(M, live)
    res = {}
    for j in jobs: res.update({k: L.Res(**v) for k, v in j['results'].items()} if j['id'] == 'standard' else L.fetch_batch(j))
    return res


def neon_reads(M, reads, mode='batch', tag=''):
    """Sends every read to Neon once (Batch API in batch mode, else standard calls) and returns {read id: {'parsed', 'text', 'tin', 'tout', 'cost_usd', 'err'}}.
    The job is stored in the manifest (stage_log numbers_check.neon_job) before waiting, so a resume does not pay twice. Stops (lives_stages.Halt) before
    submitting when spent_usd plus the worst case passes cap_usd."""
    model = NCFG.get('neon_model', 'gemini-4-neon'); eff = NCFG.get('neon_effort', 'low'); mt = int(NCFG.get('neon_max_tokens', 12000)); it = int(NCFG.get('image_tokens_estimate', 2500))
    ids = [k for k in reads if k]; st0 = M.m['stage_log'].setdefault('numbers_check', {}); batch = mode == 'batch'
    st = st0.setdefault('wide_pages_round', {}) if tag else st0   # the second round (whole pages, tag '_wide') keeps its own jobs and costs
    if not ids: return {}
    reqs = [L.Req(k, model, _prompt(reads[k]), '', None, eff, mt, images=reads[k]['images']) for k in ids]
    if 'neon_job' not in st:
        tin = sum(it * len(reads[k]['images']) + 400 for k in ids); worst = L.cost(model, tin, mt * len(ids), batch); exp_ = L.cost(model, tin, 3000 * len(ids), batch)
        st.update(neon_model=model, neon_mode=mode, neon_requests=len(ids), neon_est_expected_usd=round(exp_, 3), neon_est_worst_usd=round(worst, 3), neon_started=time.strftime('%Y-%m-%d %H:%M:%S'))
        if M.m.get('spent_usd', 0) + worst > M.m.get('cap_usd', C.PIPE['limits']['cap_usd']):
            M.save(); raise S.Halt(f"numbers check: spent ${M.m.get('spent_usd', 0):.2f} + Neon worst case ${worst:.2f} would pass the ${M.m.get('cap_usd')} cap; nothing was submitted")
        if (M.dir / 'STOP').exists(): raise S.Halt('STOP file present')
        M.event(f'numbers check: {len(ids)} table and figure crops to {model} ({mode}); expected ${exp_:.2f}, worst case ${worst:.2f}')
        st['neon_job'] = _jobs(reqs, batch); M.save(); M.event(f"numbers check: {len(st['neon_job'])} Neon job(s) submitted")
    res = _results(M, st['neon_job'])
    cut = [k for k in ids if S.is_cut(res.get(k))]
    if cut:   # no cut-off (JP, 2026-11-27): a read that ran out of output budget is sent once more with the model's largest budget (a figure with hundreds of printed values)
        big = C.max_output(model, batch=batch)
        if 'neon_job_retry' not in st:
            r2 = [L.Req(k, model, _prompt(reads[k]), '', None, eff, big, images=reads[k]['images']) for k in cut]; tin2 = sum(it * len(reads[k]['images']) + 400 for k in cut); w2 = L.cost(model, tin2, big * len(cut), batch)
            paid = sum(L.cost(model, x.tin, x.tout, batch) for x in res.values() if x)   # this round is not in spent_usd yet (review 2026-12-12)
            if M.m.get('spent_usd', 0) + paid + w2 > M.m.get('cap_usd', C.PIPE['limits']['cap_usd']): M.event(f'numbers check: {len(cut)} cut-off read(s) not retried (worst case ${w2:.2f} would pass the cap); their numbers go to JP')
            else:
                M.event(f'numbers check: {len(cut)} read(s) cut off at {mt} tokens, sent again with {big}')
                st['neon_job_retry'] = _jobs(r2, batch); M.save()
        if 'neon_job_retry' in st:
            res2 = _results(M, st['neon_job_retry'])
            for k in cut:
                a, b2 = res[k], res2.get(k)
                if b2: res[k] = L.Res(k, b2.ok, b2.text, a.tin + b2.tin, a.tout + b2.tout, b2.finish, b2.err, cache_read=a.cache_read + b2.cache_read)   # both rounds are paid
    out = {}
    for k in ids:
        x = res.get(k) or L.Res(k, False, err='no result'); c = L.cost(model, x.tin, x.tout, batch)
        out[k] = {'parsed': _parse_read(x.text, reads[k]['kind']) if x.ok else None, 'text': x.text, 'tin': x.tin, 'tout': x.tout, 'cache_read': x.cache_read, 'cost_usd': round(c, 6), 'err': x.err, 'finish': x.finish}
    spent = sum(v['cost_usd'] for v in out.values())
    if not st.get('neon_counted'): M.m['spent_usd'] = round(M.m.get('spent_usd', 0) + spent, 4); st['neon_counted'] = True   # a resume does not count it twice
    st.update(neon_actual_usd=round(spent, 4), neon_tokens_in=sum(v['tin'] for v in out.values()), neon_tokens_out=sum(v['tout'] for v in out.values()), neon_cached_tokens=sum(v['cache_read'] for v in out.values()), neon_ended=time.strftime('%Y-%m-%d %H:%M:%S'),
              neon_failed=[k for k, v in out.items() if v['parsed'] is None]); M.save()
    return out


def _fig_label_text(n): return ' '.join(str(n.get(k) or '') for k in ('row', 'column', 'label'))


def figure_lookup(values, n):
    """{'match', 'value', 'labels', 'score', 'why'} for one figure number in Neon's list of printed values. True when a printed value (not an axis tick)
    passes strict_compare and its labels (panel, series, category, measure) match the entry's row, column and label (table_cells_check.score at least
    MIN_SCORE; an entry without labels takes the only printed value that matches). 'not_located' otherwise; a figure value is never called wrong by this check."""
    hits = [v for v in values if str(v.get('kind', '')).lower() != 'axis tick' and strict_compare(n.get('value'), v.get('value')) == 'match']
    if not hits: return {'match': 'not_located', 'why': 'no printed value on the figure equals the number' + (' (only an axis tick does)' if any(strict_compare(n.get('value'), v.get('value')) == 'match' for v in values) else '')}
    want = _fig_label_text(n).strip()
    lab = lambda v: ' '.join(str(v.get(k) or '') for k in ('panel', 'series', 'category', 'measure')).strip()
    if not want: return ({'match': True, 'value': hits[0].get('value'), 'labels': lab(hits[0]), 'why': 'entry has no labels; one printed value matches'} if len(hits) == 1 else {'match': 'not_located', 'why': f'entry has no labels and {len(hits)} printed values match'})
    sc = sorted(((max(TCC.score(want, lab(v)), max((TCC.score(str(n.get(k) or ''), lab(v)) for k in ('row', 'column', 'label') if n.get(k)), default=0)), v) for v in hits), key=lambda x: -x[0])
    s, v = sc[0]
    if s >= TCC.MIN_SCORE: return {'match': True, 'value': v.get('value'), 'labels': lab(v), 'score': round(s), 'why': ''}
    return {'match': 'not_located', 'value': v.get('value'), 'labels': lab(v), 'score': round(s), 'why': f'the value is printed on the figure but under other labels (best label score {s:.0f})'}


def table_lookup(rows, n):
    """Row and column lookup on Neon's transcription (table_cells_check's header, row and column matching), judged by strict_compare instead of
    table_cells_check.value_matches: a cell of a transcription is separated by Neon, so a cell with many numbers ('2686/3024 (89%, 87%-90%)') is a real cell
    and not a sign of merged columns. match True when one of the tied candidate cells passes strict_compare, or the number is printed in the label of the
    row found (a section row such as 'PRISMA (27 items x 112 publications)'); False when exactly one cell is a candidate, both labels agree strongly
    (table_cells_check.strong) and its main number differs; 'not_located' otherwise. Both orientations are tried (row label among the column headers)."""
    if not rows: return {'match': 'not_located', 'why': 'no table rows'}
    if not str(n.get('row') or '').strip() and not str(n.get('column') or '').strip(): return {'match': 'not_located', 'why': 'no row and no column label'}
    rows = [[c if (j == 0 or len({x.strip() for x in r if x.strip()}) > 1) else '' for j, c in enumerate(r)] for r in ([str(c or '') for c in r] for r in rows)]   # a section row whose merged cell Neon repeated in every column ('Ternary analysis' x 9, Cheng 2026 Table 2) keeps its first cell only
    header, body = TCC.split_table(rows); width = max(len(r) for r in rows)
    while len(header) > 1 and header[0] and header[0][0].strip() and not any(c.strip() for c in header[0][1:]): body.insert(0, header.pop(0))   # a section row above the column headers ('Preliminary Analysis', Cheng 2026 Table S8) names the rows below it
    while header and len(header) > 1 and header[-1] and header[-1][0].strip() and not any(c.strip() for c in header[-1][1:]): body.insert(0, header.pop())   # a section row right above the first body row ('PRISMA (27 items ...)', Woelfle 2024 Table 2) is a row group, not a header
    cols = TCC._column_names(header, width); rnames = TCC._row_names(body); value = n.get('value')
    subh = {}; leaves = {}; pad = lambda r: [str(r[j]) if j < len(r) else '' for j in range(width)]
    cur = TCC._column_names(header, width); leaf = pad(header[-1]) if header else [''] * width   # a row of labels only, inside the body (a second header such as 'Reviewers | Accuracy | Class | Precision ...' under 'Ternary analysis', Cheng 2026 Table 2): the rows below it take their column names from it
    for i, r in enumerate(body):
        if sum(1 for c in r if c.strip()) >= 3 and len({c.strip() for c in r if c.strip()}) >= 3 and not any(TCC._numeric(c) for c in r[1:] if c.strip()): cur = TCC._column_names([r], width); leaf = pad(r)
        subh[i] = cur; leaves[tuple(cur)] = leaf
    def names(i):   # the row label, with its section, and with the section's short name ('AMSTAR' for 'AMSTAR (11 items x 112 publications)') before or after it
        a, b = rnames[i]; g = b[:-len(a)].strip() if a and b.endswith(a) and b != a else ''; sg = re.split(r'\s*[(:]', g)[0].strip() if g else ''
        a2 = re.sub(r'([A-Za-z])(\d)', r'\1 \2', a.split(':')[0]).strip()   # 'Study1: Effectiveness of ...' is row 'Study 1' (Cheng 2026 Table S4)
        tx = ' '.join(c for c in body[i][1:] if c.strip() and not TCC._numeric(c) and c.strip() not in a)   # text cells after the label ('Low risk' in the Class column of row 'LLM-1', Cheng 2026 Table 2)
        return [x for x in dict.fromkeys((a, b, (a + ' ' + sg) if sg else '', (sg + ' ' + a) if sg else '', a2, (sg + ' ' + a2) if sg else '', (a + ' ' + tx) if tx else '', (sg + ' ' + a + ' ' + tx) if (tx and sg) else '')) if x]
    def best_rows(rl):
        sc = [(max(TCC.score(rl, x) for x in names(i)), i) for i in range(len(body))]; top = max((v for v, _ in sc), default=0)
        return ([i for v, i in sc if v >= top - 3] if top >= TCC.MIN_SCORE else []), top

    def look(rl, cl):
        ri, rs = best_rows(rl) if str(rl or '').strip() else (list(range(len(body))) if len(body) == 1 else [], 0)
        if not ri: return ri, [], rs, 0
        if not str(cl or '').strip(): return ri, [j for j in range(width) if any(j < len(body[i]) and TCC._numeric(body[i][j]) for i in ri)], rs, 0
        best_ = ([], [], 0)
        rsc = {i: max(TCC.score(rl, x) + 0.05 * TCC.fuzz.ratio(TCC._n(rl), TCC._n(x)) for x in names(i)) for i in ri}; bk = -1   # plain ratio breaks ties of the subset score ('Ternary LLM-1 Low risk' is nearer 'Ternary analysis LLM-1 Low risk' than 'LLM-1')
        for hk in dict.fromkeys(tuple(subh[i]) for i in ri):   # tied rows under different headers (LLM-1 under the binary and the ternary header, Cheng 2026 Table 2): the header whose column and rows match best together
            ci, cs = TCC._best([(c, l) for c, l in zip(hk, leaves[hk])], cl)   # the full header and its lowest row alone ('TN' under 'LLM-1 vs LLM-2 ... TN')
            g = [i for i in ri if tuple(subh[i]) == hk]
            if ci and cs + max(rsc[i] for i in g) > bk: best_ = (g, ci, cs); bk = cs + max(rsc[i] for i in g)
        if not best_[1]: return ri, [], rs, 0
        return best_[0], best_[1], rs, best_[2]
    tries = [(n.get('row'), n.get('column'), False), (n.get('column'), n.get('row'), True)]; best = None
    for rl, cl, sw in tries:
        ri, ci, rs, cs = look(rl, cl)
        if ri:
            labcol = not ci or 0 in ci   # the number is looked for in a row label only when the column named is the label column (the first, 'Rater') or none was found; a label such as '(3) Combined LLMs' starts like a number, so the cell test cannot tell
            top_r = max(max(TCC.score(rl, x) for x in names(i)) for i in ri); vt = re.sub(r'\s+', '', pp.repair_cell_text(str(value or '')).rstrip('%'))
            lab = [i for i in ri if labcol and vt and max(TCC.score(rl, x) for x in names(i)) >= top_r and re.search(r'(?<![\d.])' + re.escape(vt) + r'(?![\d])', re.sub(r'\s+', '', rnames[i][0]))]   # the value as written ('5/9') in the row's own label, best-scoring row only
            if lab and not ci: return {'match': True, 'cell': rnames[lab[0]][1], 'row_found': rnames[lab[0]][1], 'column_found': '', 'score': [round(rs), round(cs)], 'swapped': sw, 'why': 'number printed in the row label'}
        if not ri or not ci:
            best = best or {'match': 'not_located', 'why': ('row not found' if not ri else 'column not found') + f' (best row score {rs:.0f}, column {cs:.0f})', 'rows': len(body), 'columns': width}
            continue
        cells = [(i, j, body[i][j]) for i in ri for j in ci if j < len(body[i])]
        if not cells: best = best or {'match': 'not_located', 'why': 'the row is shorter than the column position'}; continue
        info = lambda i, j, c: {'cell': c, 'row_found': rnames[i][1], 'column_found': subh[i][j], 'score': [round(rs), round(cs)], 'swapped': sw}
        if len(cells) > 1:   # keep the cells whose row and column labels together score best (within 1 point): tied rows of other sections (PRISMA, AMSTAR) and tied columns are dropped
            sc = {(i, j): max(TCC.score(rl, x) for x in names(i)) + (TCC.score(cl, subh[i][j]) if str(cl or '').strip() else 0) for i, j, _ in cells}; top = max(sc.values())
            cells = [x for x in cells if sc[(x[0], x[1])] >= top - 1]
        lb = ' '.join(str(n.get(k) or '') for k in ('label', 'row', 'column')).lower(); role = 'lower' if re.search(r'\blower\b', lb) else 'upper' if re.search(r'\bupper\b', lb) else 'sd' if re.search(r'\b(sd|standard deviation)\b', lb) else None
        res = [(i, j, c, strict_compare(value, c, '%' in subh[i][j], role)) for i, j, c in cells]
        vt_ = re.sub(r'\s+', '', pp.repair_cell_text(str(value or '')))
        res = [(i, j, c, 'match' if (w == 'main differs' and len(c) > 40 and not TCC._numeric(c) and vt_ and re.search(r'(?<![\d.])' + re.escape(vt_) + r'(?![\d])', re.sub(r'\s+', '', pp.repair_cell_text(c)))) else w) for i, j, c, w in res]   # a prose cell that states the number ('... the interrater reliability ... was 0.91', Cheng 2026 Table S4)
        hit = next((x for x in res if x[3] == 'match'), None)
        if hit: return {'match': True, **info(*hit[:3]), 'why': ''}
        if lab: return {'match': True, 'cell': rnames[lab[0]][1], 'row_found': rnames[lab[0]][1], 'column_found': subh[ri[0]][ci[0]], 'score': [round(rs), round(cs)], 'swapped': sw, 'why': 'number printed in the row label'}
        i, j, c, why = res[0]; rl_, cl_ = (rl, cl)
        if len(cells) == 1 and why in ('main differs', 'secondary differs') and len(re.sub(r'\D', '', str(value or ''))) >= 2 and any(TCC.strong(rl_, x) for x in rnames[i] if x) and TCC.strong(cl_, subh[i][j]):
            return {'match': False, **info(i, j, c), 'why': f'value not in the named cell ({why})'}
        if best is None or not best.get('cell'): best = {'match': 'not_located', **info(i, j, c), 'why': f'{len(cells)} candidate cell(s), none has the value ({why} in the first); labels not strong enough to call it wrong' if len(cells) > 1 or why not in ('main differs', 'secondary differs') else f'value not in the cell found ({why}); labels not strong enough to call it wrong'}
    return best


NEON_OK = 'confirmed by Neon'
NEON_JP = 'not confirmed: JP check'


def reuse_reads(M, reads):
    """Neon reads of an earlier run that can stand for this run's reads at no cost (manifest reuse_reads_from, numbers redo 2, JP 2026-12-12): same read id,
    and every crop image of the read has the same name and the same bytes in the earlier run's <paper>/number_crops/. The stored transcription is used as it
    was kept there (a whole-pages second-round read included; its page images are copied into this run). Returns {read id: result as neon_reads gives it}."""
    src = M.m.get('reuse_reads_from'); out = {}
    if not src: return out
    for rid, e in reads.items():
        od = LR.RUNS / src / e['paper']; of = od / 'number_reads' / f'{rid.split("__", 1)[1]}.json'
        if not of.exists() or not same_images(e['images'], [od / 'number_crops' / Path(x).name for x in e['images']]): continue
        o = json.loads(of.read_text(encoding='utf-8')); imgs = [str(Path(e['images'][0]).parent / x) for x in o.get('images') or []]
        if o.get('round') == 'whole pages':
            for x in o.get('images') or []:
                if not (Path(e['images'][0]).parent / x).exists(): shutil.copy2(od / 'number_crops' / x, Path(e['images'][0]).parent / x)
            e['images'] = imgs; e['pages'] = o.get('pages') or e['pages']
        out[rid] = {'parsed': o.get('parsed'), 'text': o.get('raw_text'), 'tin': 0, 'tout': 0, 'cache_read': 0, 'cost_usd': 0.0, 'err': o.get('err'), 'finish': None,
                    'round': f"{o.get('round', 'crop')} (reused from {src})", 'reused_from': src}
    return out


def neon_image_check(M, papers=None, out_dir=None, mode=None):
    """Neon reader (default, JP 2026-12-12). Returns one row per numbers entry with image_check, as liquid_image_check does, with reader, read_id, transcribed
    (the cell or printed value Neon gave), row_found / column_found or labels, match (True, False or 'not_located'), control_rejected (the same lookup with one
    digit of the value changed must not match), result ('confirmed by Neon' or 'not confirmed: JP check') and cost_usd (the read's cost shared equally among
    its numbers). The result is also written onto the numbers entry in picost.json (image_check_result). Neon's transcriptions are kept in
    <paper>/number_reads/<read id>.json."""
    mode = mode or M.m.get('mode', 'batch'); reads = collect_reads(M, papers, out_dir); nopage = (reads.pop(None, None) or {}).get('numbers_without_page', [])
    reused = reuse_reads(M, reads)
    got = neon_reads(M, {k: v for k, v in reads.items() if k not in reused}, mode); got.update(reused); model = NCFG.get('neon_model', 'gemini-4-neon'); out = []; byck = {}
    st_ = M.m['stage_log'].setdefault('numbers_check', {}); st_['neon_reads_reused'] = len(reused); st_['neon_reads_total'] = len(reads); M.save()
    nums = {}   # the numbers entries of each read, for the lookups that choose the second round
    for ck in {e['paper'] for e in reads.values()}:
        fs = {f['id']: f for f in json.loads((M.dir / ck / 'picost.json').read_text(encoding='utf-8')).get('findings', [])}
        for k, e in reads.items():
            if e['paper'] == ck: nums[k] = [fs[fid]['numbers'][i] for fid, i in e['numbers']]
    def n_ok(kind, parsed, ns): return sum((table_lookup(parsed, n) if kind == 'table' else figure_lookup(parsed, n))['match'] is True for n in ns) if parsed else 0
    def n_nl(kind, parsed, ns): return sum((table_lookup(parsed, n) if kind == 'table' else figure_lookup(parsed, n))['match'] == 'not_located' for n in ns) if parsed else 0
    redo = [k for k, g in got.items() if k not in reused and (g.get('parsed') == [] or g.get('parsed') and (lambda nl: nl >= 2 and nl * 3 >= len(nums[k]))(n_nl(reads[k]['kind'], g['parsed'], nums[k])))]   # a reused read is not read again on whole pages (it costs nothing only as it was)
    wj = M.m['stage_log'].get('numbers_check', {}).get('wide_pages_round', {}).get('neon_job')
    if wj: redo = [k for k in got if any(k in j['ids'] for j in wj)]   # a resume keeps the reads that were sent, even if a lookup rule changed since
    if redo:   # second round on whole pages (2026-12-12 redo): a crop that missed the table gives no rows (caption under the table, Jiang 2025 Table 3 p10; caption at the page foot and the table on the next page, Shereefdeen 2025 Table 3 p5), and a crop that cut off the spanning header rows leaves columns unfound (Wadden 2020 Table 4: 'Sentence-level' above P, R, F1). Pages: the block page, the cited pages and the page after. The transcription that confirms more numbers is kept; both rounds are paid.
        wide = {}
        for k in redo:
            e = reads[k]; d = fitz.open(S.ex(M.m['papers'][e['paper']]['pdf']))
            try:
                cited = {n.get('pdf_page') for n in nums[k]} - {None}
                pages = sorted(q for q in ({e['key'][0]} | cited | {max(cited | {e['key'][0]}) + 1}) if 1 <= q <= len(d))
                imgs = []
                for q in pages:
                    path = Path(e['images'][0]).parent / f"{re.sub(r'[^A-Za-z0-9]+', '-', e['label'] or 'page').strip('-')}_p{q}_wholepage.png"
                    if not path.exists(): pp.crop_block(d, q, {'rect': d[q - 1].rect, 'label': 'page', 'what': 'page'}, str(path))
                    imgs.append(str(path))
            finally: d.close()
            wide[k] = {**e, 'images': imgs, 'pages': pages}
        g2 = neon_reads(M, wide, mode, tag='_wide')
        for k, g in g2.items():
            paid = dict(cost_usd=round(g['cost_usd'] + got[k]['cost_usd'], 6), tin=g['tin'] + got[k]['tin'], tout=g['tout'] + got[k]['tout'], cache_read=g.get('cache_read', 0) + got[k].get('cache_read', 0))
            if g.get('parsed') and n_ok(reads[k]['kind'], g['parsed'], nums[k]) > n_ok(reads[k]['kind'], got[k].get('parsed'), nums[k]):
                reads[k] = wide[k]; got[k] = {**g, **paid, 'round': 'whole pages'}
            else: got[k] = {**got[k], **paid, 'round': 'crop (whole pages read too, not better)'}
    for rid, e in reads.items():
        g = got.get(rid) or {}; d = M.dir / e['paper'] / 'number_reads'; d.mkdir(parents=True, exist_ok=True)
        (d / f'{rid.split("__", 1)[1]}.json').write_text(json.dumps({'read_id': rid, 'kind': e['kind'], 'label': e['label'], 'pages': e['pages'], 'images': [Path(x).name for x in e['images']], 'model': model,
                                                                     'parsed': g.get('parsed'), 'raw_text': g.get('text'), 'tin': g.get('tin'), 'tout': g.get('tout'), 'cache_read': g.get('cache_read'), 'cost_usd': g.get('cost_usd'), 'err': g.get('err'), 'round': g.get('round', 'crop')}, indent=1, ensure_ascii=False), encoding='utf-8')
        for fid, i in e['numbers']: byck.setdefault(e['paper'], {}).setdefault((fid, i), (rid, e, g, len(e['numbers'])))
    for ck in {x[0] for x in nopage}: byck.setdefault(ck, {})
    for ck, items in byck.items():
        f_ = M.dir / ck / 'picost.json'; ps = json.loads(f_.read_text(encoding='utf-8'))
        for f in ps.get('findings', []):
            for i, n in enumerate(f.get('numbers', [])):
                if not n.get('image_check'): continue
                r = {'paper': ck, 'finding': f['id'], 'value': n.get('value'), 'kind': n['image_check'], 'table_or_figure': n.get('table_or_figure'), 'row': n.get('row'), 'column': n.get('column'),
                     'pdf_page': n.get('pdf_page'), 'cell_match': n.get('cell_match'), 'cell_text': n.get('cell_text'), 'reader': model}
                if (f['id'], i) not in items:
                    r.update(images=[], read_id=None, match='not_located', result=NEON_JP, why='no page for the table or figure', cost_usd=0)
                else:
                    rid, e, g, k = items[(f['id'], i)]; parsed = g.get('parsed')
                    r.update(images=e['images'], read_id=rid, read_pages=e['pages'], cost_usd=round((g.get('cost_usd') or 0) / k, 6))
                    if parsed is None: r.update(match='not_located', result=NEON_JP, why='Neon gave no readable transcription' + (f" ({g.get('err')})" if g.get('err') else ''))
                    else:
                        lk = table_lookup(parsed, n) if e['kind'] == 'table' else figure_lookup(parsed, n)
                        ctl = table_lookup(parsed, {**n, 'value': _alter_last(str(n.get('value')))}) if e['kind'] == 'table' else figure_lookup(parsed, {**n, 'value': _alter_last(str(n.get('value')))})
                        r.update(match=lk['match'], transcribed=lk.get('cell', lk.get('value')), row_found=lk.get('row_found'), column_found=lk.get('column_found'), labels=lk.get('labels'), why=lk.get('why'),
                                 control_rejected=ctl['match'] is not True)
                        r['result'] = NEON_OK if lk['match'] is True and r['control_rejected'] else NEON_JP
                        if lk['match'] is True and not r['control_rejected']: r['why'] = 'a copy with one digit changed also matched'
                n['image_check_result'] = {k: r.get(k) for k in ('reader', 'read_id', 'match', 'transcribed', 'row_found', 'column_found', 'labels', 'control_rejected', 'result', 'why', 'cost_usd')}
                n['image_check_result']['images'] = [Path(x).name for x in r.get('images') or []]
                out.append(r)
        f_.write_text(json.dumps(ps, indent=1, ensure_ascii=False), encoding='utf-8')
    return out


def image_check(M, papers=None, out_dir=None, mode=None):
    """Stage 9 image check of the numbers stage 2 marked image_check; the reader is numbers_check.image_reader in config/pipeline.json ('neon' default, 'liquid')."""
    if image_reader() == 'liquid': return liquid_image_check(M, papers, out_dir)
    return neon_image_check(M, papers, out_dir, mode)


JP_RESULTS = {'not found: JP check', NEON_JP}


def run_numbers_check(M):
    """Pipeline step (after verification): statement numbers that are not in the text of the cited pages are looked up on the screenshots by Liquid (screenshot_check);
    numbers that stage 2 marked image_check are read on their whole table or figure by the reader of config numbers_check (Neon by default). What is not
    confirmed goes to JP. Writes numbers_check.json in the run folder; times and costs go to the manifest's stage_log numbers_check."""
    st = M.m['stage_log'].setdefault('numbers_check', {}); st['started'] = st.get('started') or time.strftime('%Y-%m-%d %H:%M:%S'); M.save()
    res = []
    for ck, p in M.m['papers'].items(): res += check(M, ck, p)
    t0 = time.time(); sc_f = M.dir / 'numbers_check_screenshots.json'
    if sc_f.exists(): out = json.loads(sc_f.read_text(encoding='utf-8'))   # a resume does not ask Liquid again
    else:
        LIQUID_USAGE.update(calls=0, usd=0.0); out = screenshot_check(M, res)
        for x in out: x['result'] = [classify(t, f, c) for t, f, c in zip(x['tokens'], x['found'], x['control'])]
        sc_f.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
    if LIQUID_USAGE['calls']: st['screenshot_check_seconds'] = round(time.time() - t0); st['screenshot_check_liquid_calls'] = LIQUID_USAGE['calls']; st['screenshot_check_liquid_usd'] = round(LIQUID_USAGE['usd'], 4)
    img = image_check(M)   # figure values and table values the cell lookup left (JP, 2026-12-11); reader Neon since 2026-12-12
    (M.dir / 'numbers_check.json').write_text(json.dumps({'checked_findings': len(res), 'flagged': out, 'image_reader': image_reader(), 'image_checked': img}, indent=1, ensure_ascii=False), encoding='utf-8')
    st.update(status='done', ended=time.strftime('%Y-%m-%d %H:%M:%S'), findings=len(res), flagged=len(out), numbers_for_jp=sum(r == 'not found: JP check' for x in out for r in x['result']), image_reader=image_reader(),
              image_checked=len(img), image_check_cost_usd=round(sum(x.get('cost_usd') or 0 for x in img), 4), image_not_found=sum(x['result'] in JP_RESULTS for x in img),
              image_confirmed=sum(x['result'] in (NEON_OK, 'seen on screenshot') for x in img), statement_check_numbers=sum(len(x.get('statement_check_numbers') or []) for x in res),
              screenshot_check_reused=sum(1 for x in out if x.get('reused_from'))); M.save()
    return out
