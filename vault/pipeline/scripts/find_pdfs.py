#!/usr/bin/env python3
"""Find the PDFs of papers given DOIs, remember per DOI which routes were tried, record the latest version of each paper, and list its supplements; the one PDF fetcher of LIVES-DP (JP, 2026-12-11).
Merged on 2026-12-11 from find_pdfs.py (2026-12-04), fetch_pdfs.py (2026-12-01) and fetch_pdfs_more.py (2026-12-03); the two old scripts are now wrappers that print a deprecation note and call this file.

  python3 find_pdfs.py run INPUT --out DIR [--cache FILE] [--retry] [--recheck-versions] [--max-fail 2] [--no-fetchpdf] [--serp] [--serp-cap 40] [--no-manifest] [--folder NAME_OR_ID] [--vault]
        INPUT is a CSV with a DOI column (Title and Year columns are optional; rows labelled no in a "JP: relevant?" column are skipped), a text file with one DOI per line, or several --doi values.
        Step 0: the DOI cache (default ~/.cache/lives-bench/find_pdfs_doi_cache.json): a PDF this script already found for the DOI in any output folder is copied in, and routes already tried for the DOI
                are not tried again (a route that failed with a rate limit, time-out or network error is tried again; --retry tries every route again).
        Step 1: free sources, in order: preprint-server URL patterns, Unpaywall, OpenAlex locations, Semantic Scholar, Europe PMC, the DOI landing page, arXiv title search (stop after --max-fail failed sources).
        Step 1b: fetchpdf (pip package, JP 2026-12-10) on the papers step 1 missed: more sources (PubMed Central XML, Crossref, Internet Archive Scholar, Zenodo), UMD library access where
        `fetchpdf fetchcookies` was set up, and a check that the file is the right paper. Full-text XML or HTML is turned into a PDF (marked inside as not the publisher's PDF), and the XML or
        HTML is kept in DIR/fulltext under the same name. Skip with --no-fetchpdf. fetchpdf reads its keys from ~/.env.local, a link to ~/.config/lives-ai-raters/.env.
        Step 2 (paid, only with --serp): Google Scholar through SerpAPI (one search per paper that steps 1 and 1b missed, up to --serp-cap; key SERP_API_Key); the [PDF] links beside the results are downloaded and checked.
        Step 3: versions. For every DOI: Crossref relation (is-preprint-of, has-preprint), the arXiv API journal DOI field (arXiv ids), the bioRxiv/medRxiv API published field, and OpenAlex locations.
                JP's rule: cite the published or latest version, keep the older one as Archive. Written to state.csv as latest_doi, version_relation, archive_doi, version_source. No file is renamed or moved.
        Step 4: supplements list. For each PDF found, DIR/manifests/<PDF name>.json lists the main text, full-text files, and the supplementary files and data or code links found in Crossref
                (links and relations), on the landing page (only where robots.txt allows it) and in the PDF (link annotations and URLs in the text). Nothing in the list is downloaded; sizes come
                from an HTTP HEAD request or the Zenodo and figshare APIs where available. Skip with --no-manifest.
        End: DIR/manual.csv is the one still-missing list (papers with no PDF, with their web page link and any Scholar links that did not download).
  python3 find_pdfs.py manual DIR [--dry-run]      open the web pages of the missing papers in one new Brave window (JP downloads each PDF to ~/Downloads)
  python3 find_pdfs.py collect DIR [--downloads ~/Downloads] [--ask] [--any-age]   take the new PDFs from Downloads, match each to a missing paper (the paper's DOI or title is on page 1 or 2),
        rename it "Author - Year - Title.pdf", move it into DIR/pdfs (--ask: a y/n question for each match; --any-age: also files older than the last run)
  python3 find_pdfs.py drive-plan DIR --folder NAME_OR_ID      write DIR/upload_plan.json (file reference, name, parent folder id; files over 6.5 MB get a smaller copy); a Claude session uploads it, see below
  python3 find_pdfs.py status DIR                  counts by status
  python3 find_pdfs.py screening names|rename|missing [--max-fail N] [--tabs a,b]|serp [--tabs a,b] [--cap N]   the screening-tab commands of the old fetch_pdfs_more.py (files in ~/.cache/lives-bench/screening/pdfs)

Old commands still work through the wrappers: "fetch_pdfs.py get LIST [--out DIR]" runs "run LIST --out DIR" (default DIR ~/Documents/sysrevMA/pdfs-staging); "fetch_pdfs.py adopt FOLDER [--out DIR]" runs
"collect DIR --downloads FOLDER --ask --any-age"; "fetch_pdfs.py status" runs "status DIR"; "fetch_pdfs_more.py names|rename|missing|serp" runs "screening ...". Modules that import fetch_pdfs or
fetch_pdfs_more get this module.
File names: "<First author> et al. - <year> - <title>.pdf" ("A and B - ..." for two authors, the last name alone for one).
Folders (the SysRev LLMApp Drive tree, '01 - Search and Screening / Candidate PDFs'): elicit, arxiv, preprint, db, import (To import into the vault pdfs folder), candidate-pdfs. Any other value is taken as a Drive folder id.
Why upload is a separate Claude step: this computer has no Drive credentials; only the Drive connector inside a Claude session can write to Drive. For each entry of upload_plan.json call create_file with title=name, parentId=parent, mimeType application/pdf, base64Content=ref (the "sha256:<hex>:<absolute path>" file reference form), then check the folder listing for each name.
--vault also copies the PDFs of papers JP labelled yes (any "JP: relevant?" column; unlabelled and "no" papers stay out, JP 2026-12-11) to ~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers (not tracked by git).
Keys come from ~/.config/lives-ai-raters/.env (also pipeline/.env, the vault's .env or ~/.env) and are never printed. No pirate sources are used."""
import argparse, csv, hashlib, html, json, os, re, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
from pathlib import Path
from urllib.parse import quote
if __name__ == '__main__': sys.modules.setdefault('find_pdfs', sys.modules['__main__'])   # one module object when run as a script (find_supp_mat imports this file again)
F = sys.modules[__name__]   # callers wrote F.lookup, F.try_missing ... when these lived in fetch_pdfs_more.py
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

