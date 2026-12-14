#!/usr/bin/env python3
"""Per-paper license check for public screenshots, figures and tables (JP, 2026-12-09).

  python3 paper_license.py run [--force]     look up the license of every vault source page that has a DOI (OpenAlex; only the DOI is sent) and write pipeline/provenance/paper-licenses.json
  python3 paper_license.py show              print the stored table
  from paper_license import public_screenshots_ok   public_screenshots_ok(citekey) -> 'yes' | 'conditional' | 'no' | 'unknown'

The decision answers one question: may a screenshot of a figure or table of this paper be shown on the open web app?
  yes          the license of the version of record (or of the best open copy, when that is the published version) is CC0, public domain or CC BY: attribution is enough
  conditional  CC BY-SA (share-alike), CC BY-NC and CC BY-NC-SA (noncommercial use only, the app must stay noncommercial), CC BY-ND and CC BY-NC-ND (no cropping or editing of the figure), or an open license that
               OpenAlex records only for a repository copy (accepted or submitted manuscript) while the vault PDF may be the publisher version
  no           no open license is recorded, or the license is publisher-specific, implied or other (arXiv's default license also lands here): show the short quote, retyped values and a link instead
  unknown      the lookup failed or the paper has no DOI; run again
This is a screening aid, not legal advice. A paper's license can differ for its figures (third-party material), so a 'yes' still needs attribution and a takedown contact."""
import datetime, glob, html as H, json, re, sys, urllib.parse, urllib.request
from html.parser import HTMLParser
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import citekey_resolver as CR, signal_registry as SR

VAULT = SR.VAULT
SRC_DIR = VAULT / 'sysrev' / 'dgraph' / 'source'
OUT = VAULT / 'pipeline' / 'provenance' / 'paper-licenses.json'
MANUAL = VAULT / 'pipeline' / 'provenance' / 'paper-license-pages-read-in-browser.json'   # {citekey: {page, quote, cc_link?, retrieved}} copied from publisher pages that block scripts
OPEN = {'cc0': 'yes', 'public-domain': 'yes', 'pd': 'yes', 'cc-by': 'yes', 'cc-by-sa': 'conditional', 'cc-by-nc': 'conditional', 'cc-by-nc-sa': 'conditional', 'cc-by-nd': 'conditional', 'cc-by-nc-nd': 'conditional'}
WHY = {'cc-by-sa': 'share-alike: anything built from the figure must carry the same license', 'cc-by-nc': 'noncommercial use only', 'cc-by-nc-sa': 'noncommercial use only, share-alike', 'cc-by-nd': 'no cropping or editing of the figure', 'cc-by-nc-nd': 'noncommercial use only, no cropping or editing'}
SEL = 'id,doi,title,publication_year,authorships,primary_location,best_oa_location,locations'


def sources():
    out = []
    for f in sorted(SRC_DIR.glob('@*.md')) + sorted(SRC_DIR.glob('*.md')):
        head = f.read_text(encoding='utf-8').split('\n---', 2)[0]
        field = lambda n: (re.search(rf'^{n}:\s*"?([^"\n]*)"?\s*$', head, re.M) or [None, ''])[1].strip()
        key = (field('citekey') or f.stem.lstrip('@')).strip('"'); m = re.search(r'10\.\d{4,9}/\S+', field('doi'))
        au = re.search(r'^authors:\s*\n((?:\s+- .*\n)+)', head + '\n', re.M); au = [a.strip().strip('-').strip().strip('"') for a in au.group(1).splitlines()] if au else []
        if key not in {o[0] for o in out}: out.append((key, CR.norm_doi(m.group(0)) if m else '', field('license'), field('title'), au, field('apaYear')))
    return out


def arxiv_license(work, doi):
    """The license printed on the arXiv abstract page of the paper (public page; only the arXiv id is requested), or '' when the paper has no arXiv id or the page shows none."""
    ids = [m.group(1) for l in (work.get('locations') or []) for m in [re.search(r'arxiv\.org/abs/([^\s?#]+)', l.get('landing_page_url') or '')] if m]
    m = re.search(r'10\.48550/arxiv\.(.+)', doi or '', re.I)
    aid = ids[0] if ids else (m.group(1) if m else '')
    if not aid: return ''
    try: html = urllib.request.urlopen(urllib.request.Request('https://arxiv.org/abs/' + aid, headers=CR.UA), timeout=30).read().decode('utf-8', 'ignore')
    except Exception: return ''
    c = re.search(r'creativecommons\.org/(licenses|publicdomain)/([a-z\-]+)', html)
    if c: return 'cc0' if c.group(1) == 'publicdomain' else 'cc-' + c.group(2)
    return 'arxiv-nonexclusive' if 'arxiv.org/licenses/nonexclusive-distrib' in html else ''


