#!/usr/bin/env python3
"""Scores the candidate v5 prompt (answers_v5.json) against the approved prompt (screening-2026-12-17/answers_haiku.json), both Haiku 5.5, on JP's 447 labels.
Sent to JP = relevance 1 to 3 (include or maybe). Also lists the 15 ORE papers.  python3 score_v5.py"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent; E = HERE.parent / 'screening-2026-12-17'
key = json.loads((E / 'key.json').read_text()); K = {f'k{n:03d}': o for n, o in enumerate(key)}
split = json.loads((E / 'split.json').read_text())
A = {'approved 5c92a023': json.loads((E / 'answers_haiku.json').read_text()), 'v5 1da85d64': json.loads((HERE / 'answers_v5.json').read_text()), 'v5b b7be9926': json.loads((HERE / 'answers_v5b.json').read_text())}
for name, ans in A.items():
    for setn, pool in (('all 447', list(K)), ('locked test split', split['test'])):
        got = [i for i in pool if i in ans]; y = [i for i in got if K[i]['relevant']]
        sent = [i for i in got if ans[i]['relevance'] >= 1]; inc = [i for i in got if ans[i]['relevance'] >= 2]
        tp = sum(K[i]['relevant'] for i in sent)
        print(f"{name:18} {setn:18} rated {len(got)}/{len(pool)}  relevant {len(y)}  sent {len(sent)} (include {len(inc)})  recall {tp}/{len(y)}  precision {tp/len(sent):.2f}")
old, new = A['approved 5c92a023'], A['v5b b7be9926']
print('\nRelevant papers sent by the approved prompt but not by v5b:')
for i in K:
    if K[i]['relevant'] and i in old and i in new and old[i]['relevance'] >= 1 and new[i]['relevance'] < 1: print(' ', i, K[i]['title'][:100], '|', new[i]['reason'])
print('\nRelevant papers missed by both:')
for i in K:
    if K[i]['relevant'] and i in new and new[i]['relevance'] < 1 and old.get(i, {}).get('relevance', 0) < 1: print(' ', i, K[i]['title'][:100])
print('\nORE papers (approved prompt rated 1 or more):')
for i, a in new.items():
    if i.startswith('ore:'): print(' ', a['relevance'], i[4:], '|', a['reason'][:150])
