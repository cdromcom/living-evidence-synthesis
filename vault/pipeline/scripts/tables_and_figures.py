#!/usr/bin/env python3
"""Saves every captioned table and figure of a paper as a picture, for later use, and opens a local page where JP checks them (JP, 2026-12-16). No model calls, no cost.

  python3 tables_and_figures.py run RUN_ID [RUN_ID ...]   the papers of one or more runs (lives_run.py does this by itself after the extraction)
  python3 tables_and_figures.py all                       every paper of every run whose PDF is on this computer
  python3 tables_and_figures.py score                     compares the boxes the code finds with every box JP drew or approved; run it before and after any change to the crop rules
  python3 tables_and_figures.py serve [--no-open]         the checking page at http://127.0.0.1:8791 (stop with Ctrl-C)

Pictures:  sysrev/tables-and-figures/<surname>-<year>-<short title>/table-02_p07_<caption words>.png   (p07 = PDF page; supp1-p03 = page 3 of the first supplement)
Index:     sysrev/tables-and-figures/index.csv   one row per picture, and one per caption that has no picture
Papers:    sysrev/tables-and-figures/papers.json  folder, citekey, title, PDF
First list: sysrev/tables-and-figures/look-first.json  pictures that look wrong, incomplete, or missing to a reviewer, shown first on the checking page until JP marks them
JP's marks: pipeline/provenance/crop-corrections.json, read by pdf_pages.visual_blocks, so quote pictures and number checks use JP's boxes too.
The pictures stay on this computer (copyrighted papers): the folder is in .gitignore and check_repo_sync.py skips it. Node pages are never read or written."""
import argparse, contextlib, csv, fcntl, datetime, json, re, subprocess, sys, threading, unicodedata
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fitz, pdf_pages as pp
PIPE = Path(__file__).resolve().parent.parent; VAULT = PIPE.parent; OUT = VAULT / 'sysrev' / 'tables-and-figures'; PORT = 8791; NO_CAPTION = 'Table (no caption)'
STOP = set('a an the of for in on to and or with by from at as is are was were we our this that these those its their using used use between across per vs via be into than each all'.split())
COLS = ['paper_folder', 'citekey', 'kind', 'label', 'file', 'part', 'pdf_page', 'page_in_file', 'caption', 'x0', 'y0', 'x1', 'y1', 'checked_by_human_expert', 'look_first', 'id', 'page_key']


def words(t, n, cap=48):
    """The first n telling words of a text, hyphenated, lower case."""
    w = [x for x in re.sub(r"[^a-z0-9\- ]+", ' ', re.sub('[\u2010-\u2015]', '-', re.sub("['\u2019]", '', unicodedata.normalize('NFKD', t).lower())).encode('ascii', 'ignore').decode()).split() if x not in STOP and x.strip('-')]
    while len('-'.join(w[:n])) > cap and n > 1: n -= 1
    return re.sub(r'-+', '-', '-'.join(x.strip('-') for x in w[:n]))[:cap].strip('-')


def caption_words(cap):
    """The first words of a caption without its label (also when the label is printed twice), with words split at a line end joined again."""
    for _ in range(2): cap = re.sub(pp._CAPTION.pattern + r'[a-z]?\s*[.:|]?', '', cap, flags=re.I)
    return words(re.sub(r'([^\W\d_])- (?!and |or |to )([a-z])', r'\1\2', cap), 5)


def folder_name(paper, source_pdf, key=None):
    """tu-2026-paperaudit-bench: first author's surname, year, and the short title (the part before a colon or question mark when it has at most 4 words, else the first 4 telling words)."""
    m = re.match(r'(.+?) - (\d{4}) - (.+?)(?:\.pdf)?$', source_pdf); who, year, title = m.groups() if m else ((paper.get('authors') or 'unknown'), str(paper.get('year') or ''), paper.get('title') or source_pdf)
    if not isinstance(who, str): who = str(who[0])
    k = re.match(r'[a-z]+(?=[A-Z])', key or ''); who = k[0] if k else who   # the surname as it is in the citekey
    title = paper.get('title') or title; head = re.split(r'[:?]', title)[0]
    return '-'.join(x for x in (words(re.split(r' et al| and |,', who)[0], 2), re.sub(r'\D', '', year)[:4], words(head if len(head.split()) <= 4 else title, 4, 40)) if x)


