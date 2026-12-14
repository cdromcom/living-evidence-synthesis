#!/usr/bin/env python3
"""Recompute reported numbers from other reported numbers, by code only (idea 6; JP, 2026-12-11). No model call, no network.

  python3 number_recheck.py [RUN ...]       default: every paper in runs/2026-*/ (latest run per paper); prints a summary, writes provenance/number-recheck.json
  python3 number_recheck.py --paper KEY     one paper (its latest run), with every check printed

Where values are looked for (each result records its source):
  statement   the finding statements in RUN/<paper>/picost.json (the extractor's wording, so an inconsistency here can be an extraction error)
  pdf_text    sentences of the PDF text layer (PyMuPDF; line-number lines of preprints removed)
  pdf_table   tables of every page (pdf_pages.table_cells, cells repaired)
Checks:
  f1_from_pr      F1 = 2PR / (P + R), from precision and recall in the same table row (or column, when metrics are rows) or the same sentence
  from_counts     precision, recall, F1, accuracy, specificity and Cohen's kappa from TP, FP, FN, TN in the same row or sentence
  pct_from_counts k/n (p%), 'k of n (p%)', 'p% (k/n)' written out; 'k (p%)' with the column's 'n = N' header; 'k (p%)' lists in one sentence that share a denominator
  pct_sum_100     the percentages of a set of 'k (p%)' parts whose counts add up to the total should add up to about 100
  group_n_sum     group sizes in table headers ('n = 80', 'n = 77') against the header of a Total or Overall column; integer cells above a Total row against that row
Tolerance (stated): each reported value stands for an interval of one unit in its last printed digit on each side (0.65 -> 0.64 to 0.66; 28.7% -> 28.6 to 28.8), which covers both rounding
and truncation. A recomputed value is consistent when the interval it can take, given the intervals of its inputs, overlaps the reported value's interval. For pct_sum_100 the sum may differ
from 100 by one unit per part. Counts are exact integers.
Not checkable (counted, not judged): an F1 next to macro-, weighted- or averaged precision and recall (the F1 of averages is not the average of F1s); values given as mean (SD) or mean +/- SD
over runs or folds; a metric without its inputs. Every inconsistency is a candidate for JP to check on the page, not a proven error: a header can be misread, and a denominator can differ
between rows (missing data)."""
import glob, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fitz, pdf_pages as pp

PIPE = Path(__file__).resolve().parents[1]
OUT = PIPE / 'provenance' / 'number-recheck.json'
AVG = re.compile(r'macro|weighted|\bavg\b|average|averaged|\bmean\b', re.I)
NUM = r'(\d+(?:\.\d+)?|\.\d+)'


def ex(p): return str(Path(p).expanduser())


_ALL = None


def locate_pdf(p, ck):
    """(path, note) of the PDF a run used. Some PDFs moved after the run (14 of 41 on 2026-12-11): the file with the manifest's sha256 is looked for under the vault and Zotero storage,
    then a file with the same name (note 'same name, different file': page numbers may differ)."""
    global _ALL
    if os.path.exists(ex(p['pdf'])): return ex(p['pdf']), ''
    import hashlib
    if _ALL is None: _ALL = glob.glob(str(PIPE.parent / 'sysrev' / '**' / '*.pdf'), recursive=True) + glob.glob(str(Path.home() / 'Zotero' / 'storage' / '**' / '*.pdf'), recursive=True)
    au = ck.split('-')[0].lower(); cands = [x for x in _ALL if os.path.basename(x).lower().startswith(au)]
    for x in cands:
        if hashlib.sha256(open(x, 'rb').read()).hexdigest() == p.get('sha256'): return x, 'moved (same sha256)'
    same = [x for x in cands if os.path.basename(x) == os.path.basename(p['pdf']) and 'archive' not in x.lower()]
    return (same[0], 'same name, different file (page numbers may differ)') if same else (None, 'PDF not found')


