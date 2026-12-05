#!/usr/bin/env python3
"""One-time catch-up (JP approved 2026-12-04): Perplexity Decider 1.3 relevance for the rows of the eight older candidate tabs that have none (Elicit and Undermind, PubMed, Europe PMC, arXiv, preprint servers, MetaROR, Zotero, databases 2023+). No Sonnet call.
  python3 perplexity_backfill_tabs.py prepare      writes work/records.json from merge_work/merged.json (the tab contents of 2026-12-03; the order in the sheet does not matter, rows are matched by Source id) and prints the counts
  python3 perplexity_backfill_tabs.py estimate     records, tokens and the cost estimate
  python3 perplexity_backfill_tabs.py run --yes    runs the Perplexity calls (6 at once, resumable, one retry then ERROR) with the pinned prompt config/screen_prompt_2026-12-04.txt (sha8 843ec70a checked here against screen_prompt_approved.json, independent of screen_core); the cap is USD 2
  python3 perplexity_backfill_tabs.py staging      writes staging_final.xlsx (tab key, source id, title, abstract length, old decision, relevance) in the order of staging_ranges.json; the session uploads it to Drive by file reference and the values reach the tabs by lookup on the Source id (no value is typed)
  python3 perplexity_backfill_tabs.py crosstab     old Decision of each tab against the Perplexity decision (include 2 or 3, maybe 1, exclude 0, ERROR) and how many rows would change
  python3 perplexity_backfill_tabs.py status       counts of answers, ERROR and relevance by tab, the usage and the cost
Rows skipped: Decision duplicate, seed papers (title match), Year before 2023 or blank (not in the recall pool), rows that already have a Perplexity value (none had on 2026-12-04). The Decision column of the tabs is NOT changed by this step.
Files: ~/.cache/lives-bench/screening/perp_backfill/ (records.json, perplexity.jsonl)."""
import json, sys, time, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hashlib, os, threading
from concurrent.futures import ThreadPoolExecutor
import recall_sample as RS
# This older run is pinned to the approved prompt of 2026-12-04 (sha8 843ec70a) and does not depend on screen_core, whose prompt another change may replace.
PROMPT_FILE = Path(__file__).resolve().parent.parent / 'config' / 'screen_prompt_2026-12-04.txt'; PINNED_SHA8 = '843ec70a'
APPROVED = Path(__file__).resolve().parent.parent / 'config' / 'screen_prompt_approved.json'
OPTIONS = {'0': 'clearly not eligible', '1': 'unlikely', '2': 'possible', '3': 'likely eligible'}
SUFFIX = '\n\nAnswer only the relevance question: choose 0, 1, 2 or 3.'
WORKERS = 6
W = Path.home() / '.cache/lives-bench/screening/perp_backfill'
MERGED = Path.home() / '.cache/lives-bench/screening/merge_work/merged.json'
PRICE = 0.02 / 1e6   # USD per input token (decision_models.PRICE_PER_M perplexity)
CAP_USD = 2.0
TABS = {'Candidates by source: Elicit and Undermind': 'elicit', 'Candidates by source: PubMed': 'pubmed', 'Candidates by source: Europe PMC': 'epmc', 'Candidates by source: arXiv': 'arxiv',
        'Candidates by source: preprint servers': 'preprint', 'Candidates by source: MetaROR': 'metaror', 'Candidates by source: Zotero': 'zotero', 'Candidates by source: databases 2023+': 'databases'}


