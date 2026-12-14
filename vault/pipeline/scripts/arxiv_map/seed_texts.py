#!/usr/bin/env python3
"""Build the seed texts for the arXiv map (JP 2026-12-11): title + abstract for the 121 seeds in config/seed_corpus_2026-12-08.json.
Abstract source, first that works: arXiv snapshot (seed_arxiv_matches.json), OpenAlex by exact-title search (word overlap of titles >= 0.9), the printed abstract already stored.
  python3 seed_texts.py OUTDIR      -> OUTDIR/seeds.json (pdf, task, group, title, abstract, abstract_source, arxiv_id)"""
import json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
out = Path(sys.argv[1]); seeds = json.load(open(Path.home() / 'living-synthesis/pipeline/config/seed_corpus_2026-12-08.json'))
ax = json.load(open(out / 'seed_arxiv_matches.json'))
for ln in open(Path.home() / '.config/lives-ai-raters/.env'):
    m = re.match(r'\s*(?:export\s+)?(OPENALEX\w*)\s*=\s*"?([^"\n]+)', ln)
    if m: os.environ.setdefault(m.group(1), m.group(2))
akey = next((v for k, v in os.environ.items() if k.startswith('OPENALEX') and 'KEY' in k), None)
words = lambda t: set(re.findall(r'[a-z0-9]+', t.lower()))
def openalex(title):
    q = urllib.parse.quote(re.sub(r'[^\w\s-]', ' ', title)[:250]); url = f'https://api.openalex.org/works?search={q}&per_page=5&select=id,title,abstract_inverted_index,doi' + (f'&api_key={akey}' if akey else '')
    try: res = json.load(urllib.request.urlopen(url, timeout=30))['results']
    except Exception as e: return None, f'error {e}'
    for r in res:
        a, b = words(title), words(r.get('title') or '')
        if a and len(a & b) / max(len(a), 1) >= 0.9 and r.get('abstract_inverted_index'):
            inv = r['abstract_inverted_index']; pos = sorted((p, w) for w, ps in inv.items() for p in ps)
            return ' '.join(w for _, w in pos), r['id']
    return None, 'no match with abstract'
rows = []
for s in seeds:
    r = {k: s[k] for k in ('pdf', 'task', 'group', 'title')}
    if s['pdf'] in ax:
        m = ax[s['pdf']]; r.update(title=m['title'], abstract=m['abstract'], abstract_source='arXiv snapshot', arxiv_id=m['id'])
    else:
        a, src = openalex(s['title']); time.sleep(0.15)
        if a and len(a.split()) >= 60: r.update(abstract=a, abstract_source='OpenAlex ' + src, arxiv_id=None)
        else: r.update(abstract=s.get('abstract') or '', abstract_source='printed in PDF (stored 2026-12-08)', arxiv_id=None)
    rows.append(r)
json.dump(rows, open(out / 'seeds.json', 'w'), indent=1)
from collections import Counter
print(Counter(r['abstract_source'].split(' W')[0] for r in rows)); print(sum(1 for r in rows if r['arxiv_id']), 'seeds in the arXiv snapshot')
