#!/usr/bin/env python3
"""Stage 1 leave-one-out over all 3.27M arXiv records, and the candidate pool for stage 2 (JP 2026-12-11).
  python stage1.py OUTDIR
Inputs in OUTDIR: static512.npy, meta.jsonl, bm25_seed.npy, seeds.json. Outputs: stage1_results.json (recall per method and system),
stage1_ranks.json (each target's position), pool.npz (rows of the stage-2 pool and each target's leave-one-out stage-1 list), seed_rows.json."""
import json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import loo
from sentence_transformers import SentenceTransformer
out = Path(sys.argv[1]); K1 = 20000; KS = [100, 500, 2000, 10000, 20000]; t0 = time.time()
seeds = json.load(open(out / 'seeds.json')); ids = [json.loads(l)['id'] for l in open(out / 'meta.jsonl')]; row_of = {x: i for i, x in enumerate(ids)}
E = np.load(out / 'static512.npy', mmap_mode='r'); N = E.shape[0]
m = SentenceTransformer('sentence-transformers/static-retrieval-mrl-en-v1', device='cpu')
Q = m.encode([s['title'] + '. ' + s['abstract'] for s in seeds], normalize_embeddings=True, truncate_dim=512).astype(np.float32)
Sd = np.zeros((len(seeds), N), np.float32)
for i in range(0, N, 500000): Sd[:, i:i+500000] = Q @ np.asarray(E[i:i+500000], dtype=np.float32).T
Sb = np.load(out / 'bm25_seed.npy').astype(np.float32); print('loaded', f'{time.time()-t0:.0f}s', flush=True)
# seed rows: exact arXiv match, plus copies (static cosine >= 0.95 to a seed, i.e. another version or a near-identical record)
own = {j: row_of[s['arxiv_id']] for j, s in enumerate(seeds) if s.get('arxiv_id') in row_of}
copies = {j: [int(r) for r in np.where(Sd[j] >= 0.95)[0]] for j in range(len(seeds))}
seed_rows = set(own.values()) | {r for v in copies.values() for r in v}
json.dump({'own': own, 'copies': copies}, open(out / 'seed_rows.json', 'w'))
tasks = sorted({s['task'] for s in seeds}); groups = [np.array([j for j, s in enumerate(seeds) if s['task'] == g]) for g in tasks]
G = Q @ Q.T; cn = lambda g: float(np.sqrt(G[np.ix_(g, g)].sum()))   # norm of the sum of seed vectors, for centroid cosine
targets = sorted(own); res = {}; ranks = {}
for meth in 'ABCD':
    for system in ('dense', 'bm25', 'hybrid'):
        rk = []
        for t in targets:
            row = own[t]; excl = np.array(sorted(seed_rows - {row}))
            if system == 'dense': L = loo.group_scores(Sd, groups, t, meth, cn)
            elif system == 'bm25': L = loo.group_scores(Sb, groups, t, meth)
            else: L = [loo.rrf(a, b) for a, b in zip(loo.group_scores(Sd, groups, t, meth, cn), loo.group_scores(Sb, groups, t, meth))]
            rk.append(loo.position(L, row, excl, K1, zero_missing=(system == 'hybrid')))
        res[f'{meth}-{system}'] = loo.summarize(rk, KS); ranks[f'{meth}-{system}'] = dict(zip([seeds[t]['pdf'] for t in targets], rk))
        print(meth, system, res[f'{meth}-{system}'], f'{time.time()-t0:.0f}s', flush=True)
json.dump({'n_targets': len(targets), 'n_records': N, 'n_seed_rows_removed': len(seed_rows), 'results': res}, open(out / 'stage1_results.json', 'w'), indent=1)
json.dump(ranks, open(out / 'stage1_ranks.json', 'w'), indent=1)
# pool: method D hybrid (task quotas, dense + bm25), each target's leave-one-out list, plus the list made with all seeds, plus all seed rows
excl_all = np.array(sorted(seed_rows)); full = [loo.rrf(a, b) for a, b in zip(loo.group_scores(Sd, groups, -1, 'D', cn), loo.group_scores(Sb, groups, -1, 'D'))]
prod = loo.merged_list(full, excl_all, K1); lists = {}
for t in targets:
    row = own[t]; excl = np.array(sorted(seed_rows - {row}))
    lists[t] = loo.merged_list([loo.rrf(a, b) for a, b in zip(loo.group_scores(Sd, groups, t, 'D', cn), loo.group_scores(Sb, groups, t, 'D'))], excl, K1)
pool = sorted(set(prod) | {r for l in lists.values() for r in l} | seed_rows)
np.savez(out / 'pool.npz', pool=np.array(pool), prod=np.array(prod), **{f't{t}': np.array(l) for t, l in lists.items()})
np.save(out / 'seeds_static.npy', Q); np.save(out / 'pool_static.npy', np.asarray(E[np.array(pool)], np.float32))
print('pool', len(pool), f'{time.time()-t0:.0f}s')