# ---------- shared settings (from fetch_pdfs_more.py) ----------
ROOT = Path.home() / '.cache/lives-bench/screening'
PDFS = ROOT / 'pdfs'; LISTS = ROOT / 'pdf_lists'; DRIVE = Path.home() / '.cache/lives-bench/for-drive'
CACHE = PDFS / 'meta_cache.json'   # author cache of the screening-tab commands
SERP_CACHE = PDFS / 'serpapi_cache.json'
DOI_CACHE = Path(os.environ['FIND_PDFS_DOI_CACHE']) if os.environ.get('FIND_PDFS_DOI_CACHE') else Path.home() / '.cache/lives-bench/find_pdfs_doi_cache.json'   # per DOI: routes tried, file found, metadata, version, manifest (2026-12-11)
TABS = ['arxiv', 'preprint', 'elicit', 'db']   # db: DB 2023+ Included and yes-labeled rows (JP, 2026-12-04)
UA = 'lives-screening/1.0'
PARTICLES = {'van', 'von', 'de', 'der', 'den', 'del', 'della', 'di', 'da', 'du', 'la', 'le', 'bin', 'ibn', 'al', 'el', 'dos', 'das', 'ten', 'ter'}
csv.field_size_limit(10 ** 9)
FIELDS_TAB = ['DOI', 'Title', 'Authors', 'Year', 'status', 'source', 'file']
FOLDERS = {'elicit': '1sYiHxJKcH9_4WLVwA-uHIfx9L4SY377I', 'arxiv': '1nJsowiv6dT3QTVa9c1O0wZxsOdu1vA8j', 'preprint': '1F_-KapO4HkeU0JdQCXqRJRTMegEcc-Io',
           'db': '1gqlGYGTKhSKuP2jGT7WX2LxZP2Vp1-sR', 'import': '1gWjWbMqNNdLLYfclWRBg-v0QH21ZZWGM', 'candidate-pdfs': '1OyOI16emHYoqSkgyCFrF7P0CQzOex1YX'}
VAULT = Path.home() / 'Documents/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers'
FIELDS = ['DOI', 'Title', 'Year', 'status', 'source', 'file', 'landing_url', 'scholar_links', 'note', 'latest_doi', 'version_relation', 'archive_doi', 'version_source', 'manifest']
MAX_MB = 6.5
DEF_OUT_STAGING = Path.home() / 'Documents/sysrevMA/pdfs-staging'   # the default folder of the old fetch_pdfs.py get
TODAY = time.strftime('%Y-%m-%d')


def load_env():
    """Keys from ~/.config/lives-ai-raters/.env first, then pipeline/.env, the vault's .env and ~/.env; values already set win; never printed."""
    for p in (Path.home() / '.config/lives-ai-raters/.env', HERE.parent / '.env', HERE.parents[1] / '.env', Path.home() / '.env'):
        if not p.exists(): continue
        for line in p.read_text(encoding='utf-8', errors='ignore').splitlines():
            m = re.match(r'\s*(?:export\s+)?([A-Za-z0-9_]+)\s*=\s*(.*?)\s*$', line)
            if m and not line.lstrip().startswith('#') and m.group(2): os.environ.setdefault(m.group(1), m.group(2).strip('"\''))


_last = {}


def throttle(url, gap=0.7):
    h = urllib.parse.urlparse(url).netloc
    if h == 'export.arxiv.org': gap = 3.0   # the arXiv API asks for 3 s between requests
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


# ---------- the DOI cache (2026-12-11) ----------
def load_cache(path):
    p = Path(path).expanduser()
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}


def save_cache(path, c):
    p = Path(path).expanduser(); p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix('.tmp'); tmp.write_text(json.dumps(c, indent=1, ensure_ascii=False), encoding='utf-8'); tmp.replace(p)


RETRY = re.compile(r'\b429\b|found but dropped|HTTP Error 5\d\d|URLError|timed out|Timeout|RemoteDisconnected|Connection(?:Reset|Refused|Aborted)|IncompleteRead', re.I)


def note_route(cache, doi, route, result):
    """Record one route's outcome for a DOI; outcomes that look temporary (rate limit, time-out, network) are marked to be tried again."""
    cache.setdefault(doi, {}).setdefault('routes', {})[route] = {'date': TODAY, 'result': result[:200], 'retry': result != 'found' and bool(RETRY.search(result))}


def done_routes(cache, doi, retry=False):
    if retry: return set()
    return {k for k, v in (cache.get(doi, {}).get('routes') or {}).items() if not v.get('retry')}


# ---------- rows of the screening tabs (from fetch_pdfs_more.py) ----------
def load_rows(status_dir=None):
    """All rows of the include lists, joined to pdf_status.csv (by DOI)."""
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
            w = crossref(doi)
            au = [' '.join(x for x in (a.get('given'), a.get('family')) if x) or a.get('name', '') for a in w.get('author', [])]
            tried.append('Crossref')
            if au: return {'authors': au, 'year': (w.get('issued', {}).get('date-parts') or [[None]])[0][0], 'title': (w.get('title') or [''])[0], 'publisher': w.get('publisher', ''), 'src': 'Crossref', 'tried': tried}
        except Exception as e: tried.append(f'Crossref failed ({type(e).__name__})')
    m = re.match(r'arxiv[: ]*(\d{4}\.\d{4,5})', (r.get('SourceId') or '').lower()) or re.search(r'arxiv\.(\d{4}\.\d{4,5})', doi)
    if m:
        try:
            x = http(f'http://export.arxiv.org/api/query?id_list={m.group(1)}')[0]
            e = x.split('<entry>', 1)[1]
            au = [html.unescape(a) for a in re.findall(r'<author>\s*<name>(.*?)</name>', e, re.S)]
            tried.append('arXiv API')
            if au: return {'authors': au, 'year': None, 'title': None, 'publisher': 'arXiv', 'src': 'arXiv API', 'tried': tried}
        except Exception as e: tried.append(f'arXiv API failed ({type(e).__name__})')
    if not title: return {'authors': [], 'year': None, 'title': None, 'publisher': '', 'src': '', 'tried': tried}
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


# ---------- naming ----------
def publisher_host(r, meta):
    p = (meta or {}).get('publisher')
    if p: return p
    d = r['DOI']
    for pre, n in (('10.1101/', 'medRxiv or bioRxiv'), ('10.21203/', 'Research Square'), ('10.20944/', 'Preprints.org'), ('10.2139/', 'SSRN'), ('10.5281/', 'Zenodo'), ('10.31219/', 'OSF Preprints'), ('10.31234/', 'PsyArXiv'), ('10.31235/', 'SocArXiv'), ('10.48550/', 'arXiv'), ('10.3390/', 'MDPI'), ('10.3389/', 'Frontiers')):
        if d.startswith(pre): return n
    h = urllib.parse.urlparse(r.get('URL') or '').netloc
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
    return f'{head} - {yr} - {t}.pdf'.replace('‐', '-').replace('‑', '-').strip()


def fmt_author(a):
    s = surname(a); rest = a.replace(s, '', 1).strip(' ,')
    return f'{s}, {rest}' if rest else s


# ---------- the PDF check and the free routes ----------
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
    if 'hal' in (r.get('URL') or ''): out.append(r['URL'].rstrip('/') + '/document')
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