def page_license(url):   # the license the source page already records (a Creative Commons address, or 'not available')
    m = re.search(r'creativecommons\.org/(licenses|publicdomain)/([a-z\-]+)', url or '')
    return ('cc0' if m.group(1) == 'publicdomain' else 'cc-' + m.group(2)) if m else ''


class _Text(HTMLParser):
    """Visible text of a page, plus license-related meta tags and links."""
    def __init__(self): super().__init__(); self.skip = 0; self.parts = []; self.meta = []; self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style', 'noscript', 'svg'): self.skip += 1
        if tag == 'meta' and re.search(r'rights|licen[sc]e', (a.get('name') or a.get('property') or ''), re.I) and a.get('content'): self.meta.append(a['content'].strip())
        if tag in ('a', 'link') and 'creativecommons.org' in (a.get('href') or ''): self.links.append(a['href'])
        if tag in ('p', 'div', 'li', 'br', 'section', 'h1', 'h2', 'h3', 'td', 'a'): self.parts.append('\n' if tag != 'a' else ' ')
    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'svg') and self.skip: self.skip -= 1
    def handle_data(self, d):
        if not self.skip: self.parts.append(d)


def fetch_page(url):
    """(final url, page html) or (None, reason). Public pages only; the request carries no personal details."""
    import time
    for attempt in range(3):   # a server error (5xx) is often temporary; a 403 is a bot check and is not retried
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; lives-pipeline license check; public pages only)', 'Accept': 'text/html'}), timeout=40)
            return r.geturl(), r.read(3_000_000).decode('utf-8', 'ignore')
        except Exception as e:
            err = f'{type(e).__name__} {getattr(e, "code", "")}'.strip()
            if getattr(e, 'code', 0) < 500: break
            time.sleep(3 * (attempt + 1))
    return None, err


def license_statement(url):
    """The license wording on an official page: {'page': final url, 'quote': text copied from the page, 'cc_link': Creative Commons address on the page or ''} or {'error': reason}."""
    final, page = fetch_page(url)
    if not final: return {'error': page}
    x = _Text(); x.feed(page); text = H.unescape(''.join(x.parts)); text = re.sub(r'[ \t\u00a0]+', ' ', text)
    cands = [m.strip() for m in x.meta if re.search(r'creative commons|licen[sc]e|cc[- ]by', m, re.I)]
    for line in re.split(r'\n+', text):
        line = line.strip()
        if 25 <= len(line) <= 700 and re.search(r'creative commons|licen[sc]ed? under|cc[- ]by|open access article', line, re.I) and not re.search(r'cookie|privacy|your preferences', line, re.I): cands.append(line)
    cands.sort(key=lambda s: (not re.search(r'creative commons', s, re.I), not re.search(r'cc[- ]by|attribution', s, re.I), len(s)))
    cc = next((l for l in x.links if re.search(r'/licenses/|/publicdomain/', l)), '')
    q = cands[0] if cands else ''
    ver = re.search(r'/(\d\.\d)/', cc)
    if q and ver:   # a footer can state two licenses (ACL: before 2016 and from 2016): keep the sentence that names the version of the linked license
        sents = [s.strip() for s in re.split(r'(?<=[.!?])\s+', q) if re.search(r'creative commons', s, re.I) and ver.group(1) in s]
        if sents: q = sents[0]
    return {'page': final, 'quote': q[:500], 'cc_link': cc}


