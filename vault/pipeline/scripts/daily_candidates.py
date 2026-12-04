#!/usr/bin/env python3
"""Candidate papers for the screening sheet (JP, 2026-11-30): new papers from Elicit and Undermind are screened with the three local embedding models and a majority vote, and the new rows go to the Google Sheet at the bottom of the tab of their source ("Candidates by source: <source>") for the Human Expert to label.
(The name says daily because it started as a daily job; the update now runs every Monday at 18:30, and once on 2026-11-30 at 14:00.)

  python3 daily_candidates.py plan                         print what to search this cycle as JSON: the Elicit searches (all four slots) and the Undermind searches, with the date to follow monitored Undermind searches from
  python3 daily_candidates.py init CSV                     mark the papers of an earlier candidate file (and the seed papers) as seen
  python3 daily_candidates.py ingest RESULT [--query-id ID] [--source elicit|undermind]   RESULT is a search result file (Elicit JSON {"papers": [...]}, or an Undermind text result); new papers are scored and written to rows_<stamp>.json
  python3 daily_candidates.py adddois STAMP FILE           fill DOIs and links into a rows file from an Undermind get_paper_info answer ("[Key] - DOI: ..." lines)
  python3 daily_candidates.py package [--title TITLE]      all rows files that are waiting for a tab (state key waiting_for_tab) become one workbook with one sheet per source tab (rows appended at the bottom of 'Candidates by source: <source>', duplicates as Decision 'duplicate'; the sheet colors them by Decision); prints its path, sha256 and the appends
  python3 daily_candidates.py pird                         PIRD columns (Sonnet 5.5, batch API; elicit_pird.py) for the waiting Elicit and Undermind rows whose Decision is include; results in pird.json of the state folder; timing and cost go to the run log; may take hours, so the weekly job runs it, not the Claude session
  python3 daily_candidates.py confirm-all                  the packaged rows are in the sheet; they count as sent
  python3 daily_candidates.py status | waiting-for-tab

Scoring (screen_papers.py): each model's similarity to the nearest seed paper of the vault, thresholds from the seeds, 2 of 3 votes = include, 1 = maybe, 0 = exclude. Papers already seen (same DOI or same normalized title) are dropped.
The tab has every decision (include, maybe, exclude), the full abstract, and the yellow columns JP: relevant? (yes/no) and JP: note; every header has a hover note. The Analysis tab (section E) counts the labels of every candidate tab.
State: ~/.cache/lives-bench/screening/daily/ (state.json, rows_*.json, cycle_*.xlsx, log.txt). Nothing here changes the vault."""
import contextlib, csv, fcntl, hashlib, json, os, re, sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import screen_papers as SP, citekey_resolver as CR, config as C, screen_rules as SR
from rapidfuzz import process as _rfp, fuzz as _rff
class RF: process = _rfp; fuzz = _rff

DIR = Path(os.environ.get('LIVES_CANDIDATE_DIR') or Path.home() / '.cache/lives-bench/screening/daily'); STATE = DIR / 'state.json'   # LIVES_CANDIDATE_DIR: a separate state folder, for a test cycle
MODELS = [m[0] for m in SP.MODELS]
HEAD = ['Date added', 'Run', 'Source and search', 'Decision', 'Votes (of 3)', 'Title', 'Year', 'Margin over thresholds'] + [f'{m} votes similar' for m in MODELS] + ['Nearest seed (majority model)', 'DOI', 'Venue', 'URL', 'Authors', 'Abstract', 'Source id', 'JP: relevant? (yes/no)', 'JP: note']
NOTES = {'Date added': 'The day this paper first appeared in a search of the candidate update.', 'Run': 'The time of the update run that found it.', 'Source and search': 'Where it came from (Elicit or Undermind) and which search of config/screening_queries.json found it.',
         'Decision': 'Majority rule of the 3 embedding models: include (light green) = at least 2 vote similar to the seed papers; maybe (light gray) = exactly 1; exclude (light red) = none. Filter or sort this column to read them in groups.', 'Votes (of 3)': 'How many of the 3 models voted similar.', 'Title': 'Title from the source.', 'Year': 'Publication year from the source.',
         'Margin over thresholds': 'Mean over the 3 models of (similarity to the nearest seed paper minus that model\'s threshold). Higher = more like the seed papers. Negative = less than the thresholds require.', 'Nearest seed (majority model)': 'The seed paper (a paper of the vault) that most models found nearest to this paper.',
         'DOI': 'DOI from the source (Undermind DOIs are looked up with get_paper_info; blank when none was found).', 'Venue': 'Journal or venue from the source.', 'URL': 'Link: the DOI link, else a link from the source.', 'Authors': 'Authors from the source.',
         'Abstract': 'The full abstract from the source (blank when the source has none; the paper was then screened on its title alone).', 'Source id': 'The identifier of the paper in its source (Elicit id, or Undermind cite key).',
         'JP: relevant? (yes/no)': 'YOUR LABEL (Human Expert): is this paper relevant to the review (yes) or not (no)? This includes excluded and maybe rows: an excluded paper you label yes is a missed paper and counts against recall on the Analysis tab. Leave blank when unsure.', 'JP: note': 'Anything you want to record about this paper.'}
