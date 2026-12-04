#!/usr/bin/env python3
"""Seed-paper test of the arXiv query version 3 on the arXiv API (JP, 2026-12-01).

  ARXIV_CONTACT=<your address> python3 arxiv_seed_test.py --smoke     one request (all:kappa), to see whether arXiv answers
  python3 arxiv_seed_test.py [--queries FILE] [--out FILE]

For each of the 27 seed papers (PDF file names in sysrev/dgraph/source/pdfs/seed-papers, without the Supp Mat file):
  1. looks the seed up on arXiv by title (is it on arXiv at all, and what is its id and submission date?);
  2. for each of the 11 queries, runs  (query) AND ti:"seed title"  and records whether the seed comes back.
     So "found" means that arXiv itself matches the seed against the query's terms, categories and date limit.
Needs the query file written by the version 3 preview (v3_queries.json; strings with <run date> as the end date).
One request every 3.2 seconds (arXiv's rule). Stops at the first HTTP 403/429 and says so: no retry loop.
Writes the table of seeds x queries to --out (JSON) and prints a summary."""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
import call_logger as cl
cl.load_env()
UA = 'LIVES-review-search/1.0 (research use' + (f'; mailto:{os.environ["ARXIV_CONTACT"]}' if os.environ.get('ARXIV_CONTACT') else '') + ')'   # contact address from the environment variable ARXIV_CONTACT (set by JP, e.g. in ~/.config/lives-ai-raters/.env); never stored in the repository
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
VAULT = Path(__file__).resolve().parents[2]
NS = {'a': 'http://www.w3.org/2005/Atom', 'o': 'http://a9.com/-/spec/opensearch/1.1/'}


def seed_titles():
    out = []
    for p in sorted((VAULT / 'sysrev/dgraph/source/pdfs/seed-papers').glob('*.pdf')):
        t = p.stem
        if 'supp' in t.lower() and 'mat' in t.lower(): continue
        t = re.sub(r'^.*? et al[._ ]*\d{4}[ _-]*(-\s*)?', '', t) if re.match(r'^.*? et al', t) else t
        parts = t.split(' - ', 2); t = parts[2] if len(parts) == 3 else (parts[1] if len(parts) == 2 else t)
        out.append(re.sub(r'\s+', ' ', t).strip())
    return out


def api(q, n=5):
    time.sleep(3.2)
    u = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'start': 0, 'max_results': n})
    req = urllib.request.Request(u, headers={'User-Agent': UA})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=60).read())
    return [(e.findtext('a:id', namespaces=NS).split('/abs/')[-1], ' '.join((e.findtext('a:title', namespaces=NS) or '').split()), (e.findtext('a:published', namespaces=NS) or '')[:10]) for e in root.findall('a:entry', NS)]


def tiq(title):
    words = [w for w in re.findall(r"[A-Za-z0-9]+", title) if len(w) > 2][:8]
    return ' AND '.join(f'ti:{w}' for w in words)


def smoke():
    r = api('all:kappa', 1); print('smoke test OK:', r[:1] or 'no result')


def main(a):
    if '--smoke' in a:
        try: smoke()
        except urllib.error.HTTPError as e: print(f'smoke test failed: HTTP {e.code}')
        return
    qf = Path(a[a.index('--queries') + 1]) if '--queries' in a else Path(__file__).resolve().parent / 'v3_queries.json'
    out = Path(a[a.index('--out') + 1]) if '--out' in a else Path.home() / '.cache/lives-bench/screening/arxiv_seed_test_v3.json'
    Q = json.loads(qf.read_text(encoding='utf-8')); today = date.today().strftime('%Y%m%d'); seeds = seed_titles(); res = []
    print(len(seeds), 'seeds,', len(Q), 'queries')
    try:
        for t in seeds:
            hit = api(tiq(t), 3); row = {'seed': t, 'arxiv': [h for h in hit if re.sub(r'\W', '', h[1].lower())[:40] == re.sub(r'\W', '', t.lower())[:40]][:1], 'queries': {}}
            if row['arxiv']:
                for k, (s, c) in Q.items():
                    r = api(f'({s.replace("<run date>", today)}) AND ({tiq(t)})', 3)
                    row['queries'][k.split(' ')[0]] = any(x[0] == row['arxiv'][0][0] for x in r)
            res.append(row); print(t[:60], '| on arXiv:', bool(row['arxiv']), '| found by queries:', [k for k, v in row['queries'].items() if v], flush=True)
    except urllib.error.HTTPError as e:
        print(f'STOPPED: arXiv answered HTTP {e.code} (no retry). {len(res)} seeds done.')
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding='utf-8')
    on = [r for r in res if r['arxiv']]; found = [r for r in on if any(r['queries'].values())]
    print(f'seeds tested {len(res)}; on arXiv {len(on)}; found by at least one query {len(found)}; not found: {[r["seed"][:50] for r in on if r not in found]}')


if __name__ == '__main__':
    main(sys.argv[1:])
