#!/usr/bin/env python3
"""Transformed copy: the authors' own structured text (JATS XML or arXiv HTML) of a paper, fetched, turned into one plain form and mapped to PDF pages,
so stage 2 can find quotes and numbers that the PDF text layer misses. Plan steps A2 and A3 (JP, 2026-12-11).

  python3 transformed_copy.py fetch [--paper TEXT] [--force]   A2: download the transformed copy of each paper of runs/2026-*/ (latest run per paper), normalize it (A3)
  python3 transformed_copy.py normalize [--paper TEXT]          A3 again from the stored raw files (no network), e.g. after a change to this script
  python3 transformed_copy.py tablecheck --paper TEXT [...] [--out FILE]   A3 check: every table of the PDF has a table with the same label in the normalized file, and its numbers are in the PDF table
  python3 transformed_copy.py show                              one line per paper: source, paragraphs, share mapped to a PDF page, tables

Files, one folder per paper (the paper folder name of the runs), shared by all runs of that paper: runs/_transformed_copy/<paper>/
  transformed_copy.xml or transformed_copy.html   the raw download, unchanged
  transformed_copy.json                           source, URL, final URL, date fetched, licence, version, the PDF (path and sha256) the map was built on, every candidate tried
  transformed_copy_normalized.json                paragraphs [{id, section, text, pdf_page, pdf_pages, map}] and tables [{id, label, caption, rows, image_only, pdf_page, pdf_pages, map}]

Sources (from provenance/fulltext-sources.json, plan step A1), all free and legal; no pirate source is ever used:
  rxiv_jats      medRxiv or bioRxiv source.xml listed by api.biorxiv.org
  arxiv_html     arxiv.org/html/<id> (LaTeXML HTML)
  pmc_jats       Europe PMC fullTextXML
  crossref_link  the publisher's own XML or HTML link from Crossref; Elsevier links go through the Elsevier API with the key in the .env file (refused off campus
                 on 2026-12-11: HTTP 401 and 403)
Every candidate a paper has is tried in that order; the one whose paragraphs map best to the PDF is kept (a candidate that maps 80% or more stops the search), because
a preprint or the published version can differ from the PDF in the vault. robots.txt is read for every host: a disallowed path is skipped and its Crawl-delay is kept
(arXiv 15 s, EBI 10 s, medRxiv 7 s on 2026-12-11), with at least 2 s between calls to one host. Keys are loaded by call_logger.load_env and never printed.
A rerun skips a paper whose transformed_copy.json names a source; --force fetches again.

Page map (A3): a paragraph's first and last sentences are looked up in the PDF text with pdf_pages.find_quote (read-only use); a table's caption, else its label
through pdf_pages.block_for_label. map = first_and_last, first, last or none. The map is valid only for the PDF it was built on: stage 2 uses the copy only when
the run's PDF sha256 equals transformed_copy.json pdf_sha256.

Stage 2 (lives_run.stage_spans, plan step A4) uses load(), find_quote() and number_pages() below."""
import glob, json, os, re, sys, time, urllib.parse, urllib.request, urllib.robotparser
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_pages as pp

PIPE = Path(__file__).resolve().parents[1]
STORE = PIPE / 'runs' / '_transformed_copy'
SOURCES_FILE = PIPE / 'provenance' / 'fulltext-sources.json'
UA = 'lives-pipeline/1.0 (transformed copy fetch; open-access full text only)'
ORDER = ['rxiv_jats', 'arxiv_html', 'pmc_jats', 'crossref_link']
GOOD_ENOUGH = 0.8
_last = {}; _robots = {}


# ---------------------------------------------------------------- polite download
def _rules(url):
    u = urllib.parse.urlparse(url); host = u.scheme + '://' + u.netloc
    if host not in _robots:
        rp = urllib.robotparser.RobotFileParser(); rp.set_url(host + '/robots.txt')
        try:
            body = urllib.request.urlopen(urllib.request.Request(host + '/robots.txt', headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace')
            rp.parse(body.splitlines() if 'user-agent' in body.lower() else [])   # a Cloudflare challenge page instead of robots.txt has no rules
        except Exception: rp.parse([])
        _robots[host] = rp
    return _robots[host]


def download(url, headers=None):
    """(status, final URL, bytes or None). Respects robots.txt (status 'robots' when disallowed) and the host's Crawl-delay (at least 2 s)."""
    rp = _rules(url)
    if not rp.can_fetch(UA, url): return 'robots', url, None
    h = urllib.parse.urlparse(url).netloc; gap = max(2.0, float(rp.crawl_delay(UA) or 0)); d = time.time() - _last.get(h, 0)
    if d < gap: time.sleep(gap - d)
    _last[h] = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA, **(headers or {})}), timeout=60)
        return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e: return e.code, url, None
    except Exception as e: return f'error: {type(e).__name__}', url, None


