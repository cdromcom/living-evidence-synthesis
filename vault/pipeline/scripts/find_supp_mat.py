#!/usr/bin/env python3
"""Find the supplementary materials of papers: scan each PDF for the terms JP approved on 2026-12-04, download what can be downloaded by script, and send the rest to JP in one new Brave window.

  python3 find_supp_mat.py scan [--extra-dirs DIR ...] [--hackathon CSV]
        Papers = every PDF in sysrev/dgraph/source/pdfs/off-shoot-papers, plus the hackathon papers (CSV with a Title column) that are found as PDFs in the extra directories.
        Each PDF is read page by page (text and link annotations). Writes DIR/scan.json and DIR/state.csv with: DOI, level, terms found, pages, repository and supplement links.
        Level A = the paper points to a separate supplement (supplementary material or information, Table S1, ESM, Online Resource, Extended Data, additional file, mmc1, media-1).
        Level B = appendix words only (Appendix A ...), usually inside the PDF itself, reported and not fetched.
        Level C = a data or code statement or a repository link (OSF, Zenodo, figshare, GitHub, GitLab, Dryad, Dataverse, Mendeley Data, Hugging Face, Kaggle).
  python3 find_supp_mat.py fetch [--limit N] [--no-fetchpdf]
        Step 0 (JP 2026-12-10): fetchpdf --pull-supplementary runs once over the papers with a DOI (PubMed Central, Europe PMC, publisher ESM pages, PLOS, APA, Zenodo, figshare, OSF, DataCite,
        Crossref); its files are copied in under the standard names, and any later download that is byte-identical to a saved file is not kept. Then, for each paper with a DOI:(1) the publisher page behind the DOI is read for supplement links (suppl, mmc, MOESM, media-, ESM, attachment); (2) links to Zenodo, figshare, OSF and GitHub found in the PDF are downloaded through their public APIs (GitHub: zip of the repository up to 30 MB). Files up to 60 MB are kept.
        Anything that fails, and every Dryad, Dataverse, Mendeley, Hugging Face or Kaggle link, goes to status 'manual'.
  python3 find_supp_mat.py manual [--dry-run]      open the pages of the 'manual' papers in one new Brave window (JP saves the files to ~/Downloads)
  python3 find_supp_mat.py assign FILE N           move a downloaded file into the supplement folder of paper N (the number in state.csv)
  python3 find_supp_mat.py collect                  take new files from ~/Downloads whose text or name shows which paper they belong to; list the others for 'assign'
  python3 find_supp_mat.py fixcaps [--apply]        rename PDFs and supplement files whose title is ALL CAPS to sentence case (acronyms stay in capitals)
  python3 find_supp_mat.py start [--go] [--seeds]  the entry point for new reports: incremental scan, the four questions, --go starts the fetch
  python3 find_supp_mat.py take N | mark N STATUS NOTE | closetabs | approve   file new downloads for paper N, record a result, close finished tabs, record JP's approval
  python3 find_supp_mat.py unzip | rename [--apply] | names   after approval: unzip every zip, one naming convention in seed-papers and off-shoot-papers, list the names with flags
  python3 find_supp_mat.py status
  Every command ends with 'NEXT:' and the next step.

Layout: next to each parent report "Author - Year - Title.pdf" a folder "Author - Year - Title - Supplementary" holds "Author - Year - Supplementary - 1.ext", "... - 2.ext" (the source of each file is in DIR/supp_files.csv). No title is ever left in ALL CAPS; acronyms such as LLM or CONSORT may be. No pirate sources are used; no browser identity is faked."""
import argparse, csv, json, re, shutil, signal, socket, subprocess, sys, time, urllib.parse, urllib.request, zipfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.argv, _argv = sys.argv[:1], sys.argv
import fetch_pdfs_more as F
import find_pdfs as FP
sys.argv = _argv

import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parent)); from pdf_dirs import task_dirs, all_pdfs, find_pdf
VAULT_PDFS = Path.home() / 'Documents/living-synthesis/sysrev/dgraph/source/pdfs'
OFFSHOOT = VAULT_PDFS / 'off-shoot-papers'
OFFSHOOT_DIRS = [d for r in (OFFSHOOT, OFFSHOOT / 'open-data', OFFSHOOT / 'closed-data') for d in task_dirs(r)]   # and, since 2026-12-05, each task-type folder inside them (pdf_dirs.py)   # since 2026-12-05 the off-shoot reports are sorted into open-data and closed-data; each PDF keeps its '- Supplementary' folder beside it


def offshoot_pdfs():
    return [p for d in OFFSHOOT_DIRS if d.is_dir() for p in sorted(d.glob('*.pdf'))]
DIR = Path.home() / '.cache/lives-bench/screening/supp_mat'
MAX_MB = 60
FIELDS = ['n', 'pdf', 'DOI', 'Title', 'level', 'terms', 'pages', 'urls', 'status', 'files', 'note']

A_TERMS = re.compile(r'supplementary\s+(?:material|materials|information|data|file|files|table|tables|figure|figures|appendix|appendices|digital content)|supplemental\s+(?:material|materials|data|information|file|files|digital content)|supporting\s+(?:information|material|materials|data)|additional\s+files?\b|online\s+supplements?|electronic\s+supplementary|\bESM\b|online\s+resources?\b|web\s+appendix|extended\s+data|multimedia\s+component|\bmmc\d|\bmedia-\d|\bMOESM|\b(?:table|fig(?:ure)?\.?)\s+S\d|\bsupplement\s+\d|supplementary\s+\w+\s+\d', re.I)
B_TERMS = re.compile(r'\bappendix\s+[A-Z0-9]\b|\bappendices\b|technical\s+appendix|methods\s+appendix|see\s+appendix', re.I)
C_TERMS = re.compile(r'data\s+availability|code\s+availability|availability\s+of\s+(?:data|code|materials)|available\s+(?:at|online|from\s+the\s+authors|upon\s+(?:reasonable\s+)?request)|prompt\s+templates?|full\s+prompts?|annotation\s+guidelines|codebook|data\s+and\s+code|protocol\s+registered|PROSPERO|pre-?registration|\bOSF\b|open\s+science\s+framework|\bzenodo\b|\bfigshare\b|\bgithub\b|\bgitlab\b|\bdryad\b|dataverse|mendeley\s+data|hugging\s*face|\bkaggle\b|\(\.(?:xlsx|csv|docx|zip)\)', re.I)
NOISE = re.compile(r'dietary|vitamin|nutrition|supplementation|appendectomy|appendicitis|appendiceal|iron supplement|oral supplement', re.I)
URL = re.compile(r'https?://[^\s<>"\')\]]+|(?:zenodo\.org|osf\.io|figshare\.com|github\.com|gitlab\.com|datadryad\.org|data\.mendeley\.com|huggingface\.co|kaggle\.com)/[^\s<>"\')\]]+', re.I)
REPO = re.compile(r'zenodo|figshare|osf\.io|github\.com|gitlab\.com|dryad|dataverse|mendeley|huggingface|kaggle', re.I)
PAGE_SUPP = re.compile(r'suppl|mmc\d|moesm|media-\d|/esm|_esm|attachment|supplementary|supporting', re.I)
FILE_EXT = re.compile(r'\.(?:pdf|docx?|xlsx?|csv|zip|txt|json|pptx?|tsv|rtf|mp4|7z)(?:\?|$)', re.I)
DOI_RE = re.compile(r'10\.\d{4,9}/[^\s"<>\x00-\x1f]+')
ACRONYMS = {'ai': 'AI', 'llm': 'LLM', 'llms': 'LLMs', 'gpt': 'GPT', 'rct': 'RCT', 'rcts': 'RCTs', 'consort': 'CONSORT', 'prisma': 'PRISMA', 'tripod': 'TRIPOD', 'spirit': 'SPIRIT', 'robins-i': 'ROBINS-I', 'rob': 'RoB', 'chatgpt': 'ChatGPT', 'nlp': 'NLP', 'usa': 'USA', 'uk': 'UK', 'covid-19': 'COVID-19', 'amstar': 'AMSTAR', 'casp': 'CASP', 'jbi': 'JBI', 'ml': 'ML', 'icu': 'ICU', 'us': 'US', 'ii': 'II', 'iii': 'III', 'ehr': 'EHR', 'qa': 'QA', 'ai-assisted': 'AI-assisted', 'icml': 'ICML', 'neurips': 'NeurIPS', 'iclr': 'ICLR', 'acl': 'ACL', 'emnlp': 'EMNLP'}


