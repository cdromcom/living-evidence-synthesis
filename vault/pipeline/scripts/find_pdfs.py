#!/usr/bin/env python3
"""Find the PDFs of papers given DOIs (or DOI and title), step by step from the free routes to the manual one, and prepare their upload to a Google Drive folder (JP, 2026-12-04).

  python3 find_pdfs.py run INPUT --out DIR [--folder NAME_OR_ID] [--serp-cap 40] [--max-fail 2] [--no-fetchpdf] [--no-serp] [--vault]
        INPUT is a CSV with a DOI column (Title and Year columns are optional), a text file with one DOI per line, or several --doi values.
        Step 1: free sources, in order: preprint-server URL patterns, Unpaywall, OpenAlex locations, Semantic Scholar, Europe PMC, the DOI landing page, arXiv title search.
        Step 1b: fetchpdf (pip package, JP 2026-12-10) on the papers step 1 missed: more sources (PubMed Central XML, Crossref, Internet Archive Scholar, Zenodo), UMD library access where
        `fetchpdf fetchcookies` was set up, and a check that the file is the right paper. Full-text XML or HTML is turned into a PDF (marked inside as not the publisher's PDF), and the XML or
        HTML is kept in DIR/fulltext under the same name. Skip with --no-fetchpdf. fetchpdf reads its keys from ~/.env.local, a link to ~/.config/lives-ai-raters/.env.
        Step 2: Google Scholar through SerpAPI (one search per paper that step 1 missed, up to --serp-cap; key SERP_API_Key in ~/.config/lives-ai-raters/.env); the [PDF] links beside the results are downloaded and checked.
        Step 3: papers still missing go to DIR/manual.csv with their web page link and the Scholar result links that did not download, for a Claude Chrome step (click the PDF link on the page) or for JP.
  python3 find_pdfs.py weekly --since YYYYMMDD_HHMMSS [--out DIR] [--decisions include[,maybe]] [--serp-cap 20]
        The PDF step of the Tuesday job (daily_candidates_run.sh): the papers screened in that run with Decision include, through every step of run.
        DIR defaults to ~/.cache/lives-bench/screening/pdfs/weekly; one state.csv for all weeks, so a paper found once is never fetched again.
  python3 find_pdfs.py manual DIR [--dry-run]      open the web pages of the missing papers in one new Brave window (JP downloads each PDF to ~/Downloads)
  python3 find_pdfs.py collect DIR [--downloads ~/Downloads]   take the new PDFs from Downloads, match each to a missing paper (the paper's DOI or title is on page 1 or 2), rename it "Author - Year - Title.pdf", move it into DIR/pdfs
  python3 find_pdfs.py drive-plan DIR --folder NAME_OR_ID      write DIR/upload_plan.json (file reference, name, parent folder id; files over 6.5 MB get a smaller copy); a Claude session uploads it, see below
  python3 find_pdfs.py status DIR                  counts by status

Folders (the SysRev LLMApp Drive tree, '01 - Search and Screening / Candidate PDFs'): elicit, arxiv, preprint, db, import (To import into the vault pdfs folder), candidate-pdfs. Any other value is taken as a Drive folder id.
Why upload is a separate Claude step: this computer has no Drive credentials; only the Drive connector inside a Claude session can write to Drive. For each entry of upload_plan.json call create_file with title=name, parentId=parent, mimeType application/pdf, base64Content=ref (the "sha256:<hex>:<absolute path>" file reference form), then check the folder listing for each name.
--vault also copies the PDFs to ~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers (not tracked by git). No pirate sources are used."""
import argparse, csv, hashlib, json, os, re, shutil, subprocess, sys, time, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.argv, _argv = sys.argv[:1], sys.argv
import fetch_pdfs_more as F
sys.argv = _argv