def load(name, default):
    f = OUT / name; return json.loads(f.read_text(encoding='utf-8')) if f.exists() else default


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True); t = path.with_suffix('.tmp'); t.write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding='utf-8'); t.replace(path)


def read_index():
    f = OUT / 'index.csv'
    if not f.exists(): return []
    with open(f, encoding='utf-8', newline='') as h: return list(csv.DictReader(h))


def write_index(rows):
    OUT.mkdir(parents=True, exist_ok=True); t = OUT / 'index.tmp'
    rows.sort(key=lambda r: (r['paper_folder'], int(r['pdf_page']), r['id']))
    with open(t, 'w', encoding='utf-8', newline='') as h: w = csv.DictWriter(h, COLS); w.writeheader(); w.writerows(rows)
    t.replace(OUT / 'index.csv')


@contextlib.contextmanager
def index_lock():
    """One program at a time may remake pictures and index.csv (a run and the checking page can be open together)."""
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / '.lock', 'w') as h: fcntl.flock(h, fcntl.LOCK_EX); yield


def part_of(entry, page):
    """('paper', page) or ('supplement 1', page in that file) for a page of the combined PDF."""
    k = entry.get('main_pages')
    if not k or page <= k: return 'paper', page
    for i, s in enumerate(entry.get('supplements') or [], 1):
        if page <= k + s['pages']: return f'supplement {i}', page - k
        k += s['pages']
    return 'supplement', page - entry['main_pages']


def caption_text(page, label, rect):
    """The whole caption with this label inside or nearest to the block."""
    cs = [c for c in pp.caption_blocks(page) if c['label'] == label]
    if not cs: return ''
    r = min(cs, key=lambda c: abs(c['rect'].y0 - rect.y0) + abs(c['rect'].y1 - rect.y1) if not c['rect'].intersects(rect) else -1)['rect']
    if page.rotation: r = r * page.derotation_matrix
    t = ' '.join(page.get_text(clip=r).split())
    if re.fullmatch(pp._CAPTION.pattern + r'\s*[.:|]?\s*', t): t = next((' '.join(b[4].split()) for b in page.get_text('blocks') if fitz.Rect(b[:4]).intersects(r) and ' '.join(b[4].split()).startswith(t)), t)   # the label stands alone on the first line
    k = t.find(label)
    return t[k:] if k > 0 and k < 12 else t   # letters of a diagonal 'ARTICLE IN PRESS' stamp before the label (Ying 2026 Figures 2 and 3)


def cut_words(page, rect):
    """Words that the edge of a box cuts through: part of the table is outside the box, or a strip of other text is inside it."""
    n = 0
    for w in page.get_text('words'):
        q = fitz.Rect(w[:4]) * page.rotation_matrix
        if q.get_area() > 0 and 0.15 < (q & rect).get_area() / q.get_area() < 0.85 and any(c.isalnum() for c in w[4]): n += 1
    return n