def try_missing(r, max_fail, skip=(), log=None):
    """(pdf bytes, route, url, failures). Routes named in skip are not tried and do not count as failures; log (a dict) gets each tried route's outcome."""
    fails = []; tried_urls = set()
    for name, fn in SOURCES:
        if len(fails) >= max_fail: break
        if name in skip: continue
        try: urls = fn(r)
        except Exception as e:
            fails.append(f'{name}: request failed ({type(e).__name__}: {str(e)[:60]})')
            if log is not None: log[name] = fails[-1]
            continue
        urls = [u for u in urls if u not in tried_urls]
        if not urls:
            if log is not None: log[name] = f'{name}: no PDF link offered'
            if name != 'preprint server pattern': fails.append(f'{name}: no PDF link offered')   # a journal DOI has no server pattern; that is not a failed source (2026-12-11)
            continue
        why = []
        for u in urls[:5]:
            tried_urls.add(u)
            try: b, final = http(u, binary=True, headers={'Accept': 'application/pdf,*/*'})
            except Exception as e: why.append(f'{urllib.parse.urlparse(u).netloc} {type(e).__name__} {str(e)[:30]}'); continue
            ok, w = verify(b, r)
            if ok:
                if log is not None: log[name] = 'found'
                return b, name, u, fails
            why.append(f'{urllib.parse.urlparse(u).netloc}: {w}')
        fails.append(f'{name}: ' + '; '.join(why[:3]))
        if log is not None: log[name] = fails[-1]
    return None, '', '', fails


# ---------- Google Scholar through SerpAPI (JP, 2026-12-04; free plan 250 searches a month; paid route, only on request) ----------
def serp_search(title, key):
    """One Google Scholar search through SerpAPI (counts as one search); results are cached by title so a paper is never searched twice."""
    c = json.load(open(SERP_CACHE)) if SERP_CACHE.exists() else {}
    if title not in c:
        c[title] = json.loads(http('https://serpapi.com/search.json?' + urllib.parse.urlencode({'engine': 'google_scholar', 'q': title[:250], 'hl': 'en', 'num': 5, 'api_key': key}))[0])
        c[title].pop('search_metadata', None); SERP_CACHE.parent.mkdir(parents=True, exist_ok=True); json.dump(c, open(SERP_CACHE, 'w'), ensure_ascii=False)
    return c[title]


def serp_urls(r, key):
    """PDF links shown beside the Google Scholar results ([PDF] resources), best title match first, then the main result links."""
    res = serp_search(r['Title'], key).get('organic_results', []); out = []
    for o in res:
        if norm(o.get('title', ''))[:50] != norm(r['Title'])[:50] and norm(r['Title'])[:50] not in norm(o.get('title', '')): continue
        out += [x['link'] for x in o.get('resources', []) if x.get('link')] + [o['link']] if o.get('link') else [x['link'] for x in o.get('resources', []) if x.get('link')]
    return list(dict.fromkeys(out))


def serp_key():
    m = re.search(r'^SERP_API_Key\s*=\s*(.+?)\s*$', (Path.home() / '.config/lives-ai-raters/.env').read_text(), re.M)
    return m.group(1).strip('"').strip("'") if m else ''


# ---------- versions: preprint or published, latest DOI (JP, 2026-12-11) ----------
PREPRINT_PREFIXES = ('10.48550/', '10.1101/', '10.64898/', '10.21203/', '10.20944/', '10.2139/', '10.31219/', '10.31222/', '10.31234/', '10.31235/', '10.36227/', '10.22541/', '10.26434/', '10.17605/')
_CR = {}


def crossref(doi):
    """The Crossref record of a DOI (memoised for this run; raises on HTTP errors such as 404 for arXiv DataCite DOIs)."""
    if doi not in _CR: _CR[doi] = jget(f'https://api.crossref.org/works/{quote(doi, safe="/")}')['message']
    return _CR[doi]


def arxiv_id(doi):
    m = re.match(r'10\.48550/arxiv\.(.+)$', doi or '', re.I)
    return m.group(1) if m else ''


def resolve_version(doi):
    """Which version of the paper to cite. Returns latest_doi, version_relation, archive_doi, version_source, plus evidence (every link found with its source) and the arXiv version number."""
    pub, pre, used, failed = [], [], [], []
    is_pre = doi.startswith(PREPRINT_PREFIXES); arxiv_v = ''
    try:
        m = crossref(doi); used.append('Crossref')
        if m.get('type') == 'posted-content': is_pre = True
        elif m.get('type') and not doi.startswith('10.48550/'): is_pre = False
        rel = m.get('relation') or {}
        for x in rel.get('is-preprint-of', []):
            if x.get('id-type') == 'doi': pub.append((norm_doi(x['id']), 'Crossref relation is-preprint-of'))
        for x in rel.get('has-preprint', []):
            if x.get('id-type') == 'doi': pre.append((norm_doi(x['id']), 'Crossref relation has-preprint'))
    except urllib.error.HTTPError as e: failed.append(f'Crossref HTTP {e.code}')
    except Exception as e: failed.append(f'Crossref {type(e).__name__}')
    aid = arxiv_id(doi)
    if aid:
        try:
            x = http(f'http://export.arxiv.org/api/query?id_list={quote(aid)}')[0]; e = (x.split('<entry>', 1) + [''])[1]; used.append('arXiv API')
            v = re.search(r'<id>http://arxiv\.org/abs/[^<]*?(v\d+)</id>', e); arxiv_v = v.group(1) if v else ''
            j = re.search(r'<arxiv:doi[^>]*>\s*(.*?)\s*</arxiv:doi>', e, re.S)
            if j:
                for d in re.split(r'[\s,;]+', j.group(1)):
                    if d.startswith('10.') and norm_doi(d) != doi: pub.append((norm_doi(d), 'arXiv API journal DOI'))
        except Exception as e: failed.append(f'arXiv API {type(e).__name__}')
    if doi.startswith(('10.1101/', '10.64898/')):
        for srv in ('medrxiv', 'biorxiv'):
            try:
                c = jget(f'https://api.biorxiv.org/details/{srv}/{doi}').get('collection') or []
                if c:
                    used.append(f'{srv} API'); p = (c[-1].get('published') or 'NA').strip()
                    if p and p.upper() != 'NA': pub.append((norm_doi(p), f'{srv} API published field'))
                    break
            except Exception as e: failed.append(f'{srv} API {type(e).__name__}')
    try:
        w = jget(f'https://api.openalex.org/works/doi:{quote(doi, safe="/")}?select=doi,type,locations,primary_location' + oa_params()); used.append('OpenAlex')
        wd = norm_doi(w.get('doi'))
        if is_pre and wd and wd != doi and not wd.startswith(PREPRINT_PREFIXES): pub.append((wd, 'OpenAlex work DOI (preprint and journal records merged)'))
        for L in w.get('locations') or []:
            md = re.search(r'doi\.org/(10\.[^\s?#]+)', L.get('landing_page_url') or '')
            if not md: continue
            ld = norm_doi(md.group(1)); st = ((L.get('source') or {}).get('type') or '')
            if ld == doi: continue
            if is_pre and L.get('version') == 'publishedVersion' and st in ('journal', 'conference', 'book series') and not ld.startswith(PREPRINT_PREFIXES): pub.append((ld, 'OpenAlex locations'))
            elif not is_pre and (st == 'repository' or ld.startswith(PREPRINT_PREFIXES)): pre.append((ld, 'OpenAlex locations'))
    except urllib.error.HTTPError as e: failed.append(f'OpenAlex HTTP {e.code}')
    except Exception as e: failed.append(f'OpenAlex {type(e).__name__}')
    pub = list(dict.fromkeys(pub)); pre = list(dict.fromkeys(pre))
    rec = {'latest_doi': doi, 'archive_doi': '', 'arxiv_version': arxiv_v, 'evidence': [{'doi': d, 'role': 'published', 'source': s} for d, s in pub] + [{'doi': d, 'role': 'preprint', 'source': s} for d, s in pre],
           'apis_answered': used, 'apis_failed': failed, 'checked': TODAY}
    if not used: rec.update(version_relation='not checked (every lookup failed)', version_source='; '.join(failed)); return rec
    if is_pre:
        if pub:
            best = pub[0][0]; srcs = sorted({s for d, s in pub if d == best})
            rec.update(latest_doi=best, archive_doi=doi, version_relation='preprint; published version found, cite it and keep this one as Archive', version_source='; '.join(srcs))
            if len({d for d, _ in pub}) > 1: rec['version_relation'] += f' (sources disagree: {", ".join(sorted({d for d, _ in pub}))})'
        else: rec.update(version_relation='preprint; no published version found' + (f' (latest arXiv version {arxiv_v})' if arxiv_v else ''), version_source='; '.join(used))
    else:
        if pre: rec.update(archive_doi='; '.join(dict.fromkeys(d for d, _ in pre)), version_relation='published version; preprint kept as Archive', version_source='; '.join(sorted({s for _, s in pre})))
        else: rec.update(version_relation='published version; no preprint found', version_source='; '.join(used))
    return rec


