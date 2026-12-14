#!/usr/bin/env python3
"""AnchorMap against UMAP, and the clusters each leads to (JP 2026-12-11).
  ~/.cache/lives-bench/venv-map/bin/python maps.py OUTDIR MODEL   (Python 3.13 environment: AnchorMap has no 3.14 build)
          MODEL = yuan | specter2 | static
Points: the 20,000 stage-1 candidates (production list, all seeds used) plus the 121 seeds. Each candidate's task = the task of its closest seed (method D).
Maps: AnchorMap 0.1.1 (CPU, defaults, random_state 0) and UMAP (defaults, random_state 0), both from the same normalized vectors (Euclidean).
Map checks: share of each point's 10 nearest neighbours kept; Spearman correlation of 3,000 points' pairwise distances (data against map); Spearman of task-centre distances; silhouette of the seeds by task.
Clusters (HDBSCAN on AnchorMap also run with leaf selection, finer clusters): ordinary pipeline = UMAP to 5 dimensions (min_dist 0) + HDBSCAN (min_cluster_size 60), as BERTopic does; AnchorMap pipeline = HDBSCAN on the AnchorMap 2-D map (same setting).
Both are compared with the task assignment (NMI, ARI) and named by their top title words (class-based TF-IDF).
Writes OUTDIR/maps_<MODEL>.json, OUTDIR/map_<MODEL>_tasks.png, OUTDIR/map_<MODEL>_clusters.png, OUTDIR/clusters_<MODEL>.csv"""
import json, sys, time, csv
from pathlib import Path
import numpy as np
out, M = Path(sys.argv[1]), sys.argv[2]; t0 = time.time(); rng = np.random.default_rng(0)
seeds = json.load(open(out / 'seeds.json')); Z = np.load(out / 'pool.npz'); pool = Z['pool']; pos = {int(r): i for i, r in enumerate(pool)}; prod = Z['prod']
recs = [json.loads(l) for l in open(out / 'pool_texts.jsonl')]
P = np.load(out / f'pool_{M}.npy'); Q = np.load(out / f'seeds_{M}.npy')   # static vectors are saved by stage2_prep (main environment)
cols = np.array([pos[int(r)] for r in prod]); X = np.concatenate([P[cols], Q]); X /= np.linalg.norm(X, axis=1, keepdims=True); n = len(cols)
titles = [recs[c]['title'] for c in cols] + [s['title'] for s in seeds]
tasks = sorted({s['task'] for s in seeds}); st = np.array([tasks.index(s['task']) for s in seeds])
sim = X[:n] @ Q.T; near = sim.argmax(1); lab = np.concatenate([st[near], st]); is_seed = np.r_[np.zeros(n, bool), np.ones(len(seeds), bool)]
from anchormap import AnchorMap
import umap, hdbscan, faiss
from scipy.stats import spearmanr
from sklearn.metrics import silhouette_score, normalized_mutual_info_score as nmi, adjusted_rand_score as ari
from sklearn.feature_extraction.text import CountVectorizer
T = {}; t = time.time(); Ya = AnchorMap(random_state=0).fit_transform(X); T['anchormap_s'] = round(time.time() - t)
t = time.time(); Yu = umap.UMAP(random_state=0).fit_transform(X); T['umap_s'] = round(time.time() - t)
def knn(A, k=10):
    ix = faiss.IndexFlatL2(A.shape[1]); ix.add(np.ascontiguousarray(A, np.float32)); return ix.search(np.ascontiguousarray(A, np.float32), k + 1)[1][:, 1:]
Kx = knn(X); s3 = rng.choice(len(X), 3000, replace=False)
from scipy.spatial.distance import pdist
dx = pdist(X[s3]); cen = lambda A: np.array([A[lab == g].mean(0) for g in range(len(tasks))])
def checks(Y):
    Ky = knn(Y); keep = np.mean([len(set(a) & set(b)) / 10 for a, b in zip(Kx, Ky)])
    return {'knn10_kept': round(float(keep), 3), 'distance_spearman': round(float(spearmanr(dx, pdist(Y[s3]))[0]), 3),
            'task_centre_spearman': round(float(spearmanr(pdist(cen(X)), pdist(cen(Y)))[0]), 3), 'seed_silhouette_by_task': round(float(silhouette_score(Y[is_seed], st)), 3)}
