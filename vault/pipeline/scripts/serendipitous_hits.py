#!/usr/bin/env python3
"""Serendipitous hits (Claude Opus 5.5 for JP; written 2026-12-18, made general the same day): citation chasing from any seed paper JP gives,
backward (the works a seed cites) and forward (the works that cite it), screened like every other record and logged in the tab TAB of the screening workbook.

  python3 serendipitous_hits.py run --doi 10.x/abc [--doi ...] [--openalex W123] [--pdf PATH --label "Smith 2027" [--doi DOI_OF_THAT_PDF]]
                                    [--direction both|backward|forward] [--direct W456 ...] [--no-push]
        registers the seeds, chases them, adds OpenAlex and Crossref metadata, marks records already in the workbook, screens only the new records
        (Sonnet 5.6 decides since 2026-12-21, Haiku 5.5 before; Perplexity Decider 1.3 beside it; Opus 5.6 second opinion; the approved PIRD-OT prompt), then rebuilds the tab with JP's labels carried over.
  python3 serendipitous_hits.py table --source "Smith 2027, Table 2" --file names.tsv   adds study names to look for (one "label<TAB>title regex" per line)
  python3 serendipitous_hits.py screen | push                                            the last two steps alone

How each seed is chased:
  DOI or OpenAlex id: backward = the OpenAlex reference list of the seed; forward = every OpenAlex work whose references include the seed.
  PDF: the text is read with the lit parser; when the PDF's DOI is given and OpenAlex has the work with a reference list, that list is used instead.
       Each reference in the PDF is matched to a record by arXiv id, DOI, a Crossref query, then OpenAlex searches; a match must have its title inside
       the reference text (fuzzy, 90 or more), must not be a book review, and must be within 2 years of the year printed in the reference. References
       that match nothing are kept as rows judged from the reference text. Forward chasing needs the seed in OpenAlex (a DOI that OpenAlex knows).
  --direct W456: adds one OpenAlex work found by a direct search (a study named in a table but in no seed's references).
Store (one place for all runs): WD/seeds.json, tables.json, records.json (each record lists [seed id, direction] links), screen.json.
Nothing is added to the weekly screening state. Keys come from ~/.config/lives-ai-raters/.env and are never printed."""
import argparse, html, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
from datetime import date
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
WD = Path.home() / '.cache/lives-bench/serendipitous-hits'; WD.mkdir(parents=True, exist_ok=True)
TAB = 'serendipitious-hits'   # the name JP gave, spelled as JP typed it
UA = 'LIVES-DP/1.0 (research tool)'
SEL = 'id,doi,title,publication_year,authorships,primary_location,abstract_inverted_index,type'


def load(name, default):
    f = WD / name; return json.loads(f.read_text()) if f.exists() else default


def save(name, obj):
    (WD / name).write_text(json.dumps(obj, indent=1, ensure_ascii=False))


def env():
    for l in Path('/Users/ppatel/.config/lives-ai-raters/.env').read_text().splitlines():
        if '=' in l and not l.lstrip().startswith('#'): k, v = l.split('=', 1); os.environ.setdefault(k.strip(), v.strip().strip('"\''))


def get(url):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 + 3 * k)
        except Exception: time.sleep(2 + 3 * k)
    return None


def oa(path, **q):
    if os.environ.get('OPENALEX_API_KEY'): q['api_key'] = os.environ['OPENALEX_API_KEY']
    return get('https://api.openalex.org/' + path + '?' + urllib.parse.urlencode(q))


def abstract(inv):
    if not inv: return ''
    pos = sorted((i, w) for w, ii in inv.items() for i in ii); return ' '.join(w for _, w in pos)


def blank():
    return {'links': [], 'openalex': '', 'doi': '', 'title': '', 'year': None, 'authors': [], 'venue': '', 'oa_type': '', 'abstract': '', 'abstract_source': '', 'cite': '', 'found': date.today().isoformat()}


def from_work(w, rec):
    rec.update({'openalex': w['id'].rsplit('/', 1)[-1], 'doi': (w.get('doi') or '').replace('https://doi.org/', ''), 'title': w.get('title') or '', 'year': w.get('publication_year'),
                'authors': [a['author']['display_name'] for a in w.get('authorships', [])], 'venue': ((w.get('primary_location') or {}).get('source') or {}).get('display_name') or '',
                'oa_type': w.get('type') or '', 'abstract': abstract(w.get('abstract_inverted_index')), 'abstract_source': 'OpenAlex' if w.get('abstract_inverted_index') else ''})
    return rec


def crossref_meta(r):
    if not r['doi']: return
    m = (get('https://api.crossref.org/works/' + urllib.parse.quote(r['doi'])) or {}).get('message') or {}
    dp = ((m.get('published') or m.get('issued') or {}).get('date-parts') or [[None]])[0]
    r.update({'cr_type': m.get('type', ''), 'cr_container': '; '.join(m.get('container-title') or []), 'cr_published': '-'.join(str(x) for x in dp if x) if dp and dp[0] else '', 'cr_publisher': m.get('publisher', '')})
    if not r['abstract'] and m.get('abstract'): r['abstract'] = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m['abstract']))).strip(); r['abstract_source'] = 'Crossref'