for _m in MODELS: NOTES[f'{_m} votes similar'] = f"yes when {_m}'s similarity to the nearest seed paper reached its threshold."
FILL = {'include': 'C6EFCE', 'maybe': 'E7E6E6', 'exclude': 'F8CBCB'}   # light green, light gray, light red
ORDER = {'include': 0, 'maybe': 1, 'exclude': 2}


@contextlib.contextmanager
def locked():
    """One writer at a time for the state and the queue (the three-model screen runs for hours while new searches may be queued)."""
    DIR.mkdir(parents=True, exist_ok=True)
    with open(DIR / '.state.lock', 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try: yield
        finally: fcntl.flock(f, fcntl.LOCK_UN)


def load_state():
    st = json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {'seen': {}, 'waiting_for_tab': [], 'runs': [], 'last_update': None}
    if 'unsent' in st: st['waiting_for_tab'] = st.pop('unsent') + st.get('waiting_for_tab', [])   # old name of the list (renamed 2026-12-01)
    return st


def save_state(s):
    DIR.mkdir(parents=True, exist_ok=True); STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding='utf-8')


def keys_of(p):
    out = []; d = CR.norm_doi(p.get('doi') or ''); t = CR.norm_title(p.get('title') or '')
    if d: out.append('doi:' + d)
    if t: out.append('title:' + t)
    return out


def seeds():
    return SP.vault_seeds(Path(os.environ.get('LIVES_VAULT') or Path(__file__).resolve().parents[2]))


