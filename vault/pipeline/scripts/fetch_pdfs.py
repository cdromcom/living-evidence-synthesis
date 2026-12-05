#!/usr/bin/env python3
"""Get PDFs for candidate papers with as little manual work as possible (JP, 2026-12-01).

  python3 fetch_pdfs.py get LIST [--out DIR]     LIST = a CSV (columns DOI, Title, Authors, Year; the candidate tabs exported as CSV work) or a text file with one DOI per line.
                                                 Tries, in order: arXiv, OpenAlex open-access locations, Europe PMC (PMC full text), Unpaywall (only if UNPAYWALL_EMAIL is set in .env).
                                                 Saves the PDFs as "<First author> et al. - <year> - <title>.pdf" in DIR (default ~/Documents/sysrevMA/pdfs-staging), writes pdf_status.csv, and
                                                 pdfs_to_get_by_hand.html: one page with a link for each paper that has no open copy (click, download, done).
  python3 fetch_pdfs.py adopt FOLDER [--out DIR] PDFs that you downloaded by hand (for example in ~/Downloads) are matched to the list by the DOI printed in the PDF or by its title, renamed the same way
                                                 and moved to DIR after you answer y or n for each match. Nothing is moved without your yes.
  python3 fetch_pdfs.py status                   counts from pdf_status.csv

Keys: read from the .env file ~/.config/lives-ai-raters/.env (also pipeline/.env, the vault's .env or ~/.env), never printed: OPENALEX_API_KEY (optional), UNPAYWALL_EMAIL (optional; your own email, sent to Unpaywall only if you set it), LENS_API_KEY (used by the database searches).
The PDFs in DIR are what you import into the Obsidian vault folder pdfs."""
import csv, html, json, os, re, shutil, sys, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
DEF_OUT = Path.home() / 'Documents/sysrevMA/pdfs-staging'


def load_env():
    for p in (Path.home() / '.config/lives-ai-raters/.env', HERE.parent / '.env', HERE.parents[1] / '.env', Path.home() / '.env'):
        if p.exists():
            for line in p.read_text(encoding='utf-8', errors='ignore').splitlines():
                m = re.match(r'\s*(?:export\s+)?([A-Z0-9_]+)\s*=\s*(.*?)\s*$', line)
                if m and not line.lstrip().startswith('#'): os.environ.setdefault(m.group(1), m.group(2).strip('"\''))


def norm_doi(d):
    d = (d or '').strip().lower(); d = re.sub(r'^(https?://(dx\.)?doi\.org/|doi:)', '', d); return d


def get(url, binary=False, timeout=40):
    req = urllib.request.Request(url, headers={'User-Agent': 'LIVES-pdf-fetch/1.0 (research use)'})
    with urllib.request.urlopen(req, timeout=timeout) as r: b = r.read(150_000_000)
    return b if binary else b.decode('utf-8', 'ignore')


def is_pdf(b): return b[:5] == b'%PDF-' and len(b) > 20_000


def file_name(row):
    au = (row.get('Authors') or '').split(',')[0].strip(); last = au.split()[-1] if au else 'Unknown'; yr = re.search(r'(20\d\d|19\d\d)', str(row.get('Year') or '')); yr = yr.group(1) if yr else 'n.d.'
    t = re.sub(r'[\\/:*?"<>|]', '', (row.get('Title') or 'untitled')).strip(); t = re.sub(r'\s+', ' ', t)[:110]
    return f'{last} et al. - {yr} - {t}.pdf'