def resolve(cite):
    """One reference string -> an OpenAlex work, or None. arXiv id, then DOI, then a Crossref bibliographic query, then an OpenAlex title search; a match needs the title inside the reference (fuzzy, 90 or more)."""
    from rapidfuzz import fuzz
    cite = re.sub(r'org/\s+abs', 'org/abs', re.sub(r'(arxiv\.)\s+(org)', r'\1\2', cite, flags=re.I))   # the PDF text breaks some URLs with spaces
    first = re.split(r'[,.]| and ', cite.strip(), 1)[0].split()[-1].lower() if cite.strip() else ''   # first author's surname as printed
    yrs = [int(y) for y in re.findall(r'\b(19[5-9]\d|20[0-4]\d)\b', re.sub(r'https?://\S+|arXiv:\S+|\d{4}\.\d{4,5}|accessed[^.]*', '', cite, flags=re.I))]
    def ok(w):
        """Title inside the reference; not a book review (a review's title names the book's author, as the 2010 review of Gelman and Hill 2007 did);
        published no more than a year before the earliest printed year and no more than 5 after the latest (a preprint can appear years later in a journal)."""
        if not (w and w.get('title')) or fuzz.partial_ratio(w['title'].lower(), cite.lower()) < 90: return False
        if re.match(r'\s*(book reviews?|review of)\b', w['title'], re.I) or w.get('type') == 'book-review' or (len(first) > 2 and first in w['title'].lower()): return False
        y = w.get('publication_year'); return not (yrs and y and (y < min(yrs) - 1 or y > max(yrs) + 5))
    ax = re.search(r'(?:arxiv\.org/(?:abs/)?\s*|arXiv:)(\d{4}\.\d{4,5})', cite)
    if ax:
        w = oa('works/doi:10.48550/arxiv.' + ax.group(1), select=SEL)
        if w: return w, 'arXiv id'
    d = re.search(r'doi:\s*(10\.\d{4,9}/\S+?)\.?(?:\s|$|URL)', cite)
    if d:
        w = oa('works/doi:' + d.group(1).rstrip('.'), select=SEL)
        if w: return w, 'DOI'
    q = re.sub(r'URL\s*\S+|https?://\S+', '', cite)
    cr = ((get('https://api.crossref.org/works?rows=3&query.bibliographic=' + urllib.parse.quote(q[:300])) or {}).get('message') or {}).get('items') or []
    for it in cr:
        if it.get('DOI') and it.get('type') != 'book-review':
            w = oa('works/doi:' + it['DOI'], select=SEL)
            if ok(w): return w, 'Crossref query'
    for w in (oa('works', search=q[:250], per_page=5, select=SEL) or {}).get('results', []):
        if ok(w): return w, 'OpenAlex search'
    for seg in [x.strip(' .') for x in re.split(r'\.\s|\.(?=[A-Z])', q) if len(x.strip()) > 25][:3]:   # each sentence-like part of the reference as a title
        for w in (oa('works', filter='title.search:' + re.sub(r'[,:;?!\"]', ' ', seg)[:200], per_page=5, select=SEL) or {}).get('results', []):
            if w.get('title') and fuzz.ratio(w['title'].lower().strip(' .'), seg.lower()) >= 90 and ok(w): return w, 'OpenAlex title search'
    return None, ''


def work_records(ids):
    """OpenAlex ids -> {id: record} with OpenAlex metadata, 50 per call."""
    out = {}
    for i in range(0, len(ids), 50):
        for w in (oa('works', filter='openalex_id:' + '|'.join(ids[i:i + 50]), per_page=50, select=SEL) or {}).get('results', []):
            r = from_work(w, blank()); out[r['openalex']] = r
    return out


def citing(oid):
    """Every OpenAlex work that cites oid (forward chasing), cursor-paged."""
    out, cur = [], '*'
    while cur:
        res = oa('works', filter='cites:' + oid, per_page=200, cursor=cur, select=SEL) or {}
        out += res.get('results', []); cur = (res.get('meta') or {}).get('next_cursor') if res.get('results') else None
    return out


def pdf_references(path):
    """The reference list of a PDF, one string per reference, from the lit parser's text: entries are split at blank lines (or at [n] / n. numbers),
    the list ends at an appendix heading, page-number lines are dropped, and URLs broken across lines are joined."""
    txt = subprocess.run(['lit', 'parse', str(path)], capture_output=True, text=True).stdout
    lines = txt.splitlines(); starts = [k for k, l in enumerate(lines) if re.fullmatch(r'\s*(\d+\.?\s*)?(references|bibliography|works cited|literature cited)\s*', l, re.I)]
    if not starts: return []
    body = lines[starts[-1] + 1:]
    end = next((k for k, l in enumerate(body) if re.match(r'\s*(appendix\b|appendices\b|supplementary\b|[A-H](\.\d+)?\s+[A-Z]\w*(\s+\S+){1,})', l) and len(l.strip()) < 120 and not re.search(r'\b(19|20)\d\d\b', l)), len(body))
    body = [re.sub(r'^\s*-{2,}\s*Page\s+\d+\s*-{2,}\s*', '', l) for l in body[:end] if not re.fullmatch(r'\s*\d{1,3}\s*', l)]   # lit marks page breaks with '--- Page n ---'
    numbered = sum(bool(re.match(r'\s*(\[\d+\]|\d+\.)\s', l)) for l in body) > 5
    refs, cur = [], []
    for l in body:
        new = (not l.strip()) or (numbered and re.match(r'\s*(\[\d+\]|\d+\.)\s', l))
        if new and cur: refs.append(' '.join(cur)); cur = []
        if l.strip(): cur.append(re.sub(r'^\s*(\[\d+\]|\d+\.)\s+', '', l.strip()) if numbered else l.strip())
    if cur: refs.append(' '.join(cur))
    def fix(r):   # words hyphenated across lines ("Repro- bench"), URLs and DOIs broken after . / _ - ("scientific_ optimism.pdf", "02691728. 2026")
        r = re.sub(r'(?<![/\w.:-])([A-Za-z]{2,})-\s+([a-z]{2,})', r'\1\2', r)
        for _ in range(5): r = re.sub(r'((?:https?://|doi:\s*10\.|\b10\.\d{4,9}/)\S*?[./_-])\s+(?=[\w/])', r'\1', r)   # a URL can break more than once
        return r
    return [fix(r) for r in refs if len(r) > 30]


