#!/usr/bin/env python3
"""Finds or makes the vault citekey of a paper without asking a person (JP, 2026-11-28). One resolver for write_src.py and qs_export.py (through signal_registry.resolve_citekey).

  python3 citekey_resolver.py RUN_ID [PAPER_FOLDER ...]     print how each paper of a run resolves (no model calls; public web lookups only)

Order, stopping at the first success (each result says how it was found, in 'how'):
  1. vault-doi         the DOI of the paper equals the `doi:` of an existing source page (sysrev/dgraph/source is not searched; the live source pages are vault/source/@<citekey>.md)
  2. vault-pattern     an existing key has the shape <first author surname><first title words><year>[a-z] (title words as in `make_citekey`)
  3. arxiv             the paper has an arXiv id (in its DOI 10.48550/arXiv.<id> or its URL): the arXiv API gives the exact title, authors and first-version year; DataCite (same DOI) is the second source; an arXiv id also gives the year offline
  3b. openalex          OpenAlex finds the paper (by DOI, else by title; accepted only if the title is at least 92% similar, the first author's surname is among the authors, and the year is within 1); the DOI and
                       the canonical title, authors and year found are used to try steps 1 and 2 again
  4. crossref          the same with Crossref, when OpenAlex has nothing acceptable; last, an arXiv title search for a preprint no registry has yet
  5. generated         the paper is new to the vault: a key is made from the best metadata with the vault's convention (`make_citekey`), with a letter added if the key is taken
  6. unresolved        no first author, title or year even after the lookups: only now is a person asked (write_src.py stops and says what is missing)
Only public bibliographic data (DOI, title, authors, year) is sent to OpenAlex and Crossref. Answers are cached in pipeline/provenance/citekey-cache.json.

The vault convention, checked against the vault's source pages through OpenAlex (see the Log of 2026-11-28 for the match count): surname of the first author (lowercase, ASCII, a hyphen kept) + the first three title words that are not stop
words (the whole title, a colon does not end it), each with a capital first letter and with hyphens, dashes and other marks removed ('AI-Driven' gives AIDriven, "AI's" gives AIs), + the four-digit year (+ a, b ... when two papers would share a key). The year printed on the paper wins over the registry year."""
import difflib, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import signal_registry as SR

VAULT = SR.VAULT
CACHE = VAULT / 'pipeline' / 'provenance' / 'citekey-cache.json'
STOP = set('a an the of in on for and or to with as by at from into onto is are was were be been do does did this that these those via its their'.split())
UA = {'User-Agent': 'lives-pipeline/1.0 (citekey lookup; public bibliographic data only)'}


def _fold(s):
    return unicodedata.normalize('NFKD', re.sub('[\u2010\u2011]', '-', re.sub(r'<[^>]+>', '', s or '')))   # Crossref titles can carry markup such as <scp>.encode('ascii', 'ignore').decode()


def norm_title(t):
    return re.sub(r'[^a-z0-9]+', ' ', _fold(t).lower()).strip()


def norm_doi(d):
    d = (d or '').strip().lower()
    d = re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:)', '', d)
    return d if re.match(r'10\.\d{4,9}/\S+$', d) else ''   # 'Not reported' and other non-DOIs count as no DOI


def surname(authors):
    """Family name of the first author from 'Nicolas Bougie, Narimasa Watanabe', 'Bougie, N.; Watanabe, N.' or a list."""
    if isinstance(authors, list): first = authors[0] if authors else ''
    else: first = re.split(r';|,\s*(?=[A-Z][a-z]+ [A-Z])|\band\b|,', authors or '')[0] if authors else ''
    first = first.strip()
    if ',' in (authors or '')[:len(first) + 2] and not isinstance(authors, list) and ';' in authors: first = authors.split(';')[0].split(',')[0]
    parts = [p for p in re.split(r'\s+', first) if p]
    return re.sub(r'[^a-z\-]', '', _fold(parts[-1] if parts else '').lower())


def make_citekey(authors, title, year, taken=()):
    sur = surname(authors); words = []
    for w in _fold(title or '').split():
        w2 = re.sub(r'^[^\w]+|[^\w]+$', '', w)
        if not w2 or w2.lower() in STOP: continue
        words.append(''.join(p[:1].upper() + p[1:] for p in re.split(r'[-\u2010-\u2015]', _fold(w2))))
        if len(words) == 3: break
    key = f"{sur}{''.join(re.sub(r'[^A-Za-z0-9]', '', w) for w in words)}{re.search(r'(\d{4})', str(year)).group(1) if re.search(r'(\d{4})', str(year)) else ''}"
    if not sur or not words or not re.search(r'\d{4}', str(year)): return None
    k = key; n = 0
    while k in taken: k = key + 'abcdefghijklmnopqrstuvwxyz'[n]; n += 1
    return k


