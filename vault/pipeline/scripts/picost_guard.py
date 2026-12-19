#!/usr/bin/env python3
"""Safeguards for PICOST and PIRD-OT cells (JP, 2026-12-19), written after six PICOST cells of the HAI sheet were found wrong
(vault/pipeline/misc/evd-validation/LOG.md, 2026-12-19). No model call, no network.

  python3 picost_guard.py check CSV [--key Citekey,EVD] [--text "EVD text (final)"] [--paper Citekey] [--version-col NAME]
        checks an exported PICOST tab (CSV with a header row) and prints every flag; exit 1 when there is one
  python3 picost_guard.py selftest

The six safeguards and where they live:
  1 write by key        plan_writes(): a cell is written to the row whose key (citekey and EVD number) matches, never to a row position;
                        a key that is missing, repeated, or whose row no longer holds the value that was read refuses the whole write
  2 numbers check       numbers_check(): every number in a cell must appear in the row's own text (its EVD text, or for a run the paper's PDF text);
                        a number found only in another paper's text is flagged as a probable shifted paste
  3 paper check         names_check(): a tool, checklist, benchmark or model name (PRISMA, AMSTAR, EqInfer, GPT-4o ...) that is absent from the
                        row's own text but present in another paper's text is flagged
  4 read back           read_back(): after a write, read the cells again and compare them by key with what was meant to be written
  5 PDF only            not_reported_check(): 'Not reported' is flagged where the own text holds a date or a year range, so that a person
                        searches the PDF (Methods, captions, appendix) before accepting it; prompts/pirdot-v2.md says the same to the extractor
  6 version             version_check(): every row (or paper of a run) must name the paper version it was read from (arXiv vN, journal, preprint)

Number matching: 0.41 = .41, 1,049 = 1049, 48% = 48, 47.98 matches 47.98 only. Integers below 10 are ignored (counts of items and models
repeat across papers). A flag is a candidate for a person to check, not a proven error."""
import csv, json, re, sys
from collections import Counter, defaultdict

NUM = re.compile(r'(?<![A-Za-z]-)(?<![A-Za-z0-9_.])[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)?(?:\.\d+)?(?![A-Za-z0-9_])')
# a name: two or more capitals (PRISMA, AMSTAR, STROBE, HR@5, EqInfer), or a capitalised word joined to a digit (PRECIS-2, GPT-4o, Claude-3-Opus)
NAME = re.compile(r"\b(?:[A-Za-z]*[A-Z][a-z]*[A-Z][A-Za-z]*(?:[-@.]?\d+[A-Za-z]*)*|[A-Z][A-Za-z]*-\d+(?:\.\d+)?[A-Za-z]*(?:-[A-Za-z0-9]+)*)")
COMMON = {'LLM', 'LLMs', 'AI', 'RAG', 'PDF', 'PDFs', 'SD', 'CI', 'IQR', 'SR', 'SRs', 'MA', 'MAs', 'RCT', 'RCTs', 'USD', 'ID', 'IDs', 'NA', 'API', 'JSON',
          'URL', 'OK', 'US', 'UK', 'EU', 'Not', 'None', 'PMC', 'NLP', 'ICC', 'MAE', 'RMSE', 'AUC', 'ROC', 'F1', 'TP', 'FP', 'FN', 'TN', 'PhD', 'MD'}
DATE = re.compile(r'\b(?:19|20)\d{2}\b.{0,12}\b(?:19|20)\d{2}\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s[^.;]{0,12}?\b(?:19|20)\d{2}\b')


def norm_num(s):
    s = s.replace(',', '').lstrip('+')
    if s in ('', '.', '-'): return None
    try: v = float(s)
    except ValueError: return None
    return repr(abs(v)).rstrip('0').rstrip('.') if '.' in s else str(abs(int(v)))


def numbers(text, min_int=10):
    """The numbers written in text, normalised. Integers below min_int are left out; so are bare years only when min_int > 2100."""
    out = set()
    for m in NUM.finditer(str(text or '')):
        k = norm_num(m.group(0))
        if k is None: continue
        if '.' not in k and int(k) < min_int: continue
        out.add(k)
    return out


def names(text):
    """Tool, checklist, benchmark and model names in text. All-capital words of three letters or fewer (CS, SCI, SAR) are left out: too many papers share them."""
    out = set()
    for m in NAME.finditer(str(text or '')):
        n = m.group(0).strip('.')
        if n in COMMON or len(n) < 2 or (n.isalpha() and n.isupper() and len(n) <= 3): continue
        out.add(n)
    return out


