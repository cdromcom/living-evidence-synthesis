#!/usr/bin/env python3
"""Screens candidates_yuan.csv (958 arXiv papers from the Yuan task-centroid search, 2026-12-11) with the pipeline's one screening rule:
screen_core.screen (Sonnet 5.5, batch API, approved PIRD-OT prompt) and pird_decision.decide_row (Decision (PIRD-based), JP 2026-12-09).
Abstracts come from the snapshot pool (~/.cache/lives-bench/arxiv_map/pool_texts.jsonl). The batch job is saved in the workdir at submit time,
so a rerun waits for the same job. Output: docs/arxiv-embedding-map-2026-12-11/candidates_yuan_screened.csv"""
import csv, json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import screen_core as SCR, pird_decision as PD

DOCS = HERE.parents[1] / 'docs' / 'arxiv-embedding-map-2026-12-11'
CACHE = Path.home() / '.cache' / 'lives-bench' / 'arxiv_map'
rows = list(csv.DictReader(open(DOCS / 'candidates_yuan.csv', encoding='utf-8')))
want = {r['arxiv_id'] for r in rows}; abs_ = {}
for line in open(CACHE / 'pool_texts.jsonl', encoding='utf-8'):
    d = json.loads(line)
    if d['id'] in want: abs_[d['id']] = d['abstract']
missing = want - set(abs_)
if missing: sys.exit(f'no abstract for {len(missing)} ids, e.g. {sorted(missing)[:4]}')
papers = [{'source_id': r['arxiv_id'], 'title': r['title'], 'abstract': abs_[r['arxiv_id']]} for r in rows]
t0 = time.strftime('%H:%M:%S'); print('start', t0, len(papers), flush=True)
res = {o['source_id']: o for o in SCR.screen(papers, CACHE / 'screen_work_candidates')}
print('end', time.strftime('%H:%M:%S'), flush=True)
head = list(rows[0].keys()) + ['Decision (PIRD-based)', 'PIRD decision basis', 'Sonnet relevance (0-3)', 'Sonnet decision (relevance rule)', 'Sonnet reason', 'output_evaluated', 'benchmark', 'quantitative_agreement', 'study_type'] + [f'PIRD {k}' for k in SCR.SLOTS] + ['abstract']
with open(DOCS / 'candidates_yuan_screened.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(head)
    for r in rows:
        o = res[r['arxiv_id']]; z = o['sonnet'] or {}; p = o['pird'] or {}
        w.writerow(list(r.values()) + PD.decide_row(o) + [o['relevance'], o['decision'], z.get('reason', ''), z.get('output_evaluated', ''), z.get('benchmark', ''), z.get('quantitative_agreement', ''), z.get('study_type', '')] + [p.get(k, '') for k in SCR.SLOTS] + [abs_[r['arxiv_id']]])
print('wrote', DOCS / 'candidates_yuan_screened.csv')