def latest_runs():
    """{paper folder name: run folder} for the latest run of each paper in runs/2026-*/ (folder names sort by date)."""
    out = {}
    for f in sorted(glob.glob(str(PIPE / 'runs' / '2026-*' / '*' / 'picost.json'))): out[Path(f).parent.name] = Path(f).parent.parent
    return out


# ---------------------------------------------------------------- values with their rounding interval
def val(s):
    """(value, unit of the last digit, is_percent) of the first number in a string, or None. '0.65 (0.60-0.70)' -> 0.65; '0.66 (0.03)' and '0.66 +/- 0.03' -> None (mean and SD)."""
    s = (s or '').replace('−', '-').replace(',', '').strip()
    if re.search(r'±|\+/-', s) or re.match(r'^-?' + NUM + r'%?\s*\(\s*' + NUM + r'\s*\)\s*$', s): return 'sd'
    m = re.match(r'^\s*-?' + NUM + r'\s*(%?)', s)
    if not m: return None
    t = m.group(1); dec = len(t.split('.')[1]) if '.' in t else 0
    return float(t), 10 ** -dec, bool(m.group(2))


def iv(v, u): return (v - u, v + u)


def overlap(a, b, eps=1e-9): return a[0] <= b[1] + eps and b[0] <= a[1] + eps


def f1_range(p, r):
    lo = [2 * a * b / (a + b) if a + b > 0 else 0 for a in (p[0],) for b in (r[0],)][0]; hi = 2 * p[1] * r[1] / (p[1] + r[1]) if p[1] + r[1] > 0 else 0
    return (max(lo, 0), hi)   # F1 rises with P and with R, so the corners give the range


def scale(vals):
    """Put precision, recall and F1 on one scale (0 to 1): a set where any value is above 1 is read as percentages."""
    pct = any(v[0] > 1.0 for v in vals.values())
    return {k: ((v[0] / 100, v[1] / 100) if pct else (v[0], v[1])) for k, v in vals.items()}


def check_f1(P, R, F, where):
    s = scale({'p': P, 'r': R, 'f': F}); p, r, f = iv(*s['p']), iv(*s['r']), iv(*s['f'])
    p = (max(p[0], 0), min(p[1], 1)); r = (max(r[0], 0), min(r[1], 1)); rng = f1_range(p, r)
    calc = 2 * s['p'][0] * s['r'][0] / (s['p'][0] + s['r'][0]) if s['p'][0] + s['r'][0] else 0
    k = 100 if any(v[0] > 1 for v in (P, R, F)) else 1
    out = {'check': 'f1_from_pr', **where, 'reported': f'F1 {F[0]:g} (P {P[0]:g}, R {R[0]:g})', 'recomputed': f'{calc * k:.4g}', 'status': 'consistent' if overlap(rng, f) else 'inconsistent'}
    if out['status'] == 'inconsistent' and f[1] < min(p[0], r[0]): out['note'] = 'F1 below both P and R: typical of a macro or per-item average of F1 reported without the word macro, not of a copying error'
    return out


def check_counts(c, metrics, where):
    """Metrics recomputed from TP, FP, FN, TN (exact integers)."""
    tp, fp, fn, tn = (c.get(k) for k in ('tp', 'fp', 'fn', 'tn')); out = []
    calc = {}
    if tp is not None and fp is not None and tp + fp: calc['precision'] = tp / (tp + fp)
    if tp is not None and fn is not None and tp + fn: calc['recall'] = tp / (tp + fn)
    if 'precision' in calc and 'recall' in calc and calc['precision'] + calc['recall']: calc['f1'] = 2 * calc['precision'] * calc['recall'] / (calc['precision'] + calc['recall'])
    if None not in (tp, fp, fn, tn):
        n = tp + fp + fn + tn
        if n: calc['accuracy'] = (tp + tn) / n; po = calc['accuracy']; pe = ((tp + fp) * (tp + fn) + (fn + tn) * (fp + tn)) / n / n; calc['kappa'] = (po - pe) / (1 - pe) if pe != 1 else None
        if tn + fp: calc['specificity'] = tn / (tn + fp)
    for k, v in metrics.items():
        if k not in calc or calc[k] is None: continue
        x, u, _ = v; pct = x > 1; rep = iv(x / 100 if pct else x, u / 100 if pct else u)
        out.append({'check': 'from_counts', **where, 'reported': f'{k} {x:g} (TP {tp}, FP {fp}, FN {fn}, TN {tn})', 'recomputed': f'{calc[k] * (100 if pct else 1):.4g}', 'status': 'consistent' if overlap((calc[k], calc[k]), rep) else 'inconsistent'})
    return out


