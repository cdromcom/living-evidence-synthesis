#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt). This is a one-off script of an earlier cycle (embedding or Haiku based); the live sources (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Few-shot Haiku 5.5 test against JP's yes/no labels on the Elicit 2026-11-24 tab, records published 2023 or later (JP, 2026-12-03).
Each run shows Haiku 10 yes and 10 no labelled papers (title, full abstract, JP's decision) in the system prompt and scores the remaining labelled papers only.
Two different random example sets (seeds 1 and 2); the same held-out papers are scored by zero-shot Haiku and by the three-model embedding screen (majority vote and mean margin).
  python3 elicit_fewshot_test.py     reads llm_elicit_labels/{records,years,answers}.json written by elicit_haiku_test.py; writes fewshot_results.json"""
import json, os, random, sys, time
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault('LIVES_LLM_OUT', str(Path.home() / '.cache/lives-bench/screening/llm_elicit_labels')); os.environ['LIVES_SEED_MODE'] = 'abstract'
import llm_abstract_screen as A, llm_batch as L, llm_title_screen as T, daily_candidates as DC
D = A.OUT
rec = json.load(open(D / 'records.json'))['records']; yr = json.load(open(D / 'years.json')); zero = json.load(open(D / 'answers.json'))
pool = [d for d in rec if yr[d] >= 2023 and d in zero]; yes = [d for d in pool if rec[d]['label'] == 'yes']; no = [d for d in pool if rec[d]['label'] == 'no']
# embedding screen (texts are cached, so this is quick): majority decision and mean margin
rows, _, _ = DC.score_rows_embedding_retired([{'title': rec[d]['title'], 'abstract': rec[d]['abstract'], 'doi': d, 'source_id': d} for d in pool], 'elicit', 'few-shot test', datetime.now())
emb = {d: {'decision': r[3], 'votes': r[4], 'margin': r[7]} for d, r in zip(pool, rows)}
FS = ("\n\nBelow are papers the human reviewer already decided. Use them to calibrate your relevance scores: relevance 3 means the reviewer would include a paper like this; "
      "0 or 1 means the reviewer would exclude it. Judge the new paper against the review question and against these decisions.\n\n")


def prompt(ex):
    return A.SYSTEM + FS + '\n\n'.join(f"Example {i + 1}\nTitle: {rec[d]['title']}\nAbstract: {rec[d]['abstract']}\nReviewer decision: {'include' if rec[d]['label'] == 'yes' else 'exclude'}" for i, d in enumerate(ex))


def metrics(ids, pred):
    ty = [d for d in ids if rec[d]['label'] == 'yes']; tn = [d for d in ids if rec[d]['label'] == 'no']
    tp = sum(pred(d) for d in ty); fp = sum(pred(d) for d in tn); P = tp / (tp + fp) if tp + fp else 0; R = tp / len(ty); F = 2 * P * R / (P + R) if P + R else 0
    return {'n': len(ids), 'yes': len(ty), 'no': len(tn), 'tp': tp, 'fp': fp, 'fn': len(ty) - tp, 'tn': len(tn) - fp, 'precision': round(P, 3), 'recall': round(R, 3), 'specificity': round((len(tn) - fp) / len(tn), 3), 'f1': round(F, 3), 'accuracy': round((tp + len(tn) - fp) / len(ids), 3)}


out = {'pool': {'n': len(pool), 'yes': len(yes), 'no': len(no)}, 'runs': {}}
for seed in (1, 2):
    rnd = random.Random(seed); ex = rnd.sample(yes, 10) + rnd.sample(no, 10); rnd.shuffle(ex); test = [d for d in pool if d not in ex]
    sysm = prompt(ex); job = L.submit_batch([L.Req(d, A.MODEL, f"Title: {rec[d]['title']}\nAbstract: {rec[d]['abstract']}", system=sysm, effort='none', max_tokens=120) for d in test])
    print('seed', seed, 'submitted', job['id'], len(test), flush=True)
    while L.poll_batch(job) == 'running': time.sleep(20)
    res = L.fetch_batch(job); fs = {}
    for i, r in res.items():
        a = T.parse(r.text) if r.ok else None
        if a: fs[i] = a['relevance']
    ids = [d for d in test if d in fs]
    out['runs'][seed] = {'examples': ex, 'test': metrics(ids, lambda d: False) | {}, 'zero_shot_3': metrics(ids, lambda d: zero[d]['relevance'] >= 3), 'few_shot_3': metrics(ids, lambda d: fs[d] >= 3), 'few_shot_2': metrics(ids, lambda d: fs[d] >= 2),
                         'embed_majority_include': metrics(ids, lambda d: emb[d]['decision'] == 'include'), 'embed_include_or_maybe': metrics(ids, lambda d: emb[d]['decision'] != 'exclude'), 'embed_mean_margin_pos': metrics(ids, lambda d: emb[d]['margin'] > 0),
                         'few_shot_dist': {k: sum(1 for d in ids if fs[d] == k) for k in (3, 2, 1, 0)}, 'answers': fs}
json.dump({**out, 'embedding': emb}, open(D / 'fewshot_results.json', 'w'), indent=1)
for s, r in out['runs'].items():
    print('\nseed', s, 'held-out', r['zero_shot_3']['n'], 'papers:', r['zero_shot_3']['yes'], 'yes,', r['zero_shot_3']['no'], 'no')
    for k in ('zero_shot_3', 'few_shot_3', 'few_shot_2', 'embed_majority_include', 'embed_include_or_maybe', 'embed_mean_margin_pos'): print(f'  {k:24s}', {x: r[k][x] for x in ('precision', 'recall', 'specificity', 'f1', 'accuracy', 'tp', 'fp')})