_DEED = {}
def deed_quote(cc_link):
    """The title the Creative Commons deed page gives its license (official page of the license; cached)."""
    u = re.sub(r'^http://', 'https://', cc_link)
    if u not in _DEED:
        final, page = fetch_page(u); q = ''
        if final:
            x = _Text(); x.feed(page)
            q = next((l.strip() for l in re.split(r'\n+', H.unescape(''.join(x.parts))) if re.search(r'(Attribution|CC0|Public Domain).{0,60}(International|Universal|Unported|Generic)', l) and len(l) < 160), '')
        _DEED[u] = {'page': u, 'quote': q}
    return _DEED[u]


def lic_from_text(s):
    s = (s or '').lower().replace('_', '-')
    if re.search(r'cc0|public domain|zero', s) and 'cc-by' not in s: return 'cc0'
    m = re.search(r'creative commons attribution(?:[- ]noncommercial)?(?:[- ]share ?alike|[- ]no ?deriv\w*)?', s)
    if m:
        g = m.group(0); return 'cc-by' + ('-nc' if 'noncommercial' in g else '') + ('-sa' if 'share' in g else '') + ('-nd' if 'noderiv' in g.replace(' ', '') or 'no deriv' in g else '')
    m = re.search(r'cc[- ]by(?:[- ](?:nc|sa|nd))*', s)
    return m.group(0).replace(' ', '-') if m else ''


def biorxiv_statement(doi):
    """bioRxiv and medRxiv publish each preprint's license in their official API (the field 'license')."""
    for server in ('medrxiv', 'biorxiv'):
        url = f'https://api.biorxiv.org/details/{server}/{doi}'
        try: d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=CR.UA), timeout=30))
        except Exception: continue
        c = (d.get('collection') or [None])[-1]
        if c and c.get('license'): return {'page': url, 'quote': f'"license": "{c["license"]}" ({c.get("server", server)} record of {c.get("title", "")[:60]})', 'cc_link': '', 'license': lic_from_text(c['license'])}
    return {}


def evidence(key, rec, manual):
    """The license wording on an official page, with the page address: arXiv abstract page (its license link, then the Creative Commons deed), bioRxiv or medRxiv API, the publisher's page, or a page read in the browser (manual)."""
    doi = rec.get('doi') or ''
    if key in manual: m = manual[key]; return {**m, 'license': m.get('license') or lic_from_text(m.get('quote', '') + ' ' + m.get('cc_link', '')), 'method': 'Europe PMC record (secondary: the publisher page was not read)' if m.get('secondary') else 'read in the browser'}
    if re.match(r'10\.(1101|64898)/', doi):
        s = biorxiv_statement(doi)
        if s: return {**s, 'method': 'bioRxiv/medRxiv API'}
    url = ('https://arxiv.org/abs/' + doi.split('arxiv.', 1)[1]) if 'arxiv.' in doi.lower() else ('https://doi.org/' + doi if doi else rec.get('url_override', ''))
    if not url: return {}
    s = license_statement(url)
    if 'error' in s: return {'error': s['error']}
    if s['cc_link'] and 'arxiv.org' in s['page']:
        d = deed_quote(s['cc_link']); s['quote'] = (f'Link "Rights to this article" on the arXiv abstract page points to {s["cc_link"]}; that Creative Commons page is titled: {d["quote"]}' if d['quote'] else f'Link "Rights to this article" on the arXiv abstract page points to {s["cc_link"]}')
    elif not s['cc_link'] and 'arxiv.org' in s['page'] and 'arxiv.org/licenses/nonexclusive-distrib' in fetch_page(s['page'])[1]: s['quote'] = 'The arXiv abstract page links to arxiv.org/licenses/nonexclusive-distrib (arXiv non-exclusive license to distribute)'; s['license'] = 'arxiv-nonexclusive'
    if not s.get('quote'): return {'error': 'page read, no license wording on it'}
    return {**s, 'license': s.get('license') or page_license(s['cc_link']) or lic_from_text(s['quote']), 'method': 'official page'}