# ---------- supplements list (manifest) per paper (JP, 2026-12-11) ----------
DATA_HOST = re.compile(r'10\.5281/zenodo|10\.6084/m9\.figshare|10\.17605/osf|zenodo\.org|figshare\.com|osf\.io|datadryad\.org|dryad|dataverse|data\.mendeley\.com|huggingface\.co|kaggle\.com|openicpsr|icpsr\.umich|physionet\.org|synapse\.org', re.I)
BOILER = re.compile(r'/docs/|/login|/signup|/join|/about|/help|/pricing|/features|/explore|/topics/', re.I)
CODE_HOST = re.compile(r'github\.com|gitlab\.com|bitbucket\.org|codeocean\.com|sourceforge\.net', re.I)


def kind_of(url):
    import find_supp_mat as S
    if CODE_HOST.search(url): return 'code'
    if DATA_HOST.search(url): return 'data'
    if S.PAGE_SUPP.search(url): return 'supplement'
    if S.FILE_EXT.search(url): return 'file'
    return 'link'


def head_size(url):
    """Size and type from an HTTP HEAD request (nothing is downloaded); empty values when the server does not say."""
    throttle(url)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method='HEAD', headers={'User-Agent': UA}), timeout=15) as r:
            n = r.headers.get('Content-Length'); return (int(n) if n and n.isdigit() else None), (r.headers.get('Content-Type') or '').split(';')[0]
    except Exception: return None, ''


def robots_ok(url):
    p = urllib.parse.urlparse(url); rp = urllib.robotparser.RobotFileParser()
    try: txt = http(f'{p.scheme}://{p.netloc}/robots.txt', timeout=15, limit=500_000)[0]
    except urllib.error.HTTPError as e: return e.code == 404   # no robots.txt: allowed; 401 or 403: not allowed
    except Exception: return False
    rp.parse(txt.splitlines()); return rp.can_fetch(UA, url)


def build_manifest(r, pdf, out):
    """Write DIR/manifests/<PDF name>.json: main text, full-text files, supplementary files and data or code links (Crossref, landing page where robots.txt allows, the PDF itself). Returns the path."""
    import find_supp_mat as S
    doi = r['DOI']; items = {}; land = {}
    def add(url, found_in, kind=None, size=None, ctype=''):
        url = S.clean_url(url.strip())
        if not url.startswith('http') or url.rstrip('/') in ('https://doi.org/' + doi, 'https://doi.org'): return
        it = items.setdefault(url, {'url': url, 'kind': kind or kind_of(url), 'found_in': [], 'size_bytes': size, 'content_type': ctype})
        if found_in not in it['found_in']: it['found_in'].append(found_in)
    cr = {}
    try: cr = crossref(doi) if doi else {}
    except Exception as e: land['crossref'] = f'no Crossref record ({type(e).__name__})'
    for L in cr.get('link') or []:
        if L.get('URL'): add(L['URL'], 'Crossref link', 'main text (publisher link, ' + (L.get('content-type') or 'type unknown') + ')')
    for t in ('is-supplemented-by', 'has-related-material', 'is-supplement-to', 'has-derivation', 'is-derived-from'):
        for x in (cr.get('relation') or {}).get(t, []):
            u = ('https://doi.org/' + x['id']) if x.get('id-type') == 'doi' else x.get('id', '')
            add(u, f'Crossref relation {t}')
    lp = ((cr.get('resource') or {}).get('primary') or {}).get('URL') or (f'https://arxiv.org/abs/{arxiv_id(doi)}' if arxiv_id(doi) else '')
    land['url'] = lp
    if lp and robots_ok(lp):
        try:
            page, final = http(lp, headers={'Accept': 'text/html'}, limit=3_000_000); land['status'] = 'read'
            for h in re.findall(r'href=["\']([^"\']+)["\']', page):
                h = urllib.parse.urljoin(final, html.unescape(h))
                if (S.PAGE_SUPP.search(h) and (S.FILE_EXT.search(h) or re.search(r'/esm/|MediaObjects|mmc\d|moesm|media-\d|/suppl/|supplementary-material|downloadSupplement|attachment', h, re.I))) or (S.REPO.search(h) and not BOILER.search(h) and len([x for x in urllib.parse.urlparse(h).path.split('/') if x]) >= 2): add(h, 'landing page')   # owner/repo or record links only; site menus (Hugging Face docs on arXiv pages) left out
        except Exception as e: land['status'] = f'not read ({type(e).__name__} {str(e)[:40]})'
    elif lp: land['status'] = 'not read: robots.txt does not allow it, or robots.txt could not be read'
    else: land['status'] = 'no landing page address in Crossref'
    scan = {}
    try:
        scan = S.scan_pdf(pdf)
        for u in scan.get('urls', []): add(u, 'PDF (link or text)')
    except Exception as e: scan = {'error': type(e).__name__}
    heads = 0
    for u, it in list(items.items()):   # sizes without downloading: Zenodo and figshare APIs, else HEAD for direct file links
        try:
            mz = re.search(r'zenodo\.org/(?:records?|deposit)/(\d+)|10\.5281/zenodo\.(\d+)', u, re.I)
            mf = re.search(r'figshare\.com/articles/(?:[^/]+/)*(\d{5,})', u)
            if mz:
                for f in jget(f'https://zenodo.org/api/records/{mz.group(1) or mz.group(2)}').get('files', []): add(f['links']['self'], f'Zenodo API (record in {it["found_in"][0]})', 'data file', f.get('size'))
            elif mf:
                for f in jget(f'https://api.figshare.com/v2/articles/{mf.group(1)}').get('files', []): add(f['download_url'], f'figshare API (record in {it["found_in"][0]})', 'data file', f.get('size'))
            elif S.FILE_EXT.search(u) and heads < 12 and it['size_bytes'] is None: heads += 1; it['size_bytes'], it['content_type'] = head_size(u)
        except Exception: pass
    ft = [str(p) for p in (out / 'fulltext' / (Path(pdf).stem + '.xml'), out / 'fulltext' / (Path(pdf).stem + '.html')) if p.exists()]
    man = {'doi': doi, 'title': r.get('Title', ''), 'latest_doi': r.get('latest_doi', ''), 'version_relation': r.get('version_relation', ''),
           'main_text': {'file': str(pdf), 'source': r.get('source', ''), 'bytes': Path(pdf).stat().st_size}, 'full_text_files': ft,
           'items': sorted(items.values(), key=lambda x: (x['kind'], x['url'])), 'landing_page': land,
           'pdf_scan': {k: scan.get(k) for k in ('level', 'terms', 'pages', 'error') if k in scan},
           'built': TODAY, 'note': 'Nothing in items was downloaded. Sizes come from the Zenodo or figshare API or an HTTP HEAD request; empty when unknown. pdf_scan level: A = separate supplement, B = appendix words only, C = data or code statement or repository link (find_supp_mat.py).'}
    md = out / 'manifests'; md.mkdir(exist_ok=True); p = md / (Path(pdf).stem + '.json')
    p.write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding='utf-8'); return p


