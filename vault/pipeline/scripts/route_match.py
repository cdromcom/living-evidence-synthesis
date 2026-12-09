#!/usr/bin/env python3
"""Applies the 11 Boolean version 4 queries (v4_queries.json, no category block) locally to the downloaded records of one route and writes ONE ingest file for the route (JP, 2026-12-02).

  python3 route_match.py osf|crossref|biorxiv|medrxiv|zenodo|hal
Text searched: title and abstract (and OSF tags). Whole words or phrases, hyphens and spaces alike, endings s, es, ing, ed, er, ers (same stand-in as arxiv_local_search.py). Date from 2023-01-01. bioRxiv and medRxiv keep the latest version of a DOI. Records without a title are dropped.
Reads ~/.cache/lives-bench/screening/<route>/*.jsonl; writes ~/.cache/lives-bench/screening/routes/hits_<route>.json (papers for `daily_candidates.py ingest FILE --source ROUTE`) and counts_<route>.json (records read, matching, with abstract, per server)."""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arxiv_local_search as AL, openalex_seed_test as OA
ROOT = Path.home() / '.cache/lives-bench/screening'; OUT = ROOT / 'routes'; OUT.mkdir(exist_ok=True)
DOI_PREFIX = {'psyarxiv': '10.31234', 'socarxiv': '10.31235', 'osf': '10.31219', 'edarxiv': '10.35542', 'metaarxiv': '10.31222'}
NAMES = {'psyarxiv': 'PsyArXiv', 'socarxiv': 'SocArXiv', 'osf': 'OSF Preprints', 'edarxiv': 'EdArXiv', 'metaarxiv': 'MetaArXiv', 'lissa': 'LISSA', 'mediarxiv': 'MediArXiv', 'lawarchive': 'LawArchive', 'thesiscommons': 'Thesis Commons', 'biorxiv': 'bioRxiv', 'medrxiv': 'medRxiv', 'openreview': 'OpenReview'}


def queries():
    Q = json.loads((Path(__file__).resolve().parent / 'v4_queries.json').read_text(encoding='utf-8')); return {k.split(' ')[0]: [AL.group(g) for g in OA.blocks(s)] for k, (s, c) in Q.items()}


def match(route, r, CQ):
    """The matching of one record (a dict of the fetchers): returns (hit-key, paper dict for the ingest file, date) or None. Also used by preprint_weekly.py."""
    d = r.get('date') or r.get('date_created') or ''
    if not r['title'] or d < '2023-01-01': return None
    text = AL.norm(' '.join([r['title'], r['abstract'], ' '.join(r.get('tags') or [])])); hit = [k for k, gs in CQ.items() if all(g.search(text) for g in gs)]
    if not hit: return None
    prov = r['provider']; doi = r.get('doi') or ''
    if route == 'osf':
        base = r['id'].rsplit('_v', 1)[0]; doi = doi or (f'{DOI_PREFIX[prov]}/osf.io/{base}' if prov in DOI_PREFIX else ''); url = r.get('url') or f'https://osf.io/{base}'; key = 'osf:' + base; prov = NAMES.get(prov, prov)
    else: url = r.get('url') or (f'https://doi.org/{doi}' if doi else ''); key = r['id']; prov = NAMES.get(prov.lower(), prov)
    return key, {'title': r['title'], 'abstract': r['abstract'], 'authors': r.get('authors', ''), 'year': d[:4], 'doi': doi, 'venue': prov + ((' (' + r['subtype'] + ')') if r.get('subtype') else ''), 'urls': url, 'elicitId': r['id'], 'queries': hit, 'date': d}


def main(route):
    CQ = queries()
    files = sorted((ROOT / route).glob('*.jsonl')); hits = {}; read = 0; per = collections.Counter(); perall = collections.Counter()
    for f in files:
        for line in open(f, encoding='utf-8'):
            r = json.loads(line); read += 1; perall[r['provider']] += 1; m = match(route, r, CQ)
            if not m: continue
            key, p = m; d = p['date']
            if key not in hits or (r.get('version') and int(r['version']) > int(hits[key].get('version', 0))) or (route == 'osf' and d > hits[key]['date']): p['version'] = r.get('version') or 0; hits[key] = p
    out = list(hits.values())
    for p in out: p.pop('version', None)
    for p in out: per[p['venue']] += 1
    (OUT / f'hits_{route}.json').write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    (OUT / f'counts_{route}.json').write_text(json.dumps({'files': len(files), 'records_read': read, 'matching': len(out), 'with_abstract': sum(1 for p in out if p['abstract']), 'per_server_read': dict(perall), 'per_server_matching': dict(per)}, indent=1), encoding='utf-8')
    print(route, 'read', read, 'matching', len(out), 'with abstract', sum(1 for p in out if p['abstract'])); print(dict(per))


if __name__ == '__main__': main(sys.argv[1])