FOLDERS = {'elicit': '1sYiHxJKcH9_4WLVwA-uHIfx9L4SY377I', 'arxiv': '1nJsowiv6dT3QTVa9c1O0wZxsOdu1vA8j', 'preprint': '1F_-KapO4HkeU0JdQCXqRJRTMegEcc-Io',
           'db': '1gqlGYGTKhSKuP2jGT7WX2LxZP2Vp1-sR', 'import': '1gWjWbMqNNdLLYfclWRBg-v0QH21ZZWGM', 'candidate-pdfs': '1OyOI16emHYoqSkgyCFrF7P0CQzOex1YX'}
VAULT = Path.home() / 'Documents/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers'
FIELDS = ['DOI', 'Title', 'Year', 'status', 'source', 'file', 'landing_url', 'scholar_links', 'note']
MAX_MB = 6.5


def read_input(a):
    rows = []
    for d in a.doi or []: rows.append({'DOI': d})
    if a.input:
        p = Path(a.input)
        if p.suffix.lower() == '.csv':
            for r in csv.DictReader(open(p, encoding='utf-8-sig')):
                k = {x.lower(): x for x in r}
                rows.append({'DOI': r.get(k.get('doi', ''), ''), 'Title': r.get(k.get('title', ''), ''), 'Year': r.get(k.get('year', ''), '')})
        else: rows += [{'DOI': l.strip()} for l in p.read_text().splitlines() if l.strip() and not l.startswith('#')]
    out, seen = [], set()
    for r in rows:
        d = F.norm_doi(r.get('DOI'))
        if not d or d in seen: continue
        seen.add(d); out.append({'DOI': d, 'Title': re.sub(r'\s+', ' ', r.get('Title') or '').strip(), 'Year': (r.get('Year') or '').strip()})
    return out


def load_state(out):
    p = out / 'state.csv'
    return list(csv.DictReader(open(p, encoding='utf-8'))) if p.exists() else []