def short_label(w):
    a = w.get('authorships') or []; s = a[0]['author']['display_name'].split()[-1] if a else 'Anon'
    return f"{s}{' et al.' if len(a) > 2 else (' and ' + a[1]['author']['display_name'].split()[-1] if len(a) == 2 else '')} {w.get('publication_year') or ''}".strip()


def mark(r, tables):
    """Fills r['table'] and r['match']: which table rows name this record (title regex, or author, years and title word)."""
    t = (r['title'] + ' ' + r.get('cite', '')).lower(); allau = ' '.join(r['authors']).lower(); hits = []
    for x in tables:
        if x.get('pattern') and re.search(x['pattern'], t): hits.append((f"{x['label']} ({x['source']})", 'title words'))
        elif x.get('author') and x['author'] in allau and r['year'] in x.get('years', []) and x.get('word', '') in t: hits.append((f"{x['label']} ({x['source']})", 'author, year and title word'))
    r['table'] = '; '.join(h[0] for h in hits); r['match'] = '; '.join(sorted({h[1] for h in hits}))


def link(recs, r, sid, direction, cite=''):
    """Adds record r (or merges it into the record with the same id) with one [seed, direction] link."""
    o = recs.get(r['openalex'])
    if o is None: recs[r['openalex']] = o = r
    if [sid, direction] not in o['links']: o['links'].append([sid, direction])
    if cite and not o.get('cite'): o['cite'] = cite
    return o


def run(a):
    env(); seeds = load('seeds.json', []); recs = {r['openalex']: r for r in load('records.json', [])}; tables = load('tables.json', []); new_ids = set()
    dirs = ['backward', 'forward'] if a.direction == 'both' else [a.direction]
    if a.pdf and len(a.doi) > 1: sys.exit('--pdf takes at most one --doi (the DOI of that PDF); run the other DOIs separately')
    if a.label and len(a.doi if not a.pdf else []) + len(a.openalex) + bool(a.pdf) > 1: sys.exit('--label names one seed; run several seeds without --label (labels are made from authors and year)')
    jobs = [('doi', d) for d in a.doi if not a.pdf] + [('openalex', x) for x in a.openalex] + ([('pdf', a.pdf)] if a.pdf else [])
    for kind, val in jobs:
        w = None
        if kind == 'doi': w = oa('works/doi:' + val.replace('https://doi.org/', ''), select=SEL + ',referenced_works')
        elif kind == 'openalex': w = oa('works/' + val, select=SEL + ',referenced_works')
        elif a.doi: w = oa('works/doi:' + a.doi[0].replace('https://doi.org/', ''), select=SEL + ',referenced_works')
        if kind != 'pdf' and not w: print('skipped: OpenAlex returned no record (not indexed, or OpenAlex did not answer):', val); continue
        sid = w['id'].rsplit('/', 1)[-1] if w else 'PDF-' + re.sub(r'[^A-Za-z0-9]+', '-', a.label or Path(val).stem)[:40].strip('-').upper()
        label = a.label or (short_label(w) if w else Path(val).stem)
        seed = next((x for x in seeds if x['id'] == sid or (kind == 'pdf' and (x.get('pdf') == str(val) or x['label'] == label))), None)   # a PDF given again reuses its seed
        if seed: sid = seed['id']
        if seed is None:
            seed = {'id': sid, 'label': label, 'title': (w or {}).get('title') or Path(val).stem, 'doi': ((w or {}).get('doi') or '').replace('https://doi.org/', ''), 'pdf': str(val) if kind == 'pdf' else '',
                    'added': date.today().isoformat(), 'chased': {}}
            seeds.append(seed)
        refs_oa = (w or {}).get('referenced_works') or []
        if 'backward' in dirs and seed['chased'].get('backward') and not a.rechase: print(label, ': backward chase already done, skipped (--rechase repeats it)')
        elif 'backward' in dirs:
            if refs_oa:
                got = work_records([x.rsplit('/', 1)[-1] for x in refs_oa])
                for r in got.values(): r['resolved_by'] = "seed's OpenAlex reference list"; o = link(recs, r, sid, 'Backward'); new_ids.add(o['openalex'])
                seed['chased']['backward'] = f"{date.today().isoformat()}: {len(got)} references (OpenAlex)"
            elif kind == 'pdf':
                cites = pdf_references(val); un = 0
                for k, c in enumerate(cites, 1):
                    wk, how = resolve(c); r = blank(); r['cite'] = c; r['resolved_by'] = how
                    if wk: from_work(wk, r)
                    else: r['openalex'] = f'{sid}-REF-{k:03d}'; r['title'] = re.sub(r'URL\s*\S+', '', c).strip(); r['resolved_by'] = 'not found in OpenAlex or Crossref'; un += 1
                    o = link(recs, r, sid, 'Backward', c); new_ids.add(o['openalex']); time.sleep(0.1)
                seed['chased']['backward'] = f"{date.today().isoformat()}: {len(cites)} references read from the PDF, {un} matched no record"
            else: seed['chased']['backward'] = f"{date.today().isoformat()}: OpenAlex has no reference list for this seed; give its PDF with --pdf"
        if 'forward' in dirs:
            if w:
                cw = citing(sid)
                for x in cw: r = from_work(x, blank()); r['resolved_by'] = 'OpenAlex: works citing the seed'; o = link(recs, r, sid, 'Forward'); new_ids.add(o['openalex'])
                seed['chased']['forward'] = f"{date.today().isoformat()}: {len(cw)} citing works (OpenAlex)"
            else: seed['chased']['forward'] = f"{date.today().isoformat()}: not possible, the seed is not in OpenAlex"
        print(label, '|', seed['chased'], flush=True)
    for oid in a.direct:
        if not any(x['id'] == 'DIRECT-SEARCH' for x in seeds): seeds.append({'id': 'DIRECT-SEARCH', 'label': 'Direct search', 'title': 'Direct search: studies named in a table but in no seed\'s references', 'doi': '', 'pdf': '', 'added': date.today().isoformat(), 'chased': {}})
        wk = oa('works/' + oid, select=SEL)
        if wk: r = from_work(wk, blank()); r['resolved_by'] = 'OpenAlex title search'; o = link(recs, r, 'DIRECT-SEARCH', 'Direct search'); new_ids.add(o['openalex'])
        else: print('skipped --direct: OpenAlex returned no record for', oid)
    import daily_candidates as DC
    seen = json.loads(DC.STATE.read_text())['seen']; fresh = [recs[i] for i in new_ids if 'cr_type' not in recs[i]]
    for r in fresh:
        crossref_meta(r); r.setdefault('cr_type', ''); r['seen'] = next((seen[k] for k in DC.keys_of({'doi': r['doi'], 'title': r['title']}) if k in seen), ''); time.sleep(0.05)
    for r in recs.values(): mark(r, tables)
    save('seeds.json', seeds); save('records.json', list(recs.values()))
    print(len(new_ids), 'records linked this run;', len(fresh), 'of them new to the store;', len(recs), 'records in all', flush=True)
    screen()
    if not a.no_push: push()