def paper_rows(folder, entry, only=None, others=()):
    """Index rows of one paper, without writing anything: its blocks with a label, then its captions without a picture. only = one PDF page (others = the rows of the other pages)."""
    doc = fitz.open(Path(entry['pdf']).expanduser()); rows = []; caps = []; names = set(); seen = {}; allm = pp.corrections(); first = load('look-first.json', {})
    def blocks_of(k):
        if k not in seen: seen[k] = pp.visual_blocks(doc[k])
        return seen[k]
    legends = pp.legend_figures(doc, blocks_of) if not only or (not pp.caption_blocks(doc[only - 1]) and any(not b['label'] and b['what'] in ('image', 'drawing', 'table') for b in blocks_of(only - 1))) else {}   # one page: only a caption-free page with a graphic can be a figure after a legend page, so the whole paper is read only then (saving on the checking page, JP 2026-12-17)
    for i, page in enumerate(doc):
        if only and i + 1 != only: continue
        pk = pp.page_key(page); marks = allm.get(pk, {}); part, pin = part_of(entry, i + 1); blocks = [b for b in blocks_of(i) if b['label']]; more = pp.continued_table(doc, i, blocks_of)   # the part of a table whose caption is on another page
        if more and f"{more['label']} (continued)#1" not in marks: blocks.append({'id': f"{more['label']} (continued)#1", 'label': more['label'], 'rect': more['rect'], 'what': 'table'})
        for x in (pp.caption_after_table(doc, i, blocks_of), legends.get(i)):   # a table whose caption starts the next page, a figure on its own page after a page of legends (JP, 2026-12-17)
            if x and not any(o['label'] == x['label'] for o in blocks) and f"{x['label']}#1" not in marks: blocks.append({'id': f"{x['label']}#1", 'label': x['label'], 'rect': x['rect'], 'what': 'table' if x['label'].startswith('Table') else 'image', 'of': x['of']})
        def row(id_, label, rect, what='', cap=''):
            x = re.match(r'(?:Table|Figure) [A-Z]?\d+([a-z])\b', id_); abc = x[1] if x else ''; m = marks.get(id_, {}); kind = 'table'   # Table 4a and Table 4b stay apart
            kind = 'table' if label.startswith('Table') else 'figure'; num = re.sub(r'\D', '', label); s = ''.join(re.findall(r'([A-Z])\d', label)).lower()
            base = f"{kind}-{s + format(int(num), '02d') + abc if num else 'no-caption'}_{'p' if part == 'paper' else 'supp' + part.split()[-1] + '-p'}{pin:02d}"; tail = 'continued' if '(continued)' in id_ else caption_words(cap); f = base + ('_' + tail if tail else '')
            while f in names: f += '-b'
            names.add(f)
            return {'paper_folder': folder, 'citekey': entry.get('citekey') or '', 'kind': kind, 'label': label if label.endswith(abc) else label + abc, 'file': f + '.png' if rect is not None else '', 'part': part, 'pdf_page': i + 1, 'page_in_file': pin, 'caption': cap,
                    **dict(zip(('x0', 'y0', 'x1', 'y1'), [round(v, 1) for v in rect] if rect is not None else [''] * 4)), 'checked_by_human_expert': {'correct': 'yes, correct', 'redrawn': 'yes, box redrawn', 'nothing': 'yes, nothing to save'}.get(m.get('status'), 'no'), 'look_first': '', 'id': id_, 'page_key': pk}
        here = []
        for b in blocks: here.append(row(b['id'], b['label'], b['rect'], b['what'], '(table continued from or on another page)' if '(continued)' in b['id'] else caption_text(doc[b['of'] - 1], b['label'], doc[b['of'] - 1].rect) if 'of' in b else caption_text(page, b['label'], b['rect'])))
        for r, b in zip(here, blocks):
            r['look_first'] = first.get(f"{folder}|{i + 1}|{r['id']}", '')   # also for a checked picture, when a reviewer asks JP to check it again
            if r['checked_by_human_expert'] != 'no': continue
            if any(o is not b and (o['rect'] & b['rect']).get_area() > 0.1 * min(o['rect'].get_area(), b['rect'].get_area()) for o in blocks): r['look_first'] = 'overlaps another picture'
            elif min(b['rect'].width, b['rect'].height) < 45 and '(continued)' not in b['id']: r['look_first'] = 'very small picture'
            elif cut_words(page, b['rect']) >= 3: r['look_first'] = 'the edge of the box cuts through a line of text'
            if b.get('of') and r['label'].startswith('Figure'): r['look_first'] = f"figure on a page of its own, named by the order of the legends on PDF page {b['of']}; please check the name"

            r['look_first'] = first.get(f"{folder}|{i + 1}|{r['id']}") or r['look_first']
        rows += here; caps += [(i, page, part, c, row) for c in pp.caption_blocks(page)]
        for id_, m in marks.items():
            if m['status'] == 'nothing': rows.append(row(id_, m['label'], None, cap=caption_text(page, m['label'], page.rect)))
    have = {(r['part'], r['label']) for r in [*rows, *others]}
    for i, page, part, c, row in caps:   # a caption whose label has no picture anywhere in the same file
        if (part, c['label']) in have: continue
        have.add((part, c['label'])); r = row(c['label'] + '#1', c['label'], None, cap=caption_text(page, c['label'], c['rect'])); r['look_first'] = 'caption without a picture'; rows.append(r)
    for k, why in first.items():   # a table or figure a reviewer saw on a page where the code found neither a picture nor a caption
        fo, n, id_ = k.split('|'); n = int(n)
        if fo != folder or (only and n != only) or any(int(r['pdf_page']) == n and r['id'] == id_ for r in rows): continue
        page = doc[n - 1]; part, pin = part_of(entry, n); label = id_.split('#')[0].replace(' (continued)', '')
        rows.append({**dict.fromkeys(COLS, ''), 'paper_folder': folder, 'citekey': entry.get('citekey') or '', 'kind': 'table' if label.startswith('Table') else 'figure', 'label': label, 'part': part, 'pdf_page': n, 'page_in_file': pin, 'checked_by_human_expert': 'no', 'look_first': why, 'id': id_, 'page_key': pp.page_key(page)})
    return rows


