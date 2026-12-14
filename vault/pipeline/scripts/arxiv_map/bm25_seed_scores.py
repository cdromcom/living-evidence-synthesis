#!/usr/bin/env python3
"""BM25 score of every arXiv record against every seed (JP 2026-12-11).
  python bm25_seed_scores.py SNAPSHOT.json OUTDIR   -> OUTDIR/bm25_seed.npy (n_seeds x N, float16), row order = OUTDIR/seeds.json
Document text = title + abstract; query = seed title + abstract; terms = lowercase words, English stop words removed, hashed into 2^21 slots; k1 = 1.2, b = 0.75; query terms counted once."""
import json, sys, time
from pathlib import Path
import numpy as np, scipy.sparse as sp
from sklearn.feature_extraction.text import HashingVectorizer
snap, out = Path(sys.argv[1]), Path(sys.argv[2]); seeds = json.load(open(out / 'seeds.json'))
hv = HashingVectorizer(n_features=2**21, alternate_sign=False, norm=None, stop_words='english', token_pattern=r'(?u)\b[a-zA-Z][a-zA-Z0-9\-]+\b', dtype=np.float32)
t0 = time.time(); parts = []; buf = []
for line in open(snap, encoding='utf-8'):
    r = json.loads(line); buf.append((r.get('title') or '') + ' ' + (r.get('abstract') or ''))
    if len(buf) == 200000: parts.append(hv.transform(buf).tocsr()); buf = []; print(len(parts) * 200000, f'{time.time()-t0:.0f}s', flush=True)
if buf: parts.append(hv.transform(buf).tocsr())
X = sp.vstack(parts, format='csr'); del parts; N = X.shape[0]
dl = np.asarray(X.sum(1)).ravel(); avg = dl.mean(); k1, b = 1.2, 0.75
rowf = np.repeat(k1 * (1 - b + b * dl / avg), np.diff(X.indptr)).astype(np.float32)
X.data = X.data * (k1 + 1) / (X.data + rowf); del rowf
df = np.bincount(X.indices, minlength=X.shape[1]); idf = np.log(1 + (N - df + 0.5) / (df + 0.5)).astype(np.float32)
Q = hv.transform([s['title'] + ' ' + s['abstract'] for s in seeds]); Q.data[:] = 1; Q = (Q @ sp.diags(idf)).T.tocsc()
S = np.zeros((len(seeds), N), dtype=np.float16)
for j in range(len(seeds)): S[j] = (X @ Q[:, j]).toarray().ravel()
np.save(out / 'bm25_seed.npy', S); print('done', N, f'{time.time()-t0:.0f}s')
