#!/usr/bin/env python3
"""Live check of screen_core.screen on JP's labelled Elicit records dated 2023 or later (the same records as ensemble_rerun_2026-12-04.csv; JP, 2026-12-04).
  python3 screen_core_test.py            dry run: counts the records and prints the cost estimate; no API call
  python3 screen_core_test.py --run      calls Perplexity (84 calls) and submits ONE Sonnet batch (jobs.json saved at submit time), writes the CSV and prints precision, recall, F1, kappa and JP-no dropped
Include = relevance 2 or 3. Since the evening of 2026-12-04 the Decision is Sonnet-decided; this test runs screen with also_perplexity=True so both models are scored against JP's labels. Cost cap USD 1 (estimate before the run, actual from the batch usage after it).
CSV: ~/.cache/lives-bench/screening/llm_elicit_labels/screen_core_test_2026-12-04.csv"""
import argparse, csv, json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import screen_core as SC, screen_decision_ensemble as E
D = E.D; OUT = D / 'screen_core_test_2026-12-04.csv'; WORK = D / 'screen_core_test_work'
EST_SONNET = SC.COST_PER_PAPER; EST_PPX = 1100 * 0.02 / 1e6   # USD per record: Sonnet batch (smoketest of 2026-12-04), Perplexity list price for about 1,100 input tokens


def main(a):
    recs = E.load_records(2023); ids = list(recs); est = len(ids) * (EST_SONNET + EST_PPX)
    print(f'{len(ids)} records (JP yes {sum(v["label"] == "yes" for v in recs.values())}, no {sum(v["label"] == "no" for v in recs.values())}); prompt {SC.PROMPT_FILE.name} sha8 {SC.prompt_sha8()}; estimated cost USD {est:.3f}; cap USD {a.cap}')
    if est > a.cap: sys.exit('estimate is above the cap; stopped')
    if not a.run: print('dry run: no API call. Add --run.'); return
    t0 = time.strftime('%H:%M:%S'); print('start', t0, flush=True)
    papers = [{'source_id': i, 'title': v['title'], 'abstract': v['abstract']} for i, v in recs.items()]
    res = SC.screen(papers, WORK, also_perplexity=True); t1 = time.strftime('%H:%M:%S')
    jp = {i: recs[i]['label'] == 'yes' for i in ids}; nno = sum(not x for x in jp.values())
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['id', 'title', 'jp_label', 'perplexity_relevance', 'decision', 'perplexity_error', 'sonnet_decision'] + ['sonnet_' + k for k in SC.KEYS])
        for i, r in zip(ids, res):
            z = r['sonnet']; w.writerow([i, recs[i]['title'], recs[i]['label'], 'ERROR' if r['perplexity_relevance'] is None else r['perplexity_relevance'], r['decision'], r['perplexity_error'][:200], SC.decision_of(z['relevance']) if z else ''] + [(z[k] if z else '') for k in SC.KEYS])
    ppx = {i: (None if r['perplexity_relevance'] is None else r['perplexity_relevance'] >= 2) for i, r in zip(ids, res)}
    son = {i: (None if not r['sonnet'] else r['sonnet']['relevance'] >= 2) for i, r in zip(ids, res)}
    fmt = lambda m: f"P {m['P']:.2f} R {m['R']:.2f} F1 {m['F1']:.2f} kappa {m['kappa']:.2f} JP-no dropped {m['dropped']} of {nno} (no answer {m['err']})"
    print('Perplexity (consulted here; include = 2 or 3): ', fmt(E.metrics(jp, ppx, ids))); print('Sonnet = the Decision (include = 2 or 3):      ', fmt(E.metrics(jp, son, ids)))
    import collections
    print('Decisions', dict(collections.Counter(r['decision'] for r in res)), '; Sonnet answers', sum(1 for r in res if r['sonnet']), 'of', len(res))
    jobs = json.loads((WORK / 'jobs.json').read_text()); import llm_batch as L; tin = tout = 0
    for k in jobs:
        for r in L.fetch_batch(jobs[k]).values(): tin += r.tin; tout += r.tout
    cost = L.cost(SC.MODEL, tin, tout, batch=True) + len(ids) * EST_PPX
    print(f'Sonnet tokens in {tin}, out {tout}; cost USD {cost:.4f} (Sonnet batch from usage, Perplexity at list price from the estimate); wrote {OUT}; start {t0}, end {t1}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--run', action='store_true'); ap.add_argument('--cap', type=float, default=1.0); main(ap.parse_args())