# ---------------------------------------------------------------- normalize (A3)
def _ln(el): return el.tag.split('}')[-1] if isinstance(el.tag, str) else ''


def _txt(s): return re.sub(r'\s+', ' ', s or '').strip()


def _ancestors(el):
    a = el.getparent()
    while a is not None: yield a; a = a.getparent()


def normalize_xml(raw):
    """JATS (PMC, Europe PMC, medRxiv, bioRxiv) and Elsevier full-text XML: paragraphs of abstract, body and back matter (not the reference list) with their section
    names, and tables (table-wrap, or Elsevier ce:table) as rows of cells with label and caption. A table given only as an image has no rows (image_only)."""
    from lxml import etree
    root = etree.fromstring(raw, etree.XMLParser(recover=True, huge_tree=True))
    SKIP = {'ref-list', 'ref', 'table-wrap', 'fig', 'caption', 'bibliography', 'bib-reference', 'floats', 'table', 'figure', 'supplementary-material', 'front-stub', 'journal-meta', 'article-meta-extra'}

    def section(el):
        for a in _ancestors(el):
            if _ln(a) in ('abstract', 'trans-abstract'): return 'Abstract'
            if _ln(a) in ('sec', 'section', 'app', 'ack'):
                t = next((c for c in a if _ln(c) in ('title', 'section-title')), None); lab = next((c for c in a if _ln(c) == 'label'), None)
                return _txt(((''.join(lab.itertext()) + ' ') if lab is not None else '') + (''.join(t.itertext()) if t is not None else _ln(a)))
        return ''

    paras = []
    for el in root.iter():
        if _ln(el) not in ('p', 'para', 'simple-para'): continue
        anc = [_ln(a) for a in _ancestors(el)]
        if any(a in SKIP for a in anc) or any(a in ('p', 'para', 'simple-para') for a in anc): continue
        if not any(a in ('body', 'back', 'abstract', 'trans-abstract', 'sections', 'abstract-sec') for a in anc): continue
        t = _txt(''.join(el.itertext()))
        if len(t) >= 20: paras.append({'section': section(el), 'text': t})
    tables = []
    for el in root.iter():
        n = _ln(el)
        if n == 'table-wrap' or (n == 'table' and any(_ln(c) == 'tgroup' for c in el.iter()) and not any(_ln(a) == 'table-wrap' for a in _ancestors(el))):
            lab = next((c for c in el.iter() if _ln(c) == 'label'), None); cap = next((c for c in el.iter() if _ln(c) == 'caption'), None)
            rows = [[_txt(''.join(c.itertext())) for c in r if _ln(c) in ('td', 'th', 'entry')] for r in el.iter() if _ln(r) in ('tr', 'row')]
            rows = [r for r in rows if r]
            tables.append({'label': _txt(''.join(lab.itertext())).rstrip('.:') if lab is not None else '', 'caption': _txt(''.join(cap.itertext())) if cap is not None else '',
                           'rows': rows, 'image_only': not rows and any(_ln(c) in ('graphic', 'link') for c in el.iter())})
    return paras, tables


_TEX = {r'\pm': '±', r'\mp': '∓', r'\times': '×', r'\leq': '≤', r'\geq': '≥', r'\le': '≤', r'\ge': '≥', r'\neq': '≠', r'\approx': '≈', r'\sim': '~', r'\uparrow': '↑',
        r'\downarrow': '↓', r'\rightarrow': '→', r'\to': '→', r'\%': '%', r'\cdot': '·', r'\alpha': 'α', r'\beta': 'β', r'\kappa': 'κ', r'\rho': 'ρ', r'\sigma': 'σ', r'\mu': 'μ', r'\infty': '∞'}