def punit(t):
    """Unit of the last digit of a printed percentage; trailing zeros after the point do not count (84.60% is read as 84.6%, a common padding of a one-decimal value)."""
    t = t.rstrip('0').rstrip('.') if '.' in t else t
    return 10 ** -(len(t.split('.')[1]) if '.' in t else 0)


def check_pct(k, n, p, u, where, how):
    if not n: return None
    calc = 100 * k / n
    return {'check': 'pct_from_counts', **where, 'how': how, 'reported': f'{k}/{n} = {p:g}%', 'recomputed': f'{calc:.2f}%', 'status': 'consistent' if overlap((calc, calc), iv(p, u)) else 'inconsistent'}


# ---------------------------------------------------------------- sentences (statements and PDF text)
METRIC_RX = {
    'precision': r'precision|\bPPV\b|positive predictive value',
    'recall': r'recall|sensitivity',
    'f1': r'\bF1(?:[- ]score)?\b|\bF-?score\b|\bF-?measure\b',
    'accuracy': r'accuracy',
    'specificity': r'specificity',
    'kappa': r'kappa|κ',
}
COUNT_RX = {k: r'\b' + k.upper() + r's?\b\s*(?:=|:|of)?\s*(\d[\d,]*)\b' for k in ('tp', 'fp', 'fn', 'tn')}
LINK = r'[^\d.;]{0,25}?(?:of|=|:|was|were|is|at|reached|achieved)?\s*'


def metric_vals(s):
    """{metric: (value, unit, is_percent)} for metrics named once in a sentence, or 'many'. Two word orders: 'precision of 0.80' and '0.80 precision'; the second is used when it
    finds at least two metrics (lists such as '0.3777 Precision, 0.3187 Recall, 0.3231 F1')."""
    def collect(form):
        out = {}
        for k, rx in METRIC_RX.items():
            pat = (r'(?<![\d.])(-?\d+(?:\.\d+)?|\.\d+)\s*(%?)\s*(?:' + rx + r')') if form == 'before' else (r'(?:' + rx + r')' + LINK + r'(-?\d+(?:\.\d+)?|\.\d+)\s*(%?)')
            hits = list(re.finditer(pat, s, re.I))
            if len(hits) == 1:
                m = hits[0]; t = m.group(1); dec = len(t.split('.')[1]) if '.' in t else 0
                if '.' in t or m.group(2): out[k] = (float(t), 10 ** -dec, bool(m.group(2)))
            elif len(hits) > 1: out[k] = 'many'
        return out
    b = collect('before')
    return b if sum(isinstance(v, tuple) for v in b.values()) >= 2 else collect('after')


def implied_n(parts):
    """The denominator most 'k (p%)' parts agree on when none is written: every integer N with k/N inside the interval of p; kept when at least 3 parts and two thirds of them fit it."""
    votes = {}
    for x in parts:
        lo, hi = x[1] + x[2], max(x[1] - x[2], 1e-9)
        for N in range(max(x[0], int(100 * x[0] / lo)), int(100 * x[0] / hi) + 1):
            if N <= 100000 and overlap((100 * x[0] / N,) * 2, iv(x[1], x[2])): votes[N] = votes.get(N, 0) + 1
    if not votes: return None
    N = max(votes, key=lambda n: (votes[n], -n))
    return N if votes[N] >= 3 and votes[N] >= 2 * len(parts) / 3 else None