def table(a):
    tables = load('tables.json', []); n = 0
    for l in Path(a.file).read_text().splitlines():
        if '\t' in l: lab, pat = l.split('\t', 1); tables.append({'source': a.source, 'label': lab.strip(), 'pattern': pat.strip()}); n += 1
    save('tables.json', tables); recs = load('records.json', [])
    for r in recs: mark(r, tables)
    save('records.json', recs); print(n, 'names added from', a.source, ';', sum(a.source in r['table'] for r in recs), 'records already match them')


def screen():
    import screen_core as S
    recs = load('records.json', []); old = load('screen.json', []); done = {o['source_id'] for o in old}
    papers = [{'title': r['title'], 'abstract': r['abstract'], 'source_id': r['openalex']} for r in recs if r['openalex'] not in done]
    if not papers: print('nothing new to screen'); return
    wd = WD / ('screen' if not old else f'screen_{len(old)}')
    t0 = time.time(); out = S.screen(papers, wd);   # JP, 2026-12-21: Haiku dropped from screening; the first-pass columns hold Haiku 5.5 answers for records screened before 2026-12-21 and Sonnet 5.6 answers after
    save('screen.json', old + out)
    print(len(out), 'screened in', round((time.time() - t0) / 60, 1), 'min;', {d: sum(o['decision'] == d for o in out) for d in ('include', 'maybe', 'exclude', 'ERROR')}, flush=True)


PIRD_NOTES = ['PIRD-OT Population (P): the research outputs the AI evaluated, as the first-pass model read them from the title and abstract; "Not reported" when the abstract does not say.',
              'PIRD-OT Index test (I): the AI system under test.', 'PIRD-OT Reference test (R): what the AI was compared with (human experts, ground truth).',
              'PIRD-OT Diagnosis of interest (D): the judgement the AI makes (for example, error detection, peer review).', 'PIRD-OT Outcome (O): the reported accuracy or agreement measures; "none" when none.',
              'PIRD-OT Timeframe (T): study period or publication date as stated.']