def plan():
    q = json.loads((C.CFG / 'screening_queries.json').read_text(encoding='utf-8')); st = load_state(); since = st.get('last_update') or (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    el = [{'id': s['id'], 'label': s['label'], 'query': s['query'], 'filters': s.get('filters') or {}, 'maxResults': q.get('max_results', 100)} for s in q['slots']]
    ext = False   # 2020-22 extension dropped 2026-12-01 (JP: only 2023-onward models are in scope)
    if ext:
        el += [{**e, 'id': e['id'] + '-2020-22', 'filters': {**e['filters'], 'minYear': 2020, 'maxYear': 2022}} for e in el]; st['ext_pending'] = True; save_state(st)
    return {'extension_2020_22': ext, 'elicit': el,
            'undermind': {'workspace_id': q['undermind']['workspace_id'], 'searches': [{'id': s['id'], 'label': s['label'], 'sample_abstract': s['sample_abstract'], 'published_from': s.get('published_from', '2023')} for s in q['undermind']['slots']] + ([{'id': s['id'] + '-2020-22', 'label': s['label'] + ' (2020 to 2022 only)', 'sample_abstract': s['sample_abstract'], 'published_from': '2020', 'published_until': '2022'} for s in q['undermind']['slots']] if ext else []),
                          'pages': q['undermind'].get('pages', [0, 50]), 'follow_deep_searches': q['undermind'].get('follow_deep_searches', []), 'since': since}}


def init(csv_path):
    st = load_state(); csv.field_size_limit(10 ** 9); day = datetime.now().strftime('%Y-%m-%d')
    for r in csv.DictReader(open(csv_path, encoding='utf-8-sig')):
        for k in keys_of({'doi': r.get('DOI'), 'title': r.get('Title')}): st['seen'].setdefault(k, day)
    for sd in seeds():
        for k in keys_of(sd): st['seen'].setdefault(k, day)
    save_state(st); print(f'{len(st["seen"])} keys marked as seen')


# ---------------------------------------------------------------- reading search results
def parse_undermind(text):
    """Papers from an Undermind search_papers or inspect_deep_searches text. A paper starts with a line '[CiteKey] Title (year)' (deep searches: '[CiteKey] r=2.8[, added YYYY-MM-DD] - Title (year)'), then the venue (one or more lines), 'Date:', 'By authors - citations', 'PDF', and the abstract."""
    head = re.compile(r"^\[([A-Za-z][^\]]*?\d{2}[a-z]?)\] (?:r=[\d.]+(?:, added (\d{4}-\d{2}-\d{2}))? - )?(.+?) \((\d{4})\)$")
    lines = [l.strip() for l in text.split('\n')]; out = []; cur = None
    for l in lines:
        m = head.match(l)
        if m: cur = {'source_id': m.group(1), 'added': m.group(2) or '', 'title': m.group(3).strip(), 'year': m.group(4), 'venue': [], 'authors': '', 'date': '', 'abstract': [], 'stage': 'venue'}; out.append(cur); continue
        if cur is None: continue
        if l.startswith(('Scores (r)', 'added YYYY', 'PDF symbols', 'When presenting', 'When mentioning', 'If you found')): cur['stage'] = 'done'; continue
        if cur['stage'] == 'done': continue
        if cur['stage'] == 'venue':
            if l.startswith('Date:'): cur['date'] = l[5:].strip(); cur['stage'] = 'by'
            elif l: cur['venue'].append(l)
        elif cur['stage'] == 'by':
            if l.startswith('By '): cur['authors'] = re.sub(r' - \d+ citation.*$', '', l[3:]).strip(); cur['stage'] = 'pdf'
        elif cur['stage'] == 'pdf':
            if l.startswith('PDF '): cur['stage'] = 'abs'
        elif cur['stage'] == 'abs' and l: cur['abstract'].append(l)
    res = []
    for c in out:
        ab = ' '.join(c['abstract']); ven = re.sub(r',?\s*pp\..*$', '', ' '.join(c['venue'])).strip()
        res.append({'title': c['title'], 'abstract': '' if ab.startswith('Abstract unavailable') else ab, 'authors': c['authors'], 'year': c['year'], 'doi': '', 'venue': ven, 'urls': '', 'source_id': c['source_id'], 'date': c['date'], 'added': c['added']})
    return res


def read_result(path):
    raw = Path(path).read_text(encoding='utf-8');
    try: d = json.loads(raw)
    except ValueError: d = None
    if isinstance(d, dict) and 'papers' in d: return 'elicit', [{**p, 'source_id': str(p.get('elicitId') or '')} for p in d['papers']]
    if isinstance(d, list): return 'elicit', [{**p, 'source_id': str(p.get('elicitId') or '')} for p in d]
    text = d['result'] if isinstance(d, dict) and 'result' in d else raw
    return 'undermind', parse_undermind(text)


def write_rows(out, stamp, head, rows, summary, need_doi=None, dups=None):
    j = lambda x: json.dumps(x, ensure_ascii=False)
    Path(out).write_text('{"stamp": ' + j(stamp) + ', "summary": ' + j(summary) + ', "head": ' + j(head) + ', "need_doi": ' + j(need_doi or []) + ', "dups": ' + j(dups or []) + ',\n"rows": [\n' + ',\n'.join(j(r) for r in rows) + '\n]}\n', encoding='utf-8')


def score_rows(new, src, query_id, now):
    """Screens papers with the three models; returns (rows, counts, cite keys that need a DOI)."""
    sd = seeds(); rows = []; cnt = {'include': 0, 'maybe': 0, 'exclude': 0}; need = []
    if new:
        texts = [SP.text_of(p['title'], p.get('abstract') or '') for p in new]; res, th, _ = SP.score(texts, [SP.seed_text(s) for s in sd])
        for p, r in zip(new, res):
            nn = max(set(r['nearest'].values()), key=list(r['nearest'].values()).count); cnt[r['decision']] += 1; au = p.get('authors') or ''
            if isinstance(au, list): au = ', '.join(au)
            au = re.sub(r"^\[|\]$|'", '', str(au)); doi = CR.norm_doi(p.get('doi') or '')
            url = (f'https://doi.org/{doi}' if doi else '') or next(iter(re.findall(r'https?://[^\s\',\]]+', str(p.get('urls') or ''))), '') or str(p.get('fullTextUrl') or '').replace('None', '')
            row = [now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), f'{src.capitalize()}: {query_id}', r['decision'], r['votes'], p['title'].strip(), str(p.get('year') or ''), round(r['score'], 3)] + [('not run' if n not in r['sims'] else ('yes' if r['sims'][n] >= th[n] else 'no')) for n in MODELS] + [sd[nn]['title'][:100], doi, str(p.get('venue') or '').replace('None', ''), url, au, ('' if (p.get('abstract') or '') == 'None' else (p.get('abstract') or '')), p.get('source_id') or '', '', '']
            rows.append(row)
            if src == 'undermind' and not doi and p.get('source_id'): need.append(p['source_id'])
    return rows, cnt, need


def ingest(result, query_id='', source=None, defer=False):
    with locked(): return _ingest(result, query_id, source, defer)


