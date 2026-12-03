#!/usr/bin/env python3
"""Runs the 11 Boolean version 4 queries (v4_queries.json, same blocks as the arXiv run, no category block) on the downloaded OSF preprint metadata and writes one ingest file per provider (JP, 2026-12-02).

  python3 osf_local_search.py
Text searched: title, abstract and tags (the OSF API has no author or journal-reference field here). A term matches as a whole word or phrase, hyphens and spaces alike, with the endings s, es, ing, ed, er, ers (same stand-in as arxiv_local_search.py). Date: created from 2023-01-01.
Reads ~/.cache/lives-bench/screening/osf/<provider>.jsonl; writes osf/hits_<provider>.json (list of papers for `daily_candidates.py ingest FILE --source PROVIDER`) and osf/counts.json."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import arxiv_local_search as AL, openalex_seed_test as OA
OUT = Path.home() / '.cache/lives-bench/screening/osf'
DOI_PREFIX = {'psyarxiv': '10.31234', 'socarxiv': '10.31235', 'osf': '10.31219', 'edarxiv': '10.35542', 'metaarxiv': '10.31222'}   # DOI = prefix/osf.io/<id without _vN> (derived; the API field is often empty)
NAMES = {'psyarxiv': 'PsyArXiv', 'socarxiv': 'SocArXiv', 'osf': 'OSF Preprints', 'edarxiv': 'EdArXiv', 'metaarxiv': 'MetaArXiv', 'lissa': 'LISSA', 'mediarxiv': 'MediArXiv', 'lawarchive': 'LawArchive', 'thesiscommons': 'Thesis Commons'}


def main():
    Q = json.loads((Path(__file__).resolve().parent / 'v4_queries.json').read_text(encoding='utf-8')); CQ = {k.split(' ')[0]: [AL.group(g) for g in OA.blocks(s)] for k, (s, c) in Q.items()}
    counts = {}; read = {}
    for f in sorted(OUT.glob('*.jsonl')):
        p = f.stem; hits = []; n = 0
        for line in open(f, encoding='utf-8'):
            r = json.loads(line); n += 1
            if not r['title'] or r['date_created'] < '2023-01-01': continue
            text = AL.norm(' '.join([r['title'], r['abstract'], ' '.join(r['tags'])])); hit = [k for k, gs in CQ.items() if all(g.search(text) for g in gs)]
            if not hit: continue
            base = r['id'].rsplit('_v', 1)[0]; doi = r['doi'] or (f'{DOI_PREFIX[p]}/osf.io/{base}' if p in DOI_PREFIX else '')
            hits.append({'title': r['title'], 'abstract': r['abstract'], 'authors': '', 'year': r['date_created'][:4], 'doi': doi, 'venue': NAMES.get(p, p), 'urls': r['url'] or f'https://osf.io/{base}', 'elicitId': f"osf:{r['id']}", 'queries': hit})
        read[p] = n; counts[p] = {'records_read': n, 'matching': len(hits), 'with_abstract': sum(1 for h in hits if h['abstract'])}
        if hits: (OUT / f'hits_{p}.json').write_text(json.dumps(hits, ensure_ascii=False), encoding='utf-8')
        print(p, counts[p], flush=True)
    (OUT / 'counts.json').write_text(json.dumps(counts, indent=1)); print('total matching', sum(c['matching'] for c in counts.values()))


if __name__ == '__main__': main()
