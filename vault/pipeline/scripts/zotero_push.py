#!/usr/bin/env python3
"""Adds every record that JP marked include to the shared Zotero folder (JP, 2026-12-09).

  python3 zotero_push.py            dry run: lists what would be added, changes nothing
  python3 zotero_push.py --apply    adds the items
  python3 zotero_push.py pdfs [--apply] [--max N] [--serp]   attaches PDFs to the JP include items that have none (JP, 2026-12-10); without --apply it only counts them
        --serp: also search Google Scholar through SerpAPI (one paid search per paper, key SERP_API_Key) for papers on the manual list not yet tried that way; not used in the weekly run

PDFs: the free routes of find_pdfs.py (preprint-server links, Unpaywall, OpenAlex, Semantic Scholar, Europe PMC, the DOI landing page, arXiv title search; no SerpAPI, no pirate sources),
then fetchpdf on the papers they missed (find_pdfs.py step 1b, JP 2026-12-11: PubMed Central XML, Crossref, Internet Archive Scholar, Zenodo, UMD library access; XML or HTML full text
becomes a PDF marked as not the publisher's, and the XML or HTML is kept in ~/.cache/lives-bench/zotero-pdfs/fulltext).
Each paper is tried once. Found PDFs are saved in ~/.cache/lives-bench/zotero-pdfs/pdfs/ and uploaded to Zotero as a child attachment of the item (group file storage).
Papers no free route has go to ~/.cache/lives-bench/zotero-pdfs/manual.csv: run "find_pdfs.py manual ~/.cache/lives-bench/zotero-pdfs", save the PDFs to ~/Downloads,
then "find_pdfs.py collect ~/.cache/lives-bench/zotero-pdfs"; the next "zotero_push.py pdfs --apply" (or the weekly run) uploads them.

Include = "yes" in a column "JP: relevant? ..." of any tab of the screening workbook (JP's rule of 2026-12-09: any JP include decision counts).
Target: ZOTERO_LIBRARY_TYPE / ZOTERO_LIBRARY_ID / ZOTERO_COLLECTION_KEY in ~/.config/lives-ai-raters/.env
(OASIS Lab group 2451508, collection SysRev-LLMApp ZTFUBDZ7), with ZOTERO_API_KEY.
A record is skipped when the folder already has an item with the same DOI or the same title (letters and digits only, case ignored).
Metadata (type, authors, date, venue, abstract) comes from OpenAlex by DOI, else by title; without a match the item gets the sheet's title, DOI and URL only.
Every new item gets the tags "LIVES: JP include" and "LIVES tab: <tab name>". Nothing is deleted or changed in Zotero or in the sheet.
"""
import json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheets_push as SP
from pyzotero import zotero

norm = lambda t: re.sub(r'[^a-z0-9]', '', (t or '').lower())
ndoi = lambda d: re.sub(r'^https?://(dx\.)?doi\.org/', '', (d or '').strip().lower())
TYPES = {'preprint': 'preprint', 'article': 'journalArticle', 'review': 'journalArticle', 'book-chapter': 'bookSection', 'dissertation': 'thesis'}


def jp_includes(sh):
    out = {}
    for tab in sh.ids:
        r = sh.S.get(f"{SP.API}/values/" + urllib.parse.quote(f"'{tab}'!A1:BZ"), params={'majorDimension': 'ROWS'})
        if r.status_code != 200: continue
        v = r.json().get('values', [])
        hi = next((i for i, row in enumerate(v[:5]) if any(c.startswith('JP: relevant?') for c in row)), None)
        if hi is None: continue
        h = v[hi]; col = lambda name: next((i for i, c in enumerate(h) if c == name), None)
        j, ti, di, ui = next(i for i, c in enumerate(h) if c.startswith('JP: relevant?')), col('Title'), col('DOI'), col('URL')
        for row in v[hi + 1:]:
            cell = lambda i: row[i].strip() if i is not None and len(row) > i else ''
            if not cell(j).lower().startswith('yes'): continue
            rec = {'title': re.sub(r'^\[[0-9.v]+\]\s*', '', cell(ti)), 'doi': ndoi(cell(di)), 'url': cell(ui), 'tabs': [tab]}
            key = rec['doi'] or norm(rec['title'])
            if not key: continue
            if key in out: out[key]['tabs'] = sorted(set(out[key]['tabs'] + [tab]))
            else: out[key] = rec
    return list(out.values())


def openalex(rec):
    key = os.environ.get('OPENALEX_API_KEY', ''); q = f'&api_key={key}' if key else ''
    try:
        if rec['doi']:
            return json.load(urllib.request.urlopen(f"https://api.openalex.org/works/doi:{urllib.parse.quote(rec['doi'])}?{q[1:]}", timeout=30))
        rs = json.load(urllib.request.urlopen('https://api.openalex.org/works?per-page=1&search=' + urllib.parse.quote(re.sub(r'[^A-Za-z0-9 ]', ' ', rec['title'])) + q, timeout=30))['results']
        return rs[0] if rs and norm(rs[0].get('title')) == norm(rec['title']) else None
    except Exception:
        return None