def tex_plain(t):
    """The TeX of an arXiv math element as the PDF prints it: \\pm becomes ±, \\% becomes %, \\textbf{0.65} becomes 0.65, other commands and braces are dropped."""
    for k in sorted(_TEX, key=len, reverse=True): t = re.sub(re.escape(k) + r'(?![A-Za-z])', _TEX[k], t)
    t = re.sub(r'\\[A-Za-z]+\*?', ' ', t); t = re.sub(r'[{}$^_]|\\[,;:! ]', ' ', t)
    return _txt(t)


def normalize_html(raw):
    """arXiv LaTeXML HTML (any other HTML: <p> and <table> with <caption>). Math is replaced by its alttext (so $0.684$ reads 0.684); footnotes become their own
    paragraphs (section Footnotes) because the PDF prints them at the page foot; the bibliography is left out."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(raw, 'lxml')
    for m in soup.find_all('math'): m.replace_with(' ' + tex_plain(m.get('alttext') or m.get_text(' ')) + ' ')
    for b in soup.select('.ltx_bibliography, nav, header, footer, script, style, .ltx_page_footer, .ltx_authors'): b.decompose()
    foot = []
    for n in soup.select('.ltx_note'):
        c = n.select_one('.ltx_note_content'); t = _txt(c.get_text(' ')) if c else ''
        if len(t) >= 20: foot.append({'section': 'Footnotes', 'text': re.sub(r'^\d+\s*', '', t)})
        n.decompose()

    def section(el):
        for a in el.parents:
            if a.name == 'section' or (a.name == 'div' and 'ltx_abstract' in (a.get('class') or [])):
                h = a.find(re.compile(r'^h[1-6]$'))
                return 'Abstract' if 'ltx_abstract' in (a.get('class') or []) else (_txt(h.get_text(' ')) if h else '')
        return ''

    arx = bool(soup.select('.ltx_p'))
    paras = []
    for p in soup.select('p.ltx_p' if arx else 'p'):
        if p.find_parent(['figure', 'table']) or p.find_parent('p'): continue
        t = _txt(p.get_text(' '))
        if len(t) >= 20: paras.append({'section': section(p), 'text': t})
    tables = []
    for fig in (soup.select('figure.ltx_table') if arx else soup.find_all('table')):
        tag = fig.select_one('.ltx_tag_table') if arx else None; label = _txt(tag.get_text(' ')).rstrip(':.') if tag else ''
        cap = fig.find('figcaption') if arx else fig.find('caption')
        if tag: tag.extract()
        rows = [[_txt(c.get_text(' ')) for c in tr.find_all(['td', 'th'])] for tr in fig.find_all('tr')]
        rows = [r for r in rows if any(r)]
        captxt = _txt(cap.get_text(' ')) if cap else ''
        if not label: m = re.match(r'(Table\s+[A-Z]?\d+)', captxt); label = m.group(1) if m else ''
        tables.append({'label': label, 'caption': captxt, 'rows': rows, 'image_only': not rows and bool(fig.find('img'))})
    return paras + foot, tables


def _sentences(t):
    s = [x for x in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9(\[])', t) if len(pp.norm(x)) >= 18]
    return s or [t]


def _page_of(doc, text, after):
    """Pages of a sentence in the PDF; if find_quote misses it, its first or last 12 words. Of several pages the first one at or after `after` is taken."""
    for cand in (text, ' '.join(text.split()[:12]), ' '.join(text.split()[-12:])):
        if len(pp.norm(cand)) < 18: continue
        r = pp.find_quote(doc, cand)
        if r['found'] and r['pages']: return next((p for p in r['pages'] if p >= after), r['pages'][0])
    return None


def table_text(t): return ' '.join([t.get('label', ''), t.get('caption', '')] + [' '.join(r) for r in t.get('rows', [])])


def map_pages(doc, paras, tables):
    prev = 1
    for i, x in enumerate(paras):
        s = _sentences(x['text']); a = _page_of(doc, s[0], prev); b = _page_of(doc, s[-1], a or prev) if len(s) > 1 else a
        x['id'] = f'P{i + 1}'
        x['map'] = 'first_and_last' if a and b and len(s) > 1 else 'first' if a else 'last' if b else 'none'
        if a and b and 0 <= b - a <= 2: x['pdf_pages'] = list(range(a, b + 1))
        else: x['pdf_pages'] = [p for p in (a, b) if p][:1]
        x['pdf_page'] = x['pdf_pages'][0] if x['pdf_pages'] else None
        if x['pdf_page'] and x['section'] != 'Footnotes': prev = x['pdf_page']
    for i, t in enumerate(tables):
        t['id'] = f'T{i + 1}'; pg = _page_of(doc, _sentences(t['caption'])[0], 1) if t.get('caption') else None; t['map'] = 'caption' if pg else 'none'
        if not pg and re.match(r'Table\s+\S+', t.get('label', ''), re.I):
            pg = next((k + 1 for k in range(len(doc)) if pp.block_for_label(doc[k], t['label'])), None); t['map'] = 'label' if pg else 'none'
        t['pdf_page'] = pg; t['pdf_pages'] = [pg] if pg else []
    return paras, tables


def normalize(raw, kind, doc):
    paras, tables = (normalize_xml if kind == 'xml' else normalize_html)(raw)
    paras, tables = map_pages(doc, paras, tables)
    n = len(paras); m = sum(1 for x in paras if x['pdf_page'])
    return {'paragraphs': paras, 'tables': tables, 'stats': {'paragraphs': n, 'paragraphs_mapped': m, 'mapped_share': round(m / max(n, 1), 3), 'tables': len(tables),
            'tables_with_rows': sum(1 for t in tables if t['rows']), 'tables_image_only': sum(1 for t in tables if t['image_only']), 'tables_mapped': sum(1 for t in tables if t['pdf_page'])}}


# ---------------------------------------------------------------- licence and version
def licence_version(source, raw, final_url, doi):
    txt = raw.decode('utf-8', 'replace')
    lic = ''; ver = ''
    if source == 'arxiv_html':
        m = re.search(r'License:\s*([^<\n]{3,120})', txt); lic = _txt(m.group(1)) if m else ''
        m = re.search(r'arXiv:(\d{4}\.\d{4,5}v\d+)', txt) or re.search(r'/html/(\d{4}\.\d{4,5}v\d+)', final_url); ver = 'arXiv ' + m.group(1) if m else ''
    else:
        m = re.search(r'<(?:\w+:)?license\b[^>]*?(?:xlink:href|href)="([^"]+)"', txt) or re.search(r'<(?:\w+:)?license-p[^>]*>(.{0,300}?)</', txt, re.S)
        lic = _txt(re.sub(r'<[^>]+>', ' ', m.group(1))) if m else ''
        if source == 'pmc_jats':
            m = re.search(r'/(PMC\d+|PPR\d+)/fullTextXML', final_url) or re.search(r'<article-id pub-id-type="pmc[^"]*">([^<]+)<', txt); ver = ('Europe PMC ' + m.group(1)) if m else 'Europe PMC'
        elif source == 'rxiv_jats':
            m = re.search(r'(\d{8})(v\d+)_', txt); ver = ('medRxiv/bioRxiv ' + doi + (m.group(2) if m else '')).strip()
        else: ver = 'publisher version (Crossref link)'
    return lic, ver


# ---------------------------------------------------------------- papers
def papers(sel=None):
    """[(paper folder, run folder, manifest entry, PDF path, A1 sources entry)] for the latest run of each paper in runs/2026-*/."""
    from number_recheck import latest_runs, locate_pdf
    src = json.loads(SOURCES_FILE.read_text(encoding='utf-8')) if SOURCES_FILE.exists() else {}
    by_key = {v['key']: v for v in src.values()}
    out = []
    for ck, run in sorted(latest_runs().items()):
        if sel and not any(s.lower() in ck.lower() for s in sel): continue
        p = (json.loads((run / 'manifest.json').read_text(encoding='utf-8')).get('papers') or {}).get(ck, {})
        pdf, note = locate_pdf(p, ck)
        out.append((ck, run, p, pdf, by_key.get(ck, {})))
    return out


def candidates(a1):
    out = []
    for s in ORDER:
        u = a1.get(s)
        if not u: continue
        if s == 'crossref_link' and 'api.elsevier.com' in u:
            out.append((s, u, 'elsevier'))
        elif s == 'crossref_link' and not re.search(r'xml|html', a1.get('crossref_type', '')): continue
        else: out.append((s, u, ''))
    return out


def fetch_one(ck, run, p, pdf, a1, force=False):
    import fitz, call_logger as cl
    d = STORE / ck; meta_f = d / 'transformed_copy.json'
    if meta_f.exists() and not force and json.loads(meta_f.read_text(encoding='utf-8')).get('source'): return 'skipped (already fetched)'
    if not pdf: return 'no PDF on disk: not fetched'
    cands = candidates(a1)
    if not cands: return 'no open source in A1'
    doc = fitz.open(pdf); pp._NORM_CACHE.clear(); tried = []; best = None   # pdf_pages caches page texts by id(doc); a freed document's id can come back for the next paper
    for source, url, how in cands:
        hdr = {}
        if how == 'elsevier':
            cl.load_env(); k = os.environ.get('ELSEVIER_TDM_API_KEY') or os.environ.get('ELSEVIER_API_KEY')
            if not k: tried.append({'source': source, 'url': url, 'status': 'no Elsevier key'}); continue
            hdr = {'X-ELS-APIKey': k}
        st, final, raw = download(url, hdr)
        rec = {'source': source, 'url': url, 'final_url': final, 'status': st}
        if raw:
            kind = 'html' if (source == 'arxiv_html' or (b'<html' in raw[:3000].lower() and b'<article' not in raw[:300])) else 'xml'
            try: nz = normalize(raw, kind, doc)
            except Exception as e: rec['status'] = f'normalize error: {type(e).__name__}'; tried.append(rec); continue
            rec.update(nz['stats'])
            if nz['stats']['paragraphs'] < 5: rec['status'] = f"{st}, too little body text ({nz['stats']['paragraphs']} paragraphs): abstract only or a landing page"
            elif best is None or nz['stats']['mapped_share'] > best[3]['stats']['mapped_share']: best = (rec, raw, kind, nz)
        tried.append(rec)
        if best and best[3]['stats']['mapped_share'] >= GOOD_ENOUGH: break
    doc.close(); d.mkdir(parents=True, exist_ok=True)
    meta = {'paper': ck, 'source': None, 'candidates': tried, 'fetched': time.strftime('%Y-%m-%d'), 'run': run.name, 'pdf': str(pdf), 'pdf_sha256': p.get('sha256'), 'doi': a1.get('doi', '')}
    if best:
        rec, raw, kind, nz = best
        for old in d.glob('transformed_copy.*ml'): old.unlink()
        (d / f'transformed_copy.{kind}').write_bytes(raw)
        lic, ver = licence_version(rec['source'], raw, rec['final_url'], a1.get('doi', ''))
        meta.update(source=rec['source'], url=rec['url'], final_url=rec['final_url'], file=f'transformed_copy.{kind}', licence=lic, version=ver)
        (d / 'transformed_copy_normalized.json').write_text(json.dumps({'paper': ck, 'source': rec['source'], 'pdf_sha256': p.get('sha256'), **nz}, indent=1, ensure_ascii=False), encoding='utf-8')
    meta_f.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding='utf-8')
    return f"{meta['source']}: {best[3]['stats']}" if best else 'no candidate gave body text: ' + '; '.join(f"{c['source']} {c['status']}" for c in tried)


def renormalize(ck, pdf):
    import fitz
    d = STORE / ck; meta = json.loads((d / 'transformed_copy.json').read_text(encoding='utf-8'))
    if not meta.get('source'): return 'no copy'
    raw = (d / meta['file']).read_bytes(); doc = fitz.open(pdf or meta['pdf']); pp._NORM_CACHE.clear()
    nz = normalize(raw, meta['file'].rsplit('.', 1)[1], doc); doc.close()
    (d / 'transformed_copy_normalized.json').write_text(json.dumps({'paper': ck, 'source': meta['source'], 'pdf_sha256': meta['pdf_sha256'], **nz}, indent=1, ensure_ascii=False), encoding='utf-8')
    return str(nz['stats'])


# ---------------------------------------------------------------- A3 table check
def _block_lines(page, rect, caption_norm):
    """Text lines inside a table block of the PDF, without the lines of its caption: words grouped by their vertical centre (a new line when the centre moves
    more than 3 points)."""
    ws = sorted(page.get_text('words', clip=rect), key=lambda w: ((w[1] + w[3]) / 2, w[0])); lines = []; y = None
    for w in ws:
        c = (w[1] + w[3]) / 2
        if y is None or c - y > 3: lines.append([]); y = c
        lines[-1].append(w[4])
    out = [' '.join(l) for l in lines]
    return [l for l in out if not (pp.norm(l) and pp.norm(l) in caption_norm)]


def table_check(ck, pdf):
    """A3 check. Each table of the PDF (a 'Table N' caption block of pdf_pages.visual_blocks) against the normalized table with the same label: does it exist, does it
    have rows, and are its numbers in the PDF table (copy_numbers_in_pdf_table: share of the copy's numbers of two digits or more found in the text of the PDF block;
    'same table' at 80% or more). Matching by label and content replaced matching by row count on 2026-12-11 (JP): wrapped cells change the line count, so Adam 2026
    matched 0 of 5 tables by count; the count is still reported in line_count_result. PDF rows are counted as text lines in the table block minus the caption lines (PyMuPDF find_tables saw only
    1 to 3 rows in tables drawn without cell borders, so it is reported but not used). A cell that wraps onto two lines, or a footnote under the table, makes the PDF
    count higher; rows_on_pdf_page says how many rows of the copy have all their cells on the PDF page."""
    import fitz
    nz = json.loads((STORE / ck / 'transformed_copy_normalized.json').read_text(encoding='utf-8'))
    import table_cells_check as TCC
    by_label = {TCC.label_kind(t['label'])[1].lower(): t for t in nz['tables'] if t.get('label') and TCC.label_kind(t['label'])[1]}   # same label reading as the cell check ('TABLE 2', 'Table 2.' and 'Table 2' are one label)
    doc = fitz.open(pdf); pp._NORM_CACHE.clear(); out = []
    for i, page in enumerate(doc):
        ptxt = pp.norm(page.get_text())
        for blk in pp.visual_blocks(page):
            if not (blk.get('label') or '').lower().startswith('table'): continue
            if page.rotation: blk['rect'] = blk['rect'] * page.derotation_matrix   # blocks are as the page is shown, text and tables are read before its rotation (JP, 2026-12-16)
            t = by_label.get((TCC.label_kind(blk['label'])[1] or blk['label']).lower())
            try: ft = sum(len(x.extract()) for x in page.find_tables().tables if fitz.Rect(x.bbox).intersects(blk['rect']))
            except Exception: ft = None
            lines = _block_lines(page, blk['rect'], pp.norm((t or {}).get('label', '') + ' ' + (t or {}).get('caption', '')) or pp.norm(blk['label']))
            n_rows = len(t['rows']) if t else None
            on = sum(1 for r in (t or {}).get('rows', []) if all(pp.norm(c) in ptxt for c in r if pp.norm(c))) if t else None
            bnum = pp._number_set(pp.repair_cell_text(page.get_text(clip=blk['rect']))); nums = [x for r in (t or {}).get('rows', []) for c in r for x in pp._number_set(pp.repair_cell_text(c)) if len(x.replace('.', '').lstrip('-')) >= 2]
            share = round(sum(1 for x in nums if x in bnum) / len(nums), 3) if nums else None   # numbers compared as numbers (pdf_pages._number_set), so 12 is not found inside 0.125
            res = ('no table with this label in the transformed copy' if t is None else 'table is an image in the transformed copy (no rows)' if not t['rows']
                   else 'same table (matched by label, 80% or more of its numbers in the PDF table)' if share is not None and share >= 0.8
                   else f'matched by label, only {share:.0%} of its numbers in the PDF table' if share is not None else 'matched by label, no numbers to compare')
            out.append({'paper': ck, 'pdf_page': i + 1, 'label': blk['label'], 'pdf_lines': len(lines), 'pdf_find_tables_rows': ft, 'copy_rows': n_rows,
                        'copy_rows_on_pdf_page': on, 'copy_page': (t or {}).get('pdf_page'), 'copy_numbers_in_pdf_table': share,
                        'line_count_result': 'same rows' if t and t['rows'] and len(lines) == n_rows else f'rows differ (PDF {len(lines)} lines, copy {n_rows} rows)', 'result': res})
    return out


# ---------------------------------------------------------------- stage 2 helpers (A4)
def load(ck, p):
    """The normalized transformed copy of a paper for stage 2, or None: no copy, or the copy's page map was built on a different PDF (sha256 differs)."""
    f = STORE / ck / 'transformed_copy_normalized.json'
    if not f.exists(): return None
    d = json.loads(f.read_text(encoding='utf-8'))
    if not d.get('pdf_sha256') or d['pdf_sha256'] != p.get('sha256'): return None
    units = [(pp.norm(x['text']), x.get('pdf_pages') or []) for x in d['paragraphs']] + [(pp.norm(table_text(t)), t.get('pdf_pages') or []) for t in d['tables']]
    return {'source': d.get('source'), 'units': units, 'tables': d.get('tables') or []}   # tables (label, caption, rows) for the cell check of table_cells_check (JP, 2026-12-11)


