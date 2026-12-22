#!/usr/bin/env python3
"""Screening eval, step 1 (Claude Opus 5.5 for JP, 2026-12-17): the answer key from JP's labels.
Reads every "JP: relevant?" column of the screening sheet (live), keeps papers from 2023 on (the code drops earlier years before any model sees them), fills missing
abstracts from OpenAlex, and keeps the decisions the sheet already holds (Perplexity, Sonnet, Decision). Writes key.json. Seed papers count as relevant.
  python3 build_key.py"""
import json, re, sys, urllib.parse, urllib.request, os
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import zotero_push as Z, sheets_push as SP
SP.load_env(); sh = SP.Sheet(SP.session()); recs = {}
KEEP = {'Perplexity Decider 1.3 relevance (0-3)': 'ppx', 'Sonnet 5.5 relevance (0-3)': 'sonnet', 'Decision': 'decision'}
for tab in sh.ids:
    r = sh.S.get(f"{SP.API}/values/" + urllib.parse.quote(f"'{tab}'!A1:BZ"), params={'majorDimension': 'ROWS'})
    if r.status_code != 200: continue
    v = r.json().get('values', []); hi = next((i for i, row in enumerate(v[:5]) if any(c.startswith('JP: relevant?') for c in row)), None)
    if hi is None: continue
    h = v[hi]; f = lambda p: next((i for i, c in enumerate(h) if p(c)), None)
    j = f(lambda c: c.startswith('JP: relevant?')); ai = f(lambda c: c.lower().startswith('abstract')); ti = f(lambda c: c == 'Title'); di = f(lambda c: c == 'DOI'); yi = f(lambda c: c == 'Year')
    ks = {k: f(lambda c, k=k: c == k) for k in KEEP}
    for row in v[hi + 1:]:
        c = lambda i: row[i].strip() if i is not None and len(row) > i else ''
        lab = c(j).lower()
        if not lab: continue
        lab = 'seed' if 'seed' in lab else 'yes' if lab.startswith('yes') else 'no' if lab.startswith('no') else 'other'
        title = re.sub(r'^\[[0-9.v]+\]\s*', '', c(ti)); key = Z.ndoi(c(di)) or Z.norm(title)
        if not key: continue
        o = recs.setdefault(key, {'key': key, 'title': title, 'doi': Z.ndoi(c(di)), 'year': c(yi), 'abstract': '', 'labels': set(), 'tabs': set(), 'sheet': {}})
        o['labels'].add(lab); o['tabs'].add(tab); o['year'] = o['year'] or c(yi)
        if len(c(ai)) > len(o['abstract']): o['abstract'] = c(ai)
        for k, i in ks.items():
            if c(i) and KEEP[k] not in o['sheet']: o['sheet'][KEEP[k]] = c(i)
def oa(o):
    key = os.environ.get('OPENALEX_API_KEY', ''); q = f'&api_key={key}' if key else ''
    try:
        if o['doi']: w = json.load(urllib.request.urlopen(f"https://api.openalex.org/works/doi:{urllib.parse.quote(o['doi'])}?{q[1:]}", timeout=30))
        else:
            res = json.load(urllib.request.urlopen(f"https://api.openalex.org/works?search={urllib.parse.quote(o['title'][:200])}&per-page=1{q}", timeout=30))['results']
            w = res[0] if res and Z.norm(res[0].get('title') or '') == Z.norm(o['title']) else None
    except Exception: return None
    return w
filled = 0
for o in recs.values():
    if len(o['abstract']) > 200 and o['year']: continue
    w = oa(o)
    if not w: continue
    inv = w.get('abstract_inverted_index') or {}
    if inv and len(o['abstract']) <= 200:
        pos = sorted((p, t) for t, ps in inv.items() for p in ps); o['abstract'] = ' '.join(t for _, t in pos); filled += 1
    o['year'] = o['year'] or str(w.get('publication_year') or '')
out = []
for o in recs.values():
    L = o['labels'] - {'other'}
    if len(L - {'seed'}) > 1: continue
    o['relevant'] = bool(L & {'yes', 'seed'}); o['labels'] = sorted(o['labels']); o['tabs'] = sorted(o['tabs'])
    if (o['year'] or '9999')[:4] >= '2023': out.append(o)
(HERE / 'key.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
n = len(out); y = sum(o['relevant'] for o in out)
print(f"{n} papers from 2023 on: {y} relevant, {n - y} not; abstracts filled from OpenAlex: {filled}; still without an abstract: {sum(len(o['abstract']) <= 200 for o in out)}")
for k in ('ppx', 'sonnet', 'decision'): print(f"  sheet already has {k}: {sum(k in o['sheet'] for o in out)}")