def save_paper(folder, entry, only=None):
    with index_lock(): return _save_paper(folder, entry, only)


def _save_paper(folder, entry, only):
    """Writes the pictures of one paper (or of one PDF page of it, `only`) and returns the rows it made. Pictures of this paper that the old index names and the new one does not are removed."""
    old = read_index(); same = lambda o: o['paper_folder'] == folder and (not only or int(o['pdf_page']) == only)   # the rows this call replaces
    rows = paper_rows(folder, entry, only, [o for o in old if o['paper_folder'] == folder and not same(o)]); d = OUT / folder; d.mkdir(parents=True, exist_ok=True); pdf = str(Path(entry['pdf']).expanduser()); doc = fitz.open(pdf)
    for r in rows:
        if r['file']: pp.crop_block(doc, int(r['pdf_page']), {'rect': fitz.Rect(*[r[k] for k in ('x0', 'y0', 'x1', 'y1')]), 'label': r['label'], 'what': r['kind']}, str(d / r['file']))
    keep = {r['file'] for r in rows}
    for o in old:
        if same(o) and o['file'] and o['file'] not in keep: (d / o['file']).unlink(missing_ok=True)
    write_index([o for o in old if not same(o)] + rows)
    return rows


def add_papers(manifests):
    """Saves the papers of the given run manifests. The same PDF (SHA-256) or citekey is one folder. Returns [(folder, rows)]; papers whose PDF is not on this computer are printed."""
    import citekey_resolver as CR
    papers = load('papers.json', {}); done = []; todo = {}; gone = {}
    for mf in manifests:
        for ck, p in json.loads(Path(mf).read_text(encoding='utf-8'))['papers'].items():
            pdf = Path(p['pdf']).expanduser()
            if not pdf.exists(): gone[ck] = str(pdf); continue
            f = Path(mf).parent / ck / 'picost.json'; info = json.loads(f.read_text(encoding='utf-8')).get('paper', {}) if f.exists() else {}
            if ck not in todo or info: todo[ck] = (p, info)   # a later run replaces an earlier one
    for ck, (p, info) in todo.items():
        src = p.get('source_pdf') or Path(p['pdf']).name; key = CR.resolve(info, ck)['citekey'] if info.get('title') else None
        fo = next((k for k, v in papers.items() if v['sha256'] == p['sha256'] or (key and v.get('citekey') == key)), None)
        if fo and papers[fo].get('supplements') and not p.get('supplements') and Path(papers[fo]['pdf']).expanduser().exists(): p = {**p, **{k: papers[fo][k] for k in ('pdf', 'sha256', 'main_pages', 'supplements')}}; src = papers[fo]['source_pdf']   # a run without the supplements does not replace the PDF that has them
        if not fo:
            fo = base = folder_name(info, src, key); n = 2
            while fo in papers: fo = f'{base}-{n}'; n += 1
        papers[fo] = {'citekey': key or papers.get(fo, {}).get('citekey'), 'title': info.get('title') or src, 'source_pdf': src, 'pdf': p['pdf'], 'sha256': p['sha256'], 'main_pages': p.get('main_pages'), 'supplements': p.get('supplements') or []}
        rows = save_paper(fo, papers[fo]); dump(OUT / 'papers.json', papers); done.append((fo, rows))
        print(f"  {fo}: {sum(1 for r in rows if r['file'])} pictures, {sum(1 for r in rows if r['look_first'] == 'caption without a picture')} caption(s) without one")
    for ck, f in gone.items():
        if ck not in todo: print(f'  NOT SAVED, the PDF is not on this computer: {ck} ({f})')
    return done


