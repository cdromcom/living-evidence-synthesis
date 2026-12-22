#!/usr/bin/env python3
"""Rebuild the screening tables C1, C3 and C4 of the protocol supplement from JP's labels and the saved model answers (JP, 2026-12-21:
"script today's hand edits for the protocol tables"). No model is called. The tables were edited by hand before.
  python3 protocol_tables.py            compare: print every table row that would change; exit 1 if any would
  python3 protocol_tables.py --write    back up the supplement (.pre-tables-<date>) and replace the three tables
Inputs: evals/screening-2026-12-17/key.json (JP's labels) and split.json (locked test split); the answers_*.json files named in SETUPS.
Label-free cells (row names, costs) are kept as they are. The text around the tables is not rewritten: the script prints the figures
(counts, recall with its Wilson 95% interval) to check the prose against."""
import json, math, re, shutil, sys
from datetime import date
from pathlib import Path

EV = Path(__file__).resolve().parent.parent / 'evals'
SUPP = Path.home() / 'Documents/sysrevMA/Graded Work/SysRev Protocol/Systematic Review - Protocol (v5) - Supplementary Material.md'
key = json.loads((EV / 'screening-2026-12-17/key.json').read_text()); IDS = [f'k{n:03d}' for n in range(len(key))]
REL = {i: bool(k['relevant']) for i, k in zip(IDS, key)}; TEST = json.loads((EV / 'screening-2026-12-17/split.json').read_text())['test']
A = {n: json.loads((EV / p).read_text()) for n, p in {
    'haiku': 'screening-2026-12-17/answers_haiku.json', 'sonnet55': 'screening-2026-12-17/answers_sonnet.json', 'hydrogen': 'screening-2026-12-17/answers_hydrogen.json',
    'fable': 'screening-2026-12-19-second/answers_fable.json', 'opus55': 'screening-2026-12-19-second/answers_opus.json',
    'sonnet56': 'screening-2026-12-21-models-5-6/answers_sonnet56.json', 'opus56': 'screening-2026-12-21-models-5-6/answers_opus56.json',
    'opus56s': 'screening-2026-12-21-models-5-6/answers_opus56_after_sonnet56.json'}.items()}
r = lambda m, i: (A[m].get(i) or {}).get('relevance')
first = lambda m: (lambda i: (r(m, i) or 0) >= 1)                                      # sent to JP: relevance 1 to 3; no answer counts as not sent
chain = lambda f, s: (lambda i: first(f)(i) and r(s, i) != 0)                         # a second-opinion 0 sets the record aside as "likely no"
f2 = lambda x: f'{x:.2f}'


def counts(sent, ids):
    tp = sum(sent(i) and REL[i] for i in ids); fp = sum(sent(i) and not REL[i] for i in ids); fn = sum(REL[i] and not sent(i) for i in ids); tn = len(ids) - tp - fp - fn
    return tp, fn, fp, tn


def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return f'{c - h:.2f} to {min(1, c + h):.2f}'


def c1():
    rows = []
    for m in ('haiku', 'sonnet55', 'hydrogen'):
        tp, fn, fp, tn = counts(first(m), IDS)
        rows.append([str(len(IDS)), *map(str, (tp, fn, fp, tn)), f2(tp / (tp + fn)), f2(tn / (tn + fp)), f2(tp / (tp + fp)), f2(2 * tp / (2 * tp + fp + fn)), f2((tp + tn) / len(IDS))])
    return None, rows


def c3():
    sent = [i for i in IDS if first('haiku')(i)]; kept_all = sum(REL[i] for i in sent); st = [i for i in TEST if i in sent]; kept_test = sum(REL[i] for i in st)
    head = {2: f'Relevant records kept (of {kept_all})', 4: f'Test split: relevant kept (of the {kept_test} Haiku sent)'}
    rows = []
    for f in (first('haiku'), chain('haiku', 'fable'), chain('haiku', 'opus55')):
        left = [i for i in sent if f(i)]; rows.append([str(len(left)), str(sum(REL[i] for i in left)), f2(sum(REL[i] for i in left) / len(left)), f"{sum(REL[i] for i in st if f(i))} of {kept_test}", None])
    return head, rows


def c4():
    head = {10: f'Test split: relevant found (of {sum(REL[i] for i in TEST)}); precision'}
    rows = []
    for f in (first('haiku'), chain('haiku', 'opus55'), chain('haiku', 'opus56'), first('sonnet56'), chain('sonnet56', 'opus56s')):
        tp, fn, fp, tn = counts(f, IDS); ttp, _, tfp, _ = counts(f, TEST)
        rows.append([str(tp + fp), *map(str, (tp, fn, fp, tn)), f2(tp / (tp + fn)), f2(tn / (tn + fp)), f2(tp / (tp + fp)), f2(2 * tp / (2 * tp + fp + fn)), f'{ttp}; {f2(ttp / (ttp + tfp))}'])
    return head, rows


TABLES = {'**Table C1. Screening evaluation': c1, '**Table C3. Second opinion': c3, '**Table C4. Newer models': c4}
cells = lambda line: [c.strip() for c in line.strip().strip('|').split('|')]
lines = SUPP.read_text().split('\n'); changed = []
for start, fn in TABLES.items():
    h = next(n for n, l in enumerate(lines) if l.startswith(start)); t = next(n for n in range(h + 1, len(lines)) if lines[n].startswith('|'))
    head, rows = fn(); hc = cells(lines[t])
    for c, v in (head or {}).items(): hc[c] = v
    new = ['| ' + ' | '.join(hc) + ' |']
    for k, vals in enumerate(rows):
        old = cells(lines[t + 2 + k]); new.append('| ' + ' | '.join([old[0]] + [o if v is None else v for o, v in zip(old[1:], vals)]) + ' |')
    for n, l in zip([t] + list(range(t + 2, t + 2 + len(rows))), new):
        if lines[n] != l: changed.append((start.strip('*'), lines[n], l)); lines[n] = l
for name, o, n in changed: print(f'{name}\n  was: {o}\n  now: {n}')
print(f'{len(changed)} table rows differ from the labels and answers' if changed else 'tables match the labels and answers')
P = sum(REL.values())
for name, f in (('Haiku 5.5', first('haiku')), ('Sonnet 5.6', first('sonnet56')), ('Sonnet 5.6, then Opus 5.6', chain('sonnet56', 'opus56s'))):
    tp, fn, fp, tn = counts(f, IDS); print(f'for the text: {name}: {tp} of {P} relevant, recall 95% CI {wilson(tp, P)}, {tp + fp} sent; missed: {[key[int(i[1:])]["title"][:50] for i in IDS if REL[i] and not f(i)]}')
if '--write' in sys.argv and changed:
    b = SUPP.with_name(SUPP.name + f'.pre-tables-{date.today()}'); shutil.copy2(SUPP, b); SUPP.write_text('\n'.join(lines)); print('written; backup', b.name)
sys.exit(1 if changed and '--write' not in sys.argv else 0)