# ---------- run: input, state ----------
def read_input(a):
    rows = []
    for d in a.doi or []: rows.append({'DOI': d})
    if a.input:
        p = Path(a.input).expanduser()
        if p.suffix.lower() == '.csv':
            for r in csv.DictReader(open(p, encoding='utf-8-sig')):
                k = {x.lower(): x for x in r if x}
                if any(c.lower().startswith('jp: relevant') and (r.get(c) or '').strip().lower() == 'no' for c in r if c): continue   # JP said no (kept from fetch_pdfs.py get)
                rows.append({'DOI': r.get(k.get('doi', ''), ''), 'Title': r.get(k.get('title', ''), ''), 'Year': r.get(k.get('year', ''), '')})
        else: rows += [{'DOI': l.strip()} for l in p.read_text().splitlines() if l.strip() and not l.startswith('#')]
    out, seen = [], set()
    for r in rows:
        d = norm_doi(r.get('DOI'))
        if not d or d in seen: continue
        seen.add(d); out.append({'DOI': d, 'Title': re.sub(r'\s+', ' ', r.get('Title') or '').strip(), 'Year': (r.get('Year') or '').strip()})
    return out


def load_state(out):
    p = out / 'state.csv'
    return list(csv.DictReader(open(p, encoding='utf-8'))) if p.exists() else []


MISSING = ('manual', 'scholar-links', 'dropped-name', 'todo', 'todo-serp')


