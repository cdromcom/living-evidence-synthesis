#!/usr/bin/env python3
"""Sonnet 5.5 against JP's yes/no labels on the Elicit 2026-11-24 tab (JP, 2026-12-03). Same Sonnet prompt as llm_sonnet_arxiv.py; one batch for the 111 labelled records with an abstract; Sonnet does not see the labels or Haiku's answers.
  python3 elicit_sonnet_test.py run      submits, waits, writes llm_elicit_labels/sonnet_answers.json and prints the cost, time and agreement tables (all labelled; 2023 onward)"""
import json, os, sys, time, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault('LIVES_LLM_NO_SEEDS', '1')
import llm_batch as L, llm_sonnet_arxiv as S
D = Path.home() / '.cache/lives-bench/screening/llm_elicit_labels'
rec = json.load(open(D / 'records.json'))['records']; yrs = json.load(open(D / 'years.json'))
reqs = S.reqs({d: (v['title'], v['abstract']) for d, v in rec.items()})
t0 = time.strftime('%H:%M:%S'); job = L.submit_batch(reqs); print('submitted', job['id'], job['n'], 'at', t0, flush=True)
while L.poll_batch(job) == 'running': time.sleep(30)
res = L.fetch_batch(job); ans = {}; tin = tout = 0
for i, r in res.items():
    a = S.parse(r.text) if r.ok else None
    if a: ans[i] = a; tin += r.tin; tout += r.tout
    else: print('failed', i, r.err if not r.ok else r.text[:150])
json.dump(ans, open(D / 'sonnet_answers.json', 'w')); t1 = time.strftime('%H:%M:%S')
print('answers', len(ans), 'of', len(rec), 'tokens in/out', tin, tout, 'batch cost USD', round(L.cost(S.MODEL, tin, tout, batch=True), 3), 'started', t0, 'finished', t1)
for name, keep in (('all labelled', lambda d: True), ('2023 onward', lambda d: yrs.get(d, 0) >= 2023)):
    ds = [d for d in ans if keep(d)]
    print(name, collections.Counter(rec[d]['label'] for d in ds))
    for thr in (3, 2):
        tp = sum(rec[d]['label'] == 'yes' and ans[d]['relevance'] >= thr for d in ds); fp = sum(rec[d]['label'] == 'no' and ans[d]['relevance'] >= thr for d in ds)
        fn = sum(rec[d]['label'] == 'yes' and ans[d]['relevance'] < thr for d in ds); tn = sum(rec[d]['label'] == 'no' and ans[d]['relevance'] < thr for d in ds)
        p = tp / (tp + fp) if tp + fp else 0; r_ = tp / (tp + fn) if tp + fn else 0; sp = tn / (tn + fp) if tn + fp else 0
        print(f'  Sonnet relevance >= {thr}: TP {tp} FP {fp} FN {fn} TN {tn} | precision {p:.2f} recall {r_:.2f} specificity {sp:.2f} F1 {2*p*r_/(p+r_) if p+r_ else 0:.2f} accuracy {(tp+tn)/len(ds):.2f}')
    print('  JP label x Sonnet relevance:', {lab: {k: sum(rec[d]['label'] == lab and ans[d]['relevance'] == k for d in ds) for k in (3, 2, 1, 0)} for lab in ('yes', 'no')})