def secondary_statement(doi):
    """When the publisher page cannot be read by a script: the license the publisher itself deposited with Crossref (its record is public, cited by its API address), then the Europe PMC record. Both are labeled secondary."""
    if not doi or 'arxiv.' in doi.lower(): return {}
    UA = {'User-Agent': 'lives-pipeline license check (public data)'}
    try:
        u = 'https://api.crossref.org/works/' + urllib.parse.quote(doi, safe='/'); w = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))['message']
        L = [l for l in w.get('license', []) if 'creativecommons.org' in l.get('URL', '') or 'wiley' not in l.get('URL', '')]
        cc = next((l['URL'] for l in L if 'creativecommons.org' in l['URL']), '')
        if cc: return {'page': u, 'quote': f'"license": URL "{cc}" (Crossref record deposited by the publisher of this article; the publisher page was not read)', 'cc_link': cc, 'license': page_license(cc), 'method': 'Crossref record (secondary: the publisher page was not read)', 'secondary': True}
    except Exception: pass
    try:
        u = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=DOI:' + urllib.parse.quote(doi); x = (json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))['resultList']['result'] or [None])[0]
        if x and x.get('license'):
            lic = {'cc by': 'cc-by', 'cc by-nc': 'cc-by-nc', 'cc by-nc-nd': 'cc-by-nc-nd', 'cc by-nc-sa': 'cc-by-nc-sa', 'cc by-sa': 'cc-by-sa', 'cc by-nd': 'cc-by-nd', 'cc0': 'cc0'}.get(x['license'].lower(), x['license'])
            return {'page': f"https://europepmc.org/article/{x['source']}/{x['id']}", 'quote': f'"license": "{x["license"]}" (Europe PMC record of this article; the publisher page was not read)', 'license': lic, 'method': 'Europe PMC record (secondary: the publisher page was not read)', 'secondary': True}
    except Exception: pass
    return {}


PDF_OF = {}   # key -> path of the vault PDF, set by seed_items() and lookup()


def pdf_statement(pdf):
    """The license or copyright line printed on pages 1 and 2 of the vault PDF (pdftotext; no network, no model call). This is the statement of the version the vault holds."""
    import subprocess
    try: txt = subprocess.run(['pdftotext', '-l', '2', str(pdf), '-'], capture_output=True, text=True, timeout=60).stdout.replace('\u00ad', '').replace('\u2011', '-')   # soft and non-breaking hyphens split names like CC BY-NC
    except Exception: return {}
    sents = [re.sub(r'\s+', ' ', s).strip() for s in re.split(r'(?<=[.!?])\s+|\n\n', txt)]
    sents = [s for s in sents if len(s) < 400]
    own = r'(this|the present|our)\s+(article|work|paper|preprint|manuscript|version|document)|made available under|re-?use permitted|distributed under the terms|open access article|^creative commons|^cc[- ]by|^©'   # the paper's own statement, not a sentence about the licenses of other articles it studied
    pick = next((s for s in sents if re.search(r'creative commons|\bCC[- ]BY|licen[sc]ed? under|made available under|re-?use permitted', s, re.I) and re.search(own, s, re.I)), None) or next((s for s in sents if re.search(r'all rights reserved|©\s*\d{4}\s*\w|copyright\s*(?:©|\(c\))?\s*\d{4}', s, re.I) and re.search(r'[A-Za-z]{4}', s) and len(s) < 200), None)
    if not pick: return {}
    lic = lic_from_text(pick) or ('all-rights-reserved' if re.search(r'all rights reserved', pick, re.I) else '')
    return {'page': f'PDF in the vault: {Path(pdf).name}, pages 1 to 2', 'quote': pick, 'license': lic, 'method': 'printed on the PDF in the vault (secondary: no official page was readable)', 'secondary': True}


def decide(work):
    prim, best = work.get('primary_location') or {}, work.get('best_oa_location') or {}
    lics = sorted({(l.get('license') or '') for l in (work.get('locations') or []) if l.get('license')})
    if prim.get('license'): lic, where, ver = prim['license'], 'version of record', prim.get('version')
    elif best.get('license'): lic, where, ver = best['license'], 'best open copy', best.get('version')
    else: return 'no', '', 'no license recorded', lics, None
    dec = OPEN.get(lic, 'no')
    if dec == 'no': return 'no', lic, f'{lic} is not an open license that allows reuse of figures', lics, ver
    reason = WHY.get(lic, '')
    if where == 'best open copy' and ver != 'publishedVersion':
        dec = 'conditional'; reason = (reason + '; ' if reason else '') + f'the {lic} license is recorded for a repository copy ({ver}), the vault PDF may be the publisher version'
    return dec, lic, reason, lics, ver