# ---------------------------------------------------------------- the checking page
LOCK = threading.Lock()


def mark(folder, page_no, id_, status, label=None, rect=None):
    """Records one decision of JP and saves the paper's pictures again."""
    papers = load('papers.json', {}); e = papers[folder]; doc = fitz.open(Path(e['pdf']).expanduser()); page = doc[page_no - 1]; pk = pp.page_key(page)
    db = json.loads(pp.CORRECTIONS.read_text(encoding='utf-8')) if pp.CORRECTIONS.exists() else {'_about': "JP's decisions from the checking page of tables_and_figures.py. Keys: a hash of the page's content, then label#order on the page. Boxes are in points, as the page is shown. pdf_pages.visual_blocks applies them.", 'pages': {}}
    marks = db['pages'].setdefault(pk, {})
    first = load('look-first.json', {}); fk = f'{folder}|{page_no}|{id_}'
    if status == 'undo':
        why = marks.pop(id_, {}).get('look_first')
        if why: first[fk] = why; dump(OUT / 'look-first.json', first)   # back on the first list
    else:
        cur = next((b for b in pp.visual_blocks(page) if b['id'] == id_), None); m = re.fullmatch(r'\s*(table|figure|fig\.?)\s*([a-z]?\d+)[a-z]?\s*', label or id_.split('#')[0], re.I)
        if not m and label != NO_CAPTION: raise ValueError('The name must look like Table 2, Figure 3, or Table S4.')
        label = pp._label(m[1], m[2]) if m else label
        if status == 'correct' and marks.get(id_, {}).get('status') == 'redrawn': status, rect = 'redrawn', marks[id_]['rect']   # JP approves a box JP drew
        if status == 'new': k = 1 + max([int(x.split('#')[1]) for x in [b['id'] for b in pp.visual_blocks(page)] + list(marks) if x.split('#')[0] == label] or [0]); id_, status = f'{label}#{k}', 'redrawn'
        if status == 'correct' and rect is None: rect = list(cur['rect'])
        if status == 'redrawn':
            r = fitz.Rect(rect) & page.rect
            if r.is_empty or r.width < 15 or r.height < 10: raise ValueError('The box is too small.')
            rect = list(r)
        code = next((x for x in with_ids(pp.found_blocks(page)) if x['id'] == id_), None)   # what the code found, kept beside JP's box: the pairs that new crop rules are made from and tested on (score)
        why = first.get(fk) or marks.get(id_, {}).get('look_first')
        marks[id_] = {**({'look_first': why} if why else {}), 'code_rect': [round(v, 1) for v in code['rect']] if code else None, 'status': status, 'label': label, 'rect': [round(v, 1) for v in rect] if status != 'nothing' else None, 'paper': folder, 'pdf_page': page_no, 'by': 'JP', 'date': datetime.date.today().isoformat()}
    if not marks: db['pages'].pop(pk)
    if status != 'undo' and first.pop(fk, None): dump(OUT / 'look-first.json', first)
    dump(pp.CORRECTIONS, db); save_paper(folder, e, page_no)
    for step in (-1, 1):   # the parts of this table on the pages before and after depend on this page
        n = page_no + step; more = id_.startswith('Table')
        while more and 1 <= n <= len(doc):
            had = [r for r in read_index() if r['paper_folder'] == folder and int(r['pdf_page']) == n and '(continued)' in r['id']]; more = bool(had) or any('(continued)' in r['id'] for r in save_paper(folder, e, n))
            if had: save_paper(folder, e, n)
            n += step
    return id_


