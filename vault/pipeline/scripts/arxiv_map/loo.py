#!/usr/bin/env python3
"""Leave-one-out test of seed-based retrieval (JP 2026-12-11). Shared by stage 1 (all 3.27M records) and stage 2 (the candidate pool).
For each seed found in the arXiv snapshot (the target): hide it, score every other record from the remaining seeds, and find the target's position in the ranked list.
Ways of using the seeds (the "methods"):
  A  one average of all seeds (the global centroid, the approach JP ruled out; kept as the baseline)
  B  closest single seed (each record scored by its highest similarity to any seed; ignores tasks)
  C  task centroids: one average per task folder, record scored by its best task
  D  task quotas: one list per task (record scored by its closest seed in that task), lists merged in turn, one record per task per turn, duplicates skipped
Systems: dense (cosine), bm25, hybrid (reciprocal rank fusion of the dense and bm25 ranks, constant 60, each system's top 50,000 only).
Other seeds and their copies are removed from every ranking; only the target stays."""
import numpy as np
RRF_TOP, RRF_K = 50000, 60

def group_scores(S, groups, t, method, cent_norm=None):
    """S: seeds x N scores. groups: list of index arrays (seed rows per task). t: hidden seed index. Returns list of score arrays (one per list to merge)."""
    keep = lambda g: g[g != t]
    if method == 'A':
        g = np.concatenate(groups); g = keep(g); s = S[g].astype(np.float32).sum(0); return [s / (cent_norm(g) if cent_norm else len(g))]
    if method == 'B':
        g = keep(np.concatenate(groups)); return [S[g].astype(np.float32).max(0)]
    if method == 'C':
        out = None
        for g in groups:
            g = keep(g)
            if len(g) == 0: continue
            s = S[g].astype(np.float32).sum(0) / (cent_norm(g) if cent_norm else len(g)); out = s if out is None else np.maximum(out, s)
        return [out]
    if method == 'D':
        return [S[keep(g)].astype(np.float32).max(0) for g in groups if len(keep(g))]

def rrf(a, b):
    out = np.zeros_like(a)
    for s in (a, b):
        k = min(RRF_TOP, len(s)); top = np.argpartition(-s, k - 1)[:k] if k < len(s) else np.arange(len(s)); top = top[np.argsort(-s[top])]; out[top] += 1.0 / (RRF_K + np.arange(1, k + 1))
    return out

def position(lists, row, excl, kmax, zero_missing=False):
    """1-based position of `row` in the merged ranking; lists merged in turn when there are several. Returns kmax + 1 when beyond kmax."""
    lists = [l.copy() for l in lists]
    for l in lists:
        l[excl] = -np.inf
        if zero_missing: l[l == 0] = -np.inf
    if len(lists) == 1:
        l = lists[0]
        if not np.isfinite(l[row]): return kmax + 1
        return int((l > l[row]).sum()) + 1
    tops = []
    for l in lists:
        k = min(kmax, len(l) - 1); top = np.argpartition(-l, k)[:k]; top = top[np.argsort(-l[top])]; tops.append(top[np.isfinite(l[top])])
    seen = set(); pos = 0
    for i in range(kmax):
        for top in tops:
            if i < len(top):
                r = int(top[i])
                if r in seen: continue
                seen.add(r); pos += 1
                if r == row: return pos
                if pos >= kmax: return kmax + 1
    return kmax + 1

def merged_list(lists, excl, kmax):
    lists = [l.copy() for l in lists]
    for l in lists: l[excl] = -np.inf
    tops = []
    for l in lists:
        k = min(kmax, len(l) - 1); top = np.argpartition(-l, k)[:k]; tops.append(top[np.argsort(-l[top])])
    seen = []; ss = set()
    for i in range(kmax):
        for top in tops:
            if i < len(top) and int(top[i]) not in ss: ss.add(int(top[i])); seen.append(int(top[i]))
        if len(seen) >= kmax: break
    return seen[:kmax]

def summarize(ranks, ks):
    r = np.array(ranks); return {**{f'recall@{k}': round(float((r <= k).mean()), 3) for k in ks}, 'median_rank': float(np.median(r)), 'mrr': round(float((1 / r).mean()), 4)}
