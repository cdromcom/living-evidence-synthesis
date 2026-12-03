#!/usr/bin/env python3
"""Fetchers for the preprint servers and repositories beyond arXiv and OSF (JP, 2026-12-02). Public APIs, no keys, no contact address sent.

  python3 preprint_fetchers.py crossref [PREFIX ...]   EarthArXiv, engrXiv, ChemRxiv, TechRxiv, ScienceOpen, Preprints.org, Research Square, Authorea (Crossref, posted since 2023-01-01, abstracts included)
  python3 preprint_fetchers.py biorxiv|medrxiv [YEAR]  the servers' own API, month by month from 2023-01-01 (30 records a call; run one process per year to go faster)
  python3 preprint_fetchers.py zenodo                  11 Boolean version 4 queries on the server (type publication), sliced by month when a query has more than 9,000 hits
  python3 preprint_fetchers.py hal                     the same queries on HAL (Solr), documents produced from 2023-01-01
Writes ~/.cache/lives-bench/screening/<route>/<name>.jsonl, one JSON per record: id, provider, title, abstract, doi, date, authors, url. Resumable where the API pages by cursor. Matching is done afterwards by route_match.py."""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import openalex_seed_test as OA
ROOT = Path.home() / '.cache/lives-bench/screening'; START = '2023-01-01'; END = date.today().isoformat()
PREFIX = {'10.31223': 'EarthArXiv', '10.31224': 'engrXiv', '10.26434': 'ChemRxiv', '10.36227': 'TechRxiv', '10.14293': 'ScienceOpen', '10.20944': 'Preprints.org', '10.21203': 'Research Square', '10.22541': 'Authorea'}


def get(url, data=None, headers=None, tries=6):
    for k in range(tries):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, data=data, headers={'User-Agent': 'lives-pipeline/1.0', **(headers or {})}), timeout=90))
        except Exception as e:
            if k == tries - 1: raise
            time.sleep(6 * (k + 1)); print('retry', k + 1, str(e)[:90], flush=True)


