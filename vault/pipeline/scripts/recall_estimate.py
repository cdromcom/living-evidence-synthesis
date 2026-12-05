#!/usr/bin/env python3
"""Recall check on the live stream (JP, 2026-12-04): reads the labelled sample and estimates how many eligible papers each screening rule misses.

  python3 recall_estimate.py LABELS.csv [--truth jp|rater2] [--unsure drop|yes|no] [--boot 4000]
  python3 recall_estimate.py --selftest

LABELS.csv is the tab 'Recall sample (blind) 2026-12-04' exported as CSV (File > Download > CSV), or an .xlsx of it; columns 'Sample id', 'JP: relevant? (yes/no/unsure)', 'Rater 2: relevant? (yes/no/unsure)' are read.
It is joined to ~/.cache/lives-bench/screening/recall_sample/join.csv and strata.json (written by recall_sample.py; local only, never uploaded).
Truth label: JP's by default (--truth rater2 uses Rater 2). 'unsure' and blank labels are dropped (--unsure yes|no counts them as yes or no instead); the count dropped is printed.

Method (stratified estimate, Horvitz-Thompson style): each cell (stratum x source x wave) has N records in the pool and m labelled sample records. A total is the sum over cells of N_h x (sample mean of the 0/1 value in cell h), so each sampled record stands for N_h / m_h pool records.
 eligible total T = sum N_h * mean(eligible); true positives of a rule TP = sum N_h * mean(eligible AND rule); the exact number of records the rule includes (PP) comes from the pool counts stored in strata.json.
 sensitivity (recall) = TP / T; precision at the real prevalence = TP / PP; eligible papers missed = T - TP, in a pool of N - PP excluded records.
 95% intervals: stratified bootstrap (resample the labelled records within each cell, 4000 times, fixed seed, percentile interval). It is used instead of a Wilson interval because the ratio mixes weighted strata. A cell with no labelled record is left out and reported (the estimate is then biased low).
Rules: Perplexity include (relevance >= 2), Perplexity include or maybe (>= 1), Sonnet include (>= 2), Sonnet include or maybe (>= 1), either model >= 1.
Agreement of JP and Rater 2 (when both columns are filled): percent agreement and Cohen's kappa on yes/no/unsure, and on yes/no only. These use the sampled records unweighted (the sample over-represents rare strata).
The list at the end gives the labelled eligible papers that were excluded (Perplexity 0), then those Perplexity rated maybe (1), with title, source, Perplexity and Sonnet."""
import csv, json, random, sys
from collections import Counter, defaultdict
from pathlib import Path
D = Path.home() / '.cache/lives-bench/screening/recall_sample'
JP, R2 = 'JP: relevant? (yes/no/unsure)', 'Rater 2: relevant? (yes/no/unsure)'
RULES = [('Perplexity include (>= 2)', lambda p, s: p >= 2, False), ('Perplexity include or maybe (>= 1)', lambda p, s: p >= 1, False),
         ('Sonnet include (>= 2)', lambda p, s: s >= 2, True), ('Sonnet include or maybe (>= 1)', lambda p, s: s >= 1, True), ('either model >= 1', lambda p, s: p >= 1 or s >= 1, True)]


def read_labels(path):
    if str(path).lower().endswith('.xlsx'):
        import openpyxl
        ws = openpyxl.load_workbook(path, read_only=True).worksheets[0]; rows = list(ws.iter_rows(values_only=True)); h = [str(x or '') for x in rows[0]]
        return [dict(zip(h, ['' if v is None else str(v) for v in r])) for r in rows[1:]]
    with open(path, newline='', encoding='utf-8') as fh: return list(csv.DictReader(fh))


def lab(v, unsure):
    v = (v or '').strip().lower()
    if v in ('yes', 'no'): return v == 'yes'
    if v == 'unsure' and unsure in ('yes', 'no'): return unsure == 'yes'
    return None