def with_ids(blocks):
    n = {}
    for b in blocks: n[b['label']] = n.get(b['label'], 0) + 1; b['id'] = f"{b['label']}#{n[b['label']]}"
    return blocks


def score():
    """How well the crop code alone finds the boxes JP drew or approved: the share of words the two boxes have in common (or of area, for a picture without words)."""
    papers = load('papers.json', {}); out = []
    for pk, g in pp.corrections().items():
        for id_, m in g.items():
            if m['status'] == 'nothing' or m['label'] == NO_CAPTION or m['paper'] not in papers: continue
            page = fitz.open(Path(papers[m['paper']]['pdf']).expanduser())[m['pdf_page'] - 1]; j = fitz.Rect(m['rect']); b = next((x['rect'] for x in with_ids(pp.found_blocks(page)) if x['id'] == id_), None); s = 0
            if b:
                ws = [fitz.Rect(w[:4]) * page.rotation_matrix for w in page.get_text('words')]; held = lambda r: {i for i, w in enumerate(ws) if (w & r).get_area() > 0.5 * w.get_area()}; x, y = held(b), held(j); area = (b & j).get_area() / ((b | j).get_area() or 1)
                s = len(x & y) / len(x | y) if y else area
            out.append((s, m['paper'], m['pdf_page'], id_, m['status']))
    for s, *r in sorted(out): print(f'  {s:4.0%}', *r) if s < 0.9 else None
    print(f"{sum(1 for o in out if o[0] >= 0.9)} of {len(out)} boxes match JP's (at least 90% of the words in common). The others are listed above.")
    return out


def open_page():
    """Opens the checking page in Brave. Starts its server first when it is not running, and starts it again when the code changed since. The server goes on after the run ends."""
    import os, signal, time, urllib.request
    def who():   # the answer of our own server, {} for another program on the port, None when nothing answers
        try: a = json.loads(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/version', timeout=3).read())
        except (ConnectionError, TimeoutError): return None
        except Exception as e: return None if isinstance(getattr(e, 'reason', None), ConnectionError) else {}
        return a if isinstance(a, dict) and a.get('page') == 'tables_and_figures' else {}
    a = who()
    if a and a['code'] != code_version(): os.kill(a['pid'], signal.SIGTERM); time.sleep(1); a = who()
    if a is None:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve()), 'serve', '--no-open'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        end = time.time() + 15
        while a is None and time.time() < end: time.sleep(0.25); a = who()
    if not a: print(f"The checking page did not open: {'another program uses port ' + str(PORT) if a == {} else 'its server did not start'}. Start it with: python3 {Path(__file__).resolve()} serve"); return False
    subprocess.run(['open', '-a', 'Brave Browser', f'http://127.0.0.1:{PORT}'], timeout=30); return True


def code_version(): return [(PIPE / 'scripts' / f).stat().st_mtime for f in ('tables_and_figures.py', 'tables_and_figures_page.html', 'pdf_pages.py')]