def _ingest(result, query_id='', source=None, defer=False):
    src, ps = read_result(result); src = source or src; st = load_state(); now = datetime.now(); stamp = now.strftime('%Y%m%d_%H%M%S'); new = []; dup = 0
    while (DIR / f'rows_{stamp}.json').exists() or stamp in st['waiting_for_tab']: stamp = (datetime.strptime(stamp, '%Y%m%d_%H%M%S') + timedelta(seconds=1)).strftime('%Y%m%d_%H%M%S')   # one file per ingest, even within the same second
    dups = []; titles = [k[6:] for k in st['seen'] if k.startswith('title:')]; day = now.strftime('%Y-%m-%d'); label = f"{(source or src).capitalize()}: {query_id}"
    for p in ps:
        if not (p.get('title') or '').strip(): continue
        ks = keys_of(p); hit = next((k for k in ks if k in st['seen']), None); how = ''
        if hit: how = 'same DOI' if hit.startswith('doi:') else 'same title'
        else:
            t = CR.norm_title(p['title']); m = RF.process.extractOne(t, titles, scorer=RF.fuzz.ratio, score_cutoff=92) if (t and titles) else None
            if m: hit = 'title:' + m[0]; how = f'similar title ({m[1]:.0f}% match: a preprint and its published version, or a retitled copy)'
        if hit:
            dup += 1; dups.append([day, label, p['title'].strip(), CR.norm_doi(p.get('doi') or ''), how, st['seen'].get(hit, ''), hit[6:100] if hit.startswith('title:') else hit[4:]]); continue
        new.append(p)
        for k in ks: st['seen'][k] = day
        if ks and ks[-1].startswith('title:'): titles.append(ks[-1][6:])
    if defer:
        rows, cnt, need = [], {'include': 0, 'maybe': 0, 'exclude': 0}, []
        with open(DIR / 'pending.jsonl', 'a', encoding='utf-8') as pf:
            for p in new: pf.write(json.dumps({'src': src, 'query': query_id, 'paper': p}, ensure_ascii=False) + '\n')
    else: rows, cnt, need = score_rows(new, src, query_id, now)
    DIR.mkdir(parents=True, exist_ok=True); out = DIR / f'rows_{stamp}.json'
    write_rows(out, stamp, HEAD, rows, {'source': src, 'query': query_id, 'papers_in_result': len(ps), 'already_seen': dup, 'new': len(new), **cnt, **({'deferred': len(new)} if defer else {})}, need, dups)
    st['waiting_for_tab'].append(stamp); st['runs'].append({'stamp': stamp, 'source': src, 'query': query_id, 'in_result': len(ps), 'new': len(new), **cnt}); save_state(st)
    with open(DIR / 'log.txt', 'a', encoding='utf-8') as f: f.write(f"{now.isoformat(timespec='seconds')} {src} {query_id}: {len(ps)} in result, {dup} seen, {len(new)} new (include {cnt['include']}, maybe {cnt['maybe']}, exclude {cnt['exclude']}); {out.name}\n")
    print(json.dumps({'rows_file': str(out), 'stamp': stamp, 'source': src, 'in_result': len(ps), 'already_seen': dup, 'new': len(new), 'need_doi_keys': need, **cnt}))


def screen_pending(n=1000):
    """Screens up to n deferred papers (written by ingest with defer=True) and writes rows files; resumable, run again until nothing is left. The papers being screened wait in pending.inflight.jsonl, so a crash loses nothing and new searches can queue meanwhile."""
    pf = DIR / 'pending.jsonl'; inf = DIR / 'pending.inflight.jsonl'
    with locked():
        old = [json.loads(l) for l in inf.read_text(encoding='utf-8').splitlines() if l.strip()] if inf.exists() else []
        lines = [json.loads(l) for l in pf.read_text(encoding='utf-8').splitlines() if l.strip()] if pf.exists() else []
        take = (old + lines)[:max(n, len(old))]; rest = (old + lines)[len(take):]
        if not take: print(json.dumps({'screened': 0, 'pending_left': 0})); return 0
        inf.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in take), encoding='utf-8'); pf.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in rest), encoding='utf-8')
    now = datetime.now(); groups = {}; done = 0; stamps = []
    for x in take: groups.setdefault((x['src'], x['query']), []).append(x['paper'])
    for (src, query_id), ps in groups.items():
        rows, cnt, need = score_rows(ps, src, query_id, now); stamp = now.strftime('%Y%m%d_%H%M%S')
        while (DIR / f'rows_{stamp}.json').exists() or stamp in stamps: stamp = (datetime.strptime(stamp, '%Y%m%d_%H%M%S') + timedelta(seconds=1)).strftime('%Y%m%d_%H%M%S')
        out = DIR / f'rows_{stamp}.json'; write_rows(out, stamp, HEAD, rows, {'source': src, 'query': query_id, 'papers_in_result': 0, 'already_seen': 0, 'new': 0, 'screened': len(ps), **cnt}, need, [])
        stamps.append(stamp); done += len(ps)
        with open(DIR / 'log.txt', 'a', encoding='utf-8') as f: f.write(f"{now.isoformat(timespec='seconds')} {src} {query_id}: screened {len(ps)} deferred (include {cnt['include']}, maybe {cnt['maybe']}, exclude {cnt['exclude']}); {out.name}\n")
    with locked():
        st = load_state(); st['waiting_for_tab'] += stamps; save_state(st); inf.unlink(missing_ok=True)
        left = sum(1 for l in pf.read_text(encoding='utf-8').splitlines() if l.strip()) if pf.exists() else 0
    print(json.dumps({'screened': done, 'pending_left': left})); return left