def save_state(out, rows):
    with open(out / 'state.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    man = [r for r in rows if r['status'] in MISSING]   # the one still-missing list (2026-12-11: dropped-name papers too, they have no PDF)
    with open(out / 'manual.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore'); w.writeheader(); w.writerows(man)


def paper(r):
    """The dict the free routes expect."""
    return {'tab': 'x', 'DOI': r['DOI'], 'Title': r['Title'], 'Year': r['Year'], 'ListAuthors': '', 'SourceId': '', 'URL': r.get('landing_url') or f'https://doi.org/{r["DOI"]}', 'file': '', 'source': ''}


def html_to_pdf(src, dst, note):
    """Print a downloaded HTML full text to PDF, JavaScript off, with a note on top."""
    from playwright.sync_api import sync_playwright
    h = Path(src).read_text(encoding='utf-8', errors='ignore')
    h = re.sub(r'(<body[^>]*>)', r'\1' + f'<div style="font:11px sans-serif;color:#555;margin:8px 0 12px">{note}</div>', h, count=1, flags=re.I)
    tmp = Path(dst).with_suffix('.tmp.html'); tmp.write_text(h, encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_context(java_script_enabled=False).new_page()
        pg.goto(tmp.resolve().as_uri(), wait_until='load', timeout=60000); pg.pdf(path=str(dst), format='Letter', print_background=True); b.close()
    tmp.unlink()


def fetchpdf_step(out, rows, meta, cache=None, retry=False):
    """Run fetchpdf on the papers still missing (status todo-serp); keep what it finds under the standard name, and keep any XML or HTML full text in DIR/fulltext.
    With a DOI cache, papers fetchpdf already missed are not sent again, and the outcome is recorded."""
    todo = [r for r in rows if r['status'] == 'todo-serp' and r['DOI'] and (cache is None or 'fetchpdf' not in done_routes(cache, r['DOI'], retry))]
    if not todo: return
    if not shutil.which('fetchpdf'): print('fetchpdf is not installed (pip install fetchpdf); step 1b skipped', flush=True); return
    fd = out / 'fetchpdf'; fd.mkdir(exist_ok=True); (out / 'fulltext').mkdir(exist_ok=True)
    with open(fd / 'input.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['DOI']); w.writerows([[r['DOI']] for r in todo])
    t0 = time.strftime('%H:%M:%S'); print(f'step 1b: fetchpdf on {len(todo)} papers, start {t0}', flush=True)
    with open(fd / 'results.jsonl', 'w') as so, open(fd / 'log.txt', 'w') as se:
        rc = subprocess.run(['fetchpdf', '--csv', str(fd / 'input.csv'), '--doi-column', 'DOI', '--output-dir', str(fd / 'files'), '--workers', '4', '--json'], stdout=so, stderr=se).returncode
    res = {}
    for l in open(fd / 'results.jsonl'):
        try: x = json.loads(l)
        except ValueError: continue
        if x.get('success') and x.get('path'): res[norm_doi(x['doi'])] = x
    got = 0
    for r in todo:
        x = res.get(r['DOI'])
        if not x:
            if cache is not None: note_route(cache, r['DOI'], 'fetchpdf', 'no file found' if rc == 0 else f'request failed (fetchpdf exit code {rc})')
            continue
        p = paper(r); nm = make_name(p, meta.get(r['DOI'])); why = name_problem(nm)
        if why: r.update(status='dropped-name', note=why + '; dropped'); continue
        src, fmt = Path(x['path']), x.get('format'); how = f'fetchpdf: {x.get("source")}'
        try:
            if fmt == 'pdf': shutil.copy2(src, out / 'pdfs' / nm)
            elif fmt == 'xml':
                rendered = src.with_name(src.stem + '_from_xml.pdf')   # fetchpdf renders the XML itself, with a note on page 1
                if not rendered.exists(): r['note'] = (r['note'] + ' | fetchpdf found XML only, not rendered')[:300]; continue
                shutil.copy2(src, out / 'fulltext' / (nm[:-4] + '.xml')); shutil.copy2(rendered, out / 'pdfs' / nm); how += ', PDF rendered from XML, not the publisher PDF'
            elif fmt == 'html':
                shutil.copy2(src, out / 'fulltext' / (nm[:-4] + '.html'))
                html_to_pdf(src, out / 'pdfs' / nm, f'Printed from the publisher&#39;s HTML full text (fetchpdf, {x.get("source")}) on {time.strftime("%Y-%m-%d")}. This is not the publisher&#39;s PDF.')
                how += ', PDF printed from HTML, not the publisher PDF'
            else: continue
        except Exception as e:
            r['note'] = (r['note'] + f' | fetchpdf result not kept ({type(e).__name__})')[:300]; continue
        r.update(status='found', source=how, file=nm, note=''); got += 1; print(f'FOUND via {how}: {nm[:70]}', flush=True)
        if cache is not None: note_route(cache, r['DOI'], 'fetchpdf', 'found'); cache[r['DOI']].update(file=str(out / 'pdfs' / nm), source=how)
    save_state(out, rows); print(f'step 1b: fetchpdf found {got} of {len(todo)}, {t0} to {time.strftime("%H:%M:%S")}; its log: {fd / "log.txt"}', flush=True)


def ck(r):
    """The DOI cache key of a row: its DOI, or 'title:' and the title for papers without a DOI (zotero_push.py pdfs has a few, 2026-12-11)."""
    return r['DOI'] or 'title:' + norm(r['Title'])


def run(a):
    """Steps 0 to 4 (see the top of this file). Called by zotero_push.py pdfs with two more fields (2026-12-11): a.only, a set of ck() keys (other rows of
    state.csv are kept but not worked on), and a.max_search, the most papers sent to the free routes in this run (0: no limit)."""
    load_env(); out = Path(a.out).expanduser(); (out / 'pdfs').mkdir(parents=True, exist_ok=True)
    cp = Path(a.cache).expanduser(); cache = load_cache(cp)
    rows = {ck(r): r for r in load_state(out)}; t0 = time.time()
    for r in read_input(a):
        if r['DOI'] not in rows: rows[r['DOI']] = {**{k: '' for k in FIELDS}, **r, 'status': 'todo'}
    rows = list(rows.values()); meta = {}
    only = getattr(a, 'only', None); work = [r for r in rows if not only or ck(r) in only]; cap = getattr(a, 'max_search', 0) or 0; searched = 0
    for r in work:   # fill title and year, and keep the author list for the file name (cached per DOI)
        if r['status'] in ('found', 'collected', 'in-zotero'): continue
        e = cache.setdefault(ck(r), {})
        m = e.get('meta') if (e.get('meta') or {}).get('authors') else None
        if not m: m = lookup(paper(r)); e['meta'] = {k: m.get(k) for k in ('authors', 'year', 'title', 'publisher', 'src')}
        meta[ck(r)] = m
        if not r['Title']: r['Title'] = re.sub(r'\s+', ' ', m.get('title') or '').strip()
        if not r['Year'] and m.get('year'): r['Year'] = str(m['year'])
    save_cache(cp, cache)
    # step 0: a PDF found before for the same DOI (any output folder)
    for r in work:
        if r['status'] in ('found', 'collected', 'in-zotero'): continue
        e = cache.get(ck(r), {}); f = Path(e.get('file') or '')
        if e.get('file') and f.is_file():
            nm = make_name(paper(r), meta.get(ck(r)))
            if name_problem(nm): continue
            if f.resolve() != (out / 'pdfs' / nm).resolve(): shutil.copy2(f, out / 'pdfs' / nm)
            r.update(status='found', source=f'DOI cache ({e.get("source", "")}, {f.parent})', file=nm, note=''); print(f'from the DOI cache: {nm[:70]}', flush=True)
    # step 1: free sources
    for i, r in enumerate(work, 1):
        if r['status'] in ('found', 'collected', 'in-zotero'): continue
        p = paper(r)
        if not p['Title']: r['status'] = 'manual'; r['note'] = 'no title found for this DOI'; continue
        skip = done_routes(cache, ck(r), a.retry) & {n for n, _ in SOURCES}; log = {}
        if len(skip) < len(SOURCES):   # only papers with a route left to try count toward the cap
            if cap and searched >= cap: continue   # left for the next run
            searched += 1
        b, name, u, fails = try_missing(p, a.max_fail, skip, log)
        for k, v in log.items(): note_route(cache, ck(r), k, v)
        why = name_problem(make_name(p, meta.get(ck(r)))) if b else ''
        if why:
            note_route(cache, ck(r), name, f'found but dropped ({why})')   # tried again next run, when the metadata may give a name
            r.update(status='dropped-name', note=why + '; dropped'); print(f'{i}/{len(work)} DROPPED ({why}): {r["Title"][:60]}', flush=True); save_state(out, rows); save_cache(cp, cache); continue
        if b:
            nm = make_name(p, meta.get(ck(r))); (out / 'pdfs' / nm).write_bytes(b); r.update(status='found', source=name, file=nm, note='')
            cache[ck(r)].update(file=str(out / 'pdfs' / nm), source=name, url=u); print(f'{i}/{len(work)} FOUND via {name}: {nm[:70]}', flush=True)
        else:
            prev = [f'{k}: {v["result"]}' for k, v in (cache[ck(r)].get('routes') or {}).items() if k in skip]
            r['status'] = 'todo-serp'; r['note'] = ' | '.join(fails + ([f'tried before ({len(prev)} routes, see the DOI cache; --retry tries them again)'] if prev else []))[:300]
            print(f'{i}/{len(work)} not found by free sources: {r["Title"][:60]}', flush=True)
        save_state(out, rows); save_cache(cp, cache)
    # step 1b: fetchpdf
    if not a.no_fetchpdf: fetchpdf_step(out, rows, meta, cache, a.retry); save_cache(cp, cache)
    # step 2: Google Scholar through SerpAPI (paid; only with --serp)
    key = serp_key() if a.serp else ''; used = 0
    for r in work:
        if r['status'] != 'todo-serp': continue
        p = paper(r); links = []
        if key and used < a.serp_cap and 'SerpAPI' not in done_routes(cache, ck(r), a.retry):
            used += 1
            err = False
            try: urls = serp_urls(p, key)
            except Exception as e: urls = []; err = True; r['note'] += f' | SerpAPI failed ({type(e).__name__})'; note_route(cache, ck(r), 'SerpAPI', f'request failed ({type(e).__name__})')
            for u in urls[:6]:
                try: b, _ = http(u, binary=True, headers={'Accept': 'application/pdf,*/*'})
                except Exception: links.append(u); continue
                ok, w = verify(b, p)
                why = name_problem(make_name(p, meta.get(ck(r)))) if ok else ''
                if why: r.update(status='dropped-name', note=why + '; dropped'); break
                if ok:
                    nm = make_name(p, meta.get(ck(r))); (out / 'pdfs' / nm).write_bytes(b); r.update(status='found', source='Google Scholar via SerpAPI', file=nm)
                    cache[ck(r)].update(file=str(out / 'pdfs' / nm), source='Google Scholar via SerpAPI', url=u); break
                links.append(u)
            if not err: note_route(cache, ck(r), 'SerpAPI', 'found' if r['status'] == 'found' else f'no PDF among {len(urls)} links')
        if r['status'] not in ('found', 'dropped-name'):
            r['status'] = 'scholar-links' if links else 'manual'; r['scholar_links'] = ' '.join(links) or r.get('scholar_links', '')   # Scholar links of an earlier run are kept
            r['landing_url'] = r['landing_url'] or (f'https://doi.org/{r["DOI"]}' if r['DOI'] else '')
        save_state(out, rows)
    save_cache(cp, cache)
    # step 3: versions (preprint or published; latest DOI)
    for r in work:
        if not r['DOI']: continue   # the version lookups need a DOI
        e = cache.setdefault(ck(r), {})
        if 'version' not in e or a.recheck_versions or e['version'].get('version_relation', '').startswith('not checked'): e['version'] = resolve_version(r['DOI'])
        v = e['version']; r.update(latest_doi=v['latest_doi'], version_relation=v['version_relation'], archive_doi=v['archive_doi'], version_source=v['version_source'])
    save_state(out, rows); save_cache(cp, cache)
    # step 4: supplements list for each PDF
    if not a.no_manifest:
        for r in work:
            pdf = out / 'pdfs' / r['file'] if r.get('file') else None
            if not pdf or not pdf.is_file() or (r.get('manifest') and Path(r['manifest']).is_file()): continue
            try: mp = build_manifest(r, pdf, out); r['manifest'] = str(mp); cache.setdefault(ck(r), {})['manifest'] = str(mp)
            except Exception as e: r['note'] = (r['note'] + f' | manifest not built ({type(e).__name__}: {str(e)[:60]})')[:300]
        save_state(out, rows); save_cache(cp, cache)
    if a.vault: vault_copy(out)
    c = {}
    for r in rows: c[r['status']] = c.get(r['status'], 0) + 1
    print(f'done in {time.time() - t0:.0f} s; SerpAPI searches used {used}; status {c}; still-missing list: {out / "manual.csv"}; DOI cache: {cp}')


def brave_open(urls, dry):
    if dry: print('would open in a new Brave window:', *urls, sep='\n  '); return
    subprocess.run(['open', '-na', 'Brave Browser', '--args', '--new-window', *urls], check=False)


def manual(a):
    out = Path(a.dir).expanduser(); rows = [r for r in load_state(out) if r['status'] in ('manual', 'scholar-links', 'dropped-name')]
    urls = [r['landing_url'] or f'https://doi.org/{r["DOI"]}' for r in rows]
    print(len(urls), 'pages; save each PDF to ~/Downloads, then run: find_pdfs.py collect', out); brave_open(urls, a.dry_run)


def pdf_text(path):
    import fitz
    d = fitz.open(path); t = norm(' '.join(d[i].get_text() for i in range(min(2, len(d))))); n = len(d); d.close(); return t, n


def collect(a):
    out = Path(a.dir).expanduser(); rows = load_state(out); dl = Path(a.downloads).expanduser(); (out / 'pdfs').mkdir(parents=True, exist_ok=True)
    pend = [r for r in rows if r['status'] in ('manual', 'scholar-links')]; got = 0; skipped = []
    from rapidfuzz import fuzz
    import pdf_kind
    st = out / 'state.csv'
    for f in sorted(dl.glob('*.pdf'), key=lambda x: x.stat().st_mtime):
        if not getattr(a, 'any_age', False) and st.exists() and f.stat().st_mtime < st.stat().st_mtime - 3600 * 12: continue   # only files newer than about half a day before the last run
        try: deck, why = pdf_kind.is_slide_deck(f)
        except Exception: deck, why = False, []
        if deck: print('skipped, slide deck:', f.name, '(' + '; '.join(why) + ')'); skipped.append(f.name); continue   # JP 2026-12-05
        try: txt, n = pdf_text(f)
        except Exception: continue
        hit = None
        for r in pend:
            t = norm(r['Title'])
            if (r['DOI'] and norm(r['DOI']).replace(' ', '') in txt.replace(' ', '')) or (t and (t[:70] in txt or fuzz.partial_ratio(t[:100], txt[:6000]) >= 88)): hit = r; break
        if not hit: skipped.append(f.name); continue
        nm = make_name(paper(hit), lookup(paper(hit)))
        why = name_problem(nm)
        if why: hit.update(status='dropped-name', note=why + '; dropped'); pend.remove(hit); skipped.append(f.name + f' ({why}, left in Downloads)'); continue
        if getattr(a, 'ask', False) and input(f'{f.name}\n  looks like: {hit["Title"][:100]}. Move as "{nm}"? [y/n] ').strip().lower() != 'y': skipped.append(f.name); continue   # nothing moved without a yes (kept from fetch_pdfs.py adopt)
        shutil.move(str(f), out / 'pdfs' / nm)
        hit.update(status='collected', source='downloaded by hand', file=nm); pend.remove(hit); got += 1; print('collected:', nm[:90])
    save_state(out, rows); print(f'{got} collected; {len(pend)} still missing; {len(skipped)} PDFs in Downloads matched no missing paper or were not moved (left alone)')
    for s in skipped[:5]: print('  unmatched:', s[:90])
    if got: print(f'NEXT: run "find_pdfs.py run --out {out}" (no input) to record versions and build the supplements list of the collected PDFs.')


def jp_yes():
    """DOIs and titles JP marked yes in any "JP: relevant?" column of the screening sheet (live read)."""
    import zotero_push as Z, sheets_push as SP
    SP.load_env(); recs = Z.jp_includes(SP.Sheet(SP.session()))
    return {r['doi'] for r in recs if r['doi']}, {Z.norm(r['title']) for r in recs if r['title']}, Z.norm


def vault_copy(out):
    # Only papers JP labelled yes go into the Obsidian vault; unlabelled and "no" papers stay out (JP 2026-12-11)
    VAULT.mkdir(parents=True, exist_ok=True); n = 0; skipped = []
    yd, yt, nrm = jp_yes()
    for r in load_state(out):
        if r['file'] and not (norm_doi(r['DOI']) in yd or nrm(r['Title']) in yt):
            skipped.append(r['file']); continue
        if r['file'] and not (VAULT / r['file']).exists(): shutil.copy2(out / 'pdfs' / r['file'], VAULT / r['file']); n += 1
        for ext in ('.xml', '.html'):   # the full text fetchpdf found beside the PDF made from it (JP 2026-12-10)
            ft = out / 'fulltext' / (r['file'][:-4] + ext)
            if r['file'] and ft.exists() and not (VAULT / ft.name).exists(): shutil.copy2(ft, VAULT / ft.name)
    print(n, 'PDFs copied to the vault pdfs folder;', len(skipped), 'left out because JP has not labelled them yes, e.g.', skipped[:3])
    print('NEXT (new files): python3 pipeline/scripts/tidy_new_papers.py turns Word files into PDFs and gives every PDF the standard name (find_supp_mat.py scan runs it too). NEXT (supplementary materials): ask JP the questions that `python3 pipeline/scripts/find_supp_mat.py start` prints (which reports, automatic download, Brave sites, large repositories); then run that command with --go.')


def drive_plan(a):
    out = Path(a.dir).expanduser(); parent = FOLDERS.get(a.folder, a.folder); plan = []
    for r in load_state(out):
        if not r['file']: continue
        p = out / 'pdfs' / r['file']
        if p.stat().st_size > MAX_MB * 1e6:
            subprocess.run([sys.executable, str(HERE / 'shrink_pdf.py'), str(p), '--out', str(out / 'for-drive')], capture_output=True)
            q = out / 'for-drive' / p.name
            if q.exists(): p = q
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        plan.append({'name': r['file'], 'parentId': parent, 'mimeType': 'application/pdf', 'ref': f'sha256:{h}:{p}', 'mb': round(p.stat().st_size / 1e6, 2), 'too_large': p.stat().st_size > 7e6})
    (out / 'upload_plan.json').write_text(json.dumps(plan, indent=1)); print(len(plan), 'files in', out / 'upload_plan.json', '; over 7 MB:', sum(x['too_large'] for x in plan))


def status(a):
    c = {}
    for r in load_state(Path(a.dir).expanduser()): c[r['status']] = c.get(r['status'], 0) + 1
    print(c)


# ---------- the screening-tab commands of the old fetch_pdfs_more.py (2026-12-03), unchanged ----------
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


def write_status(rows, cache):
    for tab in TABS:
        out = []
        for r in rows:
            if r['tab'] != tab: continue
            m = cache.get(key(r), {})
            au = '; '.join(fmt_author(a) for a in m.get('authors', [])) if m.get('authors') else r['ListAuthors']
            out.append({'DOI': r['DOI'], 'Title': r['Title'], 'Authors': au, 'Year': r['Year'], 'status': 'downloaded' if r['file'] else 'not open access (get by hand)', 'source': r.get('source', ''), 'file': r['file']})
        with open(PDFS / tab / 'pdf_status.csv', 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=FIELDS_TAB); w.writeheader(); w.writerows(out)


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


def cmd_serp(tabs, cap):
    load_env(); skey = serp_key(); cache = json.load(open(CACHE)); rows = load_rows()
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


def screening_main(a):
    """The argument handling of the old fetch_pdfs_more.py: names | rename | missing [--max-fail N] [--tabs a,b] | serp [--tabs a,b] [--cap N]."""
    if a[:1] == ['names']: cmd_names()
    elif a[:1] == ['rename']:
        # One-time job of 2026-12-03. It rebuilds pdf_status.csv from the old backup_pdf_status folder, so a rerun now would mark
        # 222 downloaded rows as 'not open access' (found in the 2026-12-11 test). Refuse unless --force (JP, 2026-12-11).
        if '--force' not in a: sys.exit('screening rename is a finished one-time job; rerunning it would overwrite pdf_status.csv from an old backup. Add --force only if that is intended.')
        cmd_rename()
    elif a[:1] == ['missing']: cmd_missing(int(a[a.index('--max-fail') + 1]) if '--max-fail' in a else 2, a[a.index('--tabs') + 1].split(',') if '--tabs' in a else None)
    elif a[:1] == ['serp']: cmd_serp(a[a.index('--tabs') + 1].split(',') if '--tabs' in a else ['elicit', 'arxiv'], int(a[a.index('--cap') + 1]) if '--cap' in a else 60)
    else: print(__doc__)


def fetch_pdfs_main(a):
    """The argument handling of the old fetch_pdfs.py: get LIST [--out DIR] | adopt FOLDER [--out DIR] | status [--out DIR]."""
    if not a or a[0] not in ('get', 'adopt', 'status'): print(__doc__); return
    out = a[a.index('--out') + 1] if '--out' in a else str(DEF_OUT_STAGING)
    if a[0] == 'get': main(['run', a[1], '--out', out])
    elif a[0] == 'adopt': main(['collect', out, '--downloads', a[1], '--ask', '--any-age'])
    else: main(['status', out])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('run'); s.add_argument('input', nargs='?'); s.add_argument('--doi', action='append'); s.add_argument('--out', required=True); s.add_argument('--folder')
    s.add_argument('--cache', default=str(DOI_CACHE)); s.add_argument('--retry', action='store_true'); s.add_argument('--recheck-versions', action='store_true'); s.add_argument('--no-manifest', action='store_true')
    s.add_argument('--serp-cap', type=int, default=40); s.add_argument('--max-fail', type=int, default=2); s.add_argument('--serp', action='store_true', help='use the paid SerpAPI route (off by default since 2026-12-11)')
    s.add_argument('--no-serp', action='store_true', help='kept for old command lines; SerpAPI is off unless --serp'); s.add_argument('--no-fetchpdf', action='store_true'); s.add_argument('--vault', action='store_true'); s.set_defaults(f=run)
    s = sub.add_parser('manual'); s.add_argument('dir'); s.add_argument('--dry-run', action='store_true'); s.set_defaults(f=manual)
    s = sub.add_parser('collect'); s.add_argument('dir'); s.add_argument('--downloads', default='~/Downloads'); s.add_argument('--ask', action='store_true'); s.add_argument('--any-age', action='store_true'); s.set_defaults(f=collect)
    s = sub.add_parser('drive-plan'); s.add_argument('dir'); s.add_argument('--folder', required=True); s.set_defaults(f=drive_plan)
    s = sub.add_parser('status'); s.add_argument('dir'); s.set_defaults(f=status)
    s = sub.add_parser('screening'); s.add_argument('rest', nargs=argparse.REMAINDER); s.set_defaults(f=lambda a: screening_main(a.rest))
    a = ap.parse_args(argv)
    if a.cmd == 'run' and a.serp and a.no_serp: ap.error('--serp and --no-serp together')
    a.f(a)


if __name__ == '__main__': main()
