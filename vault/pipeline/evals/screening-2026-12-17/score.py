#!/usr/bin/env python3
"""Screening eval, step 3 (Claude Opus 5.5 for JP, 2026-12-17): scores each decider against JP's labels in key.json.
Sent to JP = include or maybe (relevance 1 to 3). Recall = relevant papers sent to JP / relevant papers; precision = relevant among those sent.
The locked test split (split.json: 30 relevant, 120 not, seed 20261217) is made once and never used for tuning. Perplexity comes from the sheet (no probability cutoff there).
  python3 score.py"""
import json, random
from pathlib import Path
HERE = Path(__file__).resolve().parent; key = json.loads((HERE / 'key.json').read_text()); ids = [f'k{n:03d}' for n in range(len(key))]; K = dict(zip(ids, key))
sf = HERE / 'split.json'
if not sf.exists():
    rng = random.Random(20261217); y = [i for i in ids if K[i]['relevant']]; n = [i for i in ids if not K[i]['relevant']]
    test = sorted(rng.sample(y, 30) + rng.sample(n, 120)); sf.write_text(json.dumps({'test': test, 'tune': [i for i in ids if i not in test]}, indent=1))
split = json.loads(sf.read_text())
def rel(src, i):
    if src == 'perplexity': v = K[i]['sheet'].get('ppx', ''); return int(v[0]) if v[:1].isdigit() else None
    a = ans[src].get(i); return a['relevance'] if a else None
ans = {s: json.loads((HERE / f'answers_{s}.json').read_text()) for s in ('sonnet', 'haiku') if (HERE / f'answers_{s}.json').exists()}
rows = []
for src in ['perplexity', *ans]:
    for name, pool in (('all', ids), ('with abstract', [i for i in ids if len(K[i]['abstract']) > 200]), ('title only', [i for i in ids if len(K[i]['abstract']) <= 200]), ('test split', split['test'])):
        got = [i for i in pool if rel(src, i) is not None]; y = [i for i in got if K[i]['relevant']]; sent = [i for i in got if rel(src, i) >= 1]
        tp = sum(K[i]['relevant'] for i in sent); miss = [K[i]['title'][:70] for i in y if rel(src, i) < 1]
        rows.append({'decider': src, 'set': name, 'rated': len(got), 'of': len(pool), 'relevant': len(y), 'recall': round(tp / len(y), 3) if y else None, 'precision': round(tp / len(sent), 3) if sent else None, 'sent_to_JP': len(sent), 'missed': miss})
(HERE / 'scores.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False))
for r in rows: print(f"{r['decider']:10} {r['set']:13} rated {r['rated']:3}/{r['of']:3}  relevant {r['relevant']:2}  recall {r['recall']}  precision {r['precision']}  sent {r['sent_to_JP']}")