def sentence_checks(s, where, context=''):
    """All checks on one sentence; context (the sentence before) may supply a denominator. Returns (results, not_checkable notes)."""
    res, nc = [], []; s = s.replace('−', '-').replace(' ', ' ').replace(' ', ' ')
    mv = metric_vals(s); avg = bool(AVG.search(s))
    if 'f1' in mv:
        if all(isinstance(mv.get(k), tuple) for k in ('precision', 'recall', 'f1')):
            if avg: nc.append({'check': 'f1_from_pr', **where, 'why': 'averaged metrics (macro, weighted or mean): F1 of the averages need not match', 'text': s[:160]})
            elif re.search(r'rang(e|es|ing) from|between \d|\bto \d', s): nc.append({'check': 'f1_from_pr', **where, 'why': 'a range of values: the pairing of P, R and F1 is unclear', 'text': s[:160]})
            else: res.append(check_f1(mv['precision'], mv['recall'], mv['f1'], {**where, 'text': s[:200]}))
        elif isinstance(mv['f1'], tuple) and ('precision' in mv or 'recall' in mv): nc.append({'check': 'f1_from_pr', **where, 'why': 'F1 with only one of precision and recall, or several values of one', 'text': s[:160]})
    cnt = {}
    for k, rx in COUNT_RX.items():
        h = re.findall(rx, s)
        if len(h) == 1: cnt[k] = int(h[0].replace(',', ''))
    if len(cnt) >= 2:
        res += check_counts(cnt, {k: v for k, v in mv.items() if isinstance(v, tuple)}, {**where, 'text': s[:200]})
    # explicit k/n (p%), k of n (p%), p% (k/n)
    seen = set()
    for m in re.finditer(r'(?<![\d.])(\d[\d,]*)\s*(?:/|of|out of)\s*(\d[\d,]*)\b[^()\d%]{0,40}?\(\s*(\d+(?:\.\d+)?)\s*%', s):
        k, n, p = int(m.group(1).replace(',', '')), int(m.group(2).replace(',', '')), m.group(3)
        if k <= n: seen.add(m.start(3)); r = check_pct(k, n, float(p), punit(p), {**where, 'text': m.group(0)}, 'explicit k/n'); r and res.append(r)
    for m in re.finditer(r'(\d+(?:\.\d+)?)\s*%\s*\(\s*(\d[\d,]*)\s*/\s*(\d[\d,]*)\s*\)', s):
        p, k, n = m.group(1), int(m.group(2).replace(',', '')), int(m.group(3).replace(',', ''))
        if k <= n: seen.add(m.start(1)); r = check_pct(k, n, float(p), punit(p), {**where, 'text': m.group(0)}, 'explicit p% (k/n)'); r and res.append(r)
    # implicit 'k (p%)' parts in one sentence: a denominator shared by the other parts, or stated as n = N
    parts = [(int(m.group(1).replace(',', '')), float(m.group(2)), punit(m.group(2)), m.group(0), m.start(2)) for m in re.finditer(r'(?<![\d.,/])(\d[\d,]*)\s*(?:[a-z][a-z -]{0,25})?\(\s*(\d+(?:\.\d+)?)\s*%\s*\)', s)]
    parts = [x for x in parts if x[4] not in seen and x[1] <= 100 and x[0] > 0]
    if len(parts) >= 2 and len(re.findall(r'\d+(?:\.\d+)?', s)) > 60: nc.append({'check': 'pct_from_counts', **where, 'why': 'table text in the text layer (over 60 numbers in one stretch); tables are checked from table_cells', 'text': s[:120]}); parts = []
    if len(parts) >= 2:
        cands = {int(x.replace(',', '')) for x in re.findall(r'(?<![\d.])(\d[\d,]*)(?![\d.]*\s*%)', context + ' ' + s)}
        cands = {c for c in cands if c >= max(x[0] for x in parts) and not 1900 <= c <= 2100}
        fits = {c: [x for x in parts if overlap((100 * x[0] / c,) * 2, iv(x[1], x[2]))] for c in cands}
        best = max(fits, key=lambda c: (len(fits[c]), c), default=None); how = 'written'
        if not (best and len(fits[best]) >= 2):
            best = implied_n(parts); how = 'not written, implied by the other parts'
            if best: fits = {best: [x for x in parts if overlap((100 * x[0] / best,) * 2, iv(x[1], x[2]))]}
        if best and len(fits[best]) >= 2:
            for x in parts:
                if x in fits[best]: res.append({'check': 'pct_from_counts', **where, 'how': f'k (p%) list sharing denominator {best} ({how})', 'reported': f'{x[0]}/{best} = {x[1]:g}%', 'recomputed': f'{100 * x[0] / best:.2f}%', 'status': 'consistent', 'text': s[:220]})
                elif x[0] <= best and x[1] < 100 and 0.8 * best <= 100 * x[0] / x[1] <= 1.2 * best and not any(x in v for v in fits.values()) and not any(overlap((100 * x[0] / N,) * 2, iv(x[1], x[2])) for N in range(max(x[0], int(best * 0.8)), int(best * 1.2) + 1)): res.append({'check': 'pct_from_counts', **where, 'how': f'k (p%) list: the other parts share denominator {best} ({how})', 'reported': f'{x[0]}/{best} = {x[1]:g}%', 'recomputed': f'{100 * x[0] / best:.2f}%', 'status': 'inconsistent', 'text': s[:220]})
            inside = fits[best] + [x for x in parts if x not in fits[best] and x[0] <= best and not any(x in v for v in fits.values())]
            if sum(x[0] for x in inside) == best and len(inside) >= 2:
                tot = sum(x[1] for x in inside); tol = sum(x[2] for x in inside)
                res.append({'check': 'pct_sum_100', **where, 'reported': ' + '.join(f'{x[1]:g}' for x in inside) + f' = {tot:g}%', 'recomputed': f'counts add up to {best}, so 100%', 'status': 'consistent' if abs(tot - 100) <= tol + 1e-9 else 'inconsistent', 'text': s[:220]})
        elif len(parts) >= 2: nc.append({'check': 'pct_from_counts', **where, 'why': 'k (p%) parts without a shared denominator in the sentence', 'text': s[:160]})
    return res, nc


