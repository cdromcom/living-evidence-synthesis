#!/usr/bin/env python3
"""Adds every record that JP marked include to the shared Zotero folder (JP, 2026-12-09).

  python3 zotero_push.py            dry run: lists what would be added, changes nothing
  python3 zotero_push.py --apply    adds the items
  python3 zotero_push.py pdfs [--apply] [--max N] [--serp] [--supplements] [--doi DOI ...]   (--supplements: also write supplement links; off by default since 2026-12-11)
  python3 zotero_push.py pdfs [--apply] [--max N] [--serp] [--doi DOI ...]   PDFs, versions and supplements of the JP include items (JP, 2026-12-10 and 2026-12-11)
        Runs "find_pdfs.py run" on ~/.cache/lives-bench/zotero-pdfs (the DOI cache, PDF routes, step 3 versions, step 4 supplements lists), then for each JP include item:
        uploads a PDF it found; writes the version into Extra ("Latest version DOI: ...", "Preprint (Archive): ...", "Version check (find_pdfs.py): ...", other Extra lines kept);
        adds each code, data and supplement link of the supplements list as a linked-URL attachment titled "Supplement: <source> - <name> (<size>)". Nothing is downloaded from those links.
        A link or line already on the item is not added again. Without --apply the find_pdfs.py steps still run on this computer, and the Zotero changes are printed, not made.
        --max N: at most N papers sent to the PDF routes in this run (default 200). --doi: only these items (repeatable; for tests).
        --serp: also search Google Scholar through SerpAPI (one paid search per paper, key SERP_API_Key) for papers on the manual list not yet tried that way; not used in the weekly run

PDFs: the free routes of find_pdfs.py (preprint-server links, Unpaywall, OpenAlex, Semantic Scholar, Europe PMC, the DOI landing page, arXiv title search; no SerpAPI, no pirate sources),
then fetchpdf on the papers they missed (find_pdfs.py step 1b, JP 2026-12-11: PubMed Central XML, Crossref, Internet Archive Scholar, Zenodo, UMD library access; XML or HTML full text
becomes a PDF marked as not the publisher's, and the XML or HTML is kept in ~/.cache/lives-bench/zotero-pdfs/fulltext).
Each route is tried once per paper (the DOI cache ~/.cache/lives-bench/find_pdfs_doi_cache.json records it; a rate limit or time-out is tried again). Found PDFs are saved in ~/.cache/lives-bench/zotero-pdfs/pdfs/ and uploaded to Zotero as a child attachment of the item (group file storage).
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


PDF_DIR = Path(os.environ['ZOTERO_PDF_DIR']) if os.environ.get('ZOTERO_PDF_DIR') else Path.home() / '.cache/lives-bench/zotero-pdfs'   # env override for scratch test runs (JP, 2026-12-11)
idoi = lambda i: ndoi(i['data'].get('DOI') or (re.search(r'DOI:\s*(\S+)', i['data'].get('extra', '')) or [None, ''])[1])


def yr(i):
    m = re.search(r'\d{4}', i['data'].get('date') or ''); return m.group(0) if m else ''


def has_pdf(z, i):
    return i['meta'].get('numChildren', 0) > 0 and any(c['data'].get('contentType') == 'application/pdf' for c in z.children(i['key']))


SUPP_ON = '--supplements' in sys.argv   # supplement links are written to Zotero only with --supplements (JP, 2026-12-11)
SUPP_KINDS = ('code', 'data', 'data file', 'supplement')   # manifest kinds written to Zotero; publisher main-text links and other cited files are left out
V_LABELS = ('Latest version DOI:', 'Preprint (Archive):', 'Version check (find_pdfs.py):')
HOSTS = {'github.com': 'GitHub', 'gitlab.com': 'GitLab', 'zenodo.org': 'Zenodo', 'osf.io': 'OSF', 'figshare.com': 'figshare', 'datadryad.org': 'Dryad', 'huggingface.co': 'Hugging Face', 'kaggle.com': 'Kaggle', 'codeocean.com': 'Code Ocean', 'physionet.org': 'PhysioNet'}
uurl = lambda u: re.sub(r'^https?://(www\.)?', '', (u or '').strip()).rstrip('/').lower()   # one form of a link for the duplicate check


def version_lines(doi, v):
    """The Extra lines of the version record find_pdfs.py keeps in the DOI cache (JP's rule: cite the published or latest version, keep the older one as Archive)."""
    out = [f"Latest version DOI: {v['latest_doi']}"] if v.get('latest_doi') and v['latest_doi'] != doi else []
    out += [f'Preprint (Archive): {d}' for d in dict.fromkeys(x.strip() for x in (v.get('archive_doi') or '').split(';')) if d]
    if v.get('version_relation'): out.append(f"Version check (find_pdfs.py): {v['version_relation']}")
    return out


def new_extra(old, lines):
    """Old Extra with the find_pdfs.py version lines replaced by the current ones; every other line kept as it was."""
    keep = [l for l in (old or '').splitlines() if not l.startswith(V_LABELS)]
    return '\n'.join(keep + lines).strip()


def supp_title(it):
    u = urllib.parse.urlparse(it['url']); host = u.netloc.lower().removeprefix('www.')
    src = next((v for k, v in HOSTS.items() if host == k or host.endswith('.' + k)), host)
    path = urllib.parse.unquote(u.path).strip('/')
    md = re.match(r'10\.5281/zenodo\.(\d+)|10\.6084/m9\.figshare\.(\d+)|10\.17605/osf\.io/(\w+)', path, re.I) if host == 'doi.org' else None
    if md: return f'Supplement: {("Zenodo", "figshare", "OSF")[[g is not None for g in md.groups()].index(True)]} \u2013 record {next(g for g in md.groups() if g)}'
    m = re.search(r'records?/(\d+)/files/(.+?)(?:/content)?$', path)
    name = m.group(2) if m else (f'record {re.search(r"(\d+)$", path).group(1)}' if src == 'Zenodo' and re.search(r'records?/\d+$', path) else path or host)
    n = it.get('size_bytes'); size = '' if not n else f' ({n / 1e9:.1f} GB)' if n >= 1e9 else f' ({n / 1e6:.1f} MB)' if n >= 1e6 else f' ({max(1, round(n / 1e3))} KB)'
    return f'Supplement: {src} \u2013 {name[:120]}{size}'


def supp_items(e):
    """Code, data and supplement links of the paper's supplements list (DIR/manifests/*.json, written by find_pdfs.py step 4); one entry per link."""
    p = Path(e.get('manifest') or '')
    if not e.get('manifest') or not p.is_file(): return []
    out = {}
    for it in json.loads(p.read_text(encoding='utf-8')).get('items', []):
        if it.get('kind') in SUPP_KINDS and not it['url'].endswith('-'): out.setdefault(uurl(it['url']), it)   # a link ending in a hyphen was cut at a line break in the PDF text; left out
    return list(out.values())


def write_extras(z, i, cache, apply, ckey):
    """Write the version lines into Extra and the supplements as linked-URL attachments of Zotero item i; nothing that is already there is added again."""
    e = cache.get(ckey) or {}; v = e.get('version') or {}; lines = version_lines(idoi(i), v) if v else []
    old = i['data'].get('extra', ''); ex = new_extra(old, lines) if lines else old
    have = {uurl(c['data'].get('url')) for c in (z.everything(z.children(i['key'])) if i['meta'].get('numChildren', 0) else []) if c['data'].get('itemType') == 'attachment' and c['data'].get('url')}
    add = [it for it in supp_items(e) if uurl(it['url']) not in have] if SUPP_ON else []   # off unless --supplements (JP 2026-12-11: the lists mix cited tools with the paper's own code and data)
    new_lines = [l for l in lines if l not in (old or '').splitlines()]
    title = (i['data'].get('title') or '')[:70]
    if ex != old: print(f'  {title}: Extra ' + ('; '.join(new_lines) if new_lines else 'version lines replaced'))
    for it in add: print(f'  {title}: + {supp_title(it)}')
    if not apply: return (ex != old), len(add)
    if ex != old:
        d = z.item(i['key'])['data']; d['extra'] = new_extra(d.get('extra', ''), lines); z.update_item(d)   # read again: the item's version may have changed
    if add:
        tpl = z.item_template('attachment', 'linked_url'); items = []
        for it in add: t = dict(tpl); t.update(title=supp_title(it), url=it['url'], contentType=it.get('content_type') or ''); t.pop('parentItem', None); items.append(t)
        for k in range(0, len(items), 50):
            res = z.create_items(items[k:k + 50], parentid=i['key'])
            if res.get('failed'): print('  supplement links failed:', str(res['failed'])[:200])
    return (ex != old), len(add)


def pdfs(apply, max_n, serp=False, only_dois=()):
    """PDFs, versions and supplements of the JP include items, through find_pdfs.py run (the DOI cache, step 3 versions and step 4 supplements lists, JP 2026-12-11).
    Without --apply: the find_pdfs.py steps run on this computer (PDF folder, DOI cache, supplements lists) and the Zotero changes are printed, not made."""
    sys.argv, argv = sys.argv[:1], sys.argv   # find_pdfs reads sys.argv at import
    import find_pdfs as FP, argparse
    sys.argv = argv
    SP.load_env(); FP.load_env(); e = os.environ
    z = zotero.Zotero(e['ZOTERO_LIBRARY_ID'], e['ZOTERO_LIBRARY_TYPE'], e['ZOTERO_API_KEY'])
    have = z.everything(z.collection_items_top(e['ZOTERO_COLLECTION_KEY']))
    recs = jp_includes(SP.Sheet(SP.session())); rd = {r['doi'] for r in recs} - {''}; rt = {norm(r['title']) for r in recs}
    inc = [i for i in have if (idoi(i) and idoi(i) in rd) or norm(i['data'].get('title')) in rt]
    if only_dois: inc = [i for i in inc if idoi(i) in only_dois]; print('only the items with DOI', ', '.join(only_dois))
    pdf_in = {i['key']: has_pdf(z, i) for i in inc}; need = [i for i in inc if not pdf_in[i['key']]]
    print(f'JP include items in the folder: {len(inc)}; without a PDF: {len(need)}')
    (PDF_DIR / 'pdfs').mkdir(parents=True, exist_ok=True)
    rows = FP.load_state(PDF_DIR); byk = {FP.ck(r): r for r in rows}
    row = lambda i: byk[FP.ck({'DOI': idoi(i), 'Title': re.sub(r'\s+', ' ', i['data'].get('title') or '').strip()})]
    for i in inc:
        r = {**{f: '' for f in FP.FIELDS}, 'DOI': idoi(i), 'Title': re.sub(r'\s+', ' ', i['data'].get('title') or '').strip(), 'Year': yr(i),
             'status': 'in-zotero' if pdf_in[i['key']] else 'todo', 'landing_url': i['data'].get('url') or ''}
        if FP.ck(r) not in byk: rows.append(r); byk[FP.ck(r)] = r
        elif pdf_in[i['key']] and byk[FP.ck(r)]['status'] != 'in-zotero': byk[FP.ck(r)]['status'] = 'in-zotero'   # a PDF was attached in Zotero by hand
    FP.save_state(PDF_DIR, rows)
    # find_pdfs.py run: DOI cache, free routes, fetchpdf, SerpAPI only with --serp, versions, supplements lists (each route tried once per DOI)
    FP.run(argparse.Namespace(out=str(PDF_DIR), input=None, doi=None, cache=str(FP.DOI_CACHE), retry=False, recheck_versions=False, no_manifest=False, serp=serp, serp_cap=40,
                              max_fail=2, no_fetchpdf=False, vault=False, only={FP.ck(row(i)) for i in inc}, max_search=max_n))
    rows = FP.load_state(PDF_DIR); byk = {FP.ck(r): r for r in rows}; cache = FP.load_cache(FP.DOI_CACHE)
    up = fail = 0
    for i in need:
        r = row(i)
        if r['status'] not in ('found', 'collected') or not (PDF_DIR / 'pdfs' / r['file']).exists(): continue
        if not apply: print(f'  {r["Title"][:70]}: + PDF {r["file"]}'); continue
        res = z.attachment_simple([str(PDF_DIR / 'pdfs' / r['file'])], i['key'])
        if res.get('success') or res.get('unchanged'): r['status'] = 'in-zotero'; up += 1
        else: r['note'] = ('upload failed: ' + str(res.get('failure'))[:200]); fail += 1
        FP.save_state(PDF_DIR, rows)
    ne = ns = 0
    for i in inc:   # versions into Extra, supplements as linked-URL attachments (JP 2026-12-11)
        x, n = write_extras(z, i, cache, apply, FP.ck(row(i))); ne += x; ns += n
    c = {}
    for i in need: s_ = row(i)['status']; c[s_] = c.get(s_, 0) + 1
    verb = 'changed' if apply else 'would change (dry run, nothing written to Zotero; add --apply)'
    print(f'PDFs: uploaded to Zotero {up}; upload failures {fail}; still without a PDF {len(need) - up} (by status {c}); manual list {PDF_DIR / "manual.csv"}')
    print(f'Zotero {verb}: Extra of {ne} items; supplement links {ns}')


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'pdfs':
        mx = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 200
        only = [ndoi(sys.argv[k + 1]) for k, x in enumerate(sys.argv) if x == '--doi']
        return pdfs('--apply' in sys.argv, mx, '--serp' in sys.argv, only)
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