def vault_index():
    """({doi: citekey}, {citekey: path}) of the live source pages."""
    dois, keys = {}, {}
    for d in SR.SRC_DIRS:
        for p in d.glob('*.md'):
            ck = p.stem.lstrip('@'); keys[ck] = p; m = re.search(r'^doi:\s*"?([^\s"]+)', p.read_text(encoding='utf-8')[:8000], re.M)
            if m and norm_doi(m.group(1)): dois[norm_doi(m.group(1))] = ck   # a page with doi "Not reported" must not match every paper without a DOI (found 2026-12-05 with the Zhang page)
    return dois, keys


def by_pattern(keys, authors, title, year):
    sur = surname(authors); words = ''.join(re.sub(r'[^a-z0-9]', '', _fold(w).lower()) for w in (title or '').split() if re.sub(r'^[^\w]+|[^\w]+$', '', w).lower() not in STOP); y = re.search(r'(\d{4})', str(year)); y = y.group(1) if y else ''
    for ck in sorted(keys):
        m = re.match(rf'{re.escape(sur)}(.+?)(\d{{4}})[a-z]?$', ck.lower()) if sur else None
        if m and (not y or m.group(2) == y) and len(m.group(1)) >= 6 and words.startswith(m.group(1)): return ck
    for ck in sorted(keys):   # a preprint and its journal version can differ by a year (the vault key uses the year of the version it cites)
        m = re.match(rf'{re.escape(sur)}(.+?)(\d{{4}})[a-z]?$', ck.lower()) if sur else None
        if m and y and abs(int(m.group(2)) - int(y)) == 1 and len(m.group(1)) >= 10 and words.startswith(m.group(1)): return ck
    return None


def _cache():
    return json.loads(CACHE.read_text(encoding='utf-8')) if CACHE.exists() else {}


def _get(url):
    if 'api.openalex.org' in url and 'api_key=' not in url:   # the OpenAlex key lives in OPENALEX_API_KEY (~/.config/lives-ai-raters/.env) and is never printed or logged
        import call_logger as cl; cl.load_env(); k = os.environ.get('OPENALEX_API_KEY')
        if k: url += ('&' if '?' in url else '?') + 'api_key=' + k
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception: time.sleep(2 * (i + 1))
    return None


def _acceptable(title, authors, year, ctitle, cauthors, cyear):
    if difflib.SequenceMatcher(None, norm_title(title), norm_title(ctitle)).ratio() < 0.92: return False
    ym = re.search(r'\d{4}', str(year)) if year else None   # a year such as 'n.d.' or 'Not reported' has no digits: skip the year check (JP, 2026-12-06: it crashed the run of 5 H2 papers)
    try:
        if ym and cyear and abs(int(ym.group(0)) - int(cyear)) > 1: return False
    except (TypeError, ValueError): pass
    s = surname(authors)
    return (not s) or (not cauthors) or any(surname(a) == s for a in cauthors)   # Crossref records without an author list are accepted on title and year


_AX_LAST = [0.0]


def arxiv_id(doi='', url=''):
    """The arXiv id in a DOI (10.48550/arXiv.2310.01783) or a URL (arxiv.org/abs/..., arxiv.org/pdf/...), else None."""
    for x in (doi, url):
        m = re.search(r'(?:arxiv[./:]\s*|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Za-z]{2})?/\d{7})(?:v\d+)?', x or '', re.I)
        if m: return m.group(1)
    return None


def arxiv_year(aid):
    """The year in a new-style arXiv id (2310.01783 is October 2023): works offline, for a paper no registry knows yet."""
    m = re.match(r'(\d{2})\d{2}\.', aid or ''); return 2000 + int(m.group(1)) if m else None


def _arxiv(query):
    """Entries of the arXiv API (Atom): list of {'doi','title','authors','year'}. arXiv asks for one request every 3 seconds."""
    import xml.etree.ElementTree as ET
    wait = 3.1 - (time.time() - _AX_LAST[0])
    if wait > 0: time.sleep(wait)
    xml = None
    for i in range(4):   # arXiv answers 429 when requests come too fast: wait longer each time
        try: xml = urllib.request.urlopen(urllib.request.Request('https://export.arxiv.org/api/query?' + query, headers=UA), timeout=40).read(); _AX_LAST[0] = time.time(); break
        except Exception: _AX_LAST[0] = time.time(); time.sleep(8 * (i + 1))
    if xml is None: return None
    ns = {'a': 'http://www.w3.org/2005/Atom'}; out = []
    for e in ET.fromstring(xml).findall('a:entry', ns):
        idu = (e.findtext('a:id', '', ns) or ''); m = re.search(r'abs/(.+?)(?:v\d+)?$', idu)
        if not m or 'api/errors' in idu: continue
        out.append({'doi': '10.48550/arxiv.' + m.group(1).lower(), 'title': ' '.join((e.findtext('a:title', '', ns) or '').split()), 'authors': [(a.findtext('a:name', '', ns) or '').strip() for a in e.findall('a:author', ns)], 'year': int((e.findtext('a:published', '', ns) or '0000')[:4]) or None})
    return out