def candidates_for(doi):
    """URLs that may give a PDF for this DOI, with a label for the source."""
    out = []; m = re.match(r'10\.48550/arxiv\.(.+)$', doi)
    if m: out.append(('arXiv', f'https://arxiv.org/pdf/{m.group(1)}'))
    try:
        key = os.environ.get('OPENALEX_API_KEY'); u = f'https://api.openalex.org/works/doi:{urllib.parse.quote(doi)}' + (f'?api_key={key}' if key else '')
        w = json.loads(get(u))
        locs = ([w.get('best_oa_location')] if w.get('best_oa_location') else []) + (w.get('locations') or [])
        for L in locs:
            if L and L.get('pdf_url'): out.append(('OpenAlex open access', L['pdf_url']))
        ids = w.get('ids') or {}
        if ids.get('pmcid'): out.append(('Europe PMC', f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={ids['pmcid'].rsplit('/', 1)[-1]}&blobtype=pdf"))
    except Exception: pass
    em = os.environ.get('UNPAYWALL_EMAIL')
    if em:
        try:
            w = json.loads(get(f'https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email={urllib.parse.quote(em)}'))
            for L in ([w.get('best_oa_location')] if w.get('best_oa_location') else []) + (w.get('oa_locations') or []):
                if L and L.get('url_for_pdf'): out.append(('Unpaywall', L['url_for_pdf']))
        except Exception: pass
    seen = set(); return [(a, b) for a, b in out if not (b in seen or seen.add(b))]


def read_list(path):
    p = Path(path)
    if p.suffix.lower() == '.csv':
        csv.field_size_limit(10 ** 9); rows = list(csv.DictReader(open(p, encoding='utf-8-sig'))); out = []
        for r in rows:
            if not r.get('DOI'): continue
            if r.get('JP: relevant? (yes/no)', 'yes').strip().lower() == 'no': continue
            out.append({'DOI': norm_doi(r['DOI']), 'Title': r.get('Title', ''), 'Authors': r.get('Authors', ''), 'Year': r.get('Year', '')})
        return out
    return [{'DOI': norm_doi(l), 'Title': norm_doi(l).replace('/', '_'), 'Authors': '', 'Year': ''} for l in p.read_text().splitlines() if l.strip()]


def cmd_get(lst, out):
    load_env(); out = Path(out); out.mkdir(parents=True, exist_ok=True); rows = read_list(lst); res = []
    for i, r in enumerate(rows, 1):
        name = file_name(r); dest = out / name
        if dest.exists(): res.append({**r, 'status': 'already there', 'source': '', 'file': name}); continue
        got = None
        for src, url in candidates_for(r['DOI']):
            try: b = get(url, True)
            except Exception: continue
            if is_pdf(b): dest.write_bytes(b); got = src; break
            time.sleep(0.3)
        res.append({**r, 'status': 'downloaded' if got else 'not open access (get by hand)', 'source': got or '', 'file': name if got else ''}); print(f'{i}/{len(rows)} {res[-1]["status"]}: {r["Title"][:70]}', flush=True)
        time.sleep(0.5)
    with open(out / 'pdf_status.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['DOI', 'Title', 'Authors', 'Year', 'status', 'source', 'file']); w.writeheader(); w.writerows(res)
    todo = [r for r in res if r['status'].startswith('not open')]
    li = ''.join(f'<li><a href="https://doi.org/{html.escape(r["DOI"])}" target="_blank">{html.escape(r["Title"][:140])}</a> <small>({html.escape(r["DOI"])})</small></li>' for r in todo)
    (out / 'pdfs_to_get_by_hand.html').write_text(f'<meta charset=utf-8><title>PDFs to get by hand</title><h2>{len(todo)} papers without an open copy</h2><p>Click each link (use your library proxy if needed), save the PDF in Downloads, then run: python3 fetch_pdfs.py adopt ~/Downloads</p><ol>{li}</ol>', encoding='utf-8')
    n = sum(r['status'] == 'downloaded' for r in res); print(f'{n} downloaded, {len(res) - n - len(todo)} already there, {len(todo)} to get by hand: {out}/pdfs_to_get_by_hand.html')


def pdf_text_and_title(p):
    import fitz
    d = fitz.open(p); txt = ''.join(d[i].get_text() for i in range(min(2, len(d)))); t = (d.metadata or {}).get('title') or ''; d.close(); return txt, t


def cmd_adopt(folder, out):
    from rapidfuzz import fuzz
    out = Path(out); st = out / 'pdf_status.csv'
    if not st.exists(): print('Run get first (no pdf_status.csv).'); return
    rows = list(csv.DictReader(open(st, encoding='utf-8'))); todo = [r for r in rows if r['status'].startswith('not open')]; moved = 0
    for p in sorted(Path(folder).expanduser().glob('*.pdf')):
        if (out / p.name).exists(): continue
        import pdf_kind
        try: deck, why = pdf_kind.is_slide_deck(p)
        except Exception: deck, why = False, []
        if deck: print('skipped, slide deck:', p.name, '(' + '; '.join(why) + ')'); continue   # JP 2026-12-05
        try: txt, mt = pdf_text_and_title(p)
        except Exception: continue
        low = txt.lower(); best = None
        for r in todo:
            if r['DOI'] and r['DOI'] in low: best = (r, 'DOI printed in the PDF'); break
        if not best:
            sc = [(max(fuzz.partial_ratio(r['Title'].lower()[:120], low[:4000]), fuzz.ratio(r['Title'].lower(), mt.lower())), r) for r in todo]
            if sc: s, r = max(sc, key=lambda x: x[0]); best = (r, f'title match {s:.0f}%') if s >= 88 else None
        if not best: continue
        r, why = best; name = file_name(r)
        if input(f'{p.name}\n  looks like: {r["Title"][:100]} ({why}). Move as "{name}"? [y/n] ').strip().lower() == 'y':
            shutil.move(str(p), str(out / name)); r['status'] = 'downloaded'; r['source'] = 'by hand'; r['file'] = name; moved += 1; todo.remove(r)
    with open(st, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['DOI', 'Title', 'Authors', 'Year', 'status', 'source', 'file']); w.writeheader(); w.writerows(rows)
    print(f'{moved} PDFs adopted; {len(todo)} still to get.')
    print('NEXT (new files): python3 pipeline/scripts/tidy_new_papers.py turns Word files into PDFs and gives every PDF the standard name (find_supp_mat.py scan runs it too). NEXT (supplementary materials): ask JP the questions that `python3 pipeline/scripts/find_supp_mat.py start` prints (which reports, automatic download, Brave sites, large repositories); then run that command with --go.')


def main(a):
    if not a or a[0] not in ('get', 'adopt', 'status'): print(__doc__); return
    opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d); out = opt('--out', str(DEF_OUT))
    if a[0] == 'get': cmd_get(a[1], out)
    elif a[0] == 'adopt': cmd_adopt(a[1], out)
    else:
        rows = list(csv.DictReader(open(Path(out) / 'pdf_status.csv', encoding='utf-8'))); import collections; print(dict(collections.Counter(r['status'] for r in rows)))


if __name__ == '__main__': main(sys.argv[1:])