def sentences(text):
    return [x.strip() for x in re.split(r'(?<=[.;!?])\s+(?=[A-Z(])', text) if re.search(r'\d', x)]


def page_text_clean(page):
    lines = [l for l in pp.page_text(page).split('\n') if not re.fullmatch(r'\s*\d{1,4}\s*', l)]   # line numbers of preprints and page numbers
    return re.sub(r'\s+', ' ', ' '.join(lines))


# ---------------------------------------------------------------- tables
HDR = {
    'precision': r'^(prec(ision)?\.?|p|ppv)$', 'recall': r'^(rec(all)?\.?|r|sens(itivity)?\.?|tpr)$', 'f1': r'^(f1|f-?1[- ]?score|f[- ]?score|f[- ]?measure|f)$',
    'accuracy': r'^(acc(uracy)?\.?)$', 'specificity': r'^(spec(ificity)?\.?|tnr)$', 'kappa': r"^(cohen'?s )?(kappa|κ|k)$",
    'tp': r'^(tp|true positives?)$', 'fp': r'^(fp|false positives?)$', 'fn': r'^(fn|false negatives?)$', 'tn': r'^(tn|true negatives?)$',
}


def lab(c):
    c = re.sub(r'\s+', ' ', (c or '').lower()).strip(); c = re.sub(r'\bf ?1\b', 'f1', c); c = re.sub(r'\s*\(%\)|\s*%$|[*†‡]', '', c).strip()
    c = re.sub(r'\s*[↑↓]$', '', c).strip()
    return c