def arxiv_by_id(aid):
    r = _arxiv('id_list=' + urllib.parse.quote(aid)); return r[0] if r else (None if r is None else False)


def arxiv_by_title(title):
    return _arxiv('max_results=5&search_query=' + urllib.parse.quote('ti:"' + re.sub(r'[^\w\s\-]', ' ', _fold(title))[:200] + '"'))


def datacite(doi):
    """DataCite record of a 10.48550 (arXiv) DOI: {'doi','title','authors','year'} or None."""
    r = _get('https://api.datacite.org/dois/' + urllib.parse.quote(norm_doi(doi), safe='/'))
    a = ((r or {}).get('data') or {}).get('attributes')
    if not a: return None
    au = []
    for c in a.get('creators', []):
        n = c.get('name') or ''; au.append((f"{c.get('givenName', '')} {c.get('familyName', '')}".strip()) if c.get('familyName') else (re.sub(r'^(.*?),\s*(.*)$', r'\2 \1', n)))
    return {'doi': norm_doi(a.get('doi')), 'title': ((a.get('titles') or [{}])[0].get('title') or ''), 'authors': au, 'year': a.get('publicationYear')}


def lookup(doi, title, authors, year, url=''):
    """{'source', 'doi', 'title', 'authors', 'year'} from DataCite by arXiv id (exact), else the arXiv API by id, else OpenAlex, else Crossref, else DataCite, else an arXiv title search; None if nothing acceptable. Cached."""
    key = norm_doi(doi) or norm_title(title); c = _cache()
    if key in c: return c[key]
    res = None; sel = 'id,doi,title,publication_year,authorships'; errs = []; aid = arxiv_id(doi, url)
    if aid:   # JP, 2026-11-30: DataCite first for anything with an arXiv id (25 of 25 accepted, no errors, 0.4 s); the arXiv API (3.1 s throttle) only when DataCite has no record
        x = datacite('10.48550/arxiv.' + aid.lower())
        if x: res = {'source': 'datacite', **x}
        else:
            x = arxiv_by_id(aid)
            if x: res = {'source': 'arxiv', **x}
            elif x is None: errs.append(1)
    if norm_doi(doi):
        r = _get(f'https://api.openalex.org/works?per-page=1&select={sel}&filter=doi:' + urllib.parse.quote(norm_doi(doi), safe='/'))
        if r is None: errs.append(1)
        w = (r or {}).get('results', [None])[0] if r and r.get('results') else None
        if w: res = {'source': 'openalex', 'doi': norm_doi(w.get('doi')), 'title': w.get('title'), 'authors': [a['author']['display_name'] for a in w['authorships']], 'year': w.get('publication_year')}
    if not res and norm_doi(doi) and norm_doi(doi).startswith('10.48550/'):
        x = datacite(doi)
        if x: res = {'source': 'datacite', **x}
    if not res and title:
        r = _get(f'https://api.openalex.org/works?per-page=5&select={sel}&search=' + urllib.parse.quote(title))
        if r is None: errs.append(1)
        for w in (r or {}).get('results', []):
            au = [a['author']['display_name'] for a in w['authorships']]
            if _acceptable(title, authors, year, w.get('title') or '', au, w.get('publication_year')): res = {'source': 'openalex', 'doi': norm_doi(w.get('doi')), 'title': w.get('title'), 'authors': au, 'year': w.get('publication_year')}; break
    if not res and title:
        r = _get('https://api.crossref.org/works?rows=5&select=DOI,title,author,issued&query.bibliographic=' + urllib.parse.quote(title))
        if r is None: errs.append(1)
        for w in ((r or {}).get('message') or {}).get('items', []):
            au = [f"{a.get('given', '')} {a.get('family', '')}".strip() for a in w.get('author', [])]; ct = (w.get('title') or [''])[0]; cy = ((w.get('issued') or {}).get('date-parts') or [[None]])[0][0]
            if _acceptable(title, authors, year, ct, au, cy): res = {'source': 'crossref', 'doi': norm_doi(w.get('DOI')), 'title': ct, 'authors': au, 'year': cy}; break
    if not res and title:   # a preprint no other registry has yet
        r = arxiv_by_title(title)
        if r is None: errs.append(1)
        for x in (r or []):
            if _acceptable(title, authors, year, x['title'], x['authors'], x['year']): res = {'source': 'arxiv', **x}; break
    if res or not errs:   # a failed request (network, rate limit) is never cached as 'not found'
        c[key] = res; CACHE.parent.mkdir(parents=True, exist_ok=True); CACHE.write_text(json.dumps(c, indent=1, ensure_ascii=False), encoding='utf-8')
    return res


