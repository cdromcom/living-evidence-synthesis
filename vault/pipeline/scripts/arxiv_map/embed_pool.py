#!/usr/bin/env python3
"""Stage 2 embeddings of the candidate pool and the seeds (JP 2026-12-11), one model per run.
  python embed_pool.py OUTDIR yuan|specter2
yuan: IEITYuan/Yuan-embedding-2.0-en (Qwen3-Embedding-0.6B tuned for retrieval), MPS float16, 256 tokens, text = title + '. ' + abstract.
  Seeds are also embedded a second time as queries with a task instruction (variant yuan-instr).
specter2: allenai/specter2_base with the proximity adapter, CLS vector, 512 tokens, text = title [SEP] abstract.
Writes OUTDIR/pool_<model>.npy (rows in pool.npz order) and OUTDIR/seeds_<model>.npy; saves progress every 1,000 records and resumes."""
import json, sys, time
from pathlib import Path
import numpy as np, torch
out, which = Path(sys.argv[1]), sys.argv[2]; t0 = time.time()
pool = np.load(out / 'pool.npz')['pool']; tf = out / 'pool_texts.jsonl'
if not tf.exists():
    want = set(int(r) for r in pool); got = {}
    for i, line in enumerate(open(Path.home() / 'living-synthesis/pipeline/screening/arxiv-metadata-oai-snapshot.json', encoding='utf-8')):
        if i in want: r = json.loads(line); got[i] = {'row': i, 'id': r['id'], 'title': ' '.join(r['title'].split()), 'abstract': ' '.join(r['abstract'].split()), 'cat': r['categories']}
    with open(tf, 'w') as f:
        for r in pool: f.write(json.dumps(got[int(r)]) + '\n')
recs = [json.loads(l) for l in open(tf)]; seeds = json.load(open(out / 'seeds.json')); print('texts', len(recs), f'{time.time()-t0:.0f}s', flush=True)
if which == 'yuan':
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer('IEITYuan/Yuan-embedding-2.0-en', device='mps', model_kwargs={'dtype': torch.float16}); m.max_seq_length = 256; D = 1024
    enc = lambda T, prompt=None: m.encode(T, batch_size=32, normalize_embeddings=True, prompt=prompt)
    txt = lambda r: r['title'] + '. ' + r['abstract']
    instr = 'Instruct: Given the title and abstract of a scientific paper, retrieve papers that study the same research task\nQuery:'
    np.save(out / 'seeds_yuan-instr.npy', enc([txt(s) for s in seeds], instr).astype(np.float32))
else:
    from transformers import AutoTokenizer; from adapters import AutoAdapterModel
    tok = AutoTokenizer.from_pretrained('allenai/specter2_base'); mod = AutoAdapterModel.from_pretrained('allenai/specter2_base')
    mod.load_adapter('allenai/specter2', source='hf', load_as='proximity', set_active=True); mod = mod.half().to('mps').eval(); D = 768
    txt = lambda r: r['title'] + tok.sep_token + r['abstract']
    def enc(T, prompt=None):
        o = []
        for i in range(0, len(T), 32):
            b = tok(T[i:i+32], padding=True, truncation=True, max_length=512, return_tensors='pt').to('mps')
            with torch.no_grad(): v = mod(**b).last_hidden_state[:, 0].float().cpu().numpy()
            o.append(v / np.linalg.norm(v, axis=1, keepdims=True))
        return np.concatenate(o)
np.save(out / f'seeds_{which}.npy', enc([txt(s) for s in seeds]).astype(np.float32))
order = np.argsort([len(txt(r)) for r in recs]); ck = out / f'pool_{which}.partial.npy'; done_f = out / f'pool_{which}.done'
V = np.load(ck) if ck.exists() else np.zeros((len(recs), D), np.float32); start = int(done_f.read_text()) if done_f.exists() else 0
for i in range(start, len(order), 1000):
    idx = order[i:i+1000]; V[idx] = enc([txt(recs[j]) for j in idx]); np.save(ck, V); done_f.write_text(str(i + len(idx)))
    el = time.time() - t0; print(f'{i+len(idx)}/{len(order)} {el:.0f}s', flush=True)
np.save(out / f'pool_{which}.npy', V); print('done', f'{time.time()-t0:.0f}s')
