#!/usr/bin/env python3
"""Comparison only (JP 2026-12-08): embedding scores of each record against the 121-paper seed corpus (config/seed_corpus_2026-12-08.json). Never changes a Sonnet decision.
Run with the embedding environment:  ~/.cache/lives-bench/venv-embed/bin/python embed_compare_score.py IN.json OUT.json
IN = list of {title, abstract}; OUT = {'model': key, 'max_seed': [...], 'lr': [...]} in the same order.
  max_seed = highest cosine similarity to any seed abstract. lr = score of a logistic regression trained on stored Sonnet decisions (config/embed_compare_lr_<model>.npz; higher = more likely include/maybe).
LIVES_EMBED_MODEL picks the model: gemini2 (default: Gemini embedding 2, API), openai3l (OpenAI text-embedding-3-large, API), gemma (EmbeddingGemma 2, local). Thresholds: config/embed_compare_models.json.
The same text format was used to measure those thresholds: title (300 characters) + '. ' + abstract (1,200 characters)."""
import json, os, sys, time
from pathlib import Path
import numpy as np
CFG = Path(__file__).resolve().parents[1] / 'config'
M = Path.home() / '.cache/lives-bench/models/embeddinggemma-2'
txt = lambda r: (r['title'].strip()[:300] + ('. ' + (r.get('abstract') or '')[:1200] if (r.get('abstract') or '') else ''))


def local_gemma(texts):
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(str(M)); m.max_seq_length = 256
    return m.encode(texts, normalize_embeddings=True, batch_size=16, show_progress_bar=False)


def _key(name):
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import decision_models as dm; dm.load_env(); return os.environ[name]


def openai3l(texts):
    import requests; k = _key('OPENAI_API_KEY'); out = []
    for i in range(0, len(texts), 100):
        r = requests.post('https://api.openai.com/v1/embeddings', headers={'Authorization': 'Bearer ' + k}, json={'model': 'text-embedding-3-large', 'input': texts[i:i + 100]}, timeout=120); r.raise_for_status(); out += [d['embedding'] for d in r.json()['data']]
    a = np.array(out, dtype=np.float32); return a / np.linalg.norm(a, axis=1, keepdims=True)


def gemini2(texts):
    import requests; k = _key('GEMINI_API_KEY'); out = []
    for i in range(0, len(texts), 100):
        body = {'requests': [{'model': 'models/gemini-embedding-2', 'content': {'parts': [{'text': t}]}, 'taskType': 'SEMANTIC_SIMILARITY'} for t in texts[i:i + 100]]}
        for tr in range(5):
            r = requests.post('https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-2:batchEmbedContents', headers={'x-goog-api-key': k}, json=body, timeout=180)
            if r.status_code == 200: break
            time.sleep(5 * (tr + 1))
        r.raise_for_status(); out += [d['values'] for d in r.json()['embeddings']]
    a = np.array(out, dtype=np.float32); return a / np.linalg.norm(a, axis=1, keepdims=True)


MODELS = {'gemini2': gemini2, 'openai3l': openai3l, 'gemma': local_gemma}
if __name__ == '__main__':
    key = os.environ.get('LIVES_EMBED_MODEL') or 'gemini2'; f = MODELS[key]
    seeds = json.loads((CFG / 'seed_corpus_2026-12-08.json').read_text(encoding='utf-8')); ps = json.load(open(sys.argv[1]))
    A = f([txt(s) for s in seeds] + [txt(p) for p in ps]); S, X = A[:len(seeds)], A[len(seeds):]
    lr = np.load(CFG / f'embed_compare_lr_{key}.npz'); out = {'model': key, 'max_seed': [float(v) for v in (X @ S.T).max(1)], 'lr': [float(v) for v in X @ lr['coef'] + lr['intercept'][0]]}
    json.dump(out, open(sys.argv[2], 'w'))