def resolve(paper, folder=''):
    """paper: the picost 'paper' dict (title, authors, year, doi, optional url). Returns {'citekey', 'how', 'doi', 'evidence', 'meta'}; citekey None only when 'how' is 'unresolved'. meta = {'doi', 'arxiv_id', 'first_author', 'title', 'year'} for the provenance checks (best values found: the DOI may be an arXiv DOI made from the arXiv id)."""
    r = _resolve(paper, folder); url = paper.get('url') or ''; found = None
    if r['how'] not in ('vault-doi', 'vault-pattern') and (paper.get('title') or paper.get('doi')): found = lookup(paper.get('doi'), paper.get('title'), paper.get('authors'), paper.get('year'), url)   # cached by the call inside _resolve
    doi = r.get('doi') or (found or {}).get('doi') or ''
    if not doi and r['how'].startswith('vault'): doi = next((d for d, k in vault_index()[0].items() if k == r['citekey']), '')   # the DOI of the vault source page
    aid = arxiv_id(doi, url) or arxiv_id(paper.get('doi'), url)
    if aid and not doi: doi = '10.48550/arxiv.' + aid.lower()
    r['meta'] = {'doi': doi, 'arxiv_id': aid, 'first_author': surname((found or {}).get('authors') or paper.get('authors')), 'title': (found or {}).get('title') or paper.get('title'), 'year': paper.get('year') or (found or {}).get('year') or arxiv_year(aid)}
    return r


def _resolve(paper, folder=''):
    doi, title, authors, year = paper.get('doi'), paper.get('title'), paper.get('authors'), paper.get('year')
    dois, keys = vault_index()
    if norm_doi(doi) in dois: return {'citekey': dois[norm_doi(doi)], 'how': 'vault-doi', 'doi': norm_doi(doi), 'evidence': 'DOI equals the doi of the source page'}
    ck = by_pattern(keys, authors, title, year)
    if ck: return {'citekey': ck, 'how': 'vault-pattern', 'doi': norm_doi(doi), 'evidence': 'first author, title words and year match an existing key'}
    found = lookup(doi, title, authors, year, paper.get('url') or '') if (title or doi) else None
    if found:
        if found['doi'] in dois: return {'citekey': dois[found['doi']], 'how': found['source'], 'doi': found['doi'], 'evidence': f"{found['source']} gave DOI {found['doi']}, which equals the doi of a source page"}
        ck = by_pattern(keys, found['authors'], found['title'], found['year'])
        if ck: return {'citekey': ck, 'how': found['source'], 'doi': found['doi'], 'evidence': f"{found['source']} metadata (title, authors, year) match an existing key"}
    if not re.search(r'\d{4}', str(year or '')) and arxiv_id(doi, paper.get('url') or ''): year = arxiv_year(arxiv_id(doi, paper.get('url') or '')) or year   # an arXiv id carries the year
    a2, t2, y2 = (found['authors'], found['title'], year if re.search(r'\d{4}', str(year or '')) else found['year']) if found else (authors, title, year)   # the year printed on the paper wins over the registry year
    ck = make_citekey(a2, t2, y2, taken=set(keys)) or make_citekey(authors, title, year, taken=set(keys))
    if ck: return {'citekey': ck, 'how': 'generated', 'doi': (found or {}).get('doi') or norm_doi(doi), 'evidence': 'new to the vault; made from ' + (found['source'] + ' metadata' if found else 'the extraction metadata')}
    return {'citekey': None, 'how': 'unresolved', 'doi': norm_doi(doi), 'evidence': f'missing: {"first author " if not surname(a2) else ""}{"title " if not t2 else ""}{"year" if not re.search(r"\d{4}", str(y2)) else ""}'.strip()}


if __name__ == '__main__':
    import call_logger as cl
    run = sys.argv[1]; man = json.loads((cl.RUNS / run / 'manifest.json').read_text(encoding='utf-8')); folders = sys.argv[2:] or list(man['papers'])
    for f in folders:
        p = json.loads((cl.RUNS / run / f / 'picost.json').read_text(encoding='utf-8'))['paper']; r = resolve(p, f); print(f"{f}: {r['citekey']} ({r['how']}; {r['evidence']})")