def numbers_check(cell, own, others):
    """Safeguard 2. own: text of the row's own paper or EVD; others: {key: text} of other papers. Returns (missing, shifted) where
    missing = numbers of the cell not in own, shifted = {other key: numbers of `missing` found in that text} when one other text holds at least
    80% of them (three or more), the mark of a block pasted from another row."""
    miss = sorted(numbers(cell) - numbers(own, 0), key=lambda x: float(x))
    shift = {}
    if len(miss) >= 3:
        for k, t in others.items():
            hit = [n for n in miss if n in numbers(t, 0)]
            if len(hit) >= max(3, 0.8 * len(miss)): shift[k] = hit
    return miss, shift


def names_check(cell, own, others, max_papers=2):
    """Safeguard 3. Names in the cell that the own text lacks and at most max_papers other papers' texts have: {name: [other keys]}.
    A name that many papers use (GPT-4o) says nothing about which paper a cell came from, so it is not flagged."""
    own_low = str(own or '').lower(); out = {}
    for n in sorted(names(cell)):
        if n.lower() in own_low: continue
        where = [k for k, t in others.items() if n.lower() in str(t or '').lower()]
        if where and len(where) <= max_papers: out[n] = where
    return out


def not_reported_check(cell, own):
    """Safeguard 5. True when the cell says Not reported but the own text holds a date or a year range."""
    return 'not reported' in str(cell or '').lower() and bool(DATE.search(str(own or '')))


def version_check(v):
    """Safeguard 6. True when a version is named."""
    v = str(v or '').strip().lower(); return bool(v) and v not in ('unknown', 'not reported', 'none', 'n/a')


def index_by_key(header, rows, key_cols):
    """Row number (1 = header, data from 2) of every key; refuses repeated keys."""
    ix = [header.index(c) for c in key_cols]; out = {}
    for i, r in enumerate(rows, 2):
        k = tuple(str(r[j] if j < len(r) else '').strip() for j in ix)
        if k in out: raise ValueError(f'key {k} is on rows {out[k]} and {i}; write by key refused')
        out[k] = i
    return out


def plan_writes(header, rows, key_cols, updates):
    """Safeguard 1. updates: [{'key': (citekey, evd), 'col': header name, 'old': value read before, 'new': value}].
    Returns [(row number, column index, new value)]; raises before anything is written when a key is missing or a cell no longer holds 'old'."""
    ix = index_by_key(header, rows, key_cols); plan = []; bad = []
    for u in updates:
        k = tuple(str(x).strip() for x in u['key'])
        if k not in ix: bad.append(f'key {k} not found'); continue
        if u['col'] not in header: bad.append(f'column {u["col"]} not found'); continue
        r = ix[k]; c = header.index(u['col']); cur = rows[r - 2][c] if c < len(rows[r - 2]) else ''
        if 'old' in u and cur != u['old']: bad.append(f'{k} {u["col"]} changed since it was read'); continue
        plan.append((r, c, u['new']))
    if bad: raise ValueError('write refused: ' + '; '.join(bad))
    return plan


def read_back(header, rows_after, key_cols, updates):
    """Safeguard 4. The updates whose cell, found again by key, does not hold the new value: [(key, col, found)]."""
    ix = index_by_key(header, rows_after, key_cols); out = []
    for u in updates:
        k = tuple(str(x).strip() for x in u['key']); r = ix.get(k)
        c = header.index(u['col']) if u['col'] in header else None
        got = rows_after[r - 2][c] if r and c is not None and c < len(rows_after[r - 2]) else None
        if got != u['new']: out.append((k, u['col'], got))
    return out


CELLS = ('P: Population', 'I: Intervention', 'C: Comparator', 'O: Outcome', 'S: Study design', 'T: Timeframe')


def check_table(header, rows, key=('Citekey', 'EVD'), text='EVD text (final)', paper='Citekey', cells=CELLS, number_cols=('O: Outcome',), version_col=None):
    """Safeguards 2, 3, 5 and 6 on a PICOST table: each row's cells against its own EVD text, other papers' EVD texts as the comparison.
    Numbers are checked in number_cols only (P, I, C, S, T legitimately add sizes and dates from the paper). Level 'flag' is a probable error;
    level 'note' (a number of the Outcome that the EVD text does not have) is common, because an Outcome cell gives more of the paper's numbers
    than the EVD statement: check those against the PDF, not against the EVD text."""
    H = {h: i for i, h in enumerate(header)}; g = lambda r, c: r[H[c]] if c in H and H[c] < len(r) else ''
    by_paper = defaultdict(list)
    for r in rows: by_paper[g(r, paper)].append(g(r, text))
    flags = []
    for r in rows:
        k = tuple(g(r, c) for c in key); own = ' '.join(by_paper[g(r, paper)])
        others = {p: ' '.join(t) for p, t in by_paper.items() if p != g(r, paper)}
        for c in cells:
            v = g(r, c)
            if not v: continue
            if c in number_cols:
                miss, shift = numbers_check(v, own, others)
                if shift: flags.append({'key': k, 'col': c, 'check': 'numbers of another paper', 'level': 'flag', 'detail': {p: n for p, n in shift.items()}})
                elif miss: flags.append({'key': k, 'col': c, 'check': 'number not in own text', 'level': 'note', 'detail': miss})
            nm = names_check(v, own, others)
            if nm: flags.append({'key': k, 'col': c, 'check': 'name from another paper', 'level': 'flag', 'detail': nm})
            if c.startswith('T') and not_reported_check(v, own): flags.append({'key': k, 'col': c, 'check': 'Not reported but the text has a date', 'level': 'flag', 'detail': ''})
        if version_col and not version_check(g(r, version_col)): flags.append({'key': k, 'col': version_col, 'check': 'no paper version', 'level': 'flag', 'detail': ''})
    return flags