def rescore_two_model(only=None):
    """Rows files that were screened with fewer than three models (a 'not run' vote) are screened again with all three models, in place. `only` (file names) limits it to those files."""
    n = 0
    for f in sorted(DIR.glob('rows_*.json')):
        if only and f.name not in only: continue
        d = json.loads(f.read_text(encoding='utf-8'))
        if not d['summary'].get('screened') or not any('not run' in r[8:11] for r in d['rows']): continue
        ps = [{'title': r[5], 'abstract': r[16], 'doi': r[12], 'authors': r[15], 'year': r[6], 'venue': r[13], 'urls': r[14], 'source_id': r[17]} for r in d['rows']]
        src, q = d['summary']['source'], d['summary']['query']; rows, cnt, need = score_rows(ps, src, q, datetime.strptime(f.stem[5:], '%Y%m%d_%H%M%S'))
        for new, old in zip(rows, d['rows']): new[0], new[1] = old[0], old[1]; new[2] = old[2]; new[-2:] = old[-2:]
        write_rows(f, d['stamp'], d['head'], rows, {**d['summary'], **cnt}, need, d.get('dups')); n += 1; print(f'{f.name}: rescored {len(rows)} rows with three models', flush=True)
    return n


def adddois(stamp, file):
    """Fills DOI and URL of the rows of one rows file from lines like '[Key] - DOI: 10.x/y' or '[Key] - Link: https://...'."""
    f = DIR / f'rows_{stamp}.json'; d = json.loads(f.read_text(encoding='utf-8')); txt = Path(file).read_text(encoding='utf-8'); m = {}
    try: txt = json.loads(txt)['result']
    except Exception: pass
    for k, kind, v in re.findall(r'\[([^\]]+)\] - (DOI|Link): (\S+)', txt): m[k] = (kind, v.rstrip('.,'))
    n = 0; st = load_state()
    for r in d['rows']:
        hit = m.get(r[17])
        if not hit: continue
        if hit[0] == 'DOI': r[12] = CR.norm_doi(hit[1]); r[14] = f'https://doi.org/{r[12]}'; st['seen']['doi:' + r[12]] = r[0]
        else: r[14] = hit[1]
        n += 1
    write_rows(f, d['stamp'], d['head'], d['rows'], d['summary'], [], d.get('dups')); save_state(st); print(f'{n} of {len(d["rows"])} rows got a DOI or link')


# ---------------------------------------------------------------- the workbook of one update
def dedupe_rows(rows):
    """Keeps the first row of each paper: same DOI, same normalized title, or a title that matches by at least 92%. Returns (kept rows, rows for the Duplicates tab)."""
    kept = []; dups = []; by_doi = {}; by_title = {}; titles = []
    for r in rows:
        d = CR.norm_doi(r[12]); t = CR.norm_title(r[5]); first = None; why = ''
        if d and d in by_doi: first, why = by_doi[d], 'same DOI'
        elif t in by_title: first, why = by_title[t], 'same title'
        elif t and titles:
            m = RF.process.extractOne(t, titles, scorer=RF.fuzz.ratio, score_cutoff=92)
            if m: first, why = by_title[m[0]], f'similar title ({m[1]:.0f}% match: a preprint and its published version, or a retitled copy)'
        if first is not None:
            dups.append([r[0], r[2], r[5], d, why, first[0], first[2] + ': ' + first[5][:80]]); continue
        kept.append(r)
        if d: by_doi[d] = r
        if t: by_title[t] = r; titles.append(t)
    return kept, dups