COLS = [('Row type', 120, 'Input = a seed paper that was chased (or the direct search). Output = one record found from a seed.'),
        ('Date', 100, 'Input rows: the day the seed was added. Output rows: the day the record was first found.'), ('Seed', 260, 'The seed paper(s) that led to this record (several when more than one does), or the direct search; Direction says how, entry by entry.'),
        ('Direction', 110, 'One entry per seed, in the same order as Seed: Backward = the seed cites this record; Forward = this record cites the seed; Direct search = found by searching for a study named in a table.'),
        ('Named in table', 260, "The study's label when it is named in one of the two tables JP sent on 2026-12-18: Wu et al. 2026, Table 1 (peer review generation methods) or Hullman 2026, Table 1 (quality proxies). Blank when in neither."),
        ('Match basis', 150, 'How the record was matched to the table: title words, or author, year and title word.'),
        ('Found by', 150, 'How the record was identified: the seed\'s OpenAlex reference list, or for Hullman references (parsed from the PDF text): arXiv id, DOI, Crossref query or OpenAlex search; blank match = not found.'),
        ('Reference as cited', 300, 'For Hullman references: the reference exactly as printed in the preprint. Blank for the others.'),
        ('Record ID', 130, 'OpenAlex work id; <seed id>-REF-nnn (or HULLMAN-REF-nn) when a PDF reference matched no record; MAMORX-OPENREVIEW for the OpenReview record.'),
        ('DOI', 200, 'DOI; blank when there is none.'), ('Title', 420, 'Title from OpenAlex (or the reference text when no record was found).'),
        ('Year', 70, 'Publication year from OpenAlex.'), ('Authors', 260, 'Authors in byline order (first 8, then the count).'),
        ('Venue (OpenAlex)', 200, 'Journal, conference or repository from OpenAlex.'), ('Type (Crossref)', 120, 'Crossref record type, for example journal-article, proceedings-article, posted-content (a preprint). Blank when Crossref has no record.'),
        ('Container (Crossref)', 220, 'Journal or proceedings title from Crossref.'), ('Published (Crossref)', 110, 'Publication date from Crossref (year-month-day as far as known).'),
        ('Publisher (Crossref)', 160, 'Publisher from Crossref.'), ('Abstract', 460, 'Abstract from OpenAlex, otherwise from Crossref (or OpenReview); blank when none has one (the models then judge from the title).'),
        ('Abstract source', 110, 'OpenAlex, Crossref, OpenReview, or blank (no abstract).'),
        ('Already in screening sheet', 140, 'The day the weekly searches first saw this record (same DOI or normalized title), so it is already in another tab; blank = new to the workbook.'),
        ('Other tabs: where', 220, 'The other tabs of the workbook that hold the same record with a decision or a JP label (same DOI or same title, ignoring case and punctuation); blank = in no other tab.'),
        ('Other tabs: decision', 130, 'The Decision the record got in those tabs (several when it is in more than one); for a row marked duplicate there, the decision it had before it was marked.'),
        ('Other tabs: JP label', 120, "JP's relevant? label for the record in those tabs; blank = not labeled there."),
        ('Unique?', 190, 'unique = in no other tab of the workbook and not one of the 27 seed papers (bold, blue cell; the row text stays black). not unique: one of the 27 seed papers = already in the review from the start. not unique: kept in other tab = another tab has it as include or maybe, or JP labeled it yes there, so JP need not judge it again here. not unique: excluded in other tab = another tab excluded it. Rows that are not unique have gray italic text (JP 2026-12-18).'),
        ('Note', 240, 'Anything to know about the row, for example a changed title.'),
        ('Decision', 100, 'include, maybe or exclude, from the deciding model: the first-pass model relevance 2 or 3 = include, 1 = maybe, 0 = exclude; Perplexity decides only when the first-pass model gave no answer. Same rule and prompt as the other tabs.'),
        ('Decider', 120, 'first (Sonnet 5.6, since 2026-12-21), haiku (Haiku 5.5, before), or perplexity (fallback) when the first-pass model gave no answer.'),
        ('First-pass relevance (0-3)', 110, 'The first-pass model (Claude Sonnet 5.6 since 2026-12-21, Claude Haiku 5.5 before; see Decider) with the approved PIRD-OT screening prompt (config/screen_prompt_pirdot_2026-12-04.txt, sha8 5c92a023), reading the title and abstract: 0 = not eligible, 1 = maybe, 2 = probably eligible, 3 = eligible.'),
        ('First pass: names an AI system?', 110, 'First-pass answer (yes / no / unclear).'), ('First pass: AI evaluates research outputs?', 120, 'First-pass answer (yes / no / unclear).'),
        ('First pass: human or benchmark comparison?', 120, 'First-pass answer (yes / no / unclear).'), ('First pass: study type', 140, 'First pass: evaluation experiment, tool or method, benchmark dataset, survey or review, opinion or position, other.'),
        ('First pass: research output evaluated', 180, 'First pass: what kind of research output the AI evaluates.'), ('First pass: quantitative agreement reported?', 120, 'First-pass answer (yes / no / unclear): does the abstract report agreement or accuracy against humans or a reference standard?'),
        ('First-pass reason', 340, "The first-pass model's one-sentence reason."),
        ('PIRD-OT: Population', 220, PIRD_NOTES[0]), ('PIRD-OT: Index test', 220, PIRD_NOTES[1]), ('PIRD-OT: Reference test', 220, PIRD_NOTES[2]), ('PIRD-OT: Diagnosis of interest', 220, PIRD_NOTES[3]),
        ('PIRD-OT: Outcome', 220, PIRD_NOTES[4]), ('PIRD-OT: Timeframe', 160, PIRD_NOTES[5]),
        ('Decision (PIRD-based)', 120, 'include, maybe or exclude from the PIRD rule (pird_decision.py, JP 2026-12-09): include needs an AI system judging scholarly research reports in a benchmark with a quantitative outcome. Same as the other tabs.'),
        ('PIRD decision basis', 320, 'The criterion that passed or failed for the PIRD-based decision.'),
        ('Perplexity Decider 1.3 relevance (0-3)', 130, 'Perplexity Decider 1.3, run beside the first-pass model on the same title and abstract, 0 to 3. It sets the Decision only when the first-pass model gave no answer. ERROR = no answer.'),
        ('Models agree?', 100, 'yes when the first-pass model and Perplexity give the same send-or-exclude answer (both 1 to 3, or both 0); no otherwise; blank when one gave no answer.'),
        ('JP: relevant? (yes/no)', 120, 'For JP: yes or no.'), ('JP: decision (include/maybe/exclude)', 150, 'For JP: the screening decision.'), ('JP: note', 300, 'For JP: a reason or note.')]
