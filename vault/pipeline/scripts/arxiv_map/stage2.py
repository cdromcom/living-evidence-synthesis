#!/usr/bin/env python3
"""Stage 2 leave-one-out (JP 2026-12-11): re-rank the stage-1 candidates with stronger embedders.
  python stage2.py OUTDIR [model ...]     models from: static yuan yuan-instr specter2 (each needs pool_<m>.npy / seeds_<m>.npy; yuan-instr uses pool_yuan.npy)
Test 1, end to end (arXiv seeds only): the hidden seed is ranked within its own leave-one-out stage-1 list (20,000 records); a seed that stage 1 missed counts as missed.
Test 2, re-ranking (all 121 seeds): the hidden seed's own vector is added to the pool's production list (the 20,000 records stage 1 returns with all seeds) and ranked there.
Hybrid systems add bm25 (test 1 only, since the bm25 scores exist only for arXiv records) by reciprocal rank fusion."""
import json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import loo
loo.RRF_TOP = 20000
out = Path(sys.argv[1]); models = sys.argv[2:] or ['static', 'yuan', 'yuan-instr', 'specter2']; KS = [10, 50, 100, 500, 2000]; t0 = time.time()
seeds = json.load(open(out / 'seeds.json')); Z = np.load(out / 'pool.npz'); pool = Z['pool']; pos = {int(r): i for i, r in enumerate(pool)}
SR = json.load(open(out / 'seed_rows.json')); own = {int(k): v for k, v in SR['own'].items()}; seed_rows = set(own.values()) | {r for v in SR['copies'].values() for r in v}
tasks = sorted({s['task'] for s in seeds}); groups = [np.array([j for j, s in enumerate(seeds) if s['task'] == g]) for g in tasks]
def vecs(m):
    base = 'yuan' if m == 'yuan-instr' else m   # static vectors come from stage1.py
    P = np.load(out / f'pool_{base}.npy'); qd = np.load(out / f'seeds_{base}.npy'); qq = np.load(out / f'seeds_{m}.npy'); return P, qq, qd   # qq: seed as query, qd: seed as document
Sb_full = np.load(out / 'bm25_seed.npy', mmap_mode='r'); Sb = np.asarray(Sb_full[:, pool], np.float32)
res = {}; ranks = {}
for m in models:
    P, qq, qd = vecs(m); S = qq @ P.T; G = qq @ qq.T; cn = lambda g: float(np.sqrt(G[np.ix_(g, g)].sum()))
    excl_pool = np.array([pos[r] for r in seed_rows if r in pos])
    for system in ([m, m + '+bm25'] if True else [m]):
        for meth in 'ABCD':
            r1 = []
            for t in sorted(own):   # test 1
                lst = Z[f't{t}']; row = own[t]
                if row not in set(lst.tolist()): r1.append(10**6); continue
                cols = np.array([pos[r] for r in lst]); tp = int(np.where(cols == pos[row])[0][0])
                if system == m: L = [l[cols] for l in loo.group_scores(S, groups, t, meth, cn)]
                else: L = [loo.rrf(a[cols], b[cols]) for a, b in zip(loo.group_scores(S, groups, t, meth, cn), loo.group_scores(Sb, groups, t, meth))]
                r1.append(loo.position(L, tp, np.array([], int), len(cols), zero_missing=(system != m)))
            key = f'{meth}-{system}'; res.setdefault('test1_end_to_end', {})[key] = loo.summarize(r1, KS); ranks.setdefault('test1', {})[key] = dict(zip([seeds[t]['pdf'] for t in sorted(own)], r1))
            if system != m: print(m, system, meth, res['test1_end_to_end'][key], flush=True); continue
            r2 = []; prod = Z['prod']; cols = np.array([pos[r] for r in prod])
            for t in range(len(seeds)):   # test 2
                extra = (qq @ qd[t])[:, None]; S2 = np.concatenate([S[:, cols], extra], 1)
                L = loo.group_scores(S2, groups, t, meth, cn); r2.append(loo.position(L, S2.shape[1] - 1, np.array([], int), S2.shape[1]))
            res.setdefault('test2_reranking', {})[key] = loo.summarize(r2, KS); ranks.setdefault('test2', {})[key] = dict(zip([seeds[t]['pdf'] for t in range(len(seeds))], r2))
            print(m, meth, 'test1', res['test1_end_to_end'][key], 'test2', res['test2_reranking'][key], f'{time.time()-t0:.0f}s', flush=True)
prev = json.load(open(out / 'stage2_results.json')) if (out / 'stage2_results.json').exists() else {}
for k in res: prev.setdefault(k, {}).update(res[k])
json.dump(prev, open(out / 'stage2_results.json', 'w'), indent=1)
pr = json.load(open(out / 'stage2_ranks.json')) if (out / 'stage2_ranks.json').exists() else {}
for k in ranks: pr.setdefault(k, {}).update(ranks[k])
json.dump(pr, open(out / 'stage2_ranks.json', 'w'), indent=1)
