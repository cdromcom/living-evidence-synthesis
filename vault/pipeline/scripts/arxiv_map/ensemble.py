#!/usr/bin/env python3
"""Test 1 (end to end, arXiv seeds) for fused systems: yuan + specter2, and yuan + specter2 + bm25, by reciprocal rank fusion; methods C and D (JP 2026-12-11).
  python ensemble.py OUTDIR   -> adds to OUTDIR/stage2_results.json and stage2_ranks.json"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import loo
loo.RRF_TOP = 20000; out = Path(sys.argv[1]); KS = [10, 50, 100, 500, 2000]
seeds = json.load(open(out / 'seeds.json')); Z = np.load(out / 'pool.npz'); pool = Z['pool']; pos = {int(r): i for i, r in enumerate(pool)}
own = {int(k): v for k, v in json.load(open(out / 'seed_rows.json'))['own'].items()}
tasks = sorted({s['task'] for s in seeds}); groups = [np.array([j for j, s in enumerate(seeds) if s['task'] == g]) for g in tasks]
def sys_scores(m):
    P = np.load(out / f'pool_{m}.npy'); q = np.load(out / f'seeds_{m}.npy'); G = q @ q.T; return q @ P.T, (lambda g: float(np.sqrt(G[np.ix_(g, g)].sum())))
Y, cy = sys_scores('yuan'); Sp, cs = sys_scores('specter2'); Sb = np.asarray(np.load(out / 'bm25_seed.npy', mmap_mode='r')[:, pool], np.float32)
res = json.load(open(out / 'stage2_results.json')); rk_all = json.load(open(out / 'stage2_ranks.json'))
for name, parts in (('yuan+specter2', ['y', 's']), ('yuan+specter2+bm25', ['y', 's', 'b'])):
    for meth in 'CD':
        r1 = []
        for t in sorted(own):
            lst = Z[f't{t}']; row = own[t]
            if row not in set(lst.tolist()): r1.append(10**6); continue
            cols = np.array([pos[r] for r in lst]); tp = int(np.where(cols == pos[row])[0][0])
            G = {'y': loo.group_scores(Y, groups, t, meth, cy), 's': loo.group_scores(Sp, groups, t, meth, cs), 'b': loo.group_scores(Sb, groups, t, meth)}
            # reciprocal rank fusion over the parts
            L = []
            for i in range(len(G['y'])):
                f = np.zeros(len(cols))
                for p in parts:
                    s = G[p][i][cols]; o = np.argsort(-s); f[o] += 1.0 / (loo.RRF_K + np.arange(1, len(o) + 1))
                L.append(f)
            r1.append(loo.position(L, tp, np.array([], int), len(cols)))
        key = f'{meth}-{name}'; res['test1_end_to_end'][key] = loo.summarize(r1, KS); rk_all['test1'][key] = dict(zip([seeds[t]['pdf'] for t in sorted(own)], r1)); print(key, res['test1_end_to_end'][key])
json.dump(res, open(out / 'stage2_results.json', 'w'), indent=1); json.dump(rk_all, open(out / 'stage2_ranks.json', 'w'), indent=1)