def metric_of(c):
    c = lab(c)
    for k, rx in HDR.items():
        if re.match(rx, c): return k
    return None


def header_rows(rows):
    """Index of the last header row (0 to 2): the last of the first three rows that has a metric label and no numeric value cell."""
    last = None
    for i, r in enumerate(rows[:3]):
        if any(metric_of(c) for c in r) and not sum(1 for c in r[1:] if isinstance(val(c), tuple)) > len(r) // 2: last = i
    return last


def row_groups(labels):
    """Split column indexes into metric groups: a new group starts when a metric repeats (Prec Recall F1 | Prec Recall F1)."""
    groups, cur = [], {}
    for j, m in labels:
        if m in cur: groups.append(cur); cur = {}
        cur[m] = j
    if cur: groups.append(cur)
    return groups


def table_checks(rows, where):
    res, nc = [], []
    if not rows or len(rows) < 2: return res, nc
    ncol = max(len(r) for r in rows); rows = [r + [''] * (ncol - len(r)) for r in rows]
    h = header_rows(rows)
    if h is not None:   # metrics are columns
        hdr_txt = [' '.join(rows[i][j] for i in range(h + 1)) for j in range(ncol)]
        labels = [(j, metric_of(rows[h][j])) for j in range(ncol) if metric_of(rows[h][j])]
        avgcol = {j for j in range(ncol) if AVG.search(hdr_txt[j])}
        for g in row_groups(labels):
            for i in range(h + 1, len(rows)):
                r = rows[i]; vals = {m: val(r[j]) for m, j in g.items()}; w = {**where, 'row': r[0][:60], 'text': ' | '.join(x for x in r if x)[:200]}
                ok = {m: v for m, v in vals.items() if isinstance(v, tuple)}
                if {'precision', 'recall', 'f1'} <= set(g):
                    if any(vals[m] == 'sd' for m in ('precision', 'recall', 'f1')): nc.append({'check': 'f1_from_pr', **w, 'why': 'mean (SD) over runs or folds'}); continue
                    if {'precision', 'recall', 'f1'} <= set(ok):
                        if {g['precision'], g['recall'], g['f1']} & avgcol or AVG.search(r[0]): nc.append({'check': 'f1_from_pr', **w, 'why': 'macro, weighted or averaged column or row'})
                        else: res.append(check_f1(ok['precision'], ok['recall'], ok['f1'], w))
                cnt = {m: int(v[0]) for m, v in ok.items() if m in ('tp', 'fp', 'fn', 'tn') and v[1] == 1}
                if len(cnt) >= 2: res += check_counts(cnt, {m: v for m, v in ok.items() if m in METRIC_RX}, w)
    else:   # metrics are rows: first cell is the metric label
        rl = {metric_of(r[0]): i for i, r in enumerate(rows) if metric_of(r[0])}
        if {'precision', 'recall', 'f1'} <= set(rl):
            for j in range(1, ncol):
                vs = {m: val(rows[rl[m]][j]) for m in ('precision', 'recall', 'f1')}; w = {**where, 'row': f'column {lab(rows[0][j])[:40]}', 'text': ' | '.join(f'{m} {rows[rl[m]][j]}' for m in vs)}
                if any(v == 'sd' for v in vs.values()): nc.append({'check': 'f1_from_pr', **w, 'why': 'mean (SD) over runs or folds'})
                elif all(isinstance(v, tuple) for v in vs.values()):
                    if AVG.search(rows[0][j]) or any(AVG.search(rows[rl[m]][0]) for m in vs): nc.append({'check': 'f1_from_pr', **w, 'why': 'macro, weighted or averaged'})
                    else: res.append(check_f1(vs['precision'], vs['recall'], vs['f1'], w))
    # k (p%) cells against the column's n = N header, and sums of parts
    first_data = next((i for i, r in enumerate(rows) if sum(1 for c in r[1:] if re.match(r'^\s*\d', c or '')) >= 1), len(rows))
    for j in range(1, ncol):
        hdr = ' '.join(rows[i][j] for i in range(first_data))
        mN = re.search(r'\b[nN]\s*=\s*(\d[\d,]*)', hdr); N = int(mN.group(1).replace(',', '')) if mN else None
        cells = []
        for i in range(first_data, len(rows)):
            m = re.match(r'^\s*(\d[\d,]*)\s*\(\s*(\d+(?:\.\d+)?)\s*%?\s*\)\s*$', rows[i][j] or '')
            cells.append((i, int(m.group(1).replace(',', '')), float(m.group(2)), punit(m.group(2))) if m else None)
        good = [c for c in cells if c and c[1] > 0]
        if not good: continue
        if N:
            for c in good:
                if c[1] <= N: res.append({**check_pct(c[1], N, c[2], c[3], {**where, 'row': rows[c[0]][0][:60], 'text': f'{rows[c[0]][0][:50]} | {rows[c[0]][j]} | header {hdr[:50]}'}, 'k (p%) cell, column header n = N')})
            run = []
            for c in cells + [None]:   # contiguous runs of k (p%) cells whose counts add up to N
                if c and c[1] >= 0: run.append(c); continue
                for a in range(len(run)):
                    for b in range(a + 2, len(run) + 1):
                        if sum(x[1] for x in run[a:b]) == N:
                            tot = sum(x[2] for x in run[a:b]); tol = sum(x[3] for x in run[a:b])
                            res.append({'check': 'pct_sum_100', **where, 'row': f'{rows[run[a][0]][0][:30]} .. {rows[run[b - 1][0]][0][:30]}', 'reported': ' + '.join(f'{x[2]:g}' for x in run[a:b]) + f' = {tot:g}%', 'recomputed': f'counts add up to n = {N}, so 100%', 'status': 'consistent' if abs(tot - 100) <= tol + 1e-9 else 'inconsistent', 'text': f'column {hdr[:60]}'})
                run = []
        elif len(good) >= 2: nc.append({'check': 'pct_from_counts', **where, 'row': f'column {hdr[:40]}', 'why': 'k (p%) cells without n = N in the column header'})
    # group n in headers against a Total or Overall column
    hdrs = [' '.join(rows[i][j] for i in range(first_data)) for j in range(ncol)]
    ns = {j: int(m.group(1).replace(',', '')) for j in range(ncol) for m in [re.search(r'\b[nN]\s*=\s*(\d[\d,]*)', hdrs[j])] if m}
    tot = [j for j in ns if re.search(r'total|overall|\ball\b|combined', hdrs[j], re.I)]
    if len(tot) == 1 and len(ns) >= 3:
        parts = [ns[j] for j in ns if j != tot[0]]
        res.append({'check': 'group_n_sum', **where, 'reported': f'total n = {ns[tot[0]]}', 'recomputed': ' + '.join(map(str, parts)) + f' = {sum(parts)}', 'status': 'consistent' if sum(parts) == ns[tot[0]] else 'inconsistent', 'text': ' | '.join(hdrs)[:200]})
    # integer cells above a Total row
    for i in range(first_data, len(rows)):
        if not re.match(r'^\s*(total|overall)\b', rows[i][0] or '', re.I): continue
        for j in range(1, ncol):
            m = re.match(r'^\s*(\d[\d,]*)\s*(?:\(|$)', rows[i][j] or '')
            if not m: continue
            T = int(m.group(1).replace(',', '')); blk = []
            for a in range(i - 1, first_data - 1, -1):
                mm = re.match(r'^\s*(\d[\d,]*)\s*(?:\(|$)', rows[a][j] or '')
                if not mm: break
                blk.append(int(mm.group(1).replace(',', '')))
            if len(blk) >= 2:
                res.append({'check': 'group_n_sum', **where, 'row': rows[i][0][:40], 'reported': f'Total row {T} (column {lab(hdrs[j])[:30]})', 'recomputed': ' + '.join(map(str, blk[::-1])) + f' = {sum(blk)}', 'status': 'consistent' if sum(blk) == T else 'inconsistent', 'text': f'{len(blk)} cells above the Total row'})
    return res, nc


