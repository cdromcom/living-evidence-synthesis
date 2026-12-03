#!/usr/bin/env python3
"""Embeds and screens the matched records of the preprint routes in ONE job (JP, 2026-12-03): osf, crossref, hal, biorxiv, medrxiv (Zenodo left out).

  python3 route_embed.py pre      writes unscored rows files (decision 'pending') so the Haiku screen can start at once
  python3 route_embed.py score    scores all records with the three models (abstract seeds, no caps), then writes the final rows files
Seen records are NOT removed (JP: embed them first); the seen list and waiting_for_tab in the daily state are not touched. Rows files: ~/.cache/lives-bench/screening/daily/routerows_<route>.json"""
import json, sys, time
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
ROUTES = ['osf', 'crossref', 'hal', 'biorxiv', 'medrxiv']; HITS = Path.home() / '.cache/lives-bench/screening/routes'; QID = 'boolean v4 (local matching on downloaded records)'


def papers():
    out = []
    for r in ROUTES:
        for p in json.load(open(HITS / f'hits_{r}.json', encoding='utf-8')): p['source_id'] = p['elicitId']; out.append((r, p))
    return out


def row(p, route, now, scored=None):
    doi = DC.CR.norm_doi(p.get('doi') or ''); url = (f'https://doi.org/{doi}' if doi else '') or p.get('urls') or ''; au = p.get('authors') or ''
    if isinstance(au, list): au = ', '.join(au)
    if scored is None: head = ['pending', '', '', '', '', '', '', '']
    else: head = scored
    return [now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), f'{route.capitalize()}: {QID}', head[0], head[1], p['title'].strip(), str(p.get('year') or ''), head[2], head[3], head[4], head[5], head[6], doi, str(p.get('venue') or ''), url, au, p.get('abstract') or '', p['source_id'], '', '']


def write(route, rows, extra):
    DC.write_rows(DC.DIR / f'routerows_{route}.json', f'route_{route}', DC.HEAD, rows, {'source': route, 'query': QID, 'new': len(rows), **extra}, [], [])


if __name__ == '__main__':
    mode = sys.argv[1]; ps = papers(); now = datetime.now(); print(len(ps), 'records', flush=True)
    if mode == 'pre':
        for r in ROUTES: write(r, [row(p, r, now) for rt, p in ps if rt == r], {'scored': False})
    else:
        t0 = time.time(); sd = DC.seeds(); assert len(sd) == 27
        rows, cnt, _ = DC.score_rows([p for _, p in ps], 'route', QID, now); print('scored in', round((time.time() - t0) / 60), 'min', cnt, flush=True)
        by = {}
        for (r, p), x in zip(ps, rows): x[2] = f'{r.capitalize()}: {QID}'; by.setdefault(r, []).append(x)
        for r in ROUTES:
            c = {k: sum(1 for x in by[r] if x[3] == k) for k in ('include', 'maybe', 'exclude')}; write(r, by[r], {'scored': True, 'seeds': '27 seed PDFs, abstracts only, no text cut', **c}); print(r, c)
