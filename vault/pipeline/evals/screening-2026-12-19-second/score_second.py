#!/usr/bin/env python3
"""Scores the second opinions: a paper Haiku sends to JP is set aside ('likely no') when the second-opinion model rates it 0. Recall and precision on JP's 447 labels.  python3 score_second.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent; E = HERE.parent / 'screening-2026-12-17'
key = json.loads((E / 'key.json').read_text()); K = {f'k{n:03d}': o for n, o in enumerate(key)}; T = set(json.loads((E / 'split.json').read_text())['test'])
H = json.loads((E / 'answers_haiku.json').read_text()); sent = [i for i in K if H.get(i, {}).get('relevance', 0) >= 1]
usage = json.loads((HERE / 'sonnet_usage.json').read_text())
for w in ('opus', 'fable'):
    A = json.loads((HERE / f'answers_{w}.json').read_text()); cost = sum(v['cost_usd'] or 0 for k, v in usage.items() if k.startswith(w))
    for nm, pool in (('all 447', sent), ('test split', [i for i in sent if i in T])):
        keep = [i for i in pool if A.get(i, {}).get('relevance', 1) >= 1]; tp = sum(K[i]['relevant'] for i in keep)
        print(f"{w:6} {nm:10} answered {sum(i in A for i in pool)}/{len(pool)}  kept {len(keep)} of {len(pool)}  relevant kept {tp}/{sum(K[i]['relevant'] for i in pool)}  precision {tp/len(keep):.2f}")
    lost = [K[i]['title'][:80] + ' | ' + A[i]['reason'][:110] for i in sent if K[i]['relevant'] and A.get(i, {}).get('relevance', 1) < 1]
    print(f"  cost ${cost:.2f}; relevant papers set aside: {len(lost)}"); [print('   ', x) for x in lost]