def find_quote(tc, quote, min_frag=18, hint_page=None):
    """Like pdf_pages.find_quote, in the transformed copy: every '...' fragment must be inside one paragraph or table, or run across two neighbouring ones.
    Returns {'found', 'pages'} with the PDF pages of the A3 map (empty when the matching paragraph has no mapped page)."""
    frags = [f.strip() for f in re.split(r'\.{3}|…|\[\.\.\.\]', quote or '') if len(pp.norm(f)) >= min_frag] or [quote or '']
    pages = set(); U = tc['units']
    for f in frags:
        k = pp.norm(f)
        if not k: return {'found': False, 'pages': []}
        hit = [i for i, (u, _) in enumerate(U) if k in u] or [i for i in range(len(U) - 1) if k in U[i][0] + U[i + 1][0]]
        if not hit: return {'found': False, 'pages': []}
        best = next((i for i in hit if hint_page in (U[i][1] or [])), hit[0])   # a sentence found twice (abstract and body) takes the place on the cited page
        pages.update(U[best][1] or (U[best + 1][1] if best + 1 < len(U) and k not in U[best][0] else []))
    return {'found': True, 'pages': sorted(pages)}


def number_pages(tc, tok):
    """PDF pages (A3 map) of the paragraphs and tables of the transformed copy that contain a number token, matched as stage 2 matches the PDF text (pdf_pages.norm,
    substring). None when the copy does not have it; [] when it has it only in unmapped paragraphs."""
    k = pp.norm(tok); hits = [pg for u, pg in tc['units'] if k and k in u]
    return None if not hits else sorted({x for pg in hits for x in pg})


