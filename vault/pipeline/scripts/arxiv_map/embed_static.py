#!/usr/bin/env python3
"""Stage 1 embeddings (JP 2026-12-11): every record in the Kaggle arXiv snapshot with static-retrieval-mrl-en-v1 (CPU, 512 dimensions, float16).
  python embed_static.py SNAPSHOT.json OUTDIR   -> OUTDIR/static512.f16 (memmap, N x 512), OUTDIR/meta.jsonl (row, id, title, categories, year)
Text = title + '. ' + abstract (whitespace collapsed), the same format used for the seeds."""
import json, re, sys, time
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
snap, out = Path(sys.argv[1]), Path(sys.argv[2]); N = sum(1 for _ in open(snap, 'rb')); D = 512
m = SentenceTransformer('sentence-transformers/static-retrieval-mrl-en-v1', device='cpu')
E = np.lib.format.open_memmap(out / 'static512.npy', mode='w+', dtype=np.float16, shape=(N, D)); fm = open(out / 'meta.jsonl', 'w'); t0 = time.time(); i = 0; buf = []
def flush():
    global i, buf
    v = m.encode([b[1] for b in buf], batch_size=4096, normalize_embeddings=True, truncate_dim=D); E[i:i + len(buf)] = v.astype(np.float16); i += len(buf); buf = []
for line in open(snap, encoding='utf-8'):
    r = json.loads(line); title = ' '.join((r.get('title') or '').split()); ab = ' '.join((r.get('abstract') or '').split())
    v = (r.get('versions') or [{}])[0].get('created', ''); y = re.search(r'(\d{4}) \d\d:', v)
    fm.write(json.dumps({'id': r['id'], 'title': title, 'cat': r.get('categories'), 'year': int(y.group(1)) if y else None}) + '\n')
    buf.append((r['id'], title + '. ' + ab))
    if len(buf) == 50000: flush(); print(f'{i} {time.time()-t0:.0f}s', flush=True)
if buf: flush()
E.flush(); print('done', i, f'{time.time()-t0:.0f}s')