def prepare():
    W.mkdir(parents=True, exist_ok=True); m = json.loads(MERGED.read_text(encoding='utf-8')); seeds = RS.seed_titles(); recs = []; rep = {}
    for tab, key in TABS.items():
        H = m[tab]['head']; ix = lambda n: H.index(n); sid = ix('Source id') if 'Source id' in H else ix('Zotero key'); c = rep.setdefault(key, collections.Counter())
        for r in m[tab]['rows']:
            c['rows'] += 1
            if r[ix('Decision')] == 'duplicate': c['duplicate'] += 1; continue
            y = str(r[ix('Year')])[:4]
            if not y.isdigit() or int(y) < 2023: c['before 2023 or blank year'] += 1; continue
            if RS.norm(r[ix('Title')])[:60] in seeds: c['seed'] += 1; continue
            if 'Perplexity Decider 1.3 relevance (0-3)' in H and str(r[ix('Perplexity Decider 1.3 relevance (0-3)')]).strip(): c['already has Perplexity'] += 1; continue
            ab = r[ix('Abstract')] or ''; c['to screen'] += 1
            if len(ab) < 200: c['abstract under 200 characters (screened on the title and the short text)'] += 1
            recs.append({'id': f'{key}|{r[sid]}', 'tab': tab, 'key': key, 'source_id': r[sid], 'title': r[ix('Title')], 'abstract': ab, 'old_decision': r[ix('Decision')], 'year': y, 'doi': r[ix('DOI')] if 'DOI' in H else '', 'venue': r[ix('Venue')] if 'Venue' in H else '', 'url': r[ix('URL')] if 'URL' in H else ''})
    ids = [r['id'] for r in recs]; assert len(ids) == len(set(ids)), 'duplicate record ids'
    (W / 'records.json').write_text(json.dumps(recs, ensure_ascii=False), encoding='utf-8')
    for k, c in rep.items(): print(k, dict(c))
    print('records to screen', len(recs))


def load(): return json.loads((W / 'records.json').read_text(encoding='utf-8'))


def tokens_est(recs): return sum(700 + (len(r['title']) + len(r['abstract'])) / 4 for r in recs)


def estimate():
    recs = load(); t = tokens_est(recs); print(f'records {len(recs)}; about {t / 1e6:.1f} million input tokens; estimated cost USD {t * PRICE:.2f} (price USD 0.02 per million input tokens; the API returns usage, so the real cost is printed at the end); cap USD {CAP_USD}')


def results():
    f = W / 'perplexity.jsonl'; d = {}
    if f.exists():
        for line in f.read_text(encoding='utf-8').splitlines():
            try: z = json.loads(line); d[z['id']] = z
            except Exception: pass
    return d


def status():
    recs = load(); d = results(); tin = sum((z.get('usage') or {}).get('input_tokens', 0) for z in d.values())
    print(f'answers {len(d)} of {len(recs)}; input tokens {tin}; cost USD {tin * PRICE:.4f}')
    by = collections.defaultdict(collections.Counter)
    for r in recs:
        z = d.get(r['id'])
        if z: by[r['key']]['ERROR' if z['relevance'] is None else str(z['relevance'])] += 1
        else: by[r['key']]['not yet'] += 1
    for k, c in by.items(): print(' ', k, dict(sorted(c.items())))


def decision(z): return 'ERROR' if z['relevance'] is None else 'include' if z['relevance'] >= 2 else 'maybe' if z['relevance'] == 1 else 'exclude'


def crosstab():
    recs = load(); d = results(); by = collections.defaultdict(collections.Counter)
    for r in recs:
        z = d.get(r['id'])
        if z: by[r['key']][(r['old_decision'], decision(z))] += 1
    for k, c in by.items():
        tot = sum(c.values()); same = sum(n for (a, b), n in c.items() if a == b)
        print(f'{k}: {tot} rows screened; old Decision equals the Perplexity decision in {same}, would change in {tot - same}')
        for o in ('include', 'maybe', 'exclude'): print(f'   old {o}: ' + ', '.join(f'{b} {c[(o, b)]}' for b in ('include', 'maybe', 'exclude', 'ERROR')))


def staging():
    from openpyxl import Workbook
    recs = load(); d = results(); wb = Workbook(); ws = wb.active; ws.title = 'tmp_perp'; ws.append(['tab key', 'source id', 'title', 'abstract length', 'old decision', 'relevance']); r = 2; ranges = {}
    for key in TABS.values():
        rows = [x for x in recs if x['key'] == key]; ranges[key] = (r, r + len(rows) - 1)
        for x in rows:
            z = d[x['id']]; ws.append([key, x['source_id'], x['title'], min(len(x['abstract']), 50000), x['old_decision'], 'ERROR' if z['relevance'] is None else z['relevance']])
            for c in range(1, 4): ws.cell(r, c).data_type = 's'
            r += 1
    wb.save(W / 'staging_final.xlsx'); print('saved', W / 'staging_final.xlsx', ranges)


