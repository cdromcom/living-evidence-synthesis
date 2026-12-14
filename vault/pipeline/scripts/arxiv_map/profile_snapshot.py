#!/usr/bin/env python3
"""Profile the Kaggle arXiv metadata snapshot (JP 2026-12-11) and find the 121 seed papers in it by title.
  python3 profile_snapshot.py SNAPSHOT.json OUTDIR
Writes OUTDIR/snapshot_profile.json (records, first-version year counts, primary-category counts, abstract length percentiles, missing fields)
and OUTDIR/seed_arxiv_matches.json (seed pdf -> arXiv id, title, abstract, categories, year)."""
import json, re, sys, time
from collections import Counter
from pathlib import Path
import numpy as np
snap, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
seeds = json.load(open(Path.home() / 'living-synthesis/pipeline/config/seed_corpus_2026-12-08.json'))
key = lambda t: re.sub(r'[^a-z0-9]', '', (t or '').lower())[:60]
skey = {key(s['title']): s['pdf'] for s in seeds}
t0 = time.time(); n = 0; years = Counter(); prim = Counter(); top = Counter(); lens = []; noabs = 0; matches = {}
with open(snap, encoding='utf-8') as f:
    for line in f:
        r = json.loads(line); n += 1
        cats = (r.get('categories') or '').split(); p = cats[0] if cats else ''
        prim[p] += 1; top[p.split('.')[0]] += 1
        v = (r.get('versions') or [{}])[0].get('created', ''); m = re.search(r'(\d{4}) \d\d:', v); y = m.group(1) if m else '?'; years[y] += 1
        a = (r.get('abstract') or '').strip(); lens.append(len(a.split())) if a else None; noabs += not a
        title = ' '.join((r.get('title') or '').split()); k = key(title)
        if k in skey: matches[skey[k]] = {'id': r['id'], 'title': title, 'abstract': ' '.join(a.split()), 'categories': r.get('categories'), 'year': y}
L = np.array(lens)
prof = {'records': n, 'seconds': round(time.time() - t0), 'no_abstract': noabs, 'abstract_words_pct': {q: int(np.percentile(L, q)) for q in (5, 25, 50, 75, 95, 99)},
        'first_version_year': dict(sorted(years.items())), 'top_archive': dict(top.most_common()), 'primary_category_top40': dict(prim.most_common(40)), 'seeds_found': len(matches)}
json.dump(prof, open(out / 'snapshot_profile.json', 'w'), indent=1); json.dump(matches, open(out / 'seed_arxiv_matches.json', 'w'), indent=1)
print(json.dumps({k: prof[k] for k in ('records', 'seconds', 'no_abstract', 'abstract_words_pct', 'seeds_found')}))