# ---------------------------------------------------------------- one paper
def recheck(ck, run):
    d = run / ck; ps = json.loads((d / 'picost.json').read_text(encoding='utf-8'))
    p = json.loads((run / 'manifest.json').read_text(encoding='utf-8'))['papers'][ck]; path, note = locate_pdf(p, ck)
    res, nc = [], []
    if not path: return {'paper': ck, 'run': run.name, 'pdf': None, 'pdf_note': note, 'checked': 0, 'consistent': 0, 'inconsistent': 0, 'not_checkable': 0, 'results': [], 'not_checkable_items': []}
    doc = fitz.open(path)
    for f in ps.get('findings', []):
        pg = sorted({s.get('pdf_page') for s in f.get('spans', []) if s.get('pdf_page')})
        r, n = sentence_checks(f.get('statement', ''), {'source': 'statement', 'finding': f['id'], 'page': pg[0] if pg else None}); res += r; nc += n
    for i in range(len(doc)):
        prev = ''
        for s in sentences(page_text_clean(doc[i])):
            r, n = sentence_checks(s, {'source': 'pdf_text', 'page': i + 1}, prev); res += r; nc += n; prev = s
        for t, rows in enumerate(pp.table_cells(doc[i])):
            r, n = table_checks(rows, {'source': 'pdf_table', 'page': i + 1, 'table': t + 1}); res += r; nc += n
    doc.close()
    return {'paper': ck, 'run': run.name, 'pdf': path, 'pdf_note': note, 'checked': len(res), 'consistent': sum(x['status'] == 'consistent' for x in res), 'inconsistent': sum(x['status'] == 'inconsistent' for x in res),
            'not_checkable': len(nc), 'results': res, 'not_checkable_items': nc}