DECISION_COLORS = {'include': 'D9EAD3', 'maybe': 'D9D9D9', 'exclude': 'F4CCCC'}   # light green, light gray, light red (JP 2026-12-18)


def color_requests(sid, m, rgb):
    """Conditional formats: each decision cell (model, PIRD-based and JP columns) is filled by its own value, then every row up to JP's columns is filled by the model Decision."""
    names = [c[0] for c in COLS]; q = []
    for col in ('Decision', 'Decision (PIRD-based)', 'JP: decision (include/maybe/exclude)'):
        k = names.index(col)
        for v, h in DECISION_COLORS.items():
            q.append({'addConditionalFormatRule': {'index': len(q), 'rule': {'ranges': [{'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': m + 1, 'startColumnIndex': k, 'endColumnIndex': k + 1}],
                      'booleanRule': {'condition': {'type': 'TEXT_EQ', 'values': [{'userEnteredValue': v}]}, 'format': {'backgroundColorStyle': rgb(h)}}}}})
    u = names.index('Unique?'); q.append({'addConditionalFormatRule': {'index': len(q), 'rule': {'ranges': [{'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': m + 1, 'startColumnIndex': u, 'endColumnIndex': u + 1}],
              'booleanRule': {'condition': {'type': 'TEXT_EQ', 'values': [{'userEnteredValue': 'unique'}]}, 'format': {'backgroundColorStyle': rgb('CFE2F3'), 'textFormat': {'bold': True}}}}}})   # light blue, bold
    d = P_col(names.index('Decision')); uc = P_col(u); jp = names.index('JP: relevant? (yes/no)')   # whole row by the model Decision, up to JP's columns (which stay yellow); the cell rules above come first
    for v, h in DECISION_COLORS.items():   # rows found in another tab: same fill, gray italic text (Sheets applies only the first rule that matches a cell)
        q.append({'addConditionalFormatRule': {'index': len(q), 'rule': {'ranges': [{'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': m + 1, 'startColumnIndex': 0, 'endColumnIndex': jp}],
                  'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=AND(${d}2="{v}",LEFT(${uc}2,10)="not unique")'}]}, 'format': {'backgroundColorStyle': rgb(h), 'textFormat': {'italic': True, 'foregroundColorStyle': rgb('808080')}}}}}})
    for v, h in DECISION_COLORS.items():
        q.append({'addConditionalFormatRule': {'index': len(q), 'rule': {'ranges': [{'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': m + 1, 'startColumnIndex': 0, 'endColumnIndex': jp}],
                  'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=${d}2="{v}"'}]}, 'format': {'backgroundColorStyle': rgb(h)}}}}})
    return q


def P_col(k):
    import sheets_push as P; return P.col(k)


SEED27 = Path.home() / '.cache/lives-bench/screening/openalex_seed_test_v3.json'   # the 27 seed papers (titles from the PDF names, OpenAlex ids where found)


def seed27(r):
    """True when the record is one of the 27 seed papers: same OpenAlex id, or for the 5 seeds without an id, the same title by openalex_seed_test.same (JP 2026-12-18: MARG was a seed)."""
    global _S27
    if '_S27' not in globals():
        import openalex_seed_test as OS
        d = json.loads(SEED27.read_text()); _S27 = ({(x.get('openalex') or {}).get('id') for x in d} - {None}, [x['seed'] for x in d if not (x.get('openalex') or {}).get('id')], OS.same)
    ids, titles, same = _S27
    return r['openalex'] in ids or any(same(t, r['title']) for t in titles)


def norm(t):
    return re.sub(r'[^a-z0-9]', '', (t or '').lower())


def other_tabs(sh):
    """{key: [(tab, decision, JP label)]} over every other tab with a Title column; keys are 'doi:<doi>' and 't:<normalized title>'.
    A row marked duplicate carries no decision of its own (the record it duplicates is listed elsewhere), so it is skipped unless it kept a 'Decision before duplicate'."""
    import sheets_push as P
    tabs = [t for t in sh.ids if t != TAB]; ix = {}
    for k in range(6):   # one batchGet for all tabs (37 single reads hit the per-minute read limit); waits and retries on 429
        r = sh.S.get(P.API + '/values:batchGet', params={'ranges': [f"'{t}'!A1:AZ5000" for t in tabs], 'majorDimension': 'ROWS'})
        if r.status_code != 429: break
        time.sleep(20 * (k + 1))
    r.raise_for_status()
    for t, vr in zip(tabs, r.json()['valueRanges']):
        v = vr.get('values', [])
        if not v or 'Title' not in v[0]: continue
        h = {c: i for i, c in enumerate(v[0])}; g = lambda r, c: str(r[h[c]]).strip() if c in h and len(r) > h[c] else ''
        dcol = next((c for c in ('Decision', 'Tab decision', 'Decision (PIRD-based)') if c in h), None); jcol = next((c for c in v[0] if c.startswith('JP: relevant?')), None)
        for r in v[1:]:
            d = g(r, dcol) if dcol else ''
            if d == 'duplicate': d = g(r, 'Decision before duplicate')
            jl = g(r, jcol) if jcol else ''
            if not d and not jl: continue
            val = (t.replace('Candidates by source: ', ''), d, jl)
            for k in (('doi:' + g(r, 'DOI').lower().replace('https://doi.org/', '')) if g(r, 'DOI') else '', ('t:' + norm(g(r, 'Title'))) if len(norm(g(r, 'Title'))) > 15 else ''):
                if k: ix.setdefault(k, []).append(val)
    return ix


