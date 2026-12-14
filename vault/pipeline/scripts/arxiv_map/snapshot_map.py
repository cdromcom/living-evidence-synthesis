#!/usr/bin/env python3
"""Where the seed tasks sit in all of arXiv (JP 2026-12-11): AnchorMap against UMAP on a random sample of 300,000 records plus the 20,000 stage-1 candidates and the 121 seeds, static vectors.
  ~/.cache/lives-bench/venv-map/bin/python snapshot_map.py OUTDIR      -> OUTDIR/snapshot_map.png, OUTDIR/snapshot_map.json
Colour = arXiv archive of the record's first category (cs, math, physics archives grouped, and so on); candidates black, seeds red stars."""
import json, sys, time
from pathlib import Path
import numpy as np
out = Path(sys.argv[1]); t0 = time.time(); rng = np.random.default_rng(0)
E = np.load(out / 'static512.npy', mmap_mode='r'); N = E.shape[0]; Z = np.load(out / 'pool.npz'); prod = Z['prod']
cats = [(json.loads(l)['cat'] or '').split()[0] for l in open(out / 'meta.jsonl')]
grp = lambda c: 'cs' if c.startswith('cs') else 'math' if c.startswith('math') else 'stat' if c.startswith('stat') else 'eess' if c.startswith('eess') else 'econ/q-fin' if c.startswith(('econ', 'q-fin')) else 'q-bio' if c.startswith('q-bio') else 'physics (all archives)'
samp = np.setdiff1d(rng.choice(N, 300000, replace=False), prod); rows = np.r_[samp, prod]
X = np.asarray(E[np.sort(rows)], np.float32); order = np.argsort(np.argsort(rows)); X = X[order]   # memmap reads in sorted order, then back to rows order
Q = np.load(out / 'seeds_static.npy'); X = np.concatenate([X, Q]); X /= np.linalg.norm(X, axis=1, keepdims=True)
ns, npd = len(samp), len(prod); G = [grp(cats[r]) for r in samp]; names = sorted(set(G)); gi = np.array([names.index(g) for g in G])
from anchormap import AnchorMap
import umap
T = {}; t = time.time(); Ya = AnchorMap(random_state=0).fit_transform(X); T['anchormap_s'] = round(time.time() - t)
t = time.time(); Yu = umap.UMAP(random_state=0, low_memory=True).fit_transform(X); T['umap_s'] = round(time.time() - t)
from scipy.stats import spearmanr; from scipy.spatial.distance import pdist
s3 = rng.choice(len(X), 3000, replace=False); dx = pdist(X[s3])
R = {'points': len(X), 'sample': ns, 'candidates': npd, 'seconds': T, 'distance_spearman': {'anchormap': round(float(spearmanr(dx, pdist(Ya[s3]))[0]), 3), 'umap': round(float(spearmanr(dx, pdist(Yu[s3]))[0]), 3)}}
json.dump(R, open(out / 'snapshot_map.json', 'w'), indent=1); np.savez(out / 'snapshot_map_coords.npz', anchormap=Ya, umap=Yu, rows=rows)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D
pal = plt.get_cmap('Set2'); fig, axs = plt.subplots(1, 2, figsize=(17, 8.4))
for ax, Y, nm in ((axs[0], Ya, f'AnchorMap ({T["anchormap_s"]} s)'), (axs[1], Yu, f'UMAP ({T["umap_s"]} s)')):
    ax.scatter(Y[:ns, 0], Y[:ns, 1], c=[pal(g) for g in gi], s=0.3, alpha=0.35, linewidths=0)
    ax.scatter(Y[ns:ns + npd, 0], Y[ns:ns + npd, 1], c='black', s=0.6, alpha=0.5, linewidths=0)
    ax.scatter(Y[ns + npd:, 0], Y[ns + npd:, 1], c='red', s=40, marker='*', edgecolors='white', linewidths=0.4); ax.set_title(nm, fontsize=12); ax.set_xticks([]); ax.set_yticks([])
h = [Line2D([], [], marker='o', ls='', color=pal(i)) for i in range(len(names))] + [Line2D([], [], marker='o', ls='', color='black'), Line2D([], [], marker='*', ls='', color='red')]
fig.legend(h, names + ['stage-1 candidates (20,000)', 'seeds (121)'], loc='lower center', ncol=len(h), fontsize=10, frameon=False)
fig.suptitle(f'All of arXiv, sampled: {ns:,} random records, static embeddings', fontsize=13); fig.tight_layout(rect=(0, 0.05, 1, 0.96)); fig.savefig(out / 'snapshot_map.png', dpi=170)
print(json.dumps(R), f'{time.time()-t0:.0f}s')