def sentence_case_if_caps(t):
    """A title that is ALL CAPS becomes sentence case; acronyms from the list stay in capitals. Other titles are returned unchanged."""
    letters = [c for c in t if c.isalpha()]
    if len(letters) < 8 or sum(c.isupper() for c in letters) / len(letters) < 0.85: return t
    out, start = [], True
    for w in re.split(r'(\s+)', t.lower()):
        core = re.sub(r'^\W+|\W+$', '', w)
        if core in ACRONYMS: w = w.replace(core, ACRONYMS[core])
        elif start and core: w = w.replace(core, core[0].upper() + core[1:], 1)
        if core: start = w.rstrip().endswith((':', '.', '?'))
        out.append(w)
    return ''.join(out)


def parse_name(p):
    m = re.match(r'^(.+?) - ((?:19|20)\d\d|n\.d\.) - (.+)$', Path(p).stem)
    return m.groups() if m else (Path(p).stem[:40], 'n.d.', Path(p).stem)


def supp_dir(pdf):
    pdf = Path(pdf); return pdf.parent / f'{pdf.stem} - Supplementary'


def load_state():
    p = DIR / 'state.csv'; return list(csv.DictReader(open(p, encoding='utf-8'))) if p.exists() else []


def save_state(rows):
    DIR.mkdir(parents=True, exist_ok=True)
    with open(DIR / 'state.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)


def clean_url(u):
    return re.sub(r'[.,;:)\]]+$', '', u)


def scan_pdf(path):
    import fitz
    d = fitz.open(path); hits = {'A': [], 'B': [], 'C': []}; pages = set(); urls = []; text0 = ''
    for i, pg in enumerate(d):
        t = pg.get_text(); text0 += t[:3000] if i < 2 else ''
        for lk in pg.get_links():
            if lk.get('uri'): urls.append(lk['uri'])
        flat = re.sub(r'\s+', ' ', t)
        for lv, rx in (('A', A_TERMS), ('B', B_TERMS), ('C', C_TERMS)):
            for m in rx.finditer(flat):
                ctx = flat[max(0, m.start() - 60): m.end() + 60]
                if NOISE.search(ctx): continue
                hits[lv].append(m.group(0).lower()); pages.add(i + 1)
        urls += [clean_url(u) for u in URL.findall(flat)]
    d.close()
    level = 'A' if hits['A'] else ('C' if hits['C'] else ('B' if hits['B'] else ''))
    doi = ''
    for m in DOI_RE.findall(text0):
        doi = re.sub(r'[.,;)]+$', '', m).lower(); break
    keep = sorted({u for u in urls if REPO.search(u) or FILE_EXT.search(u) or PAGE_SUPP.search(u)})
    terms = sorted({t for lv in 'ABC' for t in hits[lv]})
    return {'level': level, 'doi': doi, 'terms': terms[:25], 'pages': sorted(pages)[:30], 'urls': keep[:30], 'counts': {k: len(v) for k, v in hits.items()}}


def scan(a):
    import tidy_new_papers; tidy_new_papers.main([])   # first: Word files to PDF, standard names, duplicates (JP, 2026-12-04)
    papers = {p.name: p for p in offshoot_pdfs()}
    if a.seeds: papers.update({p.name: p for p in all_pdfs(SEED_DIR) if not re.match(r'(?i)supplement|appendix', parse_name(p)[2])})
    old_rows = [] if a.rescan else [r for r in load_state() if Path(r['pdf']).exists()]
    old_scan = {} if (a.rescan or not (DIR / 'scan.json').exists()) else json.loads((DIR / 'scan.json').read_text())
    known = {r['pdf'] for r in old_rows}
    if a.hackathon and Path(a.hackathon).exists():
        import difflib
        titles = [F.norm(r['Title'])[:80] for r in csv.DictReader(open(a.hackathon, encoding='utf-8'))]
        extra = [p for d in (a.extra_dirs or []) for p in Path(d).expanduser().rglob('*.pdf')]
        have = {F.norm(parse_name(n)[2])[:80] for n in papers}
        added = 0
        for p in extra:
            ft = F.norm(parse_name(p.name)[2])[:80]
            if ft in have: continue
            if any(difflib.SequenceMatcher(None, ft, t).ratio() >= 0.85 for t in titles): papers[p.name] = p; have.add(ft); added += 1
        print(f'{len(titles)} hackathon titles; {added} more PDFs found outside the vault folder (their supplement folders go beside them)')
    rows, scan_all = list(old_rows), dict(old_scan)
    papers = {k: v for k, v in papers.items() if str(v) not in known}      # only PDFs that are new since the last scan
    start = max([int(r['n']) for r in old_rows] or [0])
    print(f'{len(old_rows)} papers already scanned, {len(papers)} new')
    for n, (name, p) in enumerate(papers.items(), start + 1):
        try: r = scan_pdf(p)
        except Exception as e: r = {'level': '', 'doi': '', 'terms': [], 'pages': [], 'urls': [], 'counts': {}, 'error': str(e)[:80]}
        scan_all[str(p)] = r
        rows.append({'n': n, 'pdf': str(p), 'DOI': r['doi'], 'Title': parse_name(name)[2], 'level': r['level'], 'terms': '; '.join(r['terms'][:8]), 'pages': ' '.join(map(str, r['pages'][:10])), 'urls': ' '.join(r['urls'][:6]), 'status': 'todo', 'files': '', 'note': r.get('error', '')})
        if (n - start) % 40 == 0: print(f'scanned {n - start}/{len(papers)}', flush=True)
    DIR.mkdir(parents=True, exist_ok=True); (DIR / 'scan.json').write_text(json.dumps(scan_all, indent=1, ensure_ascii=False)); save_state(rows)
    c = {k: sum(1 for r in rows if r['level'] == k) for k in 'ABC'}
    print(f'{len(rows)} papers: level A {c["A"]}, level C {c["C"]}, level B {c["B"]}, no term {sum(1 for r in rows if not r["level"])}; with a DOI in the text {sum(1 for r in rows if r["DOI"])}; state {DIR / "state.csv"}')


def get(url, binary=True):
    return F.http(url, binary=binary, headers={'Accept': '*/*'}, limit=MAX_MB * 1_000_000)


def ext_of(url, final, ctype, cd=''):
    m = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";]+)', cd or '')
    for s in ((m.group(1) if m else ''), urllib.parse.urlparse(final).path, urllib.parse.urlparse(url).path):
        e = Path(urllib.parse.unquote(s)).suffix.lower()
        if e and len(e) <= 6: return e
    return {'application/pdf': '.pdf', 'application/zip': '.zip', 'text/csv': '.csv', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx', 'application/msword': '.doc', 'application/vnd.ms-excel': '.xls'}.get((ctype or '').split(';')[0], '')


def save_file(r, url, log, n_so_far):
    """Download url; keep it only if it is a real file (not a web page) and not the paper itself."""
    req = urllib.request.Request(url, headers={'User-Agent': F.UA, 'Accept': '*/*'})
    F.throttle(url)
    with urllib.request.urlopen(req, timeout=60) as resp:
        ctype = resp.headers.get('Content-Type', ''); cd = resp.headers.get('Content-Disposition', ''); final = resp.geturl(); b = resp.read(MAX_MB * 1_000_000 + 1)
    if len(b) > MAX_MB * 1_000_000: raise RuntimeError('over 60 MB')
    if 'html' in ctype.lower() and not FILE_EXT.search(final): raise RuntimeError('web page, not a file')
    ext = ext_of(url, final, ctype, cd)
    if not ext: raise RuntimeError('unknown file type')
    if same_file_saved(r, b): raise RuntimeError('same file as one already saved')
    head, yr, _ = parse_name(r['pdf']); d = supp_dir(r['pdf']); d.mkdir(exist_ok=True)
    nm = f'{head} - {yr} - Supplementary - {n_so_far + 1}{ext}'; (d / nm).write_bytes(b)
    with open(DIR / 'supp_files.csv', 'a', newline='', encoding='utf-8') as f: csv.writer(f).writerow([r['n'], str(d / nm), url, final, round(len(b) / 1e6, 2)])
    return nm


def same_file_saved(r, b):
    """True when these bytes are already in the paper's supplement folder (fetchpdf and the landing page often offer the same file)."""
    import hashlib
    d = supp_dir(r['pdf']); h = hashlib.sha256(b).hexdigest()
    return d.is_dir() and any(f.is_file() and f.stat().st_size == len(b) and hashlib.sha256(f.read_bytes()).hexdigest() == h for f in d.iterdir())


def fetchpdf_supp(rows):
    """Step 0 of fetch (JP 2026-12-10): fetchpdf --pull-supplementary for these papers, run once as a batch. The papers' own PDFs are linked in
    under fetchpdf's names, so it skips the paper and only looks for supplements (PubMed Central, Europe PMC, publisher ESM pages, PLOS, APA,
    Zenodo, figshare, OSF, DataCite, Crossref). Returns {DOI: [(file, source url, provider)]}; the files stay in DIR/fetchpdf-supp until copied."""
    rows = [r for r in rows if r['DOI']]
    if not rows: return {}
    if not shutil.which('fetchpdf'): print('fetchpdf is not installed (pip install fetchpdf); its supplement step is skipped', flush=True); return {}
    fd = DIR / 'fetchpdf-supp'; files = fd / 'files'; files.mkdir(parents=True, exist_ok=True)
    stem = lambda doi: doi.lower().replace('/', '--')
    for r in rows:
        ln = files / (stem(r['DOI']) + '.pdf')
        if not ln.exists() and Path(r['pdf']).exists(): ln.symlink_to(Path(r['pdf']).resolve())
    with open(fd / 'input.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['DOI']); w.writerows([[r['DOI']] for r in rows])
    t0 = time.strftime('%H:%M:%S'); print(f'fetchpdf supplements: {len(rows)} papers, start {t0}', flush=True)
    with open(fd / 'results.jsonl', 'w') as so, open(fd / 'log.txt', 'w') as se:
        subprocess.run(['fetchpdf', '--csv', str(fd / 'input.csv'), '--doi-column', 'DOI', '--output-dir', str(files), '--workers', '4', '--json',
                        '--pull-supplementary', '--on-existing', 'supplement', '--max-supplementary-mb', str(MAX_MB)], stdout=so, stderr=se)
    out = {}
    for r in rows:
        m = files / (stem(r['DOI']) + '_supplementary_info.json')
        if not m.exists(): continue
        try: man = json.loads(m.read_text())
        except ValueError: continue
        got = [(files / x['filename'], x.get('url', ''), x.get('provider', '')) for x in man.get('files', []) if (files / x['filename']).exists()]
        if got: out[r['DOI']] = got
    print(f'fetchpdf supplements: files for {len(out)} of {len(rows)} papers, {t0} to {time.strftime("%H:%M:%S")}; log {fd / "log.txt"}', flush=True)
    return out


def save_local(r, path, url, provider, n_so_far):
    """Copy a supplement fetchpdf downloaded into the paper's supplement folder under the standard name."""
    b = Path(path).read_bytes()
    if same_file_saved(r, b): raise RuntimeError('same file as one already saved')
    head, yr, _ = parse_name(r['pdf']); d = supp_dir(r['pdf']); d.mkdir(exist_ok=True)
    nm = f'{head} - {yr} - Supplementary - {n_so_far + 1}{Path(path).suffix.lower()}'; (d / nm).write_bytes(b)
    with open(DIR / 'supp_files.csv', 'a', newline='', encoding='utf-8') as f: csv.writer(f).writerow([r['n'], str(d / nm), url, f'fetchpdf: {provider}', round(len(b) / 1e6, 2)])
    return nm


def save_gh_zip(r, repo, n_so_far):
    b = subprocess.run(['gh', 'api', f'repos/{repo}/zipball'], capture_output=True, timeout=120).stdout
    if not b.startswith(b'PK'): raise RuntimeError('GitHub zip not returned')
    if same_file_saved(r, b): raise RuntimeError('same file as one already saved')
    head, yr, _ = parse_name(r['pdf']); d = supp_dir(r['pdf']); d.mkdir(exist_ok=True)
    nm = f'{head} - {yr} - Supplementary - {n_so_far + 1}.zip'; (d / nm).write_bytes(b)
    with open(DIR / 'supp_files.csv', 'a', newline='', encoding='utf-8') as f: csv.writer(f).writerow([r['n'], str(d / nm), f'https://github.com/{repo}', '', round(len(b) / 1e6, 2)])
    return nm


def repo_files(url):
    """Direct file URLs for a Zenodo, figshare, OSF or GitHub link; empty list when the host is not supported."""
    u = url.lower()
    m = re.search(r'zenodo\.org/(?:records?|doi)/(?:10\.5281/zenodo\.)?(\d+)|10\.5281/zenodo\.(\d+)', u)
    if m:
        j = F.jget(f'https://zenodo.org/api/records/{m.group(1) or m.group(2)}'); return [f['links']['self'] for f in j.get('files', [])]
    m = re.search(r'figshare\.com/.*?(\d{6,})|10\.6084/m9\.figshare\.(\d+)', u)
    if m:
        j = F.jget(f'https://api.figshare.com/v2/articles/{m.group(1) or m.group(2)}'); return [f['download_url'] for f in j.get('files', [])]
    m = re.search(r'osf\.io/(?:\w+/)?([a-z0-9]{5})\b', u)
    if m:
        j = F.jget(f'https://api.osf.io/v2/nodes/{m.group(1)}/files/osfstorage/'); return [x['links']['download'] for x in j.get('data', []) if x['attributes'].get('kind') == 'file']
    m = re.search(r'github\.com/([\w.-]+)/([\w.-]+)', url)
    if m:
        o, rp = m.group(1), re.sub(r'\.git$', '', m.group(2))
        size = subprocess.run(['gh', 'api', f'repos/{o}/{rp}', '--jq', '.size'], capture_output=True, text=True, timeout=30).stdout.strip()   # gh is signed in, so the 60 per hour limit of anonymous calls does not apply
        return [f'gh:{o}/{rp}'] if size.isdigit() and int(size) <= 30_000 else []
    return []


def landing_links(doi):
    html, final = F.http(f'https://doi.org/{doi}', headers={'Accept': 'text/html'})
    out = []
    for h in re.findall(r'href=["\']([^"\']+)["\']', html):
        h = urllib.parse.urljoin(final, h.replace('&amp;', '&'))
        if PAGE_SUPP.search(h) and (FILE_EXT.search(h) or re.search(r'/esm/|MediaObjects|mmc\d|moesm|media-\d|/suppl/|supplementary-material|downloadSupplement|attachment', h, re.I)) and h not in out: out.append(h)
    return out[:12]


def doi_by_title(title, lists):
    k = F.norm(title)[:90]
    if k in lists: return lists[k]
    import difflib
    try: it = F.jget('https://api.crossref.org/works?rows=2&select=DOI,title&query.bibliographic=' + urllib.parse.quote(title[:200]))['message']['items']
    except Exception: return ''
    for x in it:
        if x.get('title') and difflib.SequenceMatcher(None, F.norm(x['title'][0])[:90], k).ratio() >= 0.92: return x['DOI'].lower()
    return ''


class Budget(BaseException):
    pass


def fetch_one(r, saved, fails, fp=()):
    for path, url, provider in fp:   # step 0: what fetchpdf already downloaded
        try: saved.append(save_local(r, path, url, provider, len(saved)))
        except Exception as e: fails.append(f'fetchpdf {Path(path).name[-40:]}: {str(e)[:40]}')
    urls = r['urls'].split()
    scan_urls = json.loads((DIR / 'scan.json').read_text()).get(r['pdf'], {}).get('urls', urls)
    for u in scan_urls:
        if not REPO.search(u): continue
        try: fl = repo_files(u)
        except Exception as e: fl = []; fails.append(f'{u[:50]}: {str(e)[:40]}')
        if not fl and REPO.search(u): fails.append('manual-link')
        for fu in fl[:10]:
            try: saved.append(save_gh_zip(r, fu[3:], len(saved)) if fu.startswith('gh:') else save_file(r, fu, None, len(saved)))
            except Exception as e: fails.append(f'{fu[:50]}: {str(e)[:40]}'); fails.append('manual-link')
    if r['DOI']:
        try:
            for lu in landing_links(r['DOI']):
                try: saved.append(save_file(r, lu, None, len(saved)))
                except Exception as e: fails.append(f'{lu[:60]}: {str(e)[:40]}')
        except Exception as e: fails.append(f'landing page: {str(e)[:50]}')


def fetch(a):
    rows = load_state(); done = 0
    lists = {}
    for f in (Path.home() / '.cache/lives-bench/screening/pdf_lists').glob('*.csv'):
        for x in csv.DictReader(open(f, encoding='utf-8-sig')):
            if x.get('DOI') and x.get('Title'): lists[F.norm(x['Title'])[:90]] = F.norm_doi(x['DOI'])
    for r in rows:
        if r['status'] == 'todo' and not r['DOI']:
            r['DOI'] = doi_by_title(r['Title'], lists)
    save_state(rows); print('papers with a DOI after the title lookup:', sum(1 for r in rows if r['DOI']), 'of', len(rows), flush=True)
    for r in rows: r['DOI'] = re.sub(r'[\x00-\x20]', '', r['DOI'])
    todo = [r for r in rows if r['status'] in ('todo', 'manual') and (not a.only or r['n'] == str(a.only))]
    if a.limit: todo = todo[:a.limit]
    fp = {} if a.no_fetchpdf else fetchpdf_supp(todo)
    for r in rows:
        if r['status'] not in ('todo', 'manual'): continue
        if a.only and r['n'] != str(a.only): continue
        r['DOI'] = re.sub(r'[\x00-\x20]', '', r['DOI'])   # a control character from the PDF text broke the request
        if a.limit and done >= a.limit: break
        done += 1; saved = []; fails = []; manual = False
        socket.setdefaulttimeout(25); signal.signal(signal.SIGALRM, lambda *x: (_ for _ in ()).throw(Budget('over 150 s for this paper'))); signal.alarm(150)   # one slow server must not stop the run
        try:
            fetch_one(r, saved, fails, fp.get(r['DOI'], ()))
        except Budget as e: fails.append(str(e))
        finally: signal.alarm(0)
        manual = any('manual-link' in f for f in fails); fails = [f for f in fails if 'manual-link' not in f]
        if saved: r.update(status='found', files=' | '.join(saved), note='; '.join(fails)[:200])
        elif r['level'] == 'A' or manual: r.update(status='manual', note='; '.join(fails)[:200] or 'the paper points to a supplement; none found by script')
        else: r.update(status='none-found', note='; '.join(fails)[:200])
        print(f'{r["n"]}: {r["status"]} {r["level"]} {r["Title"][:60]}', flush=True); save_state(rows)
    c = {}
    for r in rows: c[r['status']] = c.get(r['status'], 0) + 1
    print('status', c)


def manual(a):
    rows = [r for r in load_state() if r['status'] == 'manual']
    urls = []
    for r in rows:
        urls.append(f'https://doi.org/{r["DOI"]}' if r['DOI'] else '')
        urls += [u if re.match(r'https?://', u) else 'https://' + u for u in r['urls'].split() if REPO.search(u)][:2]
    urls = [u for u in dict.fromkeys(urls) if u]; tot = len(urls); urls = urls[(a.part - 1) * a.batch:a.part * a.batch]
    print(f'pages {(a.part - 1) * a.batch + 1} to {(a.part - 1) * a.batch + len(urls)} of {tot} (batch {a.part} of {-(-tot // a.batch)}; run again with --part {a.part + 1} for the next).')
    print(len(rows), 'papers,', len(urls), 'pages. Save each supplement to ~/Downloads, then run collect or assign (paper numbers are in state.csv).'); FP.brave_open(urls, a.dry_run)
    if not a.dry_run:
        time.sleep(3); wid = _osa('tell application "Brave Browser" to return id of front window').strip()
        if wid.isdigit(): (DIR / 'manual_window.json').write_text(json.dumps({'window': int(wid), 'urls': urls}))   # so close_tabs touches only this window


def _osa(script):
    return subprocess.run(['osascript', '-e', script], capture_output=True, text=True, timeout=60).stdout


def _nu(u):
    return re.sub(r'^https?://(www\.)?', '', u.strip().lower()).rstrip('/')


def close_tabs(ns=None, quiet=False):
    """Close the tabs of finished papers (status found or none-found) in the Brave window opened by 'manual'. Only that window is touched, never your other windows; the window closes when no tab is left."""
    f = DIR / 'manual_window.json'
    if not f.exists(): return 0
    wid = json.loads(f.read_text())['window']; rows = [r for r in load_state() if r['status'] in ('found', 'none-found') and (ns is None or r['n'] in ns)]
    out = _osa(f'tell application "Brave Browser"\nset o to ""\ntry\nset w to (first window whose id is {wid})\nrepeat with i from 1 to (count of tabs of w)\nset o to o & i & "\t" & (title of tab i of w) & "\t" & (URL of tab i of w) & linefeed\nend repeat\nend try\nreturn o\nend tell')
    hits = []
    for line in out.splitlines():
        i, _, rest = line.partition('\t'); title, _, url = rest.partition('\t')
        if not i.isdigit() or len(_nu(url)) < 8: continue   # a tab that has not loaded is left alone
        for r in rows:
            tail = r['DOI'].split('/')[-1].lower() if r['DOI'] else ''
            if any('/' in _nu(u) and len(_nu(u)) >= 12 and (_nu(url).startswith(_nu(u)) or _nu(u).startswith(_nu(url)) or _nu(u) in urllib.parse.unquote(urllib.parse.unquote(url)).lower()) for u in r['urls'].split()): hits.append(int(i)); break   # repository or OSF page that the paper links
            if F.norm(r['Title'])[:40] and (F.norm(r['Title'])[:40] in F.norm(title) or (tail and tail in url.lower())): hits.append(int(i)); break
    for i in sorted(set(hits), reverse=True): _osa(f'tell application "Brave Browser" to tell (first window whose id is {wid}) to close tab {i}')
    left = _osa(f'tell application "Brave Browser"\ntry\nreturn count of tabs of (first window whose id is {wid})\nend try\nreturn 0\nend tell').strip()
    if left == '0': _osa(f'tell application "Brave Browser" to try\nclose (first window whose id is {wid})\nend try')
    if not quiet: print(len(set(hits)), 'tabs closed in the manual window;', left or 0, 'left')
    return len(set(hits))


def take(a):
    # move every new file (newer than the last 'take') from ~/Downloads and from the off-shoot-papers folder, where Brave also saves, to the supplement folder of paper N; identical copies are dropped
    import hashlib
    mark = DIR / 'last_take'; t0 = mark.stat().st_mtime if mark.exists() else time.time() - 600
    src = [Path(a.downloads).expanduser(), Path(a.vault).expanduser()]
    new = sorted([f for d in src for f in d.iterdir() if f.is_file() and not f.name.startswith('.') and f.suffix not in ('.part', '.crdownload') and f.stat().st_birthtime > t0], key=lambda f: f.stat().st_mtime)
    seen = set(); kept = 0
    for f in new:
        h = hashlib.md5(f.read_bytes()).hexdigest()
        if h in seen: f.unlink(); continue
        seen.add(h)
        if f.stat().st_size > 60 * 2 ** 20: print('skipped (over 60 MB):', f.name); continue
        assign(argparse.Namespace(file=str(f), n=a.n)); kept += 1
    mark.touch(); close_tabs([str(a.n)], quiet=True); print(kept, 'files taken for paper', a.n, f'({len(new) - kept} identical copies or oversize files left out)')


def mark(a):
    rows = load_state(); r = next(x for x in rows if x['n'] == str(a.n)); r.update(status=a.status, note=a.note); save_state(rows); print('paper', a.n, '->', a.status, a.note)
    if a.status != 'manual': close_tabs([str(a.n)], quiet=True)


def assign(a):
    rows = load_state(); r = next(x for x in rows if x['n'] == str(a.n)); src = Path(a.file).expanduser()
    head, yr, _ = parse_name(r['pdf']); d = supp_dir(r['pdf']); d.mkdir(exist_ok=True)
    k = len(r['files'].split(' | ')) if r['files'] else 0
    nm = f'{head} - {yr} - Supplementary - {k + 1}{src.suffix.lower()}'; shutil.move(str(src), d / nm)
    r.update(status='found', files=(r['files'] + ' | ' if r['files'] else '') + nm); save_state(rows)
    with open(DIR / 'supp_files.csv', 'a', newline='', encoding='utf-8') as f: csv.writer(f).writerow([r['n'], str(d / nm), 'downloaded by hand', '', ''])
    print('moved to', d / nm)


def collect(a):
    rows = [r for r in load_state() if r['status'] == 'manual']; dl = Path(a.downloads).expanduser(); t0 = (DIR / 'state.csv').stat().st_mtime - 3600 * 12; left = []
    for f in sorted(dl.iterdir()):
        if not f.is_file() or f.suffix.lower() not in {'.pdf', '.docx', '.doc', '.xlsx', '.xls', '.csv', '.zip', '.txt', '.pptx'} or f.stat().st_mtime < t0: continue
        blob = f.name.lower()
        try:
            if f.suffix.lower() == '.pdf':
                import fitz; d = fitz.open(f); blob += ' ' + ' '.join(d[i].get_text() for i in range(min(2, len(d)))).lower(); d.close()
        except Exception: pass
        hit = next((r for r in rows if (r['DOI'] and r['DOI'].split('/')[-1].lower() in blob) or F.norm(r['Title'])[:60] in F.norm(blob)), None)
        if hit: a.n, a.file = hit['n'], str(f); assign(a)
        else: left.append(f.name)
    print(len(left), 'new files could not be matched; use: find_supp_mat.py assign FILE N'); [print('  ', n[:90]) for n in left[:15]]


def fixcaps(a):
    n = 0
    for root in (OFFSHOOT, VAULT_PDFS / 'seed-papers'):
        for p in sorted(root.rglob('*')):
            if p.name.startswith('.') or not (p.is_file() or p.is_dir()): continue
            head, yr, t = parse_name(p) if p.is_file() else (None, None, None)
            if p.is_file() and p.suffix.lower() == '.pdf':
                new = sentence_case_if_caps(t)
                if new != t:
                    dst = p.with_name(f'{head} - {yr} - {new}.pdf'); n += 1; print('RENAME', p.name[:80], '->', dst.name[:80])
                    if a.apply:
                        old_s = supp_dir(p); p.rename(dst)
                        if old_s.exists(): old_s.rename(supp_dir(dst))
    print(f'{n} PDFs with an ALL CAPS title' + ('' if a.apply else ' (dry run; add --apply)'))


def status(a):
    rows = load_state(); c = {}
    for r in rows: c[(r['status'], r['level'] or '-')] = c.get((r['status'], r['level'] or '-'), 0) + 1
    print(len(rows), 'papers;', dict(sorted(c.items())))


# ---------------------------------------------------------------------------------------------
# After the downloads are approved: unzip, name everything the same way, read the names.

SEED_DIR = VAULT_PDFS / 'seed-papers'
ROOTS = task_dirs(SEED_DIR) + [d for d in OFFSHOOT_DIRS if d.is_dir()]
SUPP_NAME = re.compile(r'^(?P<head>.+?) - (?P<yr>(?:19|20)\d\d|n\.d\.) - Supplementary - (?P<n>\d+)(?P<ext>\.[A-Za-z0-9]+)$')
RISKY_EXT = {'.exe', '.dll', '.bat', '.cmd', '.scr', '.msi', '.dmg', '.app', '.jar', '.com', '.vbs', '.ps1', '.pkg'}
JUNK = {'.ds_store', '__macosx', 'thumbs.db'}


def _key(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def _main_pdfs(root):
    """The reports in a vault folder (not the supplements that were saved loose next to them)."""
    return [p for p in sorted(root.glob('*.pdf')) if not re.match(r'(?i)supplement|appendix', parse_name(p)[2])]


def _supp_dirs(root):
    return [d for d in sorted(root.iterdir()) if d.is_dir() and re.search(r'(?i)supplementary$', d.name)]


def _match_main(base_key, mains):
    hits = [m for m in mains if _key(m.stem).startswith(base_key)]
    return hits[0] if len(hits) == 1 else None


def unzip_all(a):
    """Unzip every .zip inside a '- Supplementary' folder into a folder named like the zip; the zip then goes to the Trash. Nothing inside is run."""
    done = 0; trash = Path.home() / '.Trash'
    for root in ROOTS:
        for d in _supp_dirs(root):
            for z in sorted(d.glob('*.zip')):
                target = d / z.stem
                if target.exists(): print('SKIP (folder exists):', z.name); continue
                try:
                    zf = zipfile.ZipFile(z); bad = zf.testzip()
                    if bad: raise RuntimeError('damaged member ' + bad)
                    members = [m for m in zf.infolist() if not any(part.lower() in JUNK for part in Path(m.filename).parts)]
                    if sum(m.file_size for m in members) > 3 * 2 ** 30: raise RuntimeError('over 3 GB unpacked')
                    base = target.resolve(); target.mkdir()
                    for m in members:
                        if (m.external_attr >> 16) & 0o170000 == 0o120000: continue          # no symbolic links
                        dest = (target / m.filename).resolve()
                        if base != dest and base not in dest.parents: raise RuntimeError('path leaves the folder: ' + m.filename)
                        if m.is_dir(): dest.mkdir(parents=True, exist_ok=True)
                        else: dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(zf.read(m))
                    zf.close()
                    n = sum(1 for _ in target.rglob('*') if _.is_file())
                    if not a.keep_zip: shutil.move(str(z), str(trash / f'{z.name[:-4]} {time.strftime("%H%M%S")}.zip'))
                    done += 1; print(f'UNZIPPED {z.name[:70]} -> {n} files' + ('' if a.keep_zip else ' (zip moved to the Trash)'))
                except Exception as e:
                    if target.exists() and not any(target.iterdir()): target.rmdir()
                    print('FAILED', z.name[:70], str(e)[:80])
    print(done, 'zip files unzipped')


def rename_plan():
    moves = []   # (src, dst)
    for root in ROOTS:
        mains = _main_pdfs(root)
        # 1) supplement PDFs saved loose next to the report
        for p in sorted(root.glob('*.pdf')):
            head, yr, t = parse_name(p)
            if not re.match(r'(?i)supplement|appendix', t): continue
            m = _match_main(_key(head + yr), mains)
            if m: moves.append((p, supp_dir(m) / f'{head} - {yr} - Supplement loose{p.suffix.lower()}'))   # numbered in step 3
        # 2) folders with another spelling of the name
        for d in _supp_dirs(root):
            base = re.sub(r'(?i)\s*-?\s*supplementary.*$', '', d.name)
            m = _match_main(_key(base), mains)
            if m and supp_dir(m).name != d.name: moves.append((d, supp_dir(m)))
    return moves


def rename_all(a):
    log = []; moved = 0
    plan = rename_plan()
    for src, dst in plan:
        if src.is_dir() and dst.exists(): print('SKIP (folder exists):', dst.name[:70]); continue
        print('FOLDER' if src.is_dir() else 'MOVE  ', src.name[:60], '->', dst.parent.name[:30] + '/' + dst.name[:50])
        if a.apply and src.is_dir(): src.rename(dst); log.append((str(src), str(dst))); moved += 1
        elif a.apply: dst.parent.mkdir(exist_ok=True); src_s, dst_s = src, dst; log.append((str(src_s), str(dst_s))); moved += 1; shutil.move(str(src_s), str(dst_s))
    # 3) names of the files at the top of each supplement folder: "<Author> - <Year> - Supplementary - <n>.<ext>"
    for root in ROOTS:
        mains = _main_pdfs(root)
        for d in _supp_dirs(root):
            m = next((x for x in mains if supp_dir(x).name == d.name), None) or _match_main(_key(re.sub(r'(?i)\s*-?\s*supplementary.*$', '', d.name)), mains)
            if not m: print('NO REPORT FOUND for folder', d.name[:70]); continue
            head, yr, _ = parse_name(m); files = [f for f in sorted(d.iterdir()) if f.is_file() and f.name.lower() not in JUNK]
            used = {int(SUPP_NAME.match(f.name)['n']) for f in files if SUPP_NAME.match(f.name) and SUPP_NAME.match(f.name)['head'] == head and SUPP_NAME.match(f.name)['yr'] == yr}
            nxt = max(used or {0}) + 1; renames = []
            for f in files:
                g = SUPP_NAME.match(f.name)
                if g and g['head'] == head and g['yr'] == yr and g['ext'] == g['ext'].lower(): continue
                if g and g['head'] == head and g['yr'] == yr: n = int(g['n'])      # only the case of the ending was wrong
                else: n = nxt; nxt += 1
                renames.append((f, d / f'{head} - {yr} - Supplementary - {n}{f.suffix.lower()}'))
            for f, dst in renames:
                print('RENAME', f.name[:55], '->', dst.name[:55])
                if a.apply and f != dst:
                    tmp = f.with_name('.tmp-' + f.name)
                    f.rename(tmp); log.append((str(f), str(dst))); moved += 1; tmp.rename(dst) if not dst.exists() else (_ for _ in ()).throw(RuntimeError('target exists: ' + dst.name))
    if a.apply and log:
        DIR.mkdir(parents=True, exist_ok=True); lf = DIR / f'rename_log_{time.strftime("%Y%m%d_%H%M%S")}.json'; lf.write_text(json.dumps(log, indent=1)); print('log of old and new names:', lf)
    print(moved if a.apply else len(plan), 'changes' + ('' if a.apply else ' planned (dry run; add --apply)'))


def names_check(a):
    """Gut check: list what is in every supplement folder and flag what looks wrong."""
    lines = []; flags = []; n_papers = n_files = 0
    for root in ROOTS:
        mains = _main_pdfs(root)
        for d in _supp_dirs(root):
            n_papers += 1; tops = sorted(x for x in d.iterdir() if x.name.lower() not in JUNK and not x.name.startswith('.'))
            files = [f for f in d.rglob('*') if f.is_file() and not any(part.lower() in JUNK for part in f.parts)]; n_files += len(files)
            m = next((x for x in mains if supp_dir(x).name == d.name), None)
            if not m: flags.append(f'{d.name[:70]}: no report PDF with this folder name')
            if not files: flags.append(f'{d.name[:70]}: folder is empty')
            lines.append(f'{root.name} | {d.name} | {len(files)} files')
            for t in tops:
                if t.is_dir(): lines.append(f'    [folder] {t.name}  ({sum(1 for _ in t.rglob("*") if _.is_file())} files)')
                else:
                    lines.append(f'    {t.name}  ({t.stat().st_size / 1e6:.2f} MB)')
                    if not SUPP_NAME.match(t.name): flags.append(f'{d.name[:50]} / {t.name[:50]}: name does not follow "Author - Year - Supplementary - n.ext"')
                    if t.stat().st_size == 0: flags.append(f'{d.name[:50]} / {t.name[:50]}: file is empty')
                    if t.suffix == '.zip': flags.append(f'{d.name[:50]} / {t.name[:50]}: still zipped (run unzip)')
            for f in files:
                if f.suffix.lower() in RISKY_EXT: flags.append(f'{d.name[:40]} / {f.name[:50]}: program file ({f.suffix}); do not open')
        for x in sorted(root.iterdir()):                 # files in the vault folder that are not reports
            if x.is_file() and x.suffix.lower() != '.pdf' and not x.name.startswith('.'): flags.append(f'{root.name} / {x.name[:60]}: loose file in the folder of reports (belongs in a Supplementary folder?)')
        for d in _supp_dirs(root):                       # two unzipped copies of the same archive
            sig = {}
            for t in d.iterdir():
                if t.is_dir():
                    k = tuple(sorted((str(f.relative_to(t)).split('/', 1)[-1], f.stat().st_size) for f in t.rglob('*') if f.is_file()))
                    if k and k in sig: flags.append(f'{d.name[:50]}: "{t.name[-30:]}" has the same files as "{sig[k][-30:]}" (duplicate?)')
                    sig.setdefault(k, t.name)
        for m in mains:                                  # a supplement saved loose next to a report
            for p in root.glob('*.pdf'):
                if re.match(r'(?i)supplement|appendix', parse_name(p)[2]) and _key(parse_name(p)[0] + parse_name(p)[1]) == _key(parse_name(m)[0] + parse_name(m)[1]): flags.append(f'{p.name[:70]}: supplement saved loose next to its report (run rename --apply)'); break
    DIR.mkdir(parents=True, exist_ok=True); rep = DIR / 'names_report.txt'; rep.write_text('\n'.join(lines) + '\n\nFLAGS\n' + '\n'.join(sorted(set(flags))) + '\n')
    print(f'{n_papers} supplement folders, {n_files} files in all; full list of names: {rep}')
    print(f'{len(set(flags))} flags' + (':' if flags else ' (none)'))
    for f in sorted(set(flags))[:15]: print('  -', f)


# ---------------------------------------------------------------------------------------------
# The guided flow: every command ends by saying what comes next, so nobody has to remember it.

STAGE = DIR / 'stage.json'
QUESTIONS = [
    ('which', 'Which reports should I look for supplementary materials for? (the new PDFs in off-shoot-papers; also the seed papers?)'),
    ('auto', 'May I download them automatically: first by script (publisher pages, Zenodo, figshare, OSF, GitHub up to 30 MB), then with browser automation for the rest? (yes / no, only list them)'),
    ('brave', 'Brave asks per site before it allows downloads that a script starts. Have you added the publisher sites to Brave (brave://settings/content/automaticDownloads, list in brave_allowed_download_sites.txt)? (yes / no, the pages open for you instead)'),
    ('big', 'A repository over 30 MB: download it anyway (yes) or list it for you to decide (no)?'),
]


def _stage():
    return json.loads(STAGE.read_text()) if STAGE.exists() else {}


def next_step():
    cmd = 'python3 pipeline/scripts/find_supp_mat.py'
    new = [p for p in offshoot_pdfs() if not re.match(r'(?i)supplement|appendix', parse_name(p)[2])]
    known = {r['pdf'] for r in load_state()} if (DIR / 'state.csv').exists() else set()
    n_new = sum(1 for p in new if str(p) not in known)
    rows = load_state() if (DIR / 'state.csv').exists() else []
    c = {}
    for r in rows: c[r['status']] = c.get(r['status'], 0) + 1
    if n_new: return f'{n_new} new reports without a scan. Ask JP the questions, then run: {cmd} start'
    if c.get('todo'): return f'{c["todo"]} papers not fetched yet. Run: {cmd} fetch'
    if c.get('manual'): return f'{c["manual"]} papers need a manual download. Run: {cmd} manual (20 pages per batch, --part 2 for the next) or use browser automation; after each paper: {cmd} take N (or {cmd} mark N none-found "reason")'
    st = _stage()
    if not st.get('approved'): return f'Downloads finished ({c.get("found", 0)} papers with files, {c.get("none-found", 0)} without). Ask JP to look at the folders and approve; then run: {cmd} approve'
    zips = [z for r in ROOTS for d in _supp_dirs(r) for z in d.glob('*.zip')]
    if zips: return f'{len(zips)} zip files. Ask JP "unzip them?", then run: {cmd} unzip'
    if rename_plan() or _nonconforming(): return f'Names differ from the standard. Ask JP "rename now?", then run: {cmd} rename --apply'
    rep = DIR / 'names_report.txt'; newest = max([d.stat().st_mtime for r in ROOTS for d in _supp_dirs(r)] + [0])
    if not rep.exists() or rep.stat().st_mtime < newest: return f'Read the file names as a gut check. Run: {cmd} names, and give JP the flags'
    return 'Supplementary materials are finished and checked. lives_run.py reads the PDFs in each "- Supplementary" folder together with the report.'


def _nonconforming():
    out = []
    for root in ROOTS:
        mains = _main_pdfs(root)
        for d in _supp_dirs(root):
            m = next((x for x in mains if supp_dir(x).name == d.name), None)
            if not m: out.append(d); continue
            head, yr, _ = parse_name(m)
            for f in d.iterdir():
                if f.is_file() and not f.name.startswith('.') and f.name.lower() not in JUNK:
                    g = SUPP_NAME.match(f.name)
                    if not (g and g['head'] == head and g['yr'] == yr and g['ext'] == g['ext'].lower()): out.append(f)
    return out


def start(a):
    """Begin the supplement flow for new reports: scan them, ask the questions, and (with --go) start the downloads."""
    print('STEP 1 of the supplementary-material flow: scan the new reports.')
    a.extra_dirs = a.hackathon = None; a.rescan = False; scan(a)
    answers = _stage().get('answers', {})
    print('\nQUESTIONS FOR THE USER (Claude: ask these with AskUserQuestion; a person at the terminal answers below):')
    for k, q in QUESTIONS:
        if sys.stdin.isatty():
            ans = input(f'  {q}\n  > ').strip(); answers[k] = ans
        else: print('  -', q)
    if sys.stdin.isatty():
        DIR.mkdir(parents=True, exist_ok=True); st = _stage(); st['answers'] = answers; st['approved'] = False; STAGE.write_text(json.dumps(st, indent=1))
    else: st = _stage(); st['approved'] = False; DIR.mkdir(parents=True, exist_ok=True); STAGE.write_text(json.dumps(st, indent=1))
    if a.go: print(); a.limit = 0; a.only = 0; fetch(a)


def approve(a):
    """JP has looked at the supplement folders and accepts them; the unzip, rename and name check follow."""
    c = {}
    for r in load_state(): c[r['status']] = c.get(r['status'], 0) + 1
    if c.get('todo') or c.get('manual'): print(f'Not yet: {c.get("todo", 0)} not fetched and {c.get("manual", 0)} manual papers are still open.'); return
    st = _stage(); st['approved'] = True; st['approved_on'] = time.strftime('%Y-%m-%d %H:%M'); st['counts'] = c; DIR.mkdir(parents=True, exist_ok=True); STAGE.write_text(json.dumps(st, indent=1)); print('Approved:', c)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('scan'); s.add_argument('--extra-dirs', nargs='*'); s.add_argument('--hackathon'); s.add_argument('--seeds', action='store_true'); s.add_argument('--rescan', action='store_true'); s.set_defaults(f=scan)
    s = sub.add_parser('fetch'); s.add_argument('--limit', type=int, default=0); s.add_argument('--only', type=int, default=0); s.add_argument('--no-fetchpdf', action='store_true'); s.set_defaults(f=fetch)
    s = sub.add_parser('manual'); s.add_argument('--dry-run', action='store_true'); s.add_argument('--batch', type=int, default=20); s.add_argument('--part', type=int, default=1); s.set_defaults(f=manual)
    s = sub.add_parser('take'); s.add_argument('n', type=int); s.add_argument('--downloads', default='~/Downloads'); s.add_argument('--vault', default='~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers'); s.set_defaults(f=take)
    s = sub.add_parser('start'); s.add_argument('--go', action='store_true'); s.add_argument('--seeds', action='store_true'); s.set_defaults(f=start)
    s = sub.add_parser('approve'); s.set_defaults(f=approve)
    s = sub.add_parser('unzip'); s.add_argument('--keep-zip', action='store_true'); s.set_defaults(f=unzip_all)
    s = sub.add_parser('rename'); s.add_argument('--apply', action='store_true'); s.set_defaults(f=rename_all)
    s = sub.add_parser('names'); s.set_defaults(f=names_check)
    s = sub.add_parser('closetabs'); s.set_defaults(f=lambda a: close_tabs()); s.add_argument('--window', type=int, default=0)
    s = sub.add_parser('mark'); s.add_argument('n', type=int); s.add_argument('status'); s.add_argument('note'); s.set_defaults(f=mark)
    s = sub.add_parser('assign'); s.add_argument('file'); s.add_argument('n', type=int); s.set_defaults(f=assign)
    s = sub.add_parser('collect'); s.add_argument('--downloads', default='~/Downloads'); s.set_defaults(f=collect)
    s = sub.add_parser('fixcaps'); s.add_argument('--apply', action='store_true'); s.set_defaults(f=fixcaps)
    s = sub.add_parser('status'); s.set_defaults(f=status)
    a = ap.parse_args(); a.f(a)
    if a.cmd not in ('closetabs',): print('\nNEXT:', next_step())
