#!/usr/bin/env python3
"""Benchmark of the citekey sources on a list of papers (JP, 2026-11-28): the vault, OpenAlex by DOI, OpenAlex by title, Crossref by DOI, Crossref by title.

  python3 citekey_benchmark.py CSV [--top 250] [--out DIR] [--methods vault,oa_doi,oa_title,cr_doi,cr_title] [--workers 4]

CSV columns: Title, Authors, DOI, Published Date (an Elicit export). For each paper the script records, per method: found (yes or no), accepted (the answer passes the resolver's own acceptance test: title at least 92% similar, first author's surname
among the authors, year within 1), the DOI returned and whether it equals the CSV DOI, the title similarity, the surname and year agreement, the seconds the request took, and the citekey made from the answer with citekey_resolver.make_citekey.
The reference key is made from the CSV's own title, authors and year. 'Same key' means the key made from a method's answer equals the reference key; 'same words' means only the year or a letter differs.
Writes DIR/results.csv (one row per paper) and DIR/summary.md. The OpenAlex API key is read from OPENALEX_API_KEY (in ~/.config/lives-ai-raters/.env) and never printed or written. Nothing here changes the vault."""
import argparse, concurrent.futures as cf, csv, difflib, json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import citekey_resolver as CR, call_logger as cl

csv.field_size_limit(10 ** 9)
SEL = 'id,doi,title,publication_year,authorships'


def oa_url(path):
    k = os.environ.get('OPENALEX_API_KEY')
    return 'https://api.openalex.org/' + path + (('&api_key=' + k) if k else '')


def timed_get(url):
    t = time.time()
    for i in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=CR.UA), timeout=40)); return r, round(time.time() - t, 2), None
        except urllib.error.HTTPError as e:
            if e.code == 404: return None, round(time.time() - t, 2), None   # not found is an answer, not an error
            err = f'HTTP {e.code}'
            if e.code == 429: time.sleep(float(e.headers.get('Retry-After') or 0) or 6 * (i + 1))
            else: time.sleep(2 * (i + 1))
        except Exception as e: err = type(e).__name__; time.sleep(2 * (i + 1))
    return None, round(time.time() - t, 2), err


def oa_w(w):
    return {'doi': CR.norm_doi(w.get('doi')), 'title': w.get('title') or '', 'authors': [a['author']['display_name'] for a in w.get('authorships', [])], 'year': w.get('publication_year')}


def cr_w(w):
    return {'doi': CR.norm_doi(w.get('DOI')), 'title': (w.get('title') or [''])[0], 'authors': [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in w.get('author', [])], 'year': ((w.get('issued') or {}).get('date-parts') or [[None]])[0][0]}


def fetch(method, row):
    """(answer dict or None, seconds, error) for one method."""
    doi, title = CR.norm_doi(row['DOI']), row['Title']
    if method == 'oa_doi':
        if not doi: return None, 0, 'no DOI in the CSV'
        r, s, e = timed_get(oa_url(f'works?per-page=1&select={SEL}&filter=doi:' + urllib.parse.quote(doi, safe='/')))
        return (oa_w(r['results'][0]) if r and r.get('results') else None), s, e
    if method == 'oa_title':
        r, s, e = timed_get(oa_url(f'works?per-page=5&select={SEL}&search=' + urllib.parse.quote(title)))
        ans = [oa_w(w) for w in (r or {}).get('results', [])]
    elif method == 'cr_doi':
        if not doi: return None, 0, 'no DOI in the CSV'
        r, s, e = timed_get('https://api.crossref.org/works/' + urllib.parse.quote(doi, safe='/'))
        return (cr_w(r['message']) if r and r.get('message') else None), s, e
    elif method == 'ax_id':
        aid = CR.arxiv_id(row['DOI'], row.get('URL', ''))
        if not aid: return None, 0, 'no arXiv id in the DOI or URL'
        t = time.time(); x = CR.arxiv_by_id(aid); return (x or None), round(time.time() - t, 2), ('HTTP error' if x is None else None)
    elif method == 'dc_doi':
        if not doi.startswith('10.48550/'): return None, 0, 'no arXiv DOI in the CSV'
        t = time.time(); x = CR.datacite(doi); return x, round(time.time() - t, 2), None
    elif method == 'ax_title':
        t = time.time(); r = CR.arxiv_by_title(title); s, e = round(time.time() - t, 2), (None if r is not None else 'HTTP error'); ans = r or []
    elif method == 'cr_title':
        r, s, e = timed_get('https://api.crossref.org/works?rows=5&select=DOI,title,author,issued&query.bibliographic=' + urllib.parse.quote(title))
        ans = [cr_w(w) for w in ((r or {}).get('message') or {}).get('items', [])]
    else: raise ValueError(method)
    for a in ans:   # the first answer that passes the resolver's acceptance test; else the best title match (reported as not accepted)
        if CR._acceptable(title, row['Authors'], row['year'], a['title'], a['authors'], a['year']): a['accepted'] = True; return a, s, e
    best = max(ans, key=lambda a: difflib.SequenceMatcher(None, CR.norm_title(title), CR.norm_title(a['title'])).ratio()) if ans else None
    if best: best['accepted'] = False
    return best, s, e


