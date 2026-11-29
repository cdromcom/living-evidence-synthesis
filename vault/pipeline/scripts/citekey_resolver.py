#!/usr/bin/env python3
"""Finds or makes the vault citekey of a paper without asking a person (JP, 2026-11-28). One resolver for write_src.py and qs_export.py (through signal_registry.resolve_citekey).

  python3 citekey_resolver.py RUN_ID [PAPER_FOLDER ...]     print how each paper of a run resolves (no model calls; public web lookups only)

Order, stopping at the first success (each result says how it was found, in 'how'):
  1. vault-doi         the DOI of the paper equals the `doi:` of an existing source page (sysrev/dgraph/source is not searched; the live source pages are vault/source/@<citekey>.md)
  2. vault-pattern     an existing key has the shape <first author surname><first title words><year>[a-z] (title words as in `make_citekey`)
  3. openalex          OpenAlex finds the paper (by DOI, else by title; accepted only if the title is at least 92% similar, the first author's surname is among the authors, and the year is within 1); the DOI and
                       the canonical title, authors and year found are used to try steps 1 and 2 again
  4. crossref          the same with Crossref, when OpenAlex has nothing acceptable
  5. generated         the paper is new to the vault: a key is made from the best metadata with the vault's convention (`make_citekey`), with a letter added if the key is taken
  6. unresolved        no first author, title or year even after the lookups: only now is a person asked (write_src.py stops and says what is missing)
Only public bibliographic data (DOI, title, authors, year) is sent to OpenAlex and Crossref. Answers are cached in pipeline/provenance/citekey-cache.json.

The vault convention, checked against the vault's source pages through OpenAlex (see the Log of 2026-11-28 for the match count): surname of the first author (lowercase, ASCII, a hyphen kept) + the first three title words that are not stop
words (the whole title, a colon does not end it), each with a capital first letter and with hyphens, dashes and other marks removed ('AI-Driven' gives AIDriven, "AI's" gives AIs), + the four-digit year (+ a, b ... when two papers would share a key). The year printed on the paper wins over the registry year."""
import difflib, json, re, sys, time, unicodedata, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import signal_registry as SR

VAULT = SR.VAULT
CACHE = VAULT / 'pipeline' / 'provenance' / 'citekey-cache.json'
STOP = set('a an the of in on for and or to with as by at from into onto is are was were be been do does did this that these those via its their'.split())
UA = {'User-Agent': 'lives-pipeline/1.0 (citekey lookup; public bibliographic data only)'}


def _fold(s):
    return unicodedata.normalize('NFKD', re.sub('[\u2010\u2011]', '-', s or '')).encode('ascii', 'ignore').decode()


def norm_title(t):
    return re.sub(r'[^a-z0-9]+', ' ', _fold(t).lower()).strip()


def norm_doi(d):
    d = (d or '').strip().lower()
    return re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:)', '', d)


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
    for w in (title or '').split():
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
        for p in d.glob('@*.md'):
            ck = p.stem[1:]; keys[ck] = p; m = re.search(r'^doi:\s*"?([^\s"]+)', p.read_text(encoding='utf-8')[:8000], re.M)
            if m: dois[norm_doi(m.group(1))] = ck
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
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except Exception: time.sleep(2 * (i + 1))
    return None


def _acceptable(title, authors, year, ctitle, cauthors, cyear):
    if difflib.SequenceMatcher(None, norm_title(title), norm_title(ctitle)).ratio() < 0.92: return False
    if year and cyear and abs(int(re.search(r'\d{4}', str(year)).group(0)) - int(cyear)) > 1: return False
    s = surname(authors)
    return (not s) or any(surname(a) == s for a in cauthors)


def lookup(doi, title, authors, year):
    """{'source', 'doi', 'title', 'authors', 'year'} from OpenAlex, else Crossref, else None; cached."""
    key = norm_doi(doi) or norm_title(title); c = _cache()
    if key in c: return c[key]
    res = None; sel = 'id,doi,title,publication_year,authorships'; errs = []
    if norm_doi(doi):
        r = _get(f'https://api.openalex.org/works?per-page=1&select={sel}&filter=doi:' + urllib.parse.quote(norm_doi(doi), safe='/'))
        if r is None: errs.append(1)
        w = (r or {}).get('results', [None])[0] if r and r.get('results') else None
        if w: res = {'source': 'openalex', 'doi': norm_doi(w.get('doi')), 'title': w.get('title'), 'authors': [a['author']['display_name'] for a in w['authorships']], 'year': w.get('publication_year')}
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
    if res or not errs:   # a failed request (network, rate limit) is never cached as 'not found'
        c[key] = res; CACHE.parent.mkdir(parents=True, exist_ok=True); CACHE.write_text(json.dumps(c, indent=1, ensure_ascii=False), encoding='utf-8')
    return res


def resolve(paper, folder=''):
    """paper: the picost 'paper' dict (title, authors, year, doi). Returns {'citekey', 'how', 'doi', 'evidence'}; citekey None only when 'how' is 'unresolved'."""
    doi, title, authors, year = paper.get('doi'), paper.get('title'), paper.get('authors'), paper.get('year')
    dois, keys = vault_index()
    if norm_doi(doi) in dois: return {'citekey': dois[norm_doi(doi)], 'how': 'vault-doi', 'doi': norm_doi(doi), 'evidence': 'DOI equals the doi of the source page'}
    ck = by_pattern(keys, authors, title, year)
    if ck: return {'citekey': ck, 'how': 'vault-pattern', 'doi': norm_doi(doi), 'evidence': 'first author, title words and year match an existing key'}
    found = lookup(doi, title, authors, year) if (title or doi) else None
    if found:
        if found['doi'] in dois: return {'citekey': dois[found['doi']], 'how': found['source'], 'doi': found['doi'], 'evidence': f"{found['source']} gave DOI {found['doi']}, which equals the doi of a source page"}
        ck = by_pattern(keys, found['authors'], found['title'], found['year'])
        if ck: return {'citekey': ck, 'how': found['source'], 'doi': found['doi'], 'evidence': f"{found['source']} metadata (title, authors, year) match an existing key"}
    a2, t2, y2 = (found['authors'], found['title'], year if re.search(r'\d{4}', str(year or '')) else found['year']) if found else (authors, title, year)   # the year printed on the paper wins over the registry year
    ck = make_citekey(a2, t2, y2, taken=set(keys)) or make_citekey(authors, title, year, taken=set(keys))
    if ck: return {'citekey': ck, 'how': 'generated', 'doi': (found or {}).get('doi') or norm_doi(doi), 'evidence': 'new to the vault; made from ' + (found['source'] + ' metadata' if found else 'the extraction metadata')}
    return {'citekey': None, 'how': 'unresolved', 'doi': norm_doi(doi), 'evidence': f'missing: {"first author " if not surname(a2) else ""}{"title " if not t2 else ""}{"year" if not re.search(r"\d{4}", str(y2)) else ""}'.strip()}


if __name__ == '__main__':
    import call_logger as cl
    run = sys.argv[1]; man = json.loads((cl.RUNS / run / 'manifest.json').read_text(encoding='utf-8')); folders = sys.argv[2:] or list(man['papers'])
    for f in folders:
        p = json.loads((cl.RUNS / run / f / 'picost.json').read_text(encoding='utf-8'))['paper']; r = resolve(p, f); print(f"{f}: {r['citekey']} ({r['how']}; {r['evidence']})")