SOURCE_TAB = {'elicit': 'Elicit and Undermind', 'undermind': 'Elicit and Undermind', 'pubmed': 'PubMed', 'epmc': 'Europe PMC', 'arxiv': 'arXiv', 'acl': 'databases 2023+', 'openalex': 'databases 2023+'}
TAB_PREFIX = 'Candidates by source: '   # since 2026-12-04 one tab per source holds every update; the weekly rows are added at the bottom (JP)
HEADS = json.loads((Path(__file__).resolve().parent.parent / 'config/candidates-by-source-heads.json').read_text(encoding='utf-8'))
DUP_HEAD = ['Date added', 'Source and search', 'Title', 'DOI', 'Why it is a duplicate', 'First seen', 'Matched record (title start or DOI)']
PIRD_HEAD = ['P: Population', 'I: Index test (task type first)', 'R: Reference test', 'D: Diagnosis of interest']   # the four last columns of the tab 'Candidates by source: Elicit and Undermind' (AM to AP); filled only for rows with Decision include
NOTES.update({PIRD_HEAD[0]: 'Population of the PIRD summary: the corpus of manuscripts, proposals or reviews being evaluated, with size, field and year when stated. Written by Claude Sonnet 5.5 (batch API) from the title and abstract only; filled for new rows with Decision include, blank for other rows.',
              PIRD_HEAD[1]: 'Index test: the AI system, prompt and decision rule under test, starting with the task type (for example error detection, review generation, score prediction). Sonnet 5.5 from title and abstract.',
              PIRD_HEAD[2]: 'Reference test: the gold standard the AI output is compared with (for example inserted errors, expert adjudication, human reviewer scores). "not stated in the abstract" when the abstract does not say.',
              PIRD_HEAD[3]: 'Diagnosis of interest: the manuscript defect or review attribute the AI is meant to detect or judge (for example methodological flaws, review helpfulness, novelty).'})
PIRD_FILE = DIR / 'pird.json'   # {normalized title: {P, I, R, D} or null when it failed twice}


def pird_key(r): return CR.norm_title(r[5])


def pird_rows():
    """Candidate rows of the waiting rows files that need PIRD: source elicit or undermind and Decision include (row index 3)."""
    out = {}
    for s in load_state()['waiting_for_tab']:
        d = json.loads((DIR / f'rows_{s}.json').read_text(encoding='utf-8'))
        if d['summary'].get('source') in ('elicit', 'undermind'):
            for r in d['rows']:
                if r[3] == 'include' and pird_key(r): out[pird_key(r)] = r
    return out


def load_pird(): return json.loads(PIRD_FILE.read_text(encoding='utf-8')) if PIRD_FILE.exists() else {}


def pird_run():
    """PIRD for the waiting include rows that have no entry yet (a failure after the retry is stored as null and not tried again). Prints one JSON line (also the run log): papers, ok, failed with examples, batches, cost, start, end."""
    import elicit_pird as EP
    with locked(): cache = load_pird(); need = {k: r for k, r in pird_rows().items() if k not in cache}
    if not need: print(json.dumps({'pird': 0, 'note': 'no new include rows from Elicit or Undermind need PIRD'})); return 0
    res, st = EP.pird([(k, r[5], r[16]) for k, r in need.items()], job_dir=DIR / 'pird_jobs')
    with locked():
        cache = load_pird(); cache.update({k: res.get(k) for k in need}); DIR.mkdir(parents=True, exist_ok=True); PIRD_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding='utf-8')
    fl = [f'{need[k][5][:50]}: {v}' for k, v in list(st['failed'].items())[:3]]
    print(json.dumps({'pird': st['n'], 'ok': st['ok'], 'failed': len(st['failed']), 'failed_examples': fl, 'batches': st['batches'], 'cost_usd': st['cost_usd'], 'started': st['started'], 'finished': st['finished'], 'seconds': st['seconds']}, ensure_ascii=False), flush=True)
    return len(st['failed'])