def strip(s): return ' '.join(re.sub(r'<[^>]+>', ' ', s or '').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"').split())


def crossref(prefixes):
    out = ROOT / 'crossref'; out.mkdir(exist_ok=True)
    for pre in prefixes or list(PREFIX):
        f = out / f'{pre.replace("/", "_")}.jsonl'; nf = out / f'{pre}.cursor'; df = out / f'{pre}.done'
        if df.exists(): continue
        cur = nf.read_text().strip() if nf.exists() and nf.read_text().strip() else '*'
        if cur == '*' and f.exists(): f.unlink()
        n = sum(1 for _ in open(f, encoding='utf-8')) if f.exists() else 0
        while True:
            d = get('https://api.crossref.org/works?' + urllib.parse.urlencode({'filter': f'prefix:{pre},from-posted-date:{START}', 'rows': 1000, 'cursor': cur, 'select': 'DOI,title,abstract,author,posted,URL'}))['message']
            items = d['items']
            if not items: break
            with open(f, 'a', encoding='utf-8') as fo:
                for i in items:
                    dp = (i.get('posted') or {}).get('date-parts', [[None]])[0]; dt = '-'.join(f'{x:02d}' if k else str(x) for k, x in enumerate(dp) if x) if dp and dp[0] else ''
                    au = ', '.join(' '.join(filter(None, [a.get('given'), a.get('family')])) for a in i.get('author', [])[:30])
                    fo.write(json.dumps({'id': 'doi:' + i['DOI'].lower(), 'provider': PREFIX.get(pre, pre), 'title': strip((i.get('title') or [''])[0]), 'abstract': strip(i.get('abstract')), 'doi': i['DOI'].lower(), 'date': dt, 'authors': au, 'url': i.get('URL', '')}, ensure_ascii=False) + '\n'); n += 1
            cur = d.get('next-cursor') or ''; nf.write_text(cur); print('crossref', PREFIX.get(pre, pre), n, 'of', d.get('total-results'), time.strftime('%H:%M:%S'), flush=True); time.sleep(0.5)
            if not cur or len(items) < 1000: break
        df.write_text(time.strftime('%Y-%m-%d %H:%M:%S'))


def biorxiv(server, year=None):
    out = ROOT / server; out.mkdir(exist_ok=True); y, m = year or 2023, 1
    while (y, m) <= (int(END[:4]), int(END[5:7])) and (year is None or y == year):
        a = f'{y}-{m:02d}-01'; ny, nm = (y + 1, 1) if m == 12 else (y, m + 1); b = min(END, (date(ny, nm, 1).toordinal() - 1) and date.fromordinal(date(ny, nm, 1).toordinal() - 1).isoformat())
        f = out / f'{y}-{m:02d}.jsonl'; df = out / f'{y}-{m:02d}.done'
        if not df.exists():
            if f.exists(): f.unlink()
            c = 0; n = 0
            while True:
                d = get(f'https://api.biorxiv.org/details/{server}/{a}/{b}/{c}'); col = d.get('collection') or []
                if not col: break
                with open(f, 'a', encoding='utf-8') as fo:
                    for x in col: fo.write(json.dumps({'id': 'doi:' + x['doi'].lower(), 'provider': server, 'version': x.get('version'), 'title': ' '.join((x.get('title') or '').split()), 'abstract': ' '.join((x.get('abstract') or '').split()), 'doi': x['doi'].lower(), 'date': x.get('date', ''), 'authors': x.get('authors', ''), 'url': f"https://doi.org/{x['doi']}"}, ensure_ascii=False) + '\n'); n += 1
                c += len(col); time.sleep(0.2)
                if c >= int(d['messages'][0].get('total', 0)): break   # the API pages by 30 records
            df.write_text(time.strftime('%Y-%m-%d %H:%M:%S')); print(server, y, m, n, time.strftime('%H:%M:%S'), flush=True)
        y, m = ny, nm


def qstring(groups, q='"%s"'): return ' AND '.join('(' + ' OR '.join(('"' + t + '"') if ' ' in t or '-' in t else t for t in g) + ')' for g in groups)


def zenodo():
    out = ROOT / 'zenodo'; out.mkdir(exist_ok=True); Q = json.loads((Path(__file__).resolve().parent / 'v4_queries.json').read_text(encoding='utf-8')); f = out / 'zenodo.jsonl'; stf = out / 'queries_done.txt'
    seen = {json.loads(l)['id'][7:]: 1 for l in open(f, encoding='utf-8')} if f.exists() else {}; done = set(stf.read_text().split()) if stf.exists() else set()   # resumable: finished queries are listed in queries_done.txt
    def run(qs, lo, hi):
        n = 0; page = 1
        while True:
            d = get('https://zenodo.org/api/records?' + urllib.parse.urlencode({'q': f'{qs} AND metadata.publication_date:[{lo} TO {hi}]', 'type': 'publication', 'size': 25, 'page': page, 'sort': 'mostrecent'})); hits = d['hits']['hits']
            for h in hits:
                m = h['metadata']
                if str(h['id']) in seen: continue
                seen[str(h['id'])] = 1; n += 1
                with open(f, 'a', encoding='utf-8') as fo: fo.write(json.dumps({'id': f"zenodo:{h['id']}", 'provider': 'Zenodo', 'subtype': (m.get('resource_type') or {}).get('subtype', ''), 'title': strip(m.get('title')), 'abstract': strip(m.get('description')), 'doi': (h.get('doi') or '').lower(), 'date': m.get('publication_date', ''), 'authors': ', '.join(c['name'] for c in m.get('creators', [])[:30]), 'url': h['links'].get('self_html', '')}, ensure_ascii=False) + '\n')
            time.sleep(1.1)
            if len(hits) < 25 or page * 25 >= 10000: break
            page += 1
        return n
    def count(qs): return get('https://zenodo.org/api/records?' + urllib.parse.urlencode({'q': f'{qs} AND metadata.publication_date:[{START} TO {END}]', 'type': 'publication', 'size': 1}), tries=2)['hits']['total']
    def one(qs):
        tot = count(qs); got = 0
        if tot <= 9000: return tot, run(qs, START, END)
        y, m = 2023, 1
        while (y, m) <= (int(END[:4]), int(END[5:7])):
            ny, nm = (y + 1, 1) if m == 12 else (y, m + 1); got += run(qs, f'{y}-{m:02d}-01', date.fromordinal(date(ny, nm, 1).toordinal() - 1).isoformat()); y, m = ny, nm
        return tot, got
    for k, (s, c) in Q.items():
        kk = k.split(' ')[0]
        if kk in done: continue
        G = OA.blocks(s)
        try: tot, got = one(qstring(G)); how = 'whole query'
        except Exception as e:   # the server answers HTTP 500 for some long queries (query 8, 2026-12-02): run the second block one term at a time and add the results
            tot = got = 0
            for t in G[1]: tt, gg = one(qstring([G[0], [t], *G[2:]])); tot += tt; got += gg
            how = f'second block split into {len(G[1])} single-term queries (HTTP 500 on the whole query: {str(e)[:40]})'
        with open(stf, 'a') as fo: fo.write(kk + '\n')
        print('zenodo query', kk, 'hits', tot, 'new records', got, len(seen), how, time.strftime('%H:%M:%S'), flush=True)


def hal():
    out = ROOT / 'hal'; out.mkdir(exist_ok=True); Q = json.loads((Path(__file__).resolve().parent / 'v4_queries.json').read_text(encoding='utf-8')); seen = set(); f = out / 'hal.jsonl'
    if f.exists(): f.unlink()
    for k, (s, c) in Q.items():
        qs = qstring(OA.blocks(s)); cur = '*'; n = 0
        while True:
            d = get('https://api.archives-ouvertes.fr/search/?' + urllib.parse.urlencode({'q': qs, 'fq': f'producedDate_s:[{START}T00:00:00Z TO *]', 'fl': 'halId_s,title_s,abstract_s,doiId_s,producedDate_s,authFullName_s,uri_s,docType_s', 'rows': 1000, 'sort': 'docid asc', 'cursorMark': cur, 'wt': 'json'}))
            docs = d['response']['docs']
            for x in docs:
                if x['halId_s'] in seen: continue
                seen.add(x['halId_s']); n += 1
                with open(f, 'a', encoding='utf-8') as fo: fo.write(json.dumps({'id': 'hal:' + x['halId_s'], 'provider': 'HAL', 'subtype': x.get('docType_s', ''), 'title': ' '.join((x.get('title_s') or [''])[0].split()), 'abstract': ' '.join((x.get('abstract_s') or [''])[0].split()), 'doi': (x.get('doiId_s') or '').lower(), 'date': x.get('producedDate_s', ''), 'authors': ', '.join((x.get('authFullName_s') or [])[:30]), 'url': x.get('uri_s', '')}, ensure_ascii=False) + '\n')
            nxt = d.get('nextCursorMark')
            if not docs or nxt == cur: break
            cur = nxt; time.sleep(0.4)
        print('hal query', k.split(' ')[0], 'numFound', d['response']['numFound'], 'new records', n, len(seen), time.strftime('%H:%M:%S'), flush=True)


if __name__ == '__main__':
    r = sys.argv[1]
    {'crossref': lambda: crossref(sys.argv[2:]), 'biorxiv': lambda: biorxiv('biorxiv', int(sys.argv[2]) if len(sys.argv) > 2 else None), 'medrxiv': lambda: biorxiv('medrxiv', int(sys.argv[2]) if len(sys.argv) > 2 else None), 'zenodo': zenodo, 'hal': hal}[r]()
