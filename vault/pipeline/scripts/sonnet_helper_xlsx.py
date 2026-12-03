#!/usr/bin/env python3
"""Builds daily/sonnet_helper.xlsx (sheet 'tmp Sonnet answers'): Source id plus the nine Sonnet columns Y to AG for the arXiv tab and the preprint-servers tab (JP, 2026-12-03). The sheet is imported into the workbook, the tab columns read it with a lookup, the formulas are turned into values, and the sheet is deleted."""
import json
from pathlib import Path
from openpyxl import Workbook
R = Path.home() / '.cache/lives-bench/screening'
def load(p): return {json.loads(l)['id']: json.loads(l) for l in open(p)}
wb = Workbook(); ws = wb.active; ws.title = 'tmp Sonnet answers'; n = 0
for name, haiku in (('arxiv', 'llm_abstract_arxiv'), ('routes', 'llm_abstract_routes')):
    S = load(R / f'llm_sonnet2_{name}/answers.jsonl'); Hk = load(R / f'{haiku}/answers.jsonl')
    for i, z in S.items():
        h = Hk.get(i); dl = None if not h else z['relevance'] - h['relevance']
        cmp = '' if dl is None else ('same' if dl == 0 else (f'Sonnet higher ({dl:+d})' if dl > 0 else f'Sonnet lower ({dl:+d})'))
        ws.append([i, z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['study_type'], z['output_evaluated'], z['quantitative_agreement'], cmp, z['reason']]); n += 1
wb.save(R / 'daily/sonnet_helper.xlsx'); print(n, 'rows')