def selftest():
    ok = []
    ok.append(numbers('kappa .41 and 0.41, 1,049 papers, 48%, 3 runs, GPT-3.5, 63-70%') == {'0.41', '1049', '48', '63', '70'})
    lou = 'o3-mini reached an F1 of 47.98% on EqInfer against the All-Positive baseline of 40.00%.'
    woe = 'PRISMA Cohen\'s kappa 0.40 (GPT-3.5) to 0.51 (Claude-3-Opus) vs human rater 1 kappa 0.81; accuracy 63-70% vs 89%'
    miss, shift = numbers_check(woe, lou, {'woelfle': woe})
    ok.append(miss and 'woelfle' in shift)
    ok.append(numbers_check('EqInfer F1: o3-mini 47.98% vs All-Positive 40.00%', lou, {'woelfle': woe}) == ([], {}))
    ok.append('PRISMA' in names_check(woe, lou, {'woelfle': woe}) and not names_check('o3-mini on EqInfer', lou, {'woelfle': woe}))
    ok.append(not_reported_check('Not reported', 'responses collected Oct 9-15, 2024') and not not_reported_check('Not reported', 'no dates here'))
    ok.append(version_check('arXiv 2410.22394v4') and not version_check('unknown') and not version_check(''))
    h = ['Citekey', 'EVD', 'O']; rows = [['a', '1', 'x'], ['b', '2', 'y']]
    ok.append(plan_writes(h, rows, ('Citekey', 'EVD'), [{'key': ('b', '2'), 'col': 'O', 'old': 'y', 'new': 'z'}]) == [(3, 2, 'z')])
    try: plan_writes(h, rows, ('Citekey', 'EVD'), [{'key': ('b', '2'), 'col': 'O', 'old': 'q', 'new': 'z'}]); ok.append(False)
    except ValueError: ok.append(True)
    try: plan_writes(h, rows + [['b', '2', 'w']], ('Citekey', 'EVD'), []); ok.append(False)
    except ValueError: ok.append(True)
    ok.append(read_back(h, [['b', '2', 'z'], ['a', '1', 'x']], ('Citekey', 'EVD'), [{'key': ('b', '2'), 'col': 'O', 'new': 'z'}]) == [])
    ok.append(read_back(h, rows, ('Citekey', 'EVD'), [{'key': ('b', '2'), 'col': 'O', 'new': 'z'}]) == [(('b', '2'), 'O', 'y')])
    return all(ok)


def main(argv):
    if not argv or argv[0] not in ('check', 'selftest'): print(__doc__); return 2
    if argv[0] == 'selftest': r = selftest(); print('picost_guard selftest', 'ok' if r else 'FAILED'); return 0 if r else 1
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('csv'); ap.add_argument('--key', default='Citekey,EVD'); ap.add_argument('--text', default='EVD text (final)')
    ap.add_argument('--paper', default='Citekey'); ap.add_argument('--version-col'); ap.add_argument('--json', action='store_true')
    ap.add_argument('--notes', action='store_true', help='also list the notes (numbers of the Outcome that the EVD text lacks)')
    a = ap.parse_args(argv[1:])
    with open(a.csv, newline='', encoding='utf-8') as f: R = list(csv.reader(f))
    al = check_table(R[0], R[1:], key=tuple(a.key.split(',')), text=a.text, paper=a.paper, version_col=a.version_col)
    fl = [x for x in al if a.notes or x['level'] == 'flag']
    if a.json: print(json.dumps(fl, indent=1, ensure_ascii=False))
    else:
        for x in fl: print(x['level'], '|', ' / '.join(x['key']), '|', x['col'], '|', x['check'], '|', json.dumps(x['detail'], ensure_ascii=False))
        print(f'{len(R) - 1} rows:', dict(Counter(f"{x['level']}: {x['check']}" for x in al)))
    return 1 if any(x['level'] == 'flag' for x in al) else 0


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