def push():
    import sheets_push as P, pird_decision as PD, screen_core as S
    P.load_env(); ss = P.session(); sh = P.Sheet(ss); n = len(COLS); last = P.col(n - 1)
    rgb = lambda h: {'rgbColor': {'red': int(h[:2], 16) / 255, 'green': int(h[2:4], 16) / 255, 'blue': int(h[4:], 16) / 255}}
    bu = lambda q: (lambda r: (r.raise_for_status(), r.json())[1])(ss.post(P.API + ':batchUpdate', json={'requests': q}))
    ot = other_tabs(sh)   # read everything before the old tab is deleted
    if TAB in sh.ids:
        old = sh.get(f"'{TAB}'!A1:ZZ5000"); oh = {c: k for k, c in enumerate(old[0])} if old else {}
        jpn = [c[0] for c in COLS if c[0].startswith('JP')]; rid = oh.get('Record ID', oh.get('OpenAlex ID'))
        keep = {r[rid]: [r[oh[c]] if c in oh and len(r) > oh[c] else '' for c in jpn] for r in old[1:] if rid is not None and len(r) > rid}
        keep = {k: v for k, v in keep.items() if any(str(x).strip() for x in v)}   # JP's labels, carried over to the rebuilt tab by Record ID
        saved = load('jp_labels.json', {}); saved.update(keep); save('jp_labels.json', saved)   # on disk before the old tab is deleted, so a failed rebuild loses nothing
        bu([{'deleteSheet': {'sheetId': sh.ids.pop(TAB)}}])
    else: keep = {}
    keep = {**load('jp_labels.json', {}), **keep}
    recs = load('records.json', []); scr = {o['source_id']: o for o in load('screen.json', [])}; seeds = load('seeds.json', []); lab = {x['id']: x['label'] for x in seeds}
    names = [c[0] for c in COLS]; dc = names.index('Decision')
    def inrow(x):
        row = [''] * n; ch = x.get('chased', {})
        row[0], row[1], row[2], row[3] = 'Input', x['added'], x['label'], ' and '.join(k.capitalize() for k, v in ch.items() if 'not possible' not in v and 'no reference list' not in v) if x['id'] != 'DIRECT-SEARCH' else 'Direct search'
        row[names.index('Record ID')], row[names.index('DOI')], row[names.index('Title')] = x['id'], x['doi'], x['title']
        row[names.index('Note')] = '; '.join(f'{k}: {v}' for k, v in ch.items()) + (f"; PDF: {x['pdf']}" if x.get('pdf') else ''); row[dc] = 'not screened (input)'
        return row
    rows = [inrow(x) for x in seeds]
    out = []
    for r in recs:
        o = scr.get(r['openalex'], {}); h = o.get('first') or o.get('haiku') or {}; hr, pr = h.get('relevance'), o.get('perplexity_relevance')
        agree = '' if hr is None or pr is None else ('yes' if (hr >= 1) == (pr >= 1) else 'no')
        au = r['authors'][:8]; au = ', '.join(au) + (f' (+{len(r["authors"]) - 8} more)' if len(r['authors']) > 8 else '')
        seed = '; '.join(lab.get(s_, s_) for s_, _ in r['links']); direc = '; '.join(d_ for _, d_ in r['links']); found = r.get('resolved_by') or "seed's OpenAlex reference list"
        hk = [h.get(k, '') for k in ('ai', 'research_objects', 'benchmark', 'study_type', 'output_evaluated', 'quantitative_agreement')] if h else [''] * 6
        hits = ot.get('doi:' + r['doi'].lower(), []) if r['doi'] else []
        hits = hits + [x for x in ot.get('t:' + norm(r['title']), []) if x not in hits] if len(norm(r['title'])) > 15 else hits
        jn = lambda xs: '; '.join(dict.fromkeys(x for x in xs if x))
        dup = 'not unique: one of the 27 seed papers' if seed27(r) else 'unique' if not hits else 'not unique: kept in other tab' if any(d in ('include', 'maybe') or j == 'yes' for _, d, j in hits) else 'not unique: excluded in other tab'
        oth = [jn(x[0] for x in hits), jn(x[1] for x in hits), jn(x[2] for x in hits), dup]
        out.append(['Output', r.get('found', ''), seed, direc, r['table'], r['match'], found, r.get('cite', ''), r['openalex'], r['doi'], r['title'], r['year'] or '', au, r['venue'],
                    r.get('cr_type', ''), r.get('cr_container', ''), r.get('cr_published', ''), r.get('cr_publisher', ''), r['abstract'][:4000], r['abstract_source'], r['seen']] + oth + [r.get('note', ''),
                    o.get('decision', 'not screened' if r.get('unscreened') else 'ERROR'), o.get('decider', ''), '' if hr is None else hr] + hk + [h.get('reason') or ''] + (S.pird_columns(o) if o else [''] * 6) + (PD.decide_row(o) if o else ['', ''])
                   + ['ERROR' if pr is None else pr, agree] + keep.get(r['openalex'], ['', '', '']))
    order = {'include': 0, 'maybe': 1, 'exclude': 2, 'ERROR': 3}
    lost = [k for k in keep if k not in {r['openalex'] for r in recs}]
    if lost: print(f'warning: JP labels for {len(lost)} Record IDs have no row now (kept in jp_labels.json):', lost[:4])
    uq = names.index('Unique?'); out.sort(key=lambda x: (x[4] == '', order.get(x[dc], 3), x[uq] != 'unique', x[10].lower()))   # table-named first, then decision, unique before not unique
    rows += out; m = len(rows); assert all(len(r) == n for r in rows), {len(r) for r in rows}
    sid = bu([{'addSheet': {'properties': {'title': TAB, 'gridProperties': {'rowCount': m + 1, 'columnCount': n, 'frozenRowCount': 1, 'hideGridlines': True}}}}])['replies'][0]['addSheet']['properties']['sheetId']; sh.ids[TAB] = sid
    ss.put(P.API + '/values/' + P.quote(f"'{TAB}'!A1:{last}{m + 1}", safe=''), params={'valueInputOption': 'RAW'}, json={'values': [[c[0] for c in COLS]] + rows}).raise_for_status()
    rg = lambda a, b, c=0, d=n: {'sheetId': sid, 'startRowIndex': a, 'endRowIndex': b, 'startColumnIndex': c, 'endColumnIndex': d}
    q = []
    for k, (name, w, note) in enumerate(COLS):
        jp = name.startswith('JP'); al = 'CENTER' if w <= 150 else 'LEFT'
        q += [{'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': k, 'endIndex': k + 1}, 'properties': {'pixelSize': w}, 'fields': 'pixelSize'}},
              {'updateCells': {'range': rg(0, 1, k, k + 1), 'rows': [{'values': [{'note': note}]}], 'fields': 'note'}},
              {'repeatCell': {'range': rg(0, 1, k, k + 1), 'cell': {'userEnteredFormat': {'textFormat': {'fontFamily': 'Spectral', 'fontSize': 11, 'bold': True, 'foregroundColorStyle': rgb('222222')}, 'wrapStrategy': 'WRAP', 'verticalAlignment': 'MIDDLE', 'horizontalAlignment': al, **({'backgroundColorStyle': rgb('FFF6D6')} if jp else {})}}, 'fields': 'userEnteredFormat'}},
              {'repeatCell': {'range': rg(1, m + 1, k, k + 1), 'cell': {'userEnteredFormat': {'textFormat': {'fontFamily': 'Google Sans', 'fontSize': 11, 'foregroundColorStyle': rgb('222222')}, 'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP', 'horizontalAlignment': al, 'numberFormat': {'type': 'TEXT', 'pattern': '@'}, **({'backgroundColorStyle': rgb('FFF6D6')} if jp else {})}}, 'fields': 'userEnteredFormat'}}]
    q += [{'repeatCell': {'range': rg(r, r + 1, 0, n - 3), 'cell': {'userEnteredFormat': {'backgroundColorStyle': rgb('F4F4F4')}}, 'fields': 'userEnteredFormat.backgroundColorStyle'}} for r in range(2, m + 1, 2)]
    q += [{'updateBorders': {'range': rg(0, 1), 'bottom': {'style': 'SOLID_MEDIUM', 'colorStyle': rgb('222222')}}},
          {'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': 1, 'endIndex': m + 1}, 'properties': {'pixelSize': 120}, 'fields': 'pixelSize'}},
          {'setDataValidation': {'range': rg(1, m + 1, n - 3, n - 2), 'rule': {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': 'yes'}, {'userEnteredValue': 'no'}]}, 'showCustomUi': True, 'strict': False}}},
          {'setDataValidation': {'range': rg(1, m + 1, n - 2, n - 1), 'rule': {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': v} for v in ('include', 'maybe', 'exclude')]}, 'showCustomUi': True, 'strict': False}}}]
    q += color_requests(sid, m, rgb)
    bu(q)
    back = sh.get(f"'{TAB}'!I2:I{m + 1}"); print(f'{TAB}: {m} rows written ({len(seeds)} inputs, {len(out)} outputs); {len(back)} rows read back; JP labels carried over for {sum(r[names.index("Record ID")] in keep for r in out)} rows'); print('TAB:', sh.url(TAB))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd', required=True)
    r_ = sub.add_parser('run'); r_.add_argument('--doi', action='append', default=[]); r_.add_argument('--openalex', action='append', default=[]); r_.add_argument('--pdf'); r_.add_argument('--label')
    r_.add_argument('--direction', choices=['both', 'backward', 'forward'], default='both'); r_.add_argument('--direct', action='append', default=[]); r_.add_argument('--no-push', action='store_true'); r_.add_argument('--rechase', action='store_true')
    t_ = sub.add_parser('table'); t_.add_argument('--source', required=True); t_.add_argument('--file', required=True)
    sub.add_parser('screen'); sub.add_parser('push')
    a = ap.parse_args()
    {'run': lambda: run(a), 'table': lambda: table(a), 'screen': screen, 'push': push}[a.cmd]()
