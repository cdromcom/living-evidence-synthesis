#!/usr/bin/env python3
"""Candidate list for JP (JP 2026-12-11): the stage-1 production list (all seeds used) re-ranked by a stage-2 model, per task (method C: each record scored by its cosine to the task's average seed vector; the closest seed is also listed).
  python candidates.py OUTDIR MODEL [PER_TASK]      -> OUTDIR/candidates_<MODEL>.csv
Columns: task, rank_in_task, arxiv_id, url, year, title, categories, similarity (cosine to the task average), closest_seed (PDF file name),
in_v3_boolean_hits (1 = also returned by the arXiv version 3 Boolean query on this snapshot, 2026-12-02 run, 2023 onward).
A record appears once, under the task where it ranks highest."""
import csv, json, sys
from pathlib import Path
import numpy as np
out, M = Path(sys.argv[1]), sys.argv[2]; K = int(sys.argv[3]) if len(sys.argv) > 3 else 100
seeds = json.load(open(out / 'seeds.json')); Z = np.load(out / 'pool.npz'); pool = Z['pool']; pos = {int(r): i for i, r in enumerate(pool)}; prod = Z['prod']
recs = [json.loads(l) for l in open(out / 'pool_texts.jsonl')]; P = np.load(out / f'pool_{M}.npy'); Q = np.load(out / f'seeds_{M}.npy')
meta_year = {}
cols = np.array([pos[int(r)] for r in prod]); S = Q @ P[cols].T
boolean = {json.loads(l)['id'] for l in open(Path.home() / '.cache/lives-bench/screening/arxiv_local_hits.jsonl')}
tasks = sorted({s['task'] for s in seeds}); best = {}
for g in tasks:
    idx = np.array([j for j, s in enumerate(seeds) if s['task'] == g]); sg = S[idx]; arg = idx[sg.argmax(0)]
    c = Q[idx].sum(0); c /= np.linalg.norm(c); mx = P[cols] @ c; order = np.argsort(-mx)
    for rk, c in enumerate(order[:K * 3]):
        if c not in best or rk < best[c][1]: best[c] = (g, rk, float(mx[c]), int(arg[c]))
rows = []
for g in tasks:
    mine = sorted([(v[1], c, v) for c, v in best.items() if v[0] == g])[:K]
    for i, (_, c, v) in enumerate(mine):
        r = recs[cols[c]]; rows.append([g, i + 1, r['id'], f'https://arxiv.org/abs/{r["id"]}', '20' + r['id'][:2] if r['id'][:2].isdigit() and '.' in r['id'] else '', r['title'], r['cat'], round(v[2], 3), seeds[v[3]]['pdf'], int(r['id'] in boolean)])
with open(out / f'candidates_{M}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['task', 'rank_in_task', 'arxiv_id', 'url', 'year_from_id', 'title', 'categories', 'similarity', 'closest_seed', 'in_v3_boolean_hits']); w.writerows(rows)
print(len(rows), 'rows;', sum(r[-1] for r in rows), 'also in the v3 Boolean hits')