def estimate(join, meta, labels, truth='jp', unsure='drop', boot=4000, seed=1):
    """join: rows of join.csv; labels: rows of the labelled tab. Returns a dict of results per rule and the overall numbers.
    A sampled record whose Sonnet value is 'NA' sits in a noS cell; the rules that use Sonnet are estimated on the S cells only (their own universe), the Perplexity rules on all cells."""
    col = JP if truth == 'jp' else R2
    L = {r['Sample id']: lab(r.get(col), unsure) for r in labels}
    cells = defaultdict(list); dropped = 0
    for j in join:
        y = L.get(j['sample_id'])
        if y is None:
            dropped += 1; continue
        cells[j['cell']].append((int(j['Perplexity']), None if j['Sonnet'] in ('NA', '') else int(j['Sonnet']), y))
    N = {c: v['N'] for c, v in meta['cells'].items()}
    hasS = {c: v.get('sonnet', 'S') == 'S' for c, v in meta['cells'].items()}
    empty = [c for c in N if c not in cells]
    ps = {c: {tuple(None if x == 'NA' else int(x) for x in k.split(',')): n for k, n in v['ps'].items()} for c, v in meta['cells'].items()}
    used = {c: v for c, v in cells.items() if c in N}
    def point(data):
        res = {}
        for name, f, needS in RULES:
            cs = [c for c in data if (hasS[c] or not needS)]
            res[name] = (sum(N[c] * sum(y for _, _, y in data[c]) / len(data[c]) for c in cs), sum(N[c] * sum(1 for p, s, y in data[c] if y and f(p, s)) / len(data[c]) for c in cs))
        res['all'] = sum(N[c] * sum(y for _, _, y in v) / len(v) for c, v in data.items())
        return res
    pt = point(used); rng = random.Random(seed); bs = []; keys = list(used)
    for _ in range(boot): bs.append(point({c: [used[c][rng.randrange(len(used[c]))] for _ in used[c]] for c in keys}))
    def ci(vals):
        vals = sorted(vals); return vals[int(0.025 * len(vals))], vals[min(len(vals) - 1, int(0.975 * len(vals)))]
    Ntot = sum(N.values())
    out = {'N': Ntot, 'labelled': sum(len(v) for v in used.values()), 'dropped': dropped, 'empty_cells': empty, 'T': pt['all'], 'T_ci': ci([b['all'] for b in bs]), 'rules': {}}
    for name, f, needS in RULES:
        cs = [c for c in N if (hasS[c] or not needS)]; Nu = sum(N[c] for c in cs)
        PP = sum(n for c in cs for (p, s), n in ps[c].items() if f(p, s)); T, tp = pt[name]
        sens = [b[name][1] / b[name][0] for b in bs if b[name][0] > 0]; prec = [b[name][1] / PP for b in bs] if PP else []; miss = [b[name][0] - b[name][1] for b in bs]
        out['rules'][name] = {'universe': Nu, 'PP': PP, 'excluded_pool': Nu - PP, 'T': T, 'sens': tp / T if T else float('nan'), 'sens_ci': ci(sens) if sens else None,
                              'prec': tp / PP if PP else float('nan'), 'prec_ci': ci(prec) if prec else None, 'missed': T - tp, 'missed_ci': ci(miss)}
    return out


def kappa(a, b):
    n = len(a)
    if not n: return float('nan'), float('nan')
    po = sum(x == y for x, y in zip(a, b)) / n; ca, cb = Counter(a), Counter(b); pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    return po, ((po - pe) / (1 - pe) if pe < 1 else float('nan'))


def agreement(labels):
    pairs = [((r.get(JP) or '').strip().lower(), (r.get(R2) or '').strip().lower()) for r in labels]
    pairs = [(a, b) for a, b in pairs if a in ('yes', 'no', 'unsure') and b in ('yes', 'no', 'unsure')]
    yn = [(a, b) for a, b in pairs if a != 'unsure' and b != 'unsure']
    return len(pairs), kappa([a for a, _ in pairs], [b for _, b in pairs]), len(yn), kappa([a for a, _ in yn], [b for _, b in yn])


def pct(x): return 'n/a' if x != x else f'{100 * x:.1f}%'


def report(res, join, labels, truth, unsure, title_of=None):
    print(f"Labelled sample records used: {res['labelled']} of {len(join)} (dropped as blank or unsure: {res['dropped']}); pool N = {res['N']}; truth = {truth}, unsure = {unsure}")
    if res['empty_cells']: print(f"WARNING cells with no labelled record (left out, estimates biased): {res['empty_cells']}")
    print(f"Estimated eligible papers in the pool: {res['T']:.0f} (95% CI {res['T_ci'][0]:.0f} to {res['T_ci'][1]:.0f}); prevalence {pct(res['T'] / res['N'])}")
    print('Intervals: stratified bootstrap, percentile 95%.\n')
    for name, v in res['rules'].items():
        print(f"{name}: universe {v['universe']} records" + ('' if v['universe'] == res['N'] else ' (only records with a Sonnet value)') + f"; includes {v['PP']}; excluded pool {v['excluded_pool']}; eligible in the universe {v['T']:.0f}")
        print(f"   sensitivity (recall) {pct(v['sens'])} (95% CI {pct(v['sens_ci'][0])} to {pct(v['sens_ci'][1])})" if v['sens_ci'] else '   sensitivity n/a')
        print(f"   precision at the real prevalence {pct(v['prec'])} (95% CI {pct(v['prec_ci'][0])} to {pct(v['prec_ci'][1])})" if v['prec_ci'] else '   precision n/a')
        print(f"   eligible papers missed in the excluded pool: {v['missed']:.0f} (95% CI {v['missed_ci'][0]:.0f} to {v['missed_ci'][1]:.0f})")
    n, (po, k), n2, (po2, k2) = agreement(labels)
    print('\nJP and Rater 2: ' + (f'{n} records with both labels: agreement {pct(po)}, Cohen kappa {k:.2f} (yes/no/unsure); yes/no only {n2} records: agreement {pct(po2)}, kappa {k2:.2f}' if n else 'not both filled yet'))


