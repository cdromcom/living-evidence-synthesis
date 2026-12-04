#!/usr/bin/env python3
"""Scores the MetaROR evaluated works (records.json of metaror_scrape.py) with the three embedding models (27 seed abstracts, whole text) and writes the rows file mr_metaror.json in the daily folder (same columns as the other candidate tabs).
Extra metadata goes to ~/.cache/lives-bench/screening/metaror/extra.json {source id: [...]}."""
import json, re, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
M = Path.home() / '.cache/lives-bench/screening/metaror'; recs = json.load(open(M / 'records.json')); now = datetime.now()
clean = lambda a: re.sub(r'\s+', ' ', re.sub(r'(?<=[^\W\d_])[\d,*†‡]+(?=\W|$)', '', a)).replace(' ,', ',').strip()
papers = []; extra = {}
titles = [re.sub(r'\W+', ' ', r['title'].lower()).strip() for r in recs]
for r, tk in zip(recs, titles):
    year = (re.search(r'\d{4}', r['preprint_date'] or r['metaror_date']) or [''])[0]; sid = f"MetaROR:{r['wp_id']}"
    papers.append({'title': r['title'], 'abstract': r['abstract'], 'year': year, 'doi': r['preprint_doi'] or r['metaror_doi'], 'venue': 'MetaROR (evaluated work)', 'authors': clean(r['authors']), 'source_id': sid, 'urls': r['url']})
    extra[sid] = [r['metaror_doi'], r['url'], r['metaror_date'], r['preprint_date'], r['preprint_url'], r['peer_reviews'], 'yes' if r['has_author_response'] else 'no', 'yes' if titles.count(tk) > 1 else 'no']
rows, cnt, _ = DC.score_rows(papers, 'metaror', 'evaluated works listing of metaror.org (public WordPress interface)', now)
for x, p in zip(rows, papers): x[2] = 'MetaROR: evaluated works listing, scraped 2026-12-03'; x[14] = next(iter(extra[p['source_id']][1:2]))
DC.write_rows(DC.DIR / 'mr_metaror.json', 'metaror', DC.HEAD, rows, {'source': 'metaror', 'new': len(rows), **cnt}, [], [])
json.dump(extra, open(M / 'extra.json', 'w'), ensure_ascii=False); print(len(rows), cnt)