def serve(open_page=True):
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from urllib.parse import urlparse, parse_qs
    import os; started = {'page': 'tables_and_figures', 'pid': os.getpid(), 'code': code_version()}; html = (PIPE / 'scripts' / 'tables_and_figures_page.html').read_bytes(); hosts = {f'127.0.0.1:{PORT}', f'localhost:{PORT}'}
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def send(self, body, kind='application/json', code=200):
            if not isinstance(body, bytes): body = json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code); self.send_header('Content-Type', kind); self.send_header('Content-Length', str(len(body))); self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            if self.headers.get('Host') not in hosts: return self.send({'error': 'local use only'}, code=403)
            u = urlparse(self.path); q = {k: v[0] for k, v in parse_qs(u.query).items()}
            if u.path == '/': return self.send(html, 'text/html; charset=utf-8')
            if u.path == '/version': return self.send(started)
            with LOCK:
                papers = {k: v for k, v in load('papers.json', {}).items() if Path(v['pdf']).expanduser().exists()}   # a paper whose PDF is gone cannot be checked
                if u.path == '/items': return self.send({'items': [r for r in read_index() if r['paper_folder'] in papers], 'papers': {k: {'title': v['title'], 'citekey': v['citekey'], 'pages': fitz.open(Path(v['pdf']).expanduser()).page_count} for k, v in papers.items()}})
                if u.path == '/page' and q.get('paper') in papers:
                    d = fitz.open(Path(papers[q['paper']]['pdf']).expanduser()); n = int(q['n'])
                    if 1 <= n <= len(d): return self.send(d[n - 1].get_pixmap(dpi=130).tobytes('png'), 'image/png')
                if u.path == '/size' and q.get('paper') in papers: r = fitz.open(Path(papers[q['paper']]['pdf']).expanduser())[int(q['n']) - 1].rect; return self.send([r.width, r.height])
                if u.path == '/picture':
                    r = next((r for r in read_index() if r['paper_folder'] == q.get('paper') and r['file'] == q.get('file')), None)   # only files the index names
                    if r and r['file']: return self.send((OUT / r['paper_folder'] / r['file']).read_bytes(), 'image/png')
            self.send({'error': 'not found'}, code=404)
        def do_POST(self):
            if self.headers.get('Host') not in hosts or self.headers.get('Origin') not in {f'http://{h}' for h in hosts} or self.path != '/mark': return self.send({'error': 'local use only'}, code=403)
            b = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            try:
                if b['status'] not in ('correct', 'redrawn', 'nothing', 'new', 'undo'): raise ValueError('unknown choice')
                with LOCK: id_ = mark(b['paper'], int(b['page']), b.get('id') or '', b['status'], b.get('label'), b.get('rect')); self.send({'ok': True, 'id': id_, 'items': [r for r in read_index() if r['paper_folder'] == b['paper']]})
            except (ValueError, KeyError, TypeError) as e: self.send({'error': str(e)}, code=400)
    srv = ThreadingHTTPServer(('127.0.0.1', PORT), H); print(f'Checking page: http://127.0.0.1:{PORT}', flush=True)
    if open_page: subprocess.run(['open', '-a', 'Brave Browser', f'http://127.0.0.1:{PORT}'])
    srv.serve_forever()


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('cmd', choices=['run', 'all', 'score', 'serve']); ap.add_argument('runs', nargs='*'); ap.add_argument('--no-open', action='store_true'); a = ap.parse_args()
    if a.cmd == 'serve': serve(not a.no_open)
    elif a.cmd == 'score': score()
    else:
        ms = [PIPE / 'runs' / r / 'manifest.json' for r in a.runs] if a.cmd == 'run' else sorted((PIPE / 'runs').glob('20*/manifest.json'))
        done = add_papers(ms); print(f"{len(done)} papers, {sum(1 for _, rs in done for r in rs if r['file'])} pictures in {OUT}")