SEED = VAULT / 'pipeline' / 'config' / 'seed_corpus_2026-12-08.json'
SEED_OUT = VAULT / 'pipeline' / 'provenance' / 'seed-paper-licenses.json'


ALT = {}   # seed key -> the title in the PDF file name (a few seed records carry a different title field)


def seed_items():   # the 121 seed PDFs embedded on 2026-12-08; the PDF file name 'First author et al. - 2025 - Title.pdf' gives first author and year
    out = []
    for i in json.loads(SEED.read_text(encoding='utf-8')):
        m = re.match(r'(.+?) - (\d{4}|n\.d\.) - ', i['pdf']); au = [m.group(1).replace(' et al.', '').strip()] if m else []
        f = next(iter((VAULT / 'sysrev' / 'dgraph' / 'source' / 'pdfs').glob('**/' + glob.escape(i['pdf']))), None)
        if f: PDF_OF[i['pdf'][:-4]] = f
        out.append((i['pdf'][:-4], '', '', i['title'], au, m.group(2) if m else '')); ALT[i['pdf'][:-4]] = re.sub(r'^.+? - (\d{4}|n\.d\.) - ', '', i['pdf'][:-4])
    return out


def _norm(s): return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def resolve_seed(title, au, year):   # DOI of a seed paper: the stored title can be cut short, so a candidate title that starts with it also counts; first-author surname and year (within 1) must match
    import time
    nt = _norm(title); s = _norm(re.split(r' and | & ', au[0])[0]).split(' ')[-1] if au else ''; ym = re.search(r'\d{4}', year or '')
    def ok(ct, cau, cy):
        nc = _norm(ct)
        if not (nc.startswith(nt) or nt.startswith(nc) or nc.startswith(' '.join(nt.split()[:4])) or __import__('difflib').SequenceMatcher(None, nt, nc).ratio() >= 0.92): return False
        if ym and cy and abs(int(ym.group(0)) - int(cy)) > 1: return False
        return (not s) or (not cau) or any(s in _norm(a).split(' ') for a in cau)
    for attempt in range(3):
        r = CR._get(f'https://api.openalex.org/works?per-page=8&select={SEL}&search=' + urllib.parse.quote(title))
        if r is not None: break
        time.sleep(4 * (attempt + 1))
    for w in (r or {}).get('results', []):
        if ok(w.get('title') or '', [a['author']['display_name'] for a in w.get('authorships', [])], w.get('publication_year')): return CR.norm_doi(w.get('doi')), 'title search in OpenAlex', w
    r = CR._get('https://api.crossref.org/works?rows=5&select=DOI,title,author,issued&query.bibliographic=' + urllib.parse.quote(title + ' ' + (au[0] if au else '')))
    for w in ((r or {}).get('message') or {}).get('items', []):
        cy = ((w.get('issued') or {}).get('date-parts') or [[None]])[0][0]
        if ok((w.get('title') or [''])[0], [a.get('family', '') for a in w.get('author', [])], cy): return CR.norm_doi(w['DOI']), 'title search in Crossref', None
    try:   # arXiv preprints that OpenAlex and Crossref do not match: the arXiv API title search (public, no key)
        time.sleep(3)
        x = urllib.request.urlopen(urllib.request.Request('http://export.arxiv.org/api/query?max_results=5&search_query=' + urllib.parse.quote('ti:"' + ' '.join(nt.split()[:10]) + '"'), headers={'User-Agent': 'lives-pipeline license check (public data)'}), timeout=40).read().decode('utf-8', 'ignore')
        for e in re.findall(r'<entry>(.*?)</entry>', x, re.S):
            ct = re.sub(r'\s+', ' ', (re.search(r'<title>(.*?)</title>', e, re.S) or [0, ''])[1]); cau = re.findall(r'<name>(.*?)</name>', e); cy = (re.search(r'<published>(\d{4})', e) or [0, None])[1]; aid = re.search(r'arxiv\.org/abs/([^v<\s]+(?:\.\d+)?)', e)
            if aid and ok(ct, cau, cy): return '10.48550/arxiv.' + aid.group(1), 'title search in arXiv', None
    except Exception: pass
    return '', '', None


