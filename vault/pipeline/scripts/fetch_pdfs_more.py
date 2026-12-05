#!/usr/bin/env python3
"""Rename the screening PDFs with a real first author and look for the still-missing PDFs by script (JP, 2026-12-03).

  python3 fetch_pdfs_more.py names            fetch first authors (OpenAlex, Crossref, arXiv API, Semantic Scholar), cache them in meta_cache.json
  python3 fetch_pdfs_more.py rename           rename the local PDFs, update pdf_status.csv, write rename_map.csv, rename the for-drive copies
  python3 fetch_pdfs_more.py missing [--max-fail N]   try to download each missing PDF (stop after N failed sources, default 2), write still_missing.csv
Files live in ~/.cache/lives-bench/screening/pdfs/{arxiv,preprint,elicit}. No pirate sources. Keys come from ~/.config/lives-ai-raters/.env and are never printed."""
import csv, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from urllib.parse import quote

ROOT = Path.home() / '.cache/lives-bench/screening'
PDFS = ROOT / 'pdfs'; LISTS = ROOT / 'pdf_lists'; DRIVE = Path.home() / '.cache/lives-bench/for-drive'
CACHE = PDFS / 'meta_cache.json'
TABS = ['arxiv', 'preprint', 'elicit', 'db']   # db: DB 2023+ Included and yes-labeled rows (JP, 2026-12-04)
UA = 'lives-screening/1.0'
PARTICLES = {'van', 'von', 'de', 'der', 'den', 'del', 'della', 'di', 'da', 'du', 'la', 'le', 'bin', 'ibn', 'al', 'el', 'dos', 'das', 'ten', 'ter'}
csv.field_size_limit(10 ** 9)
FIELDS = ['DOI', 'Title', 'Authors', 'Year', 'status', 'source', 'file']


def load_env():
    p = Path.home() / '.config/lives-ai-raters/.env'
    if p.exists():
        for line in p.read_text(errors='ignore').splitlines():
            m = re.match(r'\s*(?:export\s+)?([A-Z0-9_]+)\s*=\s*(.*?)\s*$', line)
            if m and not line.lstrip().startswith('#') and m.group(2): os.environ.setdefault(m.group(1), m.group(2).strip('"\''))


_last = {}


def throttle(url, gap=0.7):
    h = urllib.parse.urlparse(url).netloc
    w = _last.get(h, 0) + gap - time.time()
    if w > 0: time.sleep(w)
    _last[h] = time.time()


def http(url, binary=False, timeout=40, headers=None, limit=150_000_000):
    throttle(url)
    h = {'User-Agent': UA}; h.update(headers or {})
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        b = r.read(limit); final = r.geturl()
    return (b, final) if binary else (b.decode('utf-8', 'ignore'), final)


def jget(url, headers=None):
    return json.loads(http(url, headers=headers)[0])


def norm_doi(d):
    return re.sub(r'^(https?://(dx\.)?doi\.org/|doi:)', '', (d or '').strip().lower())


def norm(s):
    return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def surname(full):
    """Last name from 'First Middle Last' (keeps particles such as van der)."""
    full = (full or '').strip()
    if not full: return ''
    if ',' in full: return full.split(',')[0].strip()
    t = full.split()
    i = len(t) - 1
    while i > 1 and t[i - 1].lower() in PARTICLES: i -= 1
    return ' '.join(t[i:])


# ---------- rows ----------
def load_rows(status_dir=None):
    """All rows of the three include lists, joined to pdf_status.csv (by DOI)."""
    rows = []
    for tab in TABS:
        st = {}
        sp = (Path(status_dir) / f'{tab}.csv') if status_dir else PDFS / tab / 'pdf_status.csv'
        if sp.exists():
            for r in csv.DictReader(open(sp, encoding='utf-8')):
                st[norm_doi(r['DOI'])] = r
        for r in csv.DictReader(open(LISTS / f'{tab}_include.csv', encoding='utf-8-sig')):
            doi = norm_doi(r.get('DOI'))
            s = st.get(doi) if doi else None
            f = (s or {}).get('file', '')
            has = bool(f) and (PDFS / tab / f).exists() or bool(f) and status_dir is not None
            rows.append({'tab': tab, 'DOI': doi, 'Title': re.sub(r'\s+', ' ', r.get('Title', '')).strip(), 'Year': (r.get('Year') or '').strip(), 'ListAuthors': r.get('Authors', ''),
                         'SourceId': r.get('Source id', ''), 'URL': r.get('URL', ''), 'file': f if has else '', 'source': (s or {}).get('source', '') if has else ''})
    return rows