def pinned_prompt():
    sha = hashlib.sha256(PROMPT_FILE.read_bytes()).hexdigest()[:8]
    ok = {a['sha8'] for a in json.loads(APPROVED.read_text(encoding='utf-8'))['approved']}
    if sha != PINNED_SHA8 or sha not in ok: sys.exit(f'REFUSED: {PROMPT_FILE.name} has sha8 {sha}; this run needs {PINNED_SHA8}, listed as approved. Nothing was called.')
    return PROMPT_FILE.read_text(encoding='utf-8').strip()


def perplexity_only(papers, workdir, workers=WORKERS, on_progress=None):
    """Perplexity Decider 1.3 only, with the pinned prompt; same question and one retry then ERROR as screen_core.ask_perplexity. Resumable through <workdir>/perplexity.jsonl. Returns {id: {relevance, error, usage}}."""
    prompt = pinned_prompt()
    import decision_models as dm
    if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Perplexity call was refused')
    os.environ.setdefault('LIVES_NO_PROBE', '1')
    if not os.environ.get('PERPLEXITY_API_KEY'): dm.load_env()
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); f = wd / 'perplexity.jsonl'; lock = threading.Lock(); done = {}
    if f.exists():
        for line in f.read_text(encoding='utf-8').splitlines():
            try: z = json.loads(line); done[z['id']] = z
            except Exception: pass
    todo = [p for p in papers if p['id'] not in done]; count = {'calls': 0, 'n': 0}
    def one(p):
        q = {'relevance': dm.choice(prompt + SUFFIX, OPTIONS)}; state = f"Title: {p['title'].strip()}\nAbstract: {(p.get('abstract') or '').strip()}"; rel = None; err = None; usage = None
        for _ in range(2):
            r, err = dm.decide('perplexity', state, q)
            with lock: count['calls'] += 1
            try: rel = int(r['answers']['relevance']['choice']); err = None; usage = r.get('usage'); break
            except Exception: err = err or f'unreadable answer: {str(r)[:200]}'
        z = {'id': p['id'], 'relevance': rel, 'error': err or '', 'usage': usage}
        with lock:
            with open(f, 'a', encoding='utf-8') as fh: fh.write(json.dumps(z, ensure_ascii=False) + '\n')
            done[p['id']] = z; count['n'] += 1
            if on_progress and count['n'] % 500 == 0: on_progress(count['n'], len(todo), count['calls'])
    with ThreadPoolExecutor(workers) as ex: list(ex.map(one, todo))
    done['__calls__'] = {'calls_this_run': count['calls'], 'todo': len(todo)}
    return done


def run():
    if '--yes' not in sys.argv: estimate(); print('Add --yes to run.'); return
    recs = load(); t = tokens_est(recs)
    if t * PRICE > CAP_USD: sys.exit(f'estimate USD {t * PRICE:.2f} is over the cap USD {CAP_USD}; stopped')
    t0 = time.time(); print('start', time.strftime('%H:%M:%S'), 'records', len(recs), flush=True)
    prog = lambda n, tot, calls: print(f'  {n} of {tot} done this run, {calls} requests, {time.time() - t0:.0f} s', flush=True)
    out = perplexity_only([{'id': r['id'], 'title': r['title'], 'abstract': r['abstract']} for r in recs], W, on_progress=prog)
    print('end', time.strftime('%H:%M:%S'), f'{time.time() - t0:.0f} s; requests this run', out.get('__calls__', {}).get('calls_this_run'), flush=True); status()


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    {'prepare': prepare, 'estimate': estimate, 'run': run, 'status': status, 'staging': staging, 'crosstab': crosstab}.get(c, lambda: print(__doc__))()