def evaluate(method, row, ref_key, dois, keys):
    out = {}
    if method == 'vault':
        k = None; how = ''
        if CR.norm_doi(row['DOI']) in dois: k = dois[CR.norm_doi(row['DOI'])]; how = 'doi'
        else:
            k = CR.by_pattern(keys, row['Authors'], row['Title'], row['year'])
            how = 'pattern' if k else ''
        return {'vault_found': bool(k), 'vault_how': how, 'vault_key': k or ''}
    a, s, e = fetch(method, row); p = method + '_'
    out[p + 'seconds'] = s; out[p + 'error'] = e or ''; out[p + 'found'] = bool(a)
    if not a: return out
    sim = difflib.SequenceMatcher(None, CR.norm_title(row['Title']), CR.norm_title(a['title'])).ratio(); sur = CR.surname(row['Authors'])
    acc = a.get('accepted', (method.endswith('_doi') or method == 'ax_id') and CR._acceptable(row['Title'], row['Authors'], row['year'], a['title'], a['authors'], a['year']))
    key = CR.make_citekey(a['authors'], a['title'], row['year'] if re.search(r'\d{4}', str(row['year'])) else a['year'])
    key_reg = CR.make_citekey(a['authors'], a['title'], a['year'])
    out.update({p + 'accepted': bool(acc), p + 'doi': a['doi'], p + 'doi_equal': bool(a['doi'] and a['doi'] == CR.norm_doi(row['DOI'])), p + 'title_sim': round(sim, 3), p + 'surname_ok': bool(sur) and any(CR.surname(x) == sur for x in a['authors']),
                p + 'year_diff': (abs(int(a['year']) - int(row['year'])) if a['year'] and re.search(r'\d{4}', str(row['year'])) else ''), p + 'key': key or '', p + 'key_same': bool(key and key == ref_key),
                p + 'key_regyear': key_reg or '', p + 'key_same_regyear': bool(key_reg and key_reg == ref_key)})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('csv'); ap.add_argument('--top', type=int, default=250); ap.add_argument('--out', required=True)
    ap.add_argument('--methods', default='vault,oa_doi,oa_title,cr_doi,cr_title,ax_id,dc_doi,ax_title'); ap.add_argument('--workers', type=int, default=2); a = ap.parse_args()
    cl.load_env(); methods = a.methods.split(','); keyed = bool(os.environ.get('OPENALEX_API_KEY'))
    rows = list(csv.DictReader(open(a.csv, encoding='utf-8-sig')))[:a.top]
    for r in rows:
        m = re.search(r'(\d{4})', r.get('Published Date', '')); r['year'] = m.group(1) if m else ''
    dois, keys = CR.vault_index(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    print(f'{len(rows)} papers; methods {methods}; OpenAlex API key {"set" if keyed else "NOT set"}', flush=True)
    res = []; t0 = time.time()
    def one(i_row):
        i, row = i_row; ref = CR.make_citekey(row['Authors'], row['Title'], row['year']); rec = {'n': i + 1, 'title': row['Title'][:90], 'csv_doi': CR.norm_doi(row['DOI']), 'csv_year': row['year'], 'first_author': CR.surname(row['Authors']), 'ref_key': ref or ''}
        for m in methods: rec.update(evaluate(m, row, ref, dois, keys))
        return rec
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for k, rec in enumerate(ex.map(one, enumerate(rows))):
            res.append(rec)
            if (k + 1) % 25 == 0: print(f'  {k + 1}/{len(rows)} ({round(time.time() - t0)} s)', flush=True)
    cols = []
    for r in res:
        for c in r:
            if c not in cols: cols.append(c)
    with open(out / 'results.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(res)
    summarize(res, methods, out, keyed, round(time.time() - t0))


def summarize(res, methods, out, keyed, secs):
    n = len(res); L = [f'# Citekey source benchmark ({n} papers)', '', f'Run time {secs} s. OpenAlex API key: {"set" if keyed else "not set (shared free budget)"}. Reference key: made from the CSV title, authors and year.', '']
    withdoi = sum(1 for r in res if r['csv_doi']); L += [f'Papers with a DOI in the CSV: {withdoi} of {n}. Papers with no reference key (no author or title or year): {sum(1 for r in res if not r["ref_key"])}.', '']
    if 'vault' in methods:
        v = [r for r in res if r.get('vault_found')]; L += ['## Vault', '', f'In the vault: {len(v)} of {n} ({sum(1 for r in v if r["vault_how"] == "doi")} by DOI, {sum(1 for r in v if r["vault_how"] == "pattern")} by pattern).', '']
        L += [f'Examples: {", ".join(r["vault_key"] for r in v[:4])}', ''] if v else ['']
    L += ['## Web sources', '', '| Method | Papers tried | Found | Accepted | DOI equals CSV DOI | Surname ok | Same key (CSV year) | Same key (registry year) | Median seconds | Errors |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |']
    import statistics
    for m in methods:
        if m == 'vault': continue
        p = m + '_'; tried = [r for r in res if not str(r.get(p + 'error', '')).startswith('no ')]; f = [r for r in tried if r.get(p + 'found')]; ok = [r for r in f if r.get(p + 'accepted')]
        sec = [r[p + 'seconds'] for r in tried if r.get(p + 'seconds')]
        L.append(f"| {m} | {len(tried)} | {len(f)} | {len(ok)} | {sum(1 for r in f if r.get(p + 'doi_equal'))} | {sum(1 for r in f if r.get(p + 'surname_ok'))} | {sum(1 for r in ok if r.get(p + 'key_same'))} | {sum(1 for r in ok if r.get(p + 'key_same_regyear'))} | {statistics.median(sec) if sec else ''} | {sum(1 for r in tried if r.get(p + 'error'))} |")
    L += ['', 'Accepted = passes the resolver acceptance test (title at least 92% similar, first author surname among the authors, year within 1). Same key = the key made from an accepted answer equals the reference key.', '']
    (out / 'summary.md').write_text('\n'.join(L), encoding='utf-8'); print('\n'.join(L))


if __name__ == '__main__':
    main()