def listing(join, labels, truth, unsure):
    col = JP if truth == 'jp' else R2; L = {r['Sample id']: lab(r.get(col), unsure) for r in labels}
    for want, head in ((0, 'Labelled eligible papers that Perplexity excluded (relevance 0)'), (1, 'Labelled eligible papers that Perplexity rated maybe (relevance 1)')):
        rows = [j for j in join if L.get(j['sample_id']) and int(j['Perplexity']) == want]
        print(f'\n{head}: {len(rows)}')
        for j in rows: print(f"  {j['sample_id']} | {j['source']} | Perplexity {j['Perplexity']} | Sonnet {j['Sonnet']} | {j['title'][:140]}")


def selftest():
    """Synthetic pool, no network: two cells sampled completely (so the estimate is exact) and one sampled by half."""
    meta = {'cells': {'E|X|S|w1': {'N': 100, 'n': 100, 'sonnet': 'S', 'ps': {'0,0': 100}}, 'M|X|S|w1': {'N': 20, 'n': 20, 'sonnet': 'S', 'ps': {'1,1': 20}}, 'I|X|S|w1': {'N': 10, 'n': 10, 'sonnet': 'S', 'ps': {'2,2': 10}}, 'E|X|noS|w1': {'N': 50, 'n': 50, 'sonnet': 'noS', 'ps': {'0,NA': 50}}}}
    join, labels = [], []; i = 0
    def add(cell, p, s, y, k):
        nonlocal i
        for _ in range(k): i += 1; sid = f'S{i:04d}'; join.append({'sample_id': sid, 'cell': cell, 'Perplexity': p, 'Sonnet': 'NA' if s is None else s, 'source': 'X', 'title': f't{i}'}); labels.append({'Sample id': sid, JP: 'yes' if y else 'no', R2: 'yes' if y else 'no'})
    add('E|X|S|w1', 0, 0, True, 4); add('E|X|S|w1', 0, 0, False, 96); add('M|X|S|w1', 1, 1, True, 6); add('M|X|S|w1', 1, 1, False, 14); add('I|X|S|w1', 2, 2, True, 8); add('I|X|S|w1', 2, 2, False, 2)
    add('E|X|noS|w1', 0, None, False, 50)
    r = estimate(join, meta, labels, boot=200)
    ok = abs(r['T'] - 18) < 1e-9 and abs(r['rules']['Sonnet include or maybe (>= 1)']['sens'] - 14 / 18) < 1e-9 and abs(r['rules']['Perplexity include (>= 2)']['sens'] - 8 / 18) < 1e-9 and abs(r['rules']['Perplexity include or maybe (>= 1)']['sens'] - 14 / 18) < 1e-9 and abs(r['rules']['Perplexity include (>= 2)']['prec'] - 0.8) < 1e-9 and abs(r['rules']['Perplexity include or maybe (>= 1)']['missed'] - 4) < 1e-9
    po, k = kappa(['yes', 'no', 'yes', 'no'], ['yes', 'no', 'no', 'no'])
    return ok and abs(po - 0.75) < 1e-9 and abs(k - 0.5) < 1e-9 and agreement(labels)[1][0] == 1.0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--selftest']: print('selftest', 'ok' if selftest() else 'FAILED'); sys.exit(0 if selftest() else 1)
    if not a or a[0].startswith('--'): print(__doc__); sys.exit(0)
    opt = lambda k, d: a[a.index(k) + 1] if k in a else d
    truth, unsure, boot = opt('--truth', 'jp'), opt('--unsure', 'drop'), int(opt('--boot', 4000))
    join = list(csv.DictReader(open(D / 'join.csv', newline='', encoding='utf-8'))); meta = json.loads((D / 'strata.json').read_text())
    labels = read_labels(a[0]); res = estimate(join, meta, labels, truth, unsure, boot)
    report(res, join, labels, truth, unsure); listing(join, labels, truth, unsure)
