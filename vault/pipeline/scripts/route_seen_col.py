#!/usr/bin/env python3
"""Adds column AH 'Seen before?' to daily/route_tab_routes.xlsx (JP, 2026-12-03): compares each record with the seen list (same DOI, same title, or a title at least 92% similar) without changing the seen list."""
import json, sys
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import Font, Alignment
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
CR, RF = DC.CR, DC.RF
S = DC.load_state()['seen']; titles = [k[6:] for k in S if k.startswith('title:')]
res = {}
for r in ['osf', 'crossref', 'hal', 'biorxiv', 'medrxiv']:
    d = json.load(open(DC.DIR / f'routerows_{r}.json')); H = d['head']
    for row in d['rows']:
        x = dict(zip(H, row)); ks = DC.keys_of({'doi': x.get('DOI'), 'title': x.get('Title')}); hit = next((k for k in ks if k in S), None)
        if hit: res[x['Source id']] = f"yes, first seen {S[hit]} (same {'DOI' if hit.startswith('doi:') else 'title'})"; continue
        t = CR.norm_title(x.get('Title') or ''); m = RF.process.extractOne(t, titles, scorer=RF.fuzz.ratio, score_cutoff=92) if t else None
        res[x['Source id']] = f"possible, first seen {S['title:' + m[0]]} (similar title, {m[1]:.0f}% match)" if m else 'no'
p = DC.DIR / 'route_tab_routes.xlsx'; wb = load_workbook(p); ws = wb.worksheets[0]
c = ws.cell(1, 34, 'Seen before?'); c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top')
c.comment = Comment('Whether an earlier tab or the seed list already contains this paper: yes = same DOI or same title; possible = title at least 92% similar (a preprint and its published version, or a retitled copy); no = new. The date is when it was first seen. The records were not removed.', 'candidate update')
for i in range(2, ws.max_row + 1): ws.cell(i, 34, res[ws.cell(i, 22).value])
ws.column_dimensions['AH'].width = 44; ws.auto_filter.ref = f'A1:AH{ws.max_row}'
wb.save(p)
import collections; print(collections.Counter(v.split(',')[0] for v in res.values()), p.stat().st_size)