R = {'model': M, 'points': len(X), 'seconds': T, 'data_seed_silhouette_by_task': round(float(silhouette_score(X[is_seed], st, metric='cosine')), 3), 'anchormap': checks(Ya), 'umap': checks(Yu)}
t = time.time(); U5 = umap.UMAP(n_components=5, min_dist=0.0, random_state=0).fit_transform(X); cu = hdbscan.HDBSCAN(min_cluster_size=60).fit_predict(U5); T['umap5_hdbscan_s'] = round(time.time() - t)
ca = hdbscan.HDBSCAN(min_cluster_size=60).fit_predict(Ya); cl = hdbscan.HDBSCAN(min_cluster_size=60, cluster_selection_method='leaf').fit_predict(Ya)
def cl_checks(c):
    k = c >= 0; seed_pur = []
    for g in range(len(tasks)):
        cs = c[is_seed][st == g]; cs = cs[cs >= 0]
        if len(cs): seed_pur.append(np.bincount(cs).max() / (st == g).sum())
    return {'clusters': int(c.max() + 1), 'unclustered_share': round(float((~k).mean()), 3), 'nmi_with_tasks': round(float(nmi(lab[k], c[k])), 3), 'ari_with_tasks': round(float(ari(lab[k], c[k])), 3),
            'seeds_same_cluster_share': round(float(np.mean(seed_pur)), 3)}
R['clusters'] = {'umap5_hdbscan': cl_checks(cu), 'anchormap_hdbscan': cl_checks(ca), 'anchormap_hdbscan_leaf': cl_checks(cl)}
cv = CountVectorizer(stop_words='english', min_df=5, token_pattern=r'(?u)\b[a-zA-Z][a-zA-Z\-]{2,}\b'); C = cv.fit_transform(titles); voc = np.array(cv.get_feature_names_out())
def names(c):
    out = {}; tot = np.asarray(C.sum(0)).ravel() + 1
    for k in range(c.max() + 1):
        f = np.asarray(C[c == k].sum(0)).ravel(); w = f / (f.sum() + 1) * np.log(1 + len(titles) / tot); out[k] = ' '.join(voc[np.argsort(-w)[:6]])
    return out
na, nu, nl = names(ca), names(cu), names(cl)
with open(out / f'clusters_{M}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['pipeline', 'cluster', 'size', 'seeds_in_cluster', 'top_task', 'top_task_share', 'top_title_words'])
    for pname, c, nm in (('anchormap_hdbscan', ca, na), ('anchormap_hdbscan_leaf', cl, nl), ('umap5_hdbscan', cu, nu)):
        for k in range(c.max() + 1):
            msk = c == k; tl = np.bincount(lab[msk], minlength=len(tasks)); w.writerow([pname, k, int(msk.sum()), int((msk & is_seed).sum()), tasks[tl.argmax()], round(tl.max() / msk.sum(), 2), nm[k]])
R['seconds'] = T; json.dump(R, open(out / f'maps_{M}.json', 'w'), indent=1); np.savez(out / f'maps_{M}_coords.npz', anchormap=Ya, umap=Yu, umap5=U5, lab=lab, is_seed=is_seed, ca=ca, cu=cu, cl=cl)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
pal = plt.get_cmap('tab10')
def panel(ax, Y, colors, title):
    ax.scatter(Y[~is_seed, 0], Y[~is_seed, 1], c=colors[~is_seed], s=1.5, alpha=0.45, linewidths=0)
    ax.scatter(Y[is_seed, 0], Y[is_seed, 1], c=colors[is_seed], s=46, marker='*', edgecolors='black', linewidths=0.6); ax.set_title(title, fontsize=12); ax.set_xticks([]); ax.set_yticks([])
fig, axs = plt.subplots(1, 2, figsize=(17, 8.2)); col = np.array([pal(g) for g in lab])
panel(axs[0], Ya, col, f'AnchorMap ({T["anchormap_s"]} s)'); panel(axs[1], Yu, col, f'UMAP ({T["umap_s"]} s)')
from matplotlib.lines import Line2D
fig.legend([Line2D([], [], marker='o', ls='', color=pal(g)) for g in range(len(tasks))], tasks, loc='lower center', ncol=len(tasks), fontsize=10, frameon=False)
fig.suptitle(f'{len(cols):,} arXiv candidates and 121 seeds (stars), {M} embeddings, coloured by the task of the closest seed', fontsize=13); fig.tight_layout(rect=(0, 0.05, 1, 0.96)); fig.savefig(out / f'map_{M}_tasks.png', dpi=170)
cmap = plt.get_cmap('tab20'); cc = lambda c: np.array([cmap(k % 20) if k >= 0 else (0.82, 0.82, 0.82, 1) for k in c])
fig, axs = plt.subplots(1, 3, figsize=(25, 8.2)); panel(axs[0], Ya, cc(ca), f'HDBSCAN on AnchorMap: {ca.max()+1} clusters'); panel(axs[1], Ya, cc(cl), f'HDBSCAN (leaf) on AnchorMap: {cl.max()+1} clusters'); panel(axs[2], Yu, cc(cu), f'UMAP 5-D + HDBSCAN (shown on the UMAP map): {cu.max()+1} clusters')
fig.suptitle('Clusters (grey = not in any cluster)', fontsize=13); fig.tight_layout(rect=(0, 0, 1, 0.96)); fig.savefig(out / f'map_{M}_clusters.png', dpi=170)
print(json.dumps(R), f'{time.time()-t0:.0f}s')
