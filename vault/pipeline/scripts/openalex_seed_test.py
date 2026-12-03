#!/usr/bin/env python3
"""Seed-paper test of the arXiv query version 3 terms on the OpenAlex API (JP, 2026-12-01; the arXiv API refused requests from this computer).

  python3 openalex_seed_test.py [--queries v3_queries.json] [--out FILE]

For each of the 27 seed papers: finds it in OpenAlex by title, then for each of the 11 queries asks OpenAlex whether that work matches
  title_and_abstract.search:(I-terms) AND (task terms) [AND (outcome terms)]      (the same blocks as the arXiv query)
using the terms of the version 3 file (<run date>, categories and the date limit are NOT applied: OpenAlex has no arXiv categories, and the seeds are tested for their words only).
OpenAlex stems words by default, so 'review' also matches 'reviewing'; the arXiv API's own matching may differ. Key: OPENALEX_API_KEY in ~/.config/lives-ai-raters/.env (optional)."""
import json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, arxiv_seed_test as AS
cl.load_env()
BASE = 'https://api.openalex.org/works'; KEY = os.environ.get('OPENALEX_API_KEY')


def get(params):
    p = dict(params)
    if KEY: p['api_key'] = KEY
    time.sleep(0.15)
    return json.load(urllib.request.urlopen(BASE + '?' + urllib.parse.urlencode(p), timeout=60))


def blocks(s):
    """Top-level parenthesised groups of a version 3 string, each a list of terms; the category group is dropped."""
    groups, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(':
            depth += 1
            if depth == 1: cur = ''; continue
        if ch == ')':
            depth -= 1
            if depth == 0: groups.append(cur); continue
        if depth >= 1: cur += ch
    return [[a or b for a, b in re.findall(r'all:"([^"]+)"|all:(\S+)', g)] for g in groups if 'cat:' not in g and 'all:' in g]


def expr(terms): return '(' + ' OR '.join(f'"{t}"' for t in terms) + ')'


def norm(t): return re.sub(r'[^a-z0-9]', '', t.lower())


def same(seed, cand):
    """The seed title comes from a PDF file name (cut short, subtitle or typos): same work when the first two words match and the shared start is similar."""
    import difflib
    a, b = re.findall(r'[a-z0-9]+', seed.lower()), re.findall(r'[a-z0-9]+', (cand or '').lower())
    return len(a) >= 2 and a[:2] == b[:2] and difflib.SequenceMatcher(None, ' '.join(a[:8]), ' '.join(b[:8])).ratio() >= 0.6


def main(a):
    qf = Path(a[a.index('--queries') + 1]) if '--queries' in a else Path(__file__).resolve().parent / 'v3_queries.json'
    out = Path(a[a.index('--out') + 1]) if '--out' in a else Path.home() / '.cache/lives-bench/screening/openalex_seed_test_v3.json'
    Q = json.loads(qf.read_text(encoding='utf-8')); B = {k.split(' ')[0]: blocks(s) for k, (s, c) in Q.items()}; res = []
    for t in AS.seed_titles():
        words = ' '.join(re.findall(r'[A-Za-z0-9]+', t)[:12]); d = get({'search': words, 'per-page': 8, 'select': 'id,title,publication_year,primary_location,locations'})
        w = next((x for x in d['results'] if norm(x.get('title') or '')[:40] == norm(t)[:40] or same(t, x.get('title'))), None)
        row = {'seed': t, 'openalex': None, 'queries': {}}
        if w:
            wid = w['id'].rsplit('/', 1)[-1]; arx = any('arxiv' in json.dumps(l).lower() for l in (w.get('locations') or []))
            row['openalex'] = {'id': wid, 'year': w.get('publication_year'), 'arxiv_copy': arx}
            for k, g in B.items():
                f = 'openalex:' + wid + ',title_and_abstract.search:' + ' AND '.join(expr(x) for x in g)
                row['queries'][k] = get({'filter': f, 'per-page': 1, 'select': 'id'})['meta']['count'] > 0
        res.append(row); print(t[:62], '|', row['openalex'] and (row['openalex']['year'], 'arXiv copy' if row['openalex']['arxiv_copy'] else ''), '| queries:', [k for k, v in row['queries'].items() if v] if row['openalex'] else 'not in OpenAlex', flush=True)
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding='utf-8')
    on = [r for r in res if r['openalex']]; hit = [r for r in on if any(r['queries'].values())]
    print(f'\nseeds {len(res)}; in OpenAlex {len(on)}; found by at least one query {len(hit)}; not found: {[r["seed"][:55] for r in on if r not in hit]}')
    print('per query (seeds found):', {k: sum(r['queries'].get(k, False) for r in on) for k in B})


if __name__ == '__main__':
    main(sys.argv[1:])