def run(force=False, items=None, out=None):
    out = out or OUT
    store = json.loads(out.read_text(encoding='utf-8')) if out.exists() else {}
    manual = json.loads(MANUAL.read_text(encoding='utf-8')) if MANUAL.exists() else {}
    for key, doi, plic, title, authors, year in (items or sources()):
        if key in store and not force and store[key].get('public_screenshots') != 'unknown': continue
        rec = {'doi': doi, 'checked': datetime.date.today().isoformat()}
        rec['page_license'] = page_license(plic)
        work = None
        if not doi and title and items:   # seed papers: looser title match (see resolve_seed)
            doi, how, work = resolve_seed(title, authors, year)
            if not doi and not work and ALT.get(key) and _norm(ALT[key]) != _norm(title): doi, how, work = resolve_seed(ALT[key], authors, year)
            if doi: rec['doi'] = doi
            if doi or work: rec['found_by'] = how
            if work and not doi: rec['url_override'] = ((work.get('primary_location') or {}).get('landing_page_url') or work.get('id') or '')
        if not doi and not work and title:   # no DOI on the page: find the paper by title, accepted only when the title, first author and year match (the resolver's rule)
            r = CR._get(f'https://api.openalex.org/works?per-page=5&select={SEL}&search=' + urllib.parse.quote(title))
            for w in (r or {}).get('results', []):
                if CR._acceptable(title, authors, year, w.get('title') or '', [a['author']['display_name'] for a in w.get('authorships', [])], w.get('publication_year')): work = w; break
            if work: doi = CR.norm_doi(work.get('doi')); rec['doi'] = doi; rec['found_by'] = 'title search in OpenAlex'
        if not doi and not work:
            if rec['page_license']: rec.update(public_screenshots='conditional', license=rec['page_license'], reason='no DOI to look up; the license is the one recorded on the source page, and its version is not known')
            else: rec.update(public_screenshots='unknown', reason='no DOI on the source page, and no license recorded there')
        else:
            if work: r, res = {'results': [work]}, [work]
            else:
                r = CR._get(f'https://api.openalex.org/works?per-page=1&select={SEL}&filter=doi:' + urllib.parse.quote(doi, safe='/'))
                res = (r or {}).get('results') or []
            if not r: rec.update(public_screenshots='unknown', reason='OpenAlex lookup failed')
            elif not res: rec.update(public_screenshots='unknown', reason='OpenAlex has no record for this DOI')
            else:
                dec, lic, reason, lics, ver = decide(res[0])
                if dec == 'no' and not lic:   # OpenAlex records none: the arXiv abstract page states the license of an arXiv paper
                    al = arxiv_license(res[0], doi)
                    if al in OPEN: lic = al; dec = OPEN[al]; reason = 'license from the arXiv abstract page' + (f'; {WHY[al]}' if al in WHY else ''); ver = 'arXiv version'; rec['found_by'] = rec.get('found_by', '') or 'arXiv abstract page'
                    elif al: lic = al; reason = f'{al}: arXiv default license, no reuse right for figures'
                if dec == 'no' and not lic and rec['page_license'] in OPEN:   # OpenAlex records none; use the source page's license, flagged because its version is not known
                    lic = rec['page_license']; dec = 'conditional'; reason = 'OpenAlex records no license; the license on the source page is used, and its version is not known' + (f'; {WHY[lic]}' if lic in WHY else '')
                rec.update(public_screenshots=dec, license=lic, version=ver, all_licenses=lics, reason=reason, title=(res[0].get('title') or '')[:120], openalex=res[0].get('id'))
        if items and rec.get('doi'):   # a page already read in the browser for the same DOI (keyed by citekey in the manual file) also counts for the seed paper
            main = json.loads(OUT.read_text(encoding='utf-8')); same = [c for c, v in main.items() if (v.get('doi') or '').lower() == rec['doi'].lower() and c in manual]
            if same: manual = {**manual, key: manual[same[0]]}
        ev = evidence(key, rec, manual) if (rec.get('doi') or rec.get('url_override')) else {}
        if not ev.get('quote') and rec.get('doi'): ev = secondary_statement(rec['doi']) or ev
        if not ev.get('quote') and PDF_OF.get(key): ev = pdf_statement(PDF_OF[key]) or ev
        rec['url'] = ('https://arxiv.org/abs/' + rec['doi'].split('arxiv.', 1)[1]) if 'arxiv.' in (rec.get('doi') or '').lower() else ('https://doi.org/' + rec['doi'] if rec.get('doi') else rec.get('url_override', ''))
        if ev.get('quote'):
            rec.update(license_page=ev['page'], license_quote=ev['quote'], license_evidence=ev['method'], license_checked=datetime.date.today().isoformat())
            if ev.get('license') in ('publisher-standard-rights', 'all-rights-reserved'):   # the publisher's own page states no open license for this version
                rec['license_openalex'] = rec.get('license'); rec['license'] = ev['license']; rec['public_screenshots'] = 'no'; rec['version'] = 'version on the official page'
                rec['reason'] = 'the publisher page states ' + ('rights reserved with its standard publication model' if ev['license'] == 'publisher-standard-rights' else 'all rights reserved') + (f'; another copy (for example a preprint) carries {rec["license_openalex"]}' if rec.get('license_openalex') else '')
            elif ev.get('license') in OPEN or ev.get('license') == 'arxiv-nonexclusive':
                official = ev['license']; rec['license_openalex'] = rec.get('license')
                rec['license'] = official; rec['public_screenshots'] = OPEN.get(official, 'no'); rec['version'] = 'version on the official page'
                rec['reason'] = WHY.get(official, '') if official in OPEN else 'arXiv non-exclusive license: no reuse right for figures'
        else:
            rec['license_evidence'] = 'none: ' + ev.get('error', 'no DOI')
            if rec.get('public_screenshots') == 'yes': rec['public_screenshots'] = 'conditional'; rec['reason'] = 'license from OpenAlex only, not yet confirmed on an official page'
        store[key] = rec
    out.write_text(json.dumps(store, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    return store


def lookup(key, doi='', title='', authors=(), year='', pdf=None):
    """One paper of a LIVES-DP run: the stored record, or a new check (official page, Crossref, Europe PMC, then the statement printed on the PDF). Stored in paper-licenses.json."""
    if pdf: PDF_OF[key] = Path(pdf)
    return run(False, [(key, doi or '', '', title or '', list(authors), str(year or ''))], OUT)[key]


def provenance_item(rec):
    """The provenance row for the quality-signals store (same shape as the other scripted rows)."""
    d = rec.get('public_screenshots', 'unknown'); lic = rec.get('license') or 'none found'
    status = {'yes': 'ok', 'conditional': 'flag', 'no': 'flag'}.get(d, 'unavailable')
    res = {'yes': f'License {lic}: screenshots of figures and tables may be shown publicly with attribution.', 'conditional': f'License {lic}: screenshots may be shown only under conditions ({rec.get("reason", "")}).',
           'no': f'License {lic}: no open license for figures; show a short quote only.'}.get(d, 'No license statement was found for this paper yet.')
    return {'id': 'license', 'label': 'Reuse license for screenshots', 'tool': 'paper_license.py', 'status': status, 'result': res, 'detail': (rec.get('license_quote') or rec.get('license_evidence') or '')[:300], 'url': rec.get('license_page') or rec.get('url') or '',
            'checked_utc': rec.get('license_checked') or rec.get('checked') or '', 'http_status': None, 'data': {k: rec.get(k) for k in ('license', 'public_screenshots', 'reason', 'license_evidence', 'doi')}}


def public_screenshots_ok(citekey):
    try: return json.loads(OUT.read_text(encoding='utf-8')).get(citekey, {}).get('public_screenshots', 'unknown')
    except Exception: return 'unknown'


def show(store=None):
    store = store or json.loads(OUT.read_text(encoding='utf-8'))
    for k, v in sorted(store.items(), key=lambda kv: (kv[1].get('public_screenshots', ''), kv[0])): print(f"{v.get('public_screenshots', '?'):<12} {v.get('license') or '-':<12} {k}  {v.get('reason', '')}")
    c = {}
    for v in store.values(): c[v.get('public_screenshots')] = c.get(v.get('public_screenshots'), 0) + 1
    print(len(store), 'papers:', c)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'show'
    if cmd == 'run': show(run('--force' in sys.argv))
    elif cmd == 'seed': show(run('--force' in sys.argv, seed_items(), SEED_OUT))
    elif cmd == 'show': show()
    else: sys.exit(__doc__)