def save_state(out, rows):
    with open(out / 'state.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    man = [r for r in rows if r['status'] in ('manual', 'scholar-links')]
    with open(out / 'manual.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(man)


def paper(r):
    """The dict the sources of fetch_pdfs_more.py expect."""
    return {'tab': 'x', 'DOI': r['DOI'], 'Title': r['Title'], 'Year': r['Year'], 'ListAuthors': '', 'SourceId': '', 'URL': r.get('landing_url') or f'https://doi.org/{r["DOI"]}', 'file': '', 'source': ''}


def serp_key():
    m = re.search(r'^SERP_API_Key\s*=\s*(.+?)\s*$', (Path.home() / '.config/lives-ai-raters/.env').read_text(), re.M)
    return m.group(1).strip('"').strip("'") if m else ''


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


def fetchpdf_step(out, rows, meta):
    """Run fetchpdf on the papers still missing; keep what it finds under the standard name, and keep any XML or HTML full text in DIR/fulltext."""
    todo = [r for r in rows if r['status'] == 'todo-serp']
    if not todo: return
    if not shutil.which('fetchpdf'): print('fetchpdf is not installed (pip install fetchpdf); step 1b skipped', flush=True); return
    fd = out / 'fetchpdf'; fd.mkdir(exist_ok=True); (out / 'fulltext').mkdir(exist_ok=True)
    with open(fd / 'input.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['DOI']); w.writerows([[r['DOI']] for r in todo])
    t0 = time.strftime('%H:%M:%S'); print(f'step 1b: fetchpdf on {len(todo)} papers, start {t0}', flush=True)
    with open(fd / 'results.jsonl', 'w') as so, open(fd / 'log.txt', 'w') as se:
        subprocess.run(['fetchpdf', '--csv', str(fd / 'input.csv'), '--doi-column', 'DOI', '--output-dir', str(fd / 'files'), '--workers', '4', '--json'], stdout=so, stderr=se)
    res = {}
    for l in open(fd / 'results.jsonl'):
        try: x = json.loads(l)
        except ValueError: continue
        if x.get('success') and x.get('path'): res[F.norm_doi(x['doi'])] = x
    got = 0
    for r in todo:
        x = res.get(r['DOI'])
        if not x: continue
        p = paper(r); nm = F.make_name(p, meta.get(r['DOI'])); why = F.name_problem(nm)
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
    save_state(out, rows); print(f'step 1b: fetchpdf found {got} of {len(todo)}, {t0} to {time.strftime("%H:%M:%S")}; its log: {fd / "log.txt"}', flush=True)


def run(a):
    F.load_env(); out = Path(a.out).expanduser(); (out / 'pdfs').mkdir(parents=True, exist_ok=True); F.PDFS = out
    rows = {r['DOI']: r for r in load_state(out)}; t0 = time.time()
    for r in read_input(a):
        if r['DOI'] not in rows: rows[r['DOI']] = {**{k: '' for k in FIELDS}, **r, 'status': 'todo'}
    rows = list(rows.values()); meta = {}
    for r in rows:   # fill title and year, and keep the author list for the file name
        if r['status'] in ('found', 'collected'): continue
        m = F.lookup(paper(r)); meta[r['DOI']] = m
        if not r['Title']: r['Title'] = re.sub(r'\s+', ' ', m.get('title') or '').strip()
        if not r['Year'] and m.get('year'): r['Year'] = str(m['year'])
    # step 1: free sources
    for i, r in enumerate(rows, 1):
        if r['status'] in ('found', 'collected'): continue
        p = paper(r)
        if not p['Title']: r['status'] = 'manual'; r['note'] = 'no title found for this DOI'; continue
        b, name, u, fails = F.try_missing(p, a.max_fail)
        why = F.name_problem(F.make_name(p, meta.get(r['DOI']))) if b else ''
        if why:
            r.update(status='dropped-name', note=why + '; dropped'); print(f'{i}/{len(rows)} DROPPED ({why}): {r["Title"][:60]}', flush=True); save_state(out, rows); continue
        if b:
            nm = F.make_name(p, meta.get(r['DOI'])); (out / 'pdfs' / nm).write_bytes(b); r.update(status='found', source=name, file=nm, note=''); print(f'{i}/{len(rows)} FOUND via {name}: {nm[:70]}', flush=True)
        else: r['status'] = 'todo-serp'; r['note'] = ' | '.join(fails)[:300]; print(f'{i}/{len(rows)} not found by free sources: {r["Title"][:60]}', flush=True)
        save_state(out, rows)
    # step 1b: fetchpdf
    if not a.no_fetchpdf: fetchpdf_step(out, rows, meta)
    # step 2: Google Scholar through SerpAPI
    key = '' if a.no_serp else serp_key(); used = 0
    for r in rows:
        if r['status'] != 'todo-serp': continue
        p = paper(r); links = []
        if key and used < a.serp_cap:
            used += 1
            try: urls = F.serp_urls(p, key)
            except Exception as e: urls = []; r['note'] += f' | SerpAPI failed ({type(e).__name__})'
            for u in urls[:6]:
                try: b, _ = F.http(u, binary=True, headers={'Accept': 'application/pdf,*/*'})
                except Exception: links.append(u); continue
                ok, w = F.verify(b, p)
                why = F.name_problem(F.make_name(p, meta.get(r['DOI']))) if ok else ''
                if why: r.update(status='dropped-name', note=why + '; dropped'); break
                if ok:
                    nm = F.make_name(p, meta.get(r['DOI'])); (out / 'pdfs' / nm).write_bytes(b); r.update(status='found', source='Google Scholar via SerpAPI', file=nm); break
                links.append(u)
        if r['status'] not in ('found', 'dropped-name'):
            r['status'] = 'scholar-links' if links else 'manual'; r['scholar_links'] = ' '.join(links)
            r['landing_url'] = r['landing_url'] or f'https://doi.org/{r["DOI"]}'
        save_state(out, rows)
    if a.vault: vault_copy(out)
    c = {}
    for r in rows: c[r['status']] = c.get(r['status'], 0) + 1
    print(f'done in {time.time() - t0:.0f} s; SerpAPI searches used {used}; status {c}; missing list: {out / "manual.csv"}')


def weekly(a):
    """The PDF step of the Tuesday job (JP 2026-12-11): the papers screened in this run (rows_*.json written at or after --since) whose
    Decision is in --decisions, through every step of run (free sources, fetchpdf, Google Scholar). Missing papers wait in DIR/manual.csv."""
    cand = Path(os.environ.get('LIVES_CANDIDATE_DIR') or Path.home() / '.cache/lives-bench/screening/daily'); want = set(a.decisions.split(','))
    rows, seen = [], set()
    for f in sorted(cand.glob('rows_*.json')):
        if f.stem[5:] < a.since: continue
        d = json.loads(f.read_text(encoding='utf-8')); h = d['head']; iD, iO, iT, iY = (h.index(k) for k in ('Decision', 'DOI', 'Title', 'Year'))
        for r in d['rows']:
            doi = F.norm_doi(r[iO])
            if r[iD] in want and doi and doi not in seen: seen.add(doi); rows.append({'DOI': doi, 'Title': r[iT], 'Year': r[iY]})
    out = Path(a.out).expanduser(); out.mkdir(parents=True, exist_ok=True)
    print(f'weekly PDFs: {len(rows)} papers ({a.decisions}) screened since {a.since}', flush=True)
    if not rows: return
    inp = out / f'weekly_input_{a.since}.csv'
    with open(inp, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['DOI', 'Title', 'Year']); w.writeheader(); w.writerows(rows)
    run(argparse.Namespace(input=str(inp), doi=None, out=str(out), folder=None, serp_cap=a.serp_cap, max_fail=2, no_serp=False, no_fetchpdf=False, vault=False))


def brave_open(urls, dry):
    if dry: print('would open in a new Brave window:', *urls, sep='\n  '); return
    subprocess.run(['open', '-na', 'Brave Browser', '--args', '--new-window', *urls], check=False)


def manual(a):
    out = Path(a.dir).expanduser(); rows = [r for r in load_state(out) if r['status'] in ('manual', 'scholar-links')]
    urls = [r['landing_url'] or f'https://doi.org/{r["DOI"]}' for r in rows]
    print(len(urls), 'pages; save each PDF to ~/Downloads, then run: find_pdfs.py collect', out); brave_open(urls, a.dry_run)


def pdf_text(path):
    import fitz
    d = fitz.open(path); t = F.norm(' '.join(d[i].get_text() for i in range(min(2, len(d))))); n = len(d); d.close(); return t, n


def collect(a):
    out = Path(a.dir).expanduser(); rows = load_state(out); dl = Path(a.downloads).expanduser(); (out / 'pdfs').mkdir(exist_ok=True)
    pend = [r for r in rows if r['status'] in ('manual', 'scholar-links')]; got = 0; skipped = []
    from rapidfuzz import fuzz
    for f in sorted(dl.glob('*.pdf'), key=lambda x: x.stat().st_mtime):
        if f.stat().st_mtime < (out / 'state.csv').stat().st_mtime - 3600 * 12: continue   # only files newer than about half a day before the last run
        import pdf_kind
        try: deck, why = pdf_kind.is_slide_deck(f)
        except Exception: deck, why = False, []
        if deck: print('skipped, slide deck:', f.name, '(' + '; '.join(why) + ')'); skipped.append(f.name); continue   # JP 2026-12-05
        try: txt, n = pdf_text(f)
        except Exception: continue
        hit = None
        for r in pend:
            t = F.norm(r['Title'])
            if (r['DOI'] and r['DOI'].replace(' ', '') in txt.replace(' ', '')) or (t and (t[:70] in txt or fuzz.partial_ratio(t[:100], txt[:6000]) >= 88)): hit = r; break
        if not hit: skipped.append(f.name); continue
        nm = F.make_name(paper(hit), F.lookup(paper(hit)))
        why = F.name_problem(nm)
        if why: hit.update(status='dropped-name', note=why + '; dropped'); pend.remove(hit); skipped.append(f.name + f' ({why}, left in Downloads)'); continue
        shutil.move(str(f), out / 'pdfs' / nm)
        hit.update(status='collected', source='downloaded by hand', file=nm); pend.remove(hit); got += 1; print('collected:', nm[:90])
    save_state(out, rows); print(f'{got} collected; {len(pend)} still missing; {len(skipped)} PDFs in Downloads matched no missing paper (left alone)')
    for s in skipped[:5]: print('  unmatched:', s[:90])


def vault_copy(out):
    VAULT.mkdir(parents=True, exist_ok=True); n = 0
    for r in load_state(out):
        if r['file'] and not (VAULT / r['file']).exists(): shutil.copy2(out / 'pdfs' / r['file'], VAULT / r['file']); n += 1
        for ext in ('.xml', '.html'):   # the full text fetchpdf found beside the PDF made from it (JP 2026-12-10)
            ft = out / 'fulltext' / (r['file'][:-4] + ext)
            if r['file'] and ft.exists() and not (VAULT / ft.name).exists(): shutil.copy2(ft, VAULT / ft.name)
    print(n, 'PDFs copied to the vault pdfs folder')
    print('NEXT (new files): python3 pipeline/scripts/tidy_new_papers.py turns Word files into PDFs and gives every PDF the standard name (find_supp_mat.py scan runs it too). NEXT (supplementary materials): ask JP the questions that `python3 pipeline/scripts/find_supp_mat.py start` prints (which reports, automatic download, Brave sites, large repositories); then run that command with --go.')


def drive_plan(a):
    out = Path(a.dir).expanduser(); parent = FOLDERS.get(a.folder, a.folder); plan = []
    for r in load_state(out):
        if not r['file']: continue
        p = out / 'pdfs' / r['file']
        if p.stat().st_size > MAX_MB * 1e6:
            subprocess.run([sys.executable, str(Path(__file__).resolve().parent / 'shrink_pdf.py'), str(p), '--out', str(out / 'for-drive')], capture_output=True)
            q = out / 'for-drive' / p.name
            if q.exists(): p = q
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        plan.append({'name': r['file'], 'parentId': parent, 'mimeType': 'application/pdf', 'ref': f'sha256:{h}:{p}', 'mb': round(p.stat().st_size / 1e6, 2), 'too_large': p.stat().st_size > 7e6})
    (out / 'upload_plan.json').write_text(json.dumps(plan, indent=1)); print(len(plan), 'files in', out / 'upload_plan.json', '; over 7 MB:', sum(x['too_large'] for x in plan))


def status(a):
    c = {}
    for r in load_state(Path(a.dir).expanduser()): c[r['status']] = c.get(r['status'], 0) + 1
    print(c)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('run'); s.add_argument('input', nargs='?'); s.add_argument('--doi', action='append'); s.add_argument('--out', required=True); s.add_argument('--folder'); s.add_argument('--serp-cap', type=int, default=40); s.add_argument('--max-fail', type=int, default=2); s.add_argument('--no-serp', action='store_true'); s.add_argument('--no-fetchpdf', action='store_true'); s.add_argument('--vault', action='store_true'); s.set_defaults(f=run)
    s = sub.add_parser('weekly'); s.add_argument('--since', required=True); s.add_argument('--out', default='~/.cache/lives-bench/screening/pdfs/weekly'); s.add_argument('--decisions', default='include'); s.add_argument('--serp-cap', type=int, default=20); s.set_defaults(f=weekly)
    s = sub.add_parser('manual'); s.add_argument('dir'); s.add_argument('--dry-run', action='store_true'); s.set_defaults(f=manual)
    s = sub.add_parser('collect'); s.add_argument('dir'); s.add_argument('--downloads', default='~/Downloads'); s.set_defaults(f=collect)
    s = sub.add_parser('drive-plan'); s.add_argument('dir'); s.add_argument('--folder', required=True); s.set_defaults(f=drive_plan)
    s = sub.add_parser('status'); s.add_argument('dir'); s.set_defaults(f=status)
    a = ap.parse_args(); a.f(a)