# ---------------------------------------------------------------- main
def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('fetch', 'normalize', 'tablecheck', 'show'): print(__doc__); sys.exit(1)
    sel = [a[i + 1] for i, x in enumerate(a) if x == '--paper' and i + 1 < len(a)]
    if a[0] == 'show':
        for f in sorted(STORE.glob('*/transformed_copy.json')):
            m = json.loads(f.read_text(encoding='utf-8')); nz = f.parent / 'transformed_copy_normalized.json'
            s = json.loads(nz.read_text(encoding='utf-8'))['stats'] if nz.exists() and m.get('source') else {}
            print(f"{m['paper'][:48]:48} {str(m.get('source')):14} {s.get('paragraphs', '-'):>4} paras {s.get('mapped_share', '-'):>5} mapped {s.get('tables', '-'):>3} tables ({s.get('tables_image_only', '-')} image) | {m.get('licence', '')[:40]} | {m.get('version', '')}")
        return
    t0 = time.time(); rows = papers(sel)
    if a[0] == 'tablecheck':
        allr = []
        for ck, run, p, pdf, a1 in rows:
            if not (STORE / ck / 'transformed_copy_normalized.json').exists(): print(f'{ck}: no transformed copy'); continue
            r = table_check(ck, pdf); allr += r
            for x in r: print(f"{ck[:40]:40} p{x['pdf_page']:<3} {x['label']:10} PDF lines {x['pdf_lines']:>4} (find_tables {x['pdf_find_tables_rows']})  copy rows {str(x['copy_rows']):>4}, {x['copy_rows_on_pdf_page']} on the PDF page  {x['result']} | by count: {x['line_count_result']}")
        if '--out' in a: Path(a[a.index('--out') + 1]).write_text(json.dumps(allr, indent=1, ensure_ascii=False), encoding='utf-8')
        return
    for i, (ck, run, p, pdf, a1) in enumerate(rows):
        res = fetch_one(ck, run, p, pdf, a1, '--force' in a) if a[0] == 'fetch' else renormalize(ck, pdf) if (STORE / ck / 'transformed_copy.json').exists() else 'not fetched'
        print(f'{i + 1}/{len(rows)} {ck[:50]}: {res} ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__': main()