def item(z, rec, w):
    t = TYPES.get((w or {}).get('type'), 'journalArticle')
    it = z.item_template(t)
    it['title'] = (w or {}).get('title') or rec['title']
    if 'DOI' in it: it['DOI'] = rec['doi'] or ndoi((w or {}).get('doi'))
    elif rec['doi'] or (w or {}).get('doi'): it['extra'] = 'DOI: ' + (rec['doi'] or ndoi(w.get('doi')))
    it['url'] = rec['url'] or (f"https://doi.org/{it.get('DOI')}" if it.get('DOI') else '')
    if w:
        it['creators'] = [{'creatorType': 'author', 'name': a['author']['display_name']} for a in w.get('authorships', [])[:50]]
        it['date'] = w.get('publication_date') or ''
        venue = ((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''
        for f in ('publicationTitle', 'repository', 'university'):
            if f in it: it[f] = venue; break
        inv = w.get('abstract_inverted_index') or {}
        it['abstractNote'] = ' '.join(x for _, x in sorted((p, word) for word, ps in inv.items() for p in ps))
    it['tags'] = [{'tag': 'LIVES: JP include'}] + [{'tag': f'LIVES tab: {tab}'} for tab in rec['tabs']]
    it['collections'] = [os.environ['ZOTERO_COLLECTION_KEY']]
    return it


PDF_DIR = Path.home() / '.cache/lives-bench/zotero-pdfs'
idoi = lambda i: ndoi(i['data'].get('DOI') or (re.search(r'DOI:\s*(\S+)', i['data'].get('extra', '')) or [None, ''])[1])


def yr(i):
    m = re.search(r'\d{4}', i['data'].get('date') or ''); return m.group(0) if m else ''


def has_pdf(z, i):
    return i['meta'].get('numChildren', 0) > 0 and any(c['data'].get('contentType') == 'application/pdf' for c in z.children(i['key']))


def pdfs(apply, max_n, serp=False):
    sys.argv, argv = sys.argv[:1], sys.argv   # find_pdfs reads sys.argv at import
    import find_pdfs as FP
    sys.argv = argv; F = FP.F
    SP.load_env(); F.load_env(); e = os.environ
    z = zotero.Zotero(e['ZOTERO_LIBRARY_ID'], e['ZOTERO_LIBRARY_TYPE'], e['ZOTERO_API_KEY'])
    have = z.everything(z.collection_items_top(e['ZOTERO_COLLECTION_KEY']))
    recs = jp_includes(SP.Sheet(SP.session())); rd = {r['doi'] for r in recs} - {''}; rt = {norm(r['title']) for r in recs}
    inc = [i for i in have if (idoi(i) and idoi(i) in rd) or norm(i['data'].get('title')) in rt]
    need = [i for i in inc if not has_pdf(z, i)]
    print(f'JP include items in the folder: {len(inc)}; without a PDF: {len(need)}')
    if not apply: print('dry run: nothing searched or uploaded (add --apply)'); return
    (PDF_DIR / 'pdfs').mkdir(parents=True, exist_ok=True); F.PDFS = PDF_DIR
    rows = FP.load_state(PDF_DIR); key = lambda doi, title: doi or 'title:' + norm(title)
    byk = {key(r['DOI'], r['Title']): r for r in rows}
    for i in need:   # each paper is tried once; manual ones wait for find_pdfs.py manual and collect
        k = key(idoi(i), i['data'].get('title'))
        if k not in byk:
            r = {**{f: '' for f in FP.FIELDS}, 'DOI': idoi(i), 'Title': re.sub(r'\s+', ' ', i['data'].get('title') or '').strip(), 'Year': yr(i), 'status': 'todo'}
            rows.append(r); byk[k] = r
    tried = 0
    for i in need:
        r = byk[key(idoi(i), i['data'].get('title'))]
        if r['status'] != 'todo' or tried >= max_n: continue
        tried += 1; p = FP.paper(r); m = F.lookup(p)
        b, name, u, fails = F.try_missing(p, 2)
        nm = F.make_name(p, m) if b else ''; why = F.name_problem(nm) if b else ''
        if b and not why:
            (PDF_DIR / 'pdfs' / nm).write_bytes(b); r.update(status='found', source=name, file=nm, note='')
        else:
            r.update(status='manual', landing_url=i['data'].get('url') or (f'https://doi.org/{r["DOI"]}' if r['DOI'] else ''), note=(why or ' | '.join(fails))[:300])
        print(f'{tried}. {r["status"]:7} {r["Title"][:70]}', flush=True); FP.save_state(PDF_DIR, rows)
    # fetchpdf on the papers the free routes missed, once per paper (JP 2026-12-11): find_pdfs.py step 1b, XML or HTML full text kept in PDF_DIR/fulltext
    fp = [byk[key(idoi(i), i['data'].get('title'))] for i in need]
    fp = [r for r in fp if r['status'] == 'manual' and r['DOI'] and 'fetchpdf-tried' not in r['note']]
    if fp:
        meta = {r['DOI']: F.lookup(FP.paper(r)) for r in fp}
        for r in fp: r['status'] = 'todo-serp'   # the status fetchpdf_step works on
        FP.fetchpdf_step(PDF_DIR, rows, meta)
        for r in fp:
            if r['status'] == 'todo-serp': r['status'] = 'manual'
            if r['status'] == 'manual': r['note'] = ('fetchpdf-tried; ' + r['note'])[:300]
        FP.save_state(PDF_DIR, rows)
    if serp:   # Google Scholar through SerpAPI for the manual list, once per paper (JP, 2026-12-10)
        skey = FP.serp_key(); used = 0
        for i in need:
            r = byk[key(idoi(i), i['data'].get('title'))]
            if r['status'] != 'manual' or 'serp-tried' in r['note'] or not r['Title']: continue
            used += 1; p = FP.paper(r); links = []
            try: urls = F.serp_urls(p, skey)
            except Exception as ex: urls = []; links.append(f'SerpAPI failed ({type(ex).__name__})')
            for u in urls[:6]:
                try: b, _ = F.http(u, binary=True, headers={'Accept': 'application/pdf,*/*'})
                except Exception: links.append(u); continue
                ok, _w = F.verify(b, p)
                if ok:
                    nm = F.make_name(p, F.lookup(p))
                    if not F.name_problem(nm): (PDF_DIR / 'pdfs' / nm).write_bytes(b); r.update(status='found', source='Google Scholar via SerpAPI', file=nm); break
                links.append(u)
            if r['status'] == 'manual': r['scholar_links'] = ' '.join(x for x in links if x.startswith('http')); r['note'] = ('serp-tried; ' + r['note'])[:300]
            print(f'serp {used}. {r["status"]:7} {r["Title"][:70]}', flush=True); FP.save_state(PDF_DIR, rows)
        print(f'SerpAPI searches used: {used}')
    up = fail = 0
    for i in need:
        r = byk[key(idoi(i), i['data'].get('title'))]
        if r['status'] not in ('found', 'collected') or not (PDF_DIR / 'pdfs' / r['file']).exists(): continue
        res = z.attachment_simple([str(PDF_DIR / 'pdfs' / r['file'])], i['key'])
        if res.get('success') or res.get('unchanged'): r['status'] = 'in-zotero'; up += 1
        else: r['note'] = ('upload failed: ' + str(res.get('failure'))[:200]); fail += 1
        FP.save_state(PDF_DIR, rows)
    c = {}
    for i in need: s_ = byk[key(idoi(i), i['data'].get('title'))]['status']; c[s_] = c.get(s_, 0) + 1
    print(f'PDFs: searched {tried}; uploaded to Zotero {up}; upload failures {fail}; still without a PDF {len(need) - up} (by status {c}); manual list {PDF_DIR / "manual.csv"}')


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'pdfs':
        mx = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 200
        return pdfs('--apply' in sys.argv, mx, '--serp' in sys.argv)
    apply = '--apply' in sys.argv; SP.load_env(); e = os.environ
    z = zotero.Zotero(e['ZOTERO_LIBRARY_ID'], e['ZOTERO_LIBRARY_TYPE'], e['ZOTERO_API_KEY'])
    have = z.everything(z.collection_items_top(e['ZOTERO_COLLECTION_KEY']))
    dois = {ndoi(i['data'].get('DOI') or (re.search(r'DOI:\s*(\S+)', i['data'].get('extra', '')) or [None, ''])[1]) for i in have} - {''}
    titles = {norm(i['data'].get('title')) for i in have}
    recs = jp_includes(SP.Sheet(SP.session()))
    new = [r for r in recs if not ((r['doi'] and r['doi'] in dois) or norm(r['title']) in titles)]
    print(f'JP include records (unique): {len(recs)}; already in the folder: {len(recs) - len(new)}; to add: {len(new)}')
    items = []
    for r in new:
        w = openalex(r); time.sleep(0.15); items.append(item(z, r, w))
        print(('  + ' if w else '  + (no OpenAlex match) ') + items[-1]['title'][:100], '|', ', '.join(r['tabs']))
    if not apply: print('dry run: nothing written (add --apply)'); return
    for k in range(0, len(items), 50):
        res = z.create_items(items[k:k + 50])
        print('created', len(res.get('successful', {})), 'failed', len(res.get('failed', {})), res.get('failed') or '')


if __name__ == '__main__': main()