def main():
    a = sys.argv[1:]; L = latest_runs()
    if '--paper' in a:
        k = a[a.index('--paper') + 1]; ck = next(c for c in L if c.startswith(k)); r = recheck(ck, L[ck])
        for x in r['results']: print(x['status'][:5], x['source'], x.get('page'), x.get('finding', ''), x['check'], x.get('how', ''), '|', x['reported'], '->', x['recomputed'], '|', x.get('text', '')[:110])
        for x in r['not_checkable_items'][:30]: print('n/c  ', x['source'], x.get('page'), x['check'], x['why'], '|', (x.get('text') or x.get('row', ''))[:90])
        print(ck, {k: r[k] for k in ('checked', 'consistent', 'inconsistent', 'not_checkable')}); return
    if a: L = {ck: r for ck, r in L.items() if r.name in a}
    allr = []
    for ck, run in sorted(L.items()):
        r = recheck(ck, run); allr.append(r); print(f"{ck[:45]:45} {run.name:22} checked {r['checked']:4} consistent {r['consistent']:4} inconsistent {r['inconsistent']:3} not checkable {r['not_checkable']:3} {r['pdf_note']}", flush=True)
    OUT.write_text(json.dumps({'papers': allr}, indent=1, ensure_ascii=False), encoding='utf-8')
    t = {k: sum(r[k] for r in allr) for k in ('checked', 'consistent', 'inconsistent', 'not_checkable')}
    print(f"{len(allr)} papers; {t}; papers with at least one check {sum(1 for r in allr if r['checked'])}; with an inconsistency {sum(1 for r in allr if r['inconsistent'])}")
    from collections import Counter
    print('by check and source:', dict(Counter((x['check'], x['source'], x['status']) for r in allr for x in r['results'])))


if __name__ == '__main__': main()
