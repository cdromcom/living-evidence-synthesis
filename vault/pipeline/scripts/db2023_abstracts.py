#!/usr/bin/env python3
"""Looks up missing abstracts for the tab 'DB 2023+ include (both models)' (JP, 2026-12-03). Open APIs only (Semantic Scholar, Crossref, Europe PMC, OpenAlex).
By DOI, or by title (accepted only at 90+ title match) when there is no DOI. Each record stops after two failed sources.
Results are cached per record in ~/.cache/lives-bench/screening/db2023_abstracts/<source id>.json, so a restart repeats nothing.
  python3 db2023_abstracts.py        then prints counts per source."""
import csv, json, os, re, time, threading, collections, html, urllib.parse
from pathlib import Path
import requests
from rapidfuzz import fuzz
from concurrent.futures import ThreadPoolExecutor
BK = Path.home() / '.cache/lives-bench/wt-pr86/vault/pipeline/screening/2026-12-03_gsheet-backup/DB_2023__include__both_models_.csv'
C = Path.home() / '.cache/lives-bench/screening/db2023_abstracts'; C.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'lives-screening/1.0'}
KEY = next((l.split('=', 1)[1].strip().strip('"\'') for l in open(Path.home() / '.config/lives-ai-raters/.env') if l.startswith('SEMANTIC_SCHOLAR_API_KEY')), '')
GAP = {'api.semanticscholar.org': 1.1, 'api.crossref.org': 0.6, 'www.ebi.ac.uk': 0.6, 'api.openalex.org': 0.6}; _last = collections.defaultdict(float); _lk = collections.defaultdict(threading.Lock)


def get(url, headers=None):
    host = urllib.parse.urlparse(url).netloc
    for att in range(4):
        with _lk[host]:
            w = GAP[host] - (time.time() - _last[host]); time.sleep(max(0, w)); _last[host] = time.time()
        try: r = requests.get(url, headers={**UA, **(headers or {})}, timeout=30)
        except requests.RequestException: time.sleep(3); continue
        if r.status_code == 429 or r.status_code >= 500: time.sleep(5 * (att + 1)); continue
        return r
    return None


def clean(t):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t or '')); t = re.sub(r'\s+', ' ', t).strip()
    return re.sub(r'^(abstract|summary)[:.\s]+', '', t, flags=re.I)


def ok(t, title=None, found=None):
    return len(t) > 50 and (title is None or fuzz.ratio(re.sub(r'\W+', ' ', title).lower(), re.sub(r'\W+', ' ', found or '').lower()) >= 90)


def s2(doi, title):
    f = 'title,abstract'; H = {'x-api-key': KEY} if KEY else {}
    if doi: r = get(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{urllib.parse.quote(doi)}?fields={f}', H); d = r.json() if r is not None and r.status_code == 200 else {}
    else:
        r = get(f'https://api.semanticscholar.org/graph/v1/paper/search/match?query={urllib.parse.quote(title)}&fields={f}', H); d = (r.json().get('data') or [{}])[0] if r is not None and r.status_code == 200 else {}
    return clean(d.get('abstract')), d.get('title')


def crossref(doi, title):
    if doi: r = get(f'https://api.crossref.org/works/{urllib.parse.quote(doi)}'); d = r.json()['message'] if r is not None and r.status_code == 200 else {}
    else:
        r = get(f'https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(title)}&rows=1&select=title,abstract'); it = r.json()['message']['items'] if r is not None and r.status_code == 200 else []; d = it[0] if it else {}
    return clean(d.get('abstract')), (d.get('title') or [''])[0]


def epmc(doi, title):
    q = f'DOI:"{doi}"' if doi else f'TITLE:"{title}"'
    r = get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query={urllib.parse.quote(q)}&resultType=core&format=json&pageSize=1'); L = r.json().get('resultList', {}).get('result', []) if r is not None and r.status_code == 200 else []
    d = L[0] if L else {}; return clean(d.get('abstractText')), d.get('title')


def openalex(doi, title):
    u = f'https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}' if doi else f'https://api.openalex.org/works?search={urllib.parse.quote(title)}&per-page=1'
    r = get(u); d = r.json() if r is not None and r.status_code == 200 else {}
    if not doi: d = (d.get('results') or [{}])[0]
    inv = d.get('abstract_inverted_index') or {}; pos = sorted((p, w) for w, ps in inv.items() for p in ps)
    return clean(' '.join(w for _, w in pos)), d.get('title')


SRC = [('crossref', crossref), ('openalex', openalex), ('europe_pmc', epmc), ('semantic_scholar', s2)]   # Semantic Scholar last: slow answers (rate limit) and mostly no publisher abstracts


def work(r):
    f = C / (re.sub(r'\W', '_', r['Source id']) + '.json')
    if f.exists(): return
    doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', r['DOI'].strip(), flags=re.I); title = r['Title'].strip(); res = {'source_id': r['Source id'], 'doi': doi, 'abstract': '', 'source': '', 'failed': []}
    for name, fn in SRC:
        if len(res['failed']) >= 2: break
        try: a, t = fn(doi, title)
        except Exception as e: a, t = '', None
        if ok(a, None if doi else title, t): res['abstract'], res['source'] = a, name; break
        res['failed'].append(name)
    f.write_text(json.dumps(res), encoding='utf-8')


if __name__ == '__main__':
    rows = [r for r in csv.DictReader(open(BK, encoding='utf-8')) if r['Decision'] == 'include' and len(r['Abstract']) <= 50]
    t0 = time.strftime('%H:%M:%S'); print(len(rows), 'to look up; start', t0, flush=True)
    with ThreadPoolExecutor(8) as ex: list(ex.map(work, rows))
    res = [json.load(open(C / (re.sub(r'\W', '_', r['Source id']) + '.json'))) for r in rows]
    print('found by source', dict(collections.Counter(x['source'] or 'none' for x in res)), 'no DOI', sum(1 for x in res if not x['doi']), 'finished', time.strftime('%H:%M:%S'))