col_letter = lambda i: (chr(64 + i // 26) if i >= 26 else '') + chr(65 + i % 26)


def tab_rows(tab, cand, dups, merged_from, seed_hit, pird=None):
    """Rows of one source tab in the column layout of that tab (names in config/candidates-by-source-heads.json). Candidate rows keep their Decision; duplicates get Decision 'duplicate' (colored dark gray by the sheet's rule);
    seed papers get the seed label in Decision and in the JP column. Columns the weekly rows do not have (Haiku, Sonnet, ...) stay blank."""
    H = HEADS[tab]; ix = {h: i for i, h in enumerate(H)}; jp = next(i for i, h in enumerate(H) if h.startswith('JP: relevant')); out = []
    for n, r in enumerate(cand):
        o = [''] * len(H)
        for h, v in zip(HEAD, r):
            if h in ix: o[ix[h]] = v
        if n in seed_hit: o[ix['Decision']] = o[jp] = SR.SEED_LABEL
        a = (pird or {}).get(pird_key(r)) if r[3] == 'include' and n not in seed_hit and 'P: Population' in ix else None   # PIRD only for include rows; other rows keep the four cells blank
        if a:
            for h, k in zip(PIRD_HEAD, 'PIRD'): o[ix[h]] = a[k]
        o[ix['Merged from tab']] = merged_from; out.append(o)
    for r in dups:
        o = [''] * len(H)
        for h, v in zip(DUP_HEAD, r):
            if h in ix: o[ix[h]] = v
        o[ix['Decision']] = 'duplicate'; o[ix['Merged from tab']] = merged_from; out.append(o)
    return out


def package(title=None, since=None):
    # PIRD is made by `pird` (hours at worst, so not here): rows that still wait for it keep the whole package back
    with locked(): wait = [k for k in pird_rows() if k not in load_pird()] if not since else []
    if wait: print(json.dumps({'pird_pending': len(wait), 'appends': [], 'note': 'PIRD is not finished for these Elicit/Undermind include rows; nothing was packaged. The weekly job runs `pird` and starts the session again.'})); return
    """Builds one workbook with one sheet (t1, t2, ...) per source tab that has new rows (header = that tab's header, candidates first, then duplicates with Decision 'duplicate'). With 0 new rows no workbook is made."""
    from openpyxl import Workbook
    st = load_state(); stamps = list(st['waiting_for_tab']); summ = []; groups = {}
    if since: stamps = sorted(f.stem[5:] for f in DIR.glob('rows_*.json') if f.stem[5:] >= since)   # rebuild from earlier rows files (no state change)
    for s in stamps:
        d = json.loads((DIR / f'rows_{s}.json').read_text(encoding='utf-8')); summ.append(d['summary']); g = groups.setdefault(SOURCE_TAB[d['summary']['source']], {'rows': [], 'dups': []}); g['rows'] += d['rows']; g['dups'] += d.get('dups', [])
    now = datetime.now(); title = title or f'Candidates {now.strftime("%Y-%m-%d")}'; seed_t = SR.seed_titles(seeds()); appends = []; rows_n = 0; dup_n = 0; seed_rows = []; before_2023 = 0
    wb = Workbook(); wb.remove(wb.active)
    for k, (tab_, g) in enumerate(sorted(groups.items()), 1):
        tab = TAB_PREFIX + tab_; rows, more = dedupe_rows(g['rows']); dups = g['dups'] + more
        if not rows and not dups: continue
        rows.sort(key=lambda r: (ORDER[r[3]], -r[7])); hit = set(SR.seed_matches([r[5] for r in rows], seed_t)); seed_rows += [(tab, r[5]) for i, r in enumerate(rows) if i in hit]
        before_2023 += sum(1 for r in rows if not SR.year_ok(r[6])); out = tab_rows(tab, rows, dups, title, hit, load_pird()); H = HEADS[tab]
        ws = wb.create_sheet(f't{k}'); ws.append(H)
        for o in out: ws.append(o)
        rows_n += len(rows); dup_n += len(dups)
        appends.append({'tab': tab, 'temp_sheet': f't{k}', 'candidate_rows': len(rows), 'duplicate_rows': len(dups), 'rows': len(out), 'columns': len(H), 'title_col': col_letter(H.index('Title')), 'source_id_col': col_letter(H.index('Source id')),
                        'decision_col': col_letter(H.index('Decision')), 'jp_col': col_letter(next(i for i, h in enumerate(H) if h.startswith('JP: relevant'))), 'source_ids': [r[17] for r in rows]})
    out = sha = None
    if appends: out = DIR / f'cycle_{now.strftime("%Y%m%d_%H%M%S")}.xlsx'; wb.save(out); sha = hashlib.sha256(out.read_bytes()).hexdigest()
    c = {k: sum(s.get(k, 0) for s in summ) for k in ('papers_in_result', 'already_seen', 'new', 'include', 'maybe', 'exclude')}
    per = {}
    for s_ in summ: per[s_['source']] = per.get(s_['source'], 0) + s_.get('papers_in_result', 0)
    # one place for every search of every update (PRISMA numbers): one row per source and update
    B = st.get('boolean', {}); _mk = DIR / 'search_log_sent.txt'; sent = max(B.get('log_sent', 0), int(_mk.read_text() or 0) if _mk.exists() else 0); brows = [list(r) for r in B.get('log', [])[sent:]]; scr = {}
    for s_ in summ:
        if s_.get('screened'):
            z = scr.setdefault(s_['source'], [0, 0, 0]); z[0] += s_.get('include', 0); z[1] += s_.get('maybe', 0); z[2] += s_.get('exclude', 0)
    for r in brows:
        z = scr.get({'PubMed': 'pubmed', 'Europe PMC': 'epmc', 'ACL Anthology': 'acl', 'arXiv': 'arxiv', 'OpenAlex': 'openalex'}.get(r[1], ''), [0, 0, 0]); r[9], r[10], r[11] = r[9] + z[0], r[10] + z[1], r[11] + z[2]
    M = st.get('metaror') or {}; mrows = [list(r) for r in M.get('log', [])[M.get('log_sent', 0):]]   # the weekly MetaROR step (metaror_weekly.py): its rows go to the MetaROR tab, only its Search log rows and the Update log note are written here
    ai = {}
    for s_ in summ:
        if s_.get('screened') or s_['source'] not in ('elicit', 'undermind'): continue
        z = ai.setdefault(s_['source'], [0, 0, 0, 0, 0, 0]); z[0] += s_.get('papers_in_result', 0); z[1] += s_.get('already_seen', 0); z[2] += s_.get('new', 0); z[3] += s_.get('include', 0); z[4] += s_.get('maybe', 0); z[5] += s_.get('exclude', 0)
    day = now.strftime('%Y-%m-%d'); search_rows = [[day, k.capitalize(), 'AI search (see config/screening_queries.json)', 'from 2023-01-01 (searches take the top results)', '', v[0], '', v[1], v[2], v[3], v[4], v[5], ''] for k, v in ai.items()] + brows + mrows
    logrow = [now.strftime('%Y-%m-%d %H:%M'), ', '.join(a['tab'] for a in appends) or 'no new rows', len(stamps), c['papers_in_result'], c['already_seen'], c['new'], f"include {c['include']} / maybe {c['maybe']} / exclude {c['exclude']}", f"Elicit {per.get('elicit', 0)} results, Undermind {per.get('undermind', 0)} results; duplicates removed {c['already_seen']}; searches: " + ', '.join(dict.fromkeys(f"{s['source']} {s['query']}" for s in summ)) + ''.join(f"; MetaROR {r[5]} works listed, {r[8]} new (appended to the MetaROR tab)" for r in mrows[-1:])]
    print(json.dumps({'xlsx': str(out) if out else '', 'sha256': sha or '', 'update_label': title, 'appends': appends, 'rows': rows_n, 'duplicates': dup_n, 'counts': c, 'log_row': logrow, 'search_rows': search_rows, 'stamps': stamps, 'seed_rows': seed_rows, 'before_2023': before_2023}, ensure_ascii=False))


def confirm_all():
    st = load_state(); n = len(st['waiting_for_tab']); st['waiting_for_tab'] = []
    B = st.get('boolean'); 
    if B: B['log_sent'] = len(B.get('log', [])); (DIR / 'search_log_sent.txt').write_text(str(B['log_sent']))
    if st.pop('ext_pending', False): st['ext_2020_22_done'] = True
    if st.get('metaror'): st['metaror']['log_sent'] = len(st['metaror'].get('log', []))
    st['last_update'] = datetime.now().strftime('%Y-%m-%d'); save_state(st); print(f'{n} rows file(s) confirmed')


def main(a):
    cmds = ('plan', 'init', 'ingest', 'screen-pending', 'pird', 'rescore', 'adddois', 'package', 'confirm-all', 'waiting-for-tab', 'status')
    if not a or a[0] not in cmds: print(__doc__); return
    opt = lambda k: (a[a.index(k) + 1] if k in a else None)
    if a[0] == 'plan': print(json.dumps(plan(), ensure_ascii=False))
    elif a[0] == 'init': init(a[1])
    elif a[0] == 'ingest': ingest(a[1], opt('--query-id') or '', opt('--source'))
    elif a[0] == 'rescore': rescore_two_model(a[1:] or None)
    elif a[0] == 'screen-pending': screen_pending(int(opt('--max') or 1000))
    elif a[0] == 'pird': pird_run()
    elif a[0] == 'adddois': adddois(a[1], a[2])
    elif a[0] == 'package': package(opt('--title'), opt('--since'))
    elif a[0] == 'confirm-all': confirm_all()
    elif a[0] == 'waiting-for-tab': print(json.dumps([str(DIR / f'rows_{s}.json') for s in load_state()['waiting_for_tab']]))
    else: st = load_state(); print(json.dumps({'seen': len(st['seen']), 'waiting_for_tab': st['waiting_for_tab'], 'last_update': st.get('last_update'), 'runs': st['runs'][-8:]}, indent=1))


if __name__ == '__main__':
    main(sys.argv[1:])
