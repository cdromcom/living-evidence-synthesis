#!/usr/bin/env python3
"""Runs the arXiv query version 3 on a local copy of arXiv's metadata (the Kaggle snapshot Cornell-University/arxiv, JSON lines), without the arXiv API (JP, 2026-12-02).

  python3 arxiv_local_search.py SNAPSHOT.json [--queries v3_queries.json] [--out DIR] [--seeds]

Per record the text searched stands in for the API field all: title, abstract, authors, comments and journal reference (not full text). A query matches when
  (technology terms) AND (task terms) [AND (outcome terms)] AND (one of the listed categories) AND (first version submitted from 2023-01-01 to the run date).
A term matches as a whole word or phrase, hyphens and spaces treated alike, with the endings s, es, ing, ed, er, ers (a stand-in for arXiv's stemming; the API's own matching may differ).
Writes DIR/arxiv_local_hits.jsonl (one line per matching record: id, title, abstract, categories, date, queries that matched) and DIR/arxiv_local_counts.json (hits per query and in total).
--seeds also looks up each of the 27 seed papers (PDF file names in the vault) by title in the snapshot and reports which queries match it (the date limit is not applied to seeds)."""
import json, re, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import openalex_seed_test as OA, arxiv_seed_test as AS

START = '2023-01-01'


def norm(s): return re.sub(r'\s+', ' ', re.sub(r'[-_/]', ' ', s.lower()))


def pat(term): return re.compile(r'(?<![a-z0-9])' + re.escape(norm(term)) + r'(s|es|ing|ed|er|ers)?(?![a-z0-9])')


def group(terms): return re.compile(r'(?<![a-z0-9])(?:' + '|'.join(re.escape(norm(t)) for t in terms) + r')(?:s|es|ing|ed|er|ers)?(?![a-z0-9])')   # one pattern per block (faster than one per term)


def compile_queries(Q):
    out = {}
    for k, (s, c) in Q.items():
        cats = re.findall(r'cat:([\w.\-]+)', s); groups = OA.blocks(s)
        out[k.split(' ')[0]] = ([group(g) for g in groups], set(cats))
    return out


def matches(text, cats_of_record, cq):
    groups, cats = cq
    return bool(cats_of_record & cats) and all(g.search(text) for g in groups)


def main(a):
    snap = Path(a[0]); qf = Path(a[a.index('--queries') + 1]) if '--queries' in a else Path(__file__).resolve().parent / 'v3_queries.json'
    out = Path(a[a.index('--out') + 1]) if '--out' in a else Path.home() / '.cache/lives-bench/screening'; out.mkdir(parents=True, exist_ok=True)
    CQ = compile_queries(json.loads(qf.read_text(encoding='utf-8'))); end = date.today().isoformat(); counts = {k: 0 for k in CQ}; total = n = 0
    seeds = AS.seed_titles() if '--seeds' in a else []; seed_key = {re.sub(r'[^a-z0-9]', '', t.lower())[:40]: t for t in seeds}; seed_hit = {}
    with open(snap, encoding='utf-8') as f, open(out / 'arxiv_local_hits.jsonl', 'w', encoding='utf-8') as fo:
        for line in f:
            m = re.match(r'\{"id":"(\d\d)\d\d\.', line)
            if not m or int(m.group(1)) < 23: continue   # old-style ids and ids before 2023 (the date limit is 2023-01-01)
            r = json.loads(line); n += 1; title = ' '.join((r.get('title') or '').split()); key = re.sub(r'[^a-z0-9]', '', title.lower())[:40]
            text = norm(' '.join([title, r.get('abstract') or '', r.get('authors') or '', r.get('comments') or '', r.get('journal-ref') or '']))
            cats = set((r.get('categories') or '').split()); created = ((r.get('versions') or [{}])[0].get('created') or '')
            try: d = datetime_str(created)
            except Exception: d = (r.get('update_date') or '')
            hit = [k for k, cq in CQ.items() if matches(text, cats, cq)]
            if key in seed_key: seed_hit[seed_key[key]] = {'id': r.get('id'), 'date': d, 'queries': hit}
            if hit and START <= d <= end:
                total += 1
                for k in hit: counts[k] += 1
                fo.write(json.dumps({'id': r.get('id'), 'title': title, 'abstract': ' '.join((r.get('abstract') or '').split()), 'categories': r.get('categories'), 'date': d, 'doi': r.get('doi'), 'queries': hit}, ensure_ascii=False) + '\n')
    (out / 'arxiv_local_counts.json').write_text(json.dumps({'records_read': n, 'matching_2023_on': total, 'per_query': counts, 'seeds': seed_hit}, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f'records read (id from 2023) {n}; matching (2023-01-01 to {end}) {total}; per query {counts}')
    if seeds:
        on = {k: v for k, v in seed_hit.items()}; print(f'seeds on arXiv (found by title) {len(on)} of {len(seeds)}; found by at least one query {sum(1 for v in on.values() if v["queries"])}')
        for t in seeds: print(' ', t[:60], '|', seed_hit.get(t, 'not found in the snapshot') if t not in seed_hit else (seed_hit[t]['date'], seed_hit[t]['queries']))


def datetime_str(created):
    from email.utils import parsedate_to_datetime
    return parsedate_to_datetime(created).date().isoformat()


if __name__ == '__main__':
    main(sys.argv[1:])