def key(r): return r['tab'] + '|' + (r['DOI'] or norm(r['Title']))


# ---------- author lookup ----------
def oa_params():
    k = os.environ.get('OPENALEX_API_KEY')
    return f'&api_key={k}' if k else ''


def from_openalex(w):
    au = [a['author']['display_name'] for a in w.get('authorships', []) if a.get('author')]
    return {'authors': au, 'year': w.get('publication_year'), 'title': w.get('title'), 'publisher': ((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''}


def lookup(r):
    doi, title = r['DOI'], r['Title']; tried = []
    if doi:
        try:
            w = jget(f'https://api.openalex.org/works/doi:{quote(doi, safe="/")}?select=authorships,publication_year,title,primary_location' + oa_params())
            m = from_openalex(w); tried.append('OpenAlex DOI')
            if m['authors']: return {**m, 'src': 'OpenAlex DOI', 'tried': tried}
        except Exception as e: tried.append(f'OpenAlex DOI failed ({type(e).__name__})')
        try:
            w = jget(f'https://api.crossref.org/works/{quote(doi, safe="/")}')['message']
            au = [' '.join(x for x in (a.get('given'), a.get('family')) if x) or a.get('name', '') for a in w.get('author', [])]
            tried.append('Crossref')
            if au: return {'authors': au, 'year': (w.get('issued', {}).get('date-parts') or [[None]])[0][0], 'title': (w.get('title') or [''])[0], 'publisher': w.get('publisher', ''), 'src': 'Crossref', 'tried': tried}
        except Exception as e: tried.append(f'Crossref failed ({type(e).__name__})')
    m = re.match(r'arxiv[: ]*(\d{4}\.\d{4,5})', (r['SourceId'] or '').lower()) or re.search(r'arxiv\.(\d{4}\.\d{4,5})', doi)
    if m:
        try:
            x = http(f'http://export.arxiv.org/api/query?id_list={m.group(1)}')[0]
            e = x.split('<entry>', 1)[1]
            au = [html.unescape(a) for a in re.findall(r'<author>\s*<name>(.*?)</name>', e, re.S)]
            tried.append('arXiv API')
            if au: return {'authors': au, 'year': None, 'title': None, 'publisher': 'arXiv', 'src': 'arXiv API', 'tried': tried}
        except Exception as e: tried.append(f'arXiv API failed ({type(e).__name__})')
    for name, url, hd in (
        ('Semantic Scholar title', f'https://api.semanticscholar.org/graph/v1/paper/search/match?query={quote(title[:200])}&fields=title,authors,year', {'x-api-key': os.environ['SEMANTIC_SCHOLAR_API_KEY']} if os.environ.get('SEMANTIC_SCHOLAR_API_KEY') else {}),
        ('OpenAlex title', f'https://api.openalex.org/works?search={quote(title[:200])}&per-page=1&select=authorships,publication_year,title,primary_location' + oa_params(), {})):
        try:
            j = jget(url, hd)
            if name.startswith('Semantic'): c = (j.get('data') or [None])[0]; au = [a['name'] for a in (c or {}).get('authors', [])]; ct = (c or {}).get('title')
            else: c = (j.get('results') or [None])[0]; au = from_openalex(c)['authors'] if c else []; ct = (c or {}).get('title')
            tried.append(name)
            if au and ct and norm(ct)[:60] == norm(title)[:60]: return {'authors': au, 'year': (c or {}).get('year') or (c or {}).get('publication_year'), 'title': ct, 'publisher': '', 'src': name, 'tried': tried}
        except Exception as e: tried.append(f'{name} failed ({type(e).__name__})')
    return {'authors': [], 'year': None, 'title': None, 'publisher': '', 'src': '', 'tried': tried}


def cmd_names():
    load_env(); cache = json.load(open(CACHE)) if CACHE.exists() else {}
    rows = load_rows()
    for i, r in enumerate(rows, 1):
        k = key(r)
        if k in cache and cache[k].get('authors'): continue
        cache[k] = lookup(r)
        if i % 20 == 0: json.dump(cache, open(CACHE, 'w'), indent=1); print(i, len(rows), flush=True)
    json.dump(cache, open(CACHE, 'w'), indent=1)
    print('no author found:', sum(1 for r in rows if not cache[key(r)]['authors']))


# ---------- naming ----------
def publisher_host(r, meta):
    p = (meta or {}).get('publisher')
    if p: return p
    d = r['DOI']
    for pre, n in (('10.1101/', 'medRxiv or bioRxiv'), ('10.21203/', 'Research Square'), ('10.20944/', 'Preprints.org'), ('10.2139/', 'SSRN'), ('10.5281/', 'Zenodo'), ('10.31219/', 'OSF Preprints'), ('10.31234/', 'PsyArXiv'), ('10.31235/', 'SocArXiv'), ('10.48550/', 'arXiv'), ('10.3390/', 'MDPI'), ('10.3389/', 'Frontiers')):
        if d.startswith(pre): return n
    h = urllib.parse.urlparse(r['URL']).netloc
    return h.replace('www.', '') or 'Unknown publisher'


def name_problem(nm):
    """Why a generated file name 'Author - Year - Title.pdf' is not kept (JP, 2026-12-04): no usable author last name (fewer than 2 letters, such as 'R - 2025 - ...'). Empty string if fine."""
    head = nm.split(' - ', 1)[0].replace(' et al.', '').split(' and ')[0]
    letters = [c for c in head if c.isalpha()]
    if not letters or (len(letters) < 2 and letters[0].isascii()): return 'no author last name'   # one-letter Latin names are initials; a one-character name in another script (such as a Chinese surname) is a real name
    return ''


def make_name(r, meta):
    sn = [surname(a) for a in (meta or {}).get('authors', []) if a]
    sn = [s for s in sn if s]
    if not sn: head = publisher_host(r, meta)
    elif len(sn) == 1: head = sn[0]
    elif len(sn) == 2: head = f'{sn[0]} and {sn[1]}'
    else: head = f'{sn[0]} et al.'
    yr = re.search(r'(19|20)\d\d', r['Year'] or '') or re.search(r'(19|20)\d\d', str((meta or {}).get('year') or ''))
    yr = yr.group(0) if yr else 'n.d.'
    t = re.sub(r'[\\/:*?"<>|]', '', r['Title'] or 'untitled'); t = re.sub(r'\s+', ' ', t).strip()
    import find_supp_mat as _S; t = _S.sentence_case_if_caps(t)   # no title in ALL CAPS (JP, 2026-12-04)
    if len(t) > 100:
        c = t[:100]; t = c[:c.rfind(' ')] if ' ' in c[60:] else c
    return f'{head} - {yr} - {t}.pdf'.replace('\u2010', '-').replace('\u2011', '-').strip()


def fmt_author(a):
    s = surname(a); rest = a.replace(s, '', 1).strip(' ,')
    return f'{s}, {rest}' if rest else s


def write_status(rows, cache):
    for tab in TABS:
        out = []
        for r in rows:
            if r['tab'] != tab: continue
            m = cache.get(key(r), {})
            au = '; '.join(fmt_author(a) for a in m.get('authors', [])) if m.get('authors') else r['ListAuthors']
            out.append({'DOI': r['DOI'], 'Title': r['Title'], 'Authors': au, 'Year': r['Year'], 'status': 'downloaded' if r['file'] else 'not open access (get by hand)', 'source': r.get('source', ''), 'file': r['file']})
        with open(PDFS / tab / 'pdf_status.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(out)


def cmd_rename():
    prev = {}
    if (PDFS / 'rename_map.csv').exists():
        for t_, o_, n_ in list(csv.reader(open(PDFS / 'rename_map.csv', encoding='utf-8')))[1:]: prev[(t_, o_)] = n_
    cache = json.load(open(CACHE)); rows = load_rows(Path.home() / '.cache/lives-bench/backup_pdf_status'); mapping = []; used = {}
    for r in rows:
        k = key(r)
        oldmap = globals().setdefault('_OLD', {})
        if r['file'] and (r['tab'], r['file']) in oldmap:
            r['file'] = oldmap[(r['tab'], r['file'])]; continue
        if k in used:  # same paper listed twice in one tab: same file
            r['file'] = used[k] if r['file'] else ''; continue
        nm = make_name(r, cache.get(k)); base = nm; n = 2
        while (r['tab'], nm.lower()) in [(t, v.lower()) for (kk, v), t in [((kk2, vv), kk2.split('|')[0]) for kk2, vv in used.items()]]: nm = base[:-4] + f' ({n}).pdf'; n += 1
        used[k] = nm
        if r['file']:
            old = PDFS / r['tab'] / r['file']; new = PDFS / r['tab'] / nm
            if not old.exists() and (r['tab'], r['file']) in prev: old = PDFS / r['tab'] / prev[(r['tab'], r['file'])]
            if old.name != nm and old.exists():
                if new.exists() and not os.path.samefile(old, new): raise SystemExit(f'target exists: {new}')
                old.rename(new)
            elif not new.exists() and not old.exists(): raise SystemExit(f'neither old nor new exists: {old}')
            mapping.append((r['tab'], r['file'], nm)); oldmap[(r['tab'], r['file'])] = nm; r['file'] = nm
    write_status(rows, cache)
    with open(PDFS / 'rename_map.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['tab', 'old name', 'new name']); w.writerows(mapping)
    dm = {}
    for t, o, n in mapping: dm.setdefault(o, n)
    for p in sorted(DRIVE.glob('*.pdf')):
        if p.name in dm and dm[p.name] != p.name:
            p.rename(DRIVE / dm[p.name]); print('for-drive:', p.name, '->', dm[p.name])
        else: print('for-drive left unchanged:', p.name)
    print(len(mapping), 'files renamed/checked')


# ---------- missing PDFs ----------
def verify(b, r):
    """(ok, why): real PDF, more than 3 pages or 100 KB, title or DOI on the first two pages."""
    import fitz
    if b[:5] != b'%PDF-': return False, 'not a PDF (HTML or other content)'
    try: d = fitz.open(stream=b, filetype='pdf')
    except Exception: return False, 'PDF does not open'
    n = len(d)
    if not (n > 3 or len(b) > 100_000): return False, f'too small ({n} pages, {len(b)//1000} KB)'
    import pdf_kind
    deck, why = pdf_kind.is_slide_deck(d)
    if deck: d.close(); return False, 'slide deck, not a research report (' + '; '.join(why) + ')'   # JP 2026-12-05
    txt = norm(' '.join(d[i].get_text() for i in range(min(2, n)))); d.close()
    if r['DOI'] and norm(r['DOI']).replace(' ', '') in txt.replace(' ', ''): return True, 'DOI on page 1-2'
    t = norm(r['Title'])
    if t and t[:70] in txt: return True, 'title on page 1-2'
    from rapidfuzz import fuzz
    s = fuzz.partial_ratio(t[:100], txt[:6000]) if t else 0
    if s >= 88: return True, f'title match {s:.0f}%'
    return False, f'wrong paper (title match {s:.0f}%)'


def s_unpaywall(r):
    em = os.environ.get('UNPAYWALL_EMAIL')
    if not em or not r['DOI']: return []
    w = jget(f'https://api.unpaywall.org/v2/{quote(r["DOI"], safe="/")}?email={quote(em)}')
    return [L['url_for_pdf'] for L in ([w.get('best_oa_location')] if w.get('best_oa_location') else []) + (w.get('oa_locations') or []) if L and L.get('url_for_pdf')]


def s_openalex(r):
    if r['DOI']: w = jget(f'https://api.openalex.org/works/doi:{quote(r["DOI"], safe="/")}?select=locations,best_oa_location,open_access' + oa_params())
    else:
        j = jget(f'https://api.openalex.org/works?search={quote(r["Title"][:200])}&per-page=1&select=locations,best_oa_location,open_access,title' + oa_params())
        c = (j.get('results') or [None])[0]
        w = c if c and norm(c.get('title'))[:60] == norm(r['Title'])[:60] else {}
    out = []
    for L in ([w.get('best_oa_location')] if w.get('best_oa_location') else []) + (w.get('locations') or []):
        if L and L.get('pdf_url'): out.append(L['pdf_url'])
    oa = (w.get('open_access') or {}).get('oa_url')
    if oa: out.append(oa)
    return out


def s_s2(r):
    hd = {'x-api-key': os.environ['SEMANTIC_SCHOLAR_API_KEY']} if os.environ.get('SEMANTIC_SCHOLAR_API_KEY') else {}
    if r['DOI']: j = jget(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{quote(r["DOI"], safe="/")}?fields=openAccessPdf,title', hd)
    else:
        j = jget(f'https://api.semanticscholar.org/graph/v1/paper/search/match?query={quote(r["Title"][:200])}&fields=openAccessPdf,title', hd); j = (j.get('data') or [{}])[0]
    u = (j.get('openAccessPdf') or {}).get('url')
    return [u] if u else []


def s_epmc(r):
    if not r['DOI']: return []
    j = jget(f'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22{quote(r["DOI"], safe="/")}%22&format=json&resultType=core')
    out = []
    for x in j.get('resultList', {}).get('result', []):
        if x.get('pmcid'): out.append(f'https://europepmc.org/backend/ptpmcrender.fcgi?accid={x["pmcid"]}&blobtype=pdf')
        for u in (x.get('fullTextUrlList') or {}).get('fullTextUrl', []):
            if u.get('documentStyle') == 'pdf' and u.get('availability') in ('Free', 'Open access'): out.append(u['url'])
    return out


def s_landing(r):
    url = f'https://doi.org/{r["DOI"]}' if r['DOI'] else r['URL']
    if not url: return []
    page, final = http(url, headers={'Accept': 'text/html,application/pdf'}, limit=3_000_000)
    out = []
    for m in re.finditer(r'<meta[^>]+name=["\'](?:citation_pdf_url|eprints\.document_url|wkhealth_pdf_url)["\'][^>]*content=["\']([^"\']+)', page, re.I): out.append(m.group(1))
    for m in re.finditer(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']citation_pdf_url["\']', page, re.I): out.append(m.group(1))
    for m in re.finditer(r'href=["\']([^"\']+\.pdf(?:\?[^"\']*)?)["\']', page, re.I): out.append(m.group(1))
    return [urllib.parse.urljoin(final, html.unescape(u)) for u in out][:6]


def s_server(r):
    d = r['DOI']; out = []
    m = re.match(r'10\.48550/arxiv\.(.+)$', d, re.I)
    if m: out.append(f'https://arxiv.org/pdf/{m.group(1)}')   # arXiv DOI (added 2026-12-04)
    if re.match(r'10\.1101/', d):
        for srv in ('medrxiv', 'biorxiv'):
            try:
                c = jget(f'https://api.biorxiv.org/details/{srv}/{d}').get('collection') or []
                if c: out.append(f'https://www.{srv}.org/content/{d}v{c[-1]["version"]}.full.pdf'); break
            except Exception: pass
    m = re.match(r'10\.(?:17605|31219|31234|31235|31222)/osf\.io/(\w+)', d)
    if m: out.append(f'https://osf.io/{m.group(1)}/download')
    m = re.match(r'10\.5281/zenodo\.(\d+)', d)
    if m:
        j = jget(f'https://zenodo.org/api/records/{m.group(1)}')
        out += [f['links']['self'] for f in j.get('files', []) if f.get('key', '').lower().endswith('.pdf')]
    m = re.match(r'10\.21203/rs\.3\.rs-(\d+)/v(\d+)', d)
    if m: out.append(f'https://www.researchsquare.com/article/rs-{m.group(1)}/v{m.group(2)}.pdf')
    if d.startswith('10.20944/preprints'):
        _, final = http(f'https://doi.org/{d}', limit=3_000_000)
        out.append(final.rstrip('/') + '/download')
    if 'hal' in r['URL']: out.append(r['URL'].rstrip('/') + '/document')
    return out


def s_arxiv_title(r):
    j = http(f'http://export.arxiv.org/api/query?search_query=ti:%22{quote(r["Title"][:150])}%22&max_results=3')[0]
    out = []
    for e in j.split('<entry>')[1:]:
        t = re.search(r'<title>(.*?)</title>', e, re.S); i = re.search(r'<id>http://arxiv.org/abs/(.*?)</id>', e)
        if t and i and norm(html.unescape(t.group(1)))[:60] == norm(r['Title'])[:60]: out.append(f'https://arxiv.org/pdf/{i.group(1)}')
    return out


SOURCES = [('preprint server pattern', s_server), ('Unpaywall', s_unpaywall), ('OpenAlex locations', s_openalex), ('Semantic Scholar openAccessPdf', s_s2), ('Europe PMC', s_epmc),
           ('DOI landing page', s_landing), ('arXiv title search', s_arxiv_title)]   # server pattern first (2026-12-04): medRxiv PDFs download by direct URL; Unpaywall HTTP 429 had used up the 2 allowed failures


def try_missing(r, max_fail):
    fails = []; tried_urls = set()
    for name, fn in SOURCES:
        if len(fails) >= max_fail: break
        try: urls = fn(r)
        except Exception as e: fails.append(f'{name}: request failed ({type(e).__name__}: {str(e)[:60]})'); continue
        urls = [u for u in urls if u not in tried_urls]
        if not urls: fails.append(f'{name}: no PDF link offered'); continue
        why = []
        for u in urls[:5]:
            tried_urls.add(u)
            try: b, final = http(u, binary=True, headers={'Accept': 'application/pdf,*/*'})
            except Exception as e: why.append(f'{urllib.parse.urlparse(u).netloc} {type(e).__name__} {str(e)[:30]}'); continue
            ok, w = verify(b, r)
            if ok: return b, name, u, fails
            why.append(f'{urllib.parse.urlparse(u).netloc}: {w}')
        fails.append(f'{name}: ' + '; '.join(why[:3]))
    return None, '', '', fails


def cmd_missing(max_fail, tabs=None):
    load_env(); cache = json.load(open(CACHE)); rows = load_rows()
    todo = [r for r in rows if not r['file'] and (not tabs or r['tab'] in tabs)]
    t0 = time.time(); found = []; still = []
    for i, r in enumerate(todo, 1):
        b, name, u, fails = try_missing(r, max_fail)
        if b:
            nm = make_name(r, cache.get(key(r)))
            (PDFS / r['tab'] / nm).write_bytes(b); r['file'] = nm; r['source'] = f'{name} (fetch_pdfs_more 2026-12-03)'; found.append((r['tab'], nm)); print(f'{i}/{len(todo)} FOUND via {name}: {nm[:80]}', flush=True)
        else:
            landing = f'https://doi.org/{r["DOI"]}' if r['DOI'] else r['URL']
            try: _, final = http(landing, limit=10_000)
            except urllib.error.HTTPError as e: final = e.url or landing
            except Exception: final = landing
            still.append({'tab': r['tab'], 'DOI': r['DOI'], 'title': r['Title'], 'year': r['Year'], 'landing URL': final, 'publisher host': urllib.parse.urlparse(final).netloc, 'sources tried and failure': ' | '.join(fails)})
            print(f'{i}/{len(todo)} missing: {r["Title"][:60]}', flush=True)
    write_status(rows, cache)
    with open(PDFS / 'still_missing.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['tab', 'DOI', 'title', 'year', 'landing URL', 'publisher host', 'sources tried and failure']); w.writeheader(); w.writerows(still)
    print(f'found {len(found)} of {len(todo)}; still missing {len(still)}; {time.time() - t0:.0f} s')


# ---------- Google Scholar through SerpAPI (JP, 2026-12-04; free plan 250 searches a month) ----------
SERP_CACHE = PDFS / 'serpapi_cache.json'


def serp_search(title, key):
    """One Google Scholar search through SerpAPI (counts as one search); results are cached by title so a paper is never searched twice."""
    c = json.load(open(SERP_CACHE)) if SERP_CACHE.exists() else {}
    if title not in c:
        c[title] = json.loads(http('https://serpapi.com/search.json?' + urllib.parse.urlencode({'engine': 'google_scholar', 'q': title[:250], 'hl': 'en', 'num': 5, 'api_key': key}))[0])
        c[title].pop('search_metadata', None); json.dump(c, open(SERP_CACHE, 'w'), ensure_ascii=False)
    return c[title]


def serp_urls(r, key):
    """PDF links shown beside the Google Scholar results ([PDF] resources), best title match first, then the main result links."""
    res = serp_search(r['Title'], key).get('organic_results', []); out = []
    for o in res:
        if norm(o.get('title', ''))[:50] != norm(r['Title'])[:50] and norm(r['Title'])[:50] not in norm(o.get('title', '')): continue
        out += [x['link'] for x in o.get('resources', []) if x.get('link')] + [o['link']] if o.get('link') else [x['link'] for x in o.get('resources', []) if x.get('link')]
    return list(dict.fromkeys(out))


def cmd_serp(tabs, cap):
    load_env(); skey = re.search(r'^SERP_API_Key\s*=\s*(.+?)\s*$', (Path.home() / '.config/lives-ai-raters/.env').read_text(), re.M).group(1).strip('"').strip("'"); cache = json.load(open(CACHE)); rows = load_rows()
    todo = [r for r in rows if not r['file'] and r['tab'] in tabs][:cap]; t0 = time.time(); found = []
    for i, r in enumerate(todo, 1):
        t1 = time.time(); why = []; got = None
        try: urls = serp_urls(r, skey)
        except Exception as e: print(f'{i}/{len(todo)} search failed: {type(e).__name__} {str(e)[:60]}'); continue
        for u in urls[:6]:
            try: b, final = http(u, binary=True, headers={'Accept': 'application/pdf,*/*'})
            except Exception as e: why.append(f'{urllib.parse.urlparse(u).netloc} {type(e).__name__}'); continue
            ok, w = verify(b, r)
            if ok: got = (b, u); break
            why.append(f'{urllib.parse.urlparse(u).netloc}: {w}')
        if got:
            nm = make_name(r, cache.get(key(r))); (PDFS / r['tab'] / nm).write_bytes(got[0]); r['file'] = nm; r['source'] = 'Google Scholar via SerpAPI (2026-12-04)'; found.append((r['tab'], nm))
            print(f'{i}/{len(todo)} FOUND ({time.time()-t1:.0f} s) {nm[:80]} <- {got[1][:70]}', flush=True)
        else: print(f'{i}/{len(todo)} missing ({time.time()-t1:.0f} s) {r["Title"][:60]} | {len(urls)} links | ' + '; '.join(why[:2]), flush=True)
    write_status(rows, cache); print(f'SerpAPI: found {len(found)} of {len(todo)}; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['names']: cmd_names()
    elif a[:1] == ['rename']: cmd_rename()
    elif a[:1] == ['missing']: cmd_missing(int(a[a.index('--max-fail') + 1]) if '--max-fail' in a else 2, a[a.index('--tabs') + 1].split(',') if '--tabs' in a else None)
    elif a[:1] == ['serp']: cmd_serp(a[a.index('--tabs') + 1].split(',') if '--tabs' in a else ['elicit', 'arxiv'], int(a[a.index('--cap') + 1]) if '--cap' in a else 60)
    else: print(__doc__)
