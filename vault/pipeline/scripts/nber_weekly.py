#!/usr/bin/env python3
"""NOW (JP, 2026-12-21): screen_core.screen has Sonnet 5.6 decide, Perplexity Decider 1.3 rate beside it, and Opus 5.6 give a second opinion on includes and maybes (Haiku 5.5 and Opus 5.5 from 2026-12-19 to 2026-12-21); text below that names another decider is older.
Weekly NBER step of the candidate update (JP, 2026-12-04): finds NBER working papers from 2023-01-01 on that are not yet in the tab 'Candidates by source: NBER', screens them with screen_core.screen and prepares their rows (JP, 2026-12-04 evening: Claude Sonnet 5.5, batch mode, decides with the PIRD-OT prompt; Perplexity Decider 1.3 only when the run's Sonnet estimate is above USD 10; rows from before keep their Perplexity-decided Decision). Modeled on metaror_weekly.py.

  python3 nber_weekly.py run [--dry] [--backfill-all [--yes]] [--backfill-rest [--yes]]
  python3 nber_weekly.py rows       JSON for the Sheets append (tab title, values, source ids); the columns are the MetaROR columns with the 8 MetaROR columns replaced by the 3 NBER columns
  python3 nber_weekly.py confirm    the rows are in the tab; they count as sent
  python3 nber_weekly.py waiting    rows files not yet in the tab ([] when none)

Network (JP approved the NBER API on 2026-12-04, every Tuesday, at most 1 request per second; a descriptive User-Agent is sent): the listing endpoint
  https://www.nber.org/api/v1/working_page_listing/contentType/working_paper/_/_/search?q=<query>&page=N&sortBy=public_date   (50 per page, newest first)
gives title, authors, displaydate (month and year), a 300-character abstract, url and nid. Its date filters do not work, so the date filter is applied here to displaydate. The paper page https://www.nber.org/papers/wNNNNN gives the full abstract,
citation_doi (10.3386/wNNNNN) and the exact date. JEL codes are not available.

Modes
  weekly (state exists): the listing with an empty query is paged newest first until a page has no id that is new (ids already in state, and papers before 2023, count as known). New ids from 2023 on are fetched one by one (1 second apart).
  first run (no state), default: the 8 AI phrases x 10 review phrases of config/screening_queries.json ('nber_keyword_phrases') are searched (each query paged until papers before 2023), hits from 2023 on are fetched. The
      whole 2023+ listing is also paged once (empty query) so that every listed id is in state; without it the weekly stop rule could not tell old unscreened papers from new ones.
  first run with --backfill-all: every working paper from 2023-01-01 on is a record, no keyword filter. The listing is paged first and the estimate (requests, time, Sonnet cost) is printed; the page fetches start only with --yes.
  --backfill-rest (state exists; JP, 2026-12-04: all 2023+ working papers screened): the full 2023+ listing is paged (about 106 requests), every paper whose state value is 'listed' (never screened) becomes a record, the estimate (records, page-fetch minutes, Sonnet and Perplexity cost) is printed and the page fetches start only with --yes. Papers already screened (a date in state) and ids not in state are left alone. Resumable: the pending file keeps the fetched pages, a rerun of the same command skips them. Screening and state update are the same as in the weekly mode, so later weekly runs still stop at the first fully known page.
Screening: screen_core.screen, the prompt in ONE file (screen_core.PROMPT_FILE = config/screen_prompt_pirdot_2026-12-04.txt). The old --prompt-approved argument is gone: the screening step refuses (REFUSED, no API call, no batch, nothing written, the pending file stays) unless the sha8 of the prompt file is listed in config/screen_prompt_approved.json.
  Decision from Sonnet 5.5 (batch API only): relevance 2 or 3 include, 1 maybe, 0 exclude, ERROR when Sonnet has no answer after one retry batch; its jobs are saved in <state>/nber/work_<stamp>/jobs.json at submit time; the six PIRD-OT slots and the real batch usage are saved in pird.jsonl and sonnet_usage.json there (the NBER tab has no PIRD-OT columns).
Fetched records wait in <state>/nber/pending_<stamp>.json (the state itself changes only after screening), so a stopped or refused run resumes without new requests for the fetched papers.
New = source id 'NBER:wNNNNN' not in state['nber']['ids']. DOI key 10.3386/wNNNNN and the normalized title go on the seen list of daily_candidates.py. State: LIVES_CANDIDATE_DIR (default ~/.cache/lives-bench/screening/daily)."""
import hashlib, html, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
import metaror_weekly as MW
import screen_core as SCR
CR = DC.CR
PROMPT_FILE = SCR.PROMPT_FILE   # the ONE prompt file (screen_core)
TAB = 'Candidates by source: NBER (all 2023+)'
SRC = 'NBER: working paper listing, {}'
UA = 'LIVES-research-bot (academic literature screening)'
API = 'https://www.nber.org/api/v1/working_page_listing/contentType/working_paper/_/_/search'
PAPER = 'https://www.nber.org/papers/'
FROM_YEAR = 2023
NX = ['NBER paper number', 'NBER display date (month and year)', 'Appeared in NBER new-this-week list']
HEAD = MW.HEAD[:MW.HEAD.index(MW.XH[0])] + NX
TAIL = MW.TAIL
PPX = SCR.PPX; XTRA = ['Haiku: reason'] + SCR.NEW_COLS; ROWHEAD = HEAD + [PPX] + XTRA   # XTRA (JP, 2026-12-19): Haiku's reason and the Opus 5.5 second opinion (2026-12-19 to 21), then the Sonnet 5.6 and Opus 5.6 columns (since 2026-12-21), after the Perplexity column
assert DC.HEADS[TAB] == HEAD + TAIL + [PPX] + XTRA
W = DC.DIR / 'nber'
EST_COST_PER_PAPER = SCR.COST_PER_PAPER   # USD per paper, Sonnet batch (screen_core: an estimate until the first real batch is measured; the old prompt measured 0.00167: 40 abstracts, 42,491 input and 4,894 output tokens, USD 0.066961)
EST_PPLX_PER_PAPER = 0.00002   # USD, Perplexity decider (about)
EST_BATCH_SECONDS = 95         # the same smoketest: 40 abstracts, one batch, 95 seconds
ntitle = MW.ntitle
_last = [0.0]


def http_get(url):
    """One request, at most one per second, with a descriptive User-Agent (the selftest replaces this function)."""
    wait = 1.0 - (time.time() - _last[0])
    if wait > 0: time.sleep(wait)
    err = None
    for pause in (3, 10, 30, 60, 120, 300, 300, 300):   # a network outage (laptop asleep, DNS down) of up to about 20 minutes is waited out
        _last[0] = time.time()
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=40).read().decode('utf-8', 'replace')
        except Exception as e: err = e; time.sleep(pause)
    raise RuntimeError(f'{url}: {err}')


def prompt_sha8(): return SCR.prompt_sha8()


def wid_of(url): return url.rstrip('/').rsplit('/', 1)[-1]
def year_of(d): m = re.search(r'\d{4}', d or ''); return int(m.group()) if m else 0


class Counter_:
    def __init__(self): self.listed = 0; self.pages = 0
    def get(self, q, page):
        self.listed += 1
        return json.loads(http_get(API + '?' + urllib.parse.urlencode({'q': q, 'page': page, 'sortBy': 'public_date'})))


def page_listing(C, q, known=None, stop_on_known=False):
    """Pages the listing newest first. Returns ({wid: listing record} for 2023+, requests used). Stops after the page that has a paper before 2023, or (weekly) after a page without a new id."""
    found = {}; page = 1
    while True:
        d = C.get(q, page); res = d.get('results') or []
        if not res: break
        old = False; new_here = 0
        for r in res:
            if year_of(r['displaydate']) < FROM_YEAR: old = True; continue
            w = wid_of(r['url'])
            if known is not None and w in known: continue
            new_here += 1; found.setdefault(w, r)
        if old or (stop_on_known and new_here == 0) or page >= int(d.get('totalResults', 0) / 50) + 1: break
        page += 1
    return found


def keyword_queries():
    q = json.loads((DC.C.CFG / 'screening_queries.json').read_text(encoding='utf-8'))['nber_keyword_phrases']
    return [f'"{a}" "{b}"' for a in q['ai'] for b in q['review']]


def read_page(w):
    """Full abstract, DOI and exact date from the paper page."""
    h = http_get(PAPER + w); i = h.find('page-header__intro-inner'); a = ''
    if i >= 0: a = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h[h.find('>', i) + 1:h.find('</div>', i)]))).strip()
    doi = re.search(r'citation_doi" content="([^"]+)', h); dt = re.search(r'citation_publication_date" content="([^"]+)', h)
    return {'full_abstract': a, 'doi': doi.group(1) if doi else f'10.3386/{w}', 'date': dt.group(1) if dt else ''}


def fetch_records(recs, save=None):
    """Page fetch for every record not fetched yet, 1 second apart (done by http_get). Resumable: `save` is called every 25 pages."""
    n = 0
    for r in recs:
        if r.get('fetched'): continue
        r.update(read_page(r['wid'])); r['fetched'] = True; n += 1
        if save and n % 25 == 0: save()
    if save: save()
    return n


def listing_to_rec(w, r, queries=None):
    au = [re.sub(r'<[^>]+>', '', x).strip() for x in (r.get('authors') or [])]
    return {'wid': w, 'title': html.unescape(r['title']).strip(), 'authors': au, 'displaydate': r['displaydate'], 'listing_abstract': r.get('abstract') or '', 'newthisweek': bool(r.get('newthisweek')), 'url': 'https://www.nber.org' + r['url'], 'queries': queries or [], 'fetched': False}


def to_paper(r):
    ab = r.get('full_abstract') or r.get('listing_abstract') or ''; yr = (re.search(r'\d{4}', r.get('date') or '') or re.search(r'\d{4}', r['displaydate']))[0]
    p = {'title': r['title'], 'abstract': ab, 'year': yr, 'doi': r.get('doi') or f"10.3386/{r['wid']}", 'venue': 'NBER Working Paper', 'authors': ', '.join(r['authors']), 'source_id': f"NBER:{r['wid']}", 'urls': r['url']}
    return p, [r['wid'], r['displaydate'], 'yes' if r.get('newthisweek') else 'no']


def nstate(st):
    n = st.get('nber')
    if n is None: n = st['nber'] = {'ids': {}, 'titles': {}, 'waiting': [], 'log': [], 'log_sent': 0}
    return n


def estimate(n_records, n_requests_before):
    reqs = n_requests_before + n_records; return {'perplexity_cost_usd': round(n_records * EST_PPLX_PER_PAPER, 2), 'records': n_records, 'page_fetches': n_records, 'requests_total_incl_listing': reqs, 'fetch_minutes': round(n_records / 60, 1), 'sonnet_cost_usd': round(n_records * EST_COST_PER_PAPER, 2), 'sonnet_batch_minutes_if_one_batch': round(max(1.5, EST_BATCH_SECONDS * n_records / 40 / 60), 1)}


def latest_pending():
    fs = sorted(W.glob('pending_*.json')) if W.exists() else []
    return fs[-1] if fs else None


def fetch_stage(st, now, dry, backfill, yes, rest=False):
    """Everything before screening: listing, page fetches, pending file. Returns (pending dict, pending path) or None."""
    n = st.get('nber'); C = Counter_(); t = {}; t0 = time.time(); stamp = now.strftime('%Y%m%d_%H%M%S'); first = n is None
    if rest:
        assert n is not None, '--backfill-rest needs an existing state (use --backfill-all for a first run)'
        allp = page_listing(C, ''); t['full_listing_seconds'] = round(time.time() - t0); recs, all_ids = select_rest(allp, n['ids']); backfill = True
        print(f'full listing from {FROM_YEAR}: {len(allp)} working papers, {C.listed} listing requests; {len(recs)} are listed but never screened', flush=True)
    elif first:
        mr = {}
        if not backfill:
            qs = keyword_queries(); hits = {}
            for q in qs:
                for w, r in page_listing(C, q).items(): hits.setdefault(w, listing_to_rec(w, r)); hits[w]['queries'].append(q)
            t['keyword_listing_seconds'] = round(time.time() - t0); mr = hits; print(f'keyword queries: {len(qs)} queries, {C.listed} listing requests, {len(hits)} distinct papers from {FROM_YEAR}', flush=True)
        t1 = time.time(); allp = page_listing(C, ''); t['full_listing_seconds'] = round(time.time() - t1); all_ids = sorted(allp)
        for w, x in mr.items(): x['newthisweek'] = x['newthisweek'] or bool(allp.get(w, {}).get('newthisweek'))
        recs = [listing_to_rec(w, r) for w, r in allp.items()] if backfill else list(mr.values())
        print(f'full listing from {FROM_YEAR}: {len(all_ids)} working papers, {C.listed} listing requests so far', flush=True)
    else:
        known = n['ids']; new = page_listing(C, '', known=known, stop_on_known=True); t['listing_seconds'] = round(time.time() - t0); recs = [listing_to_rec(w, r) for w, r in new.items()]; all_ids = sorted(new)
        print(f'weekly listing: {C.listed} listing requests, {len(recs)} new papers from {FROM_YEAR}', flush=True)
    pend = {'stamp': stamp, 'mode': 'rest' if rest else 'backfill' if backfill else ('keywords' if first else 'weekly'), 'first_run': first and not rest, 'listing_requests': C.listed, 'listed_ids': all_ids, 'approved_fetch': bool(yes or not backfill), 'seconds': t, 'recs': recs}
    if dry: print(json.dumps({'dry': True, 'mode': pend['mode'], **estimate(len(recs), C.listed)})); return None
    if not recs and not first: return pend, None
    W.mkdir(parents=True, exist_ok=True); path = W / f'pending_{stamp}.json'; save = lambda: path.write_text(json.dumps(pend, ensure_ascii=False), encoding='utf-8'); save()
    if backfill and not yes:
        print(json.dumps({'needs_yes': True, 'pending': str(path), **estimate(len(recs), C.listed)})); print('Page fetches not started: run again with', '--backfill-rest' if rest else '--backfill-all', '--yes to read the', len(recs), 'paper pages.'); return None
    return finish_fetch(pend, path)


def select_rest(allp, ids):
    """Records for --backfill-rest: every listed 2023+ paper whose state value is 'listed' (never screened). Returns (records, their ids)."""
    recs = [listing_to_rec(w, r) for w, r in sorted(allp.items()) if ids.get(w) == 'listed']
    return recs, [r['wid'] for r in recs]


def finish_fetch(pend, path):
    t0 = time.time(); save = lambda: path.write_text(json.dumps(pend, ensure_ascii=False), encoding='utf-8'); n = fetch_records(pend['recs'], save); pend['seconds']['page_fetch_seconds'] = round(time.time() - t0); pend['page_fetches'] = pend.get('page_fetches', 0) + n; save()
    print(f"page fetches: {n} in {pend['seconds']['page_fetch_seconds']} s", flush=True); return pend, path


def screen_and_write(pend, path, now, L=None):
    SCR.check_prompt_approved()   # before anything is written: REFUSED unless the sha8 of the prompt file is in config/screen_prompt_approved.json
    st = DC.load_state(); n = nstate(st); day = now.strftime('%Y-%m-%d'); stamp = pend['stamp']; recs = pend['recs']; S = st['seen']; papers = []; exs = []; seen_elsewhere = 0
    for r in recs:
        p, ex = to_paper(r); papers.append(p); exs.append(ex)
        if any(k in S for k in DC.keys_of(p)): seen_elsewhere += 1
    wd = W / f'work_{stamp}'; wd.mkdir(parents=True, exist_ok=True); res = SCR.screen(papers, wd, L=L)
    rows, cnt = MW.screened_rows(papers, res, now); sa = [z for z in res if z['sonnet'] or z.get('haiku') or z.get('first')]   # Sonnet 5.6 decides since 2026-12-21 (Haiku 5.5 from 2026-12-17)
    for x, p in zip(rows, papers): x[2] = SRC.format({'keywords': f'keyword queries, first run, {day}', 'backfill': f'every working paper from {FROM_YEAR}, {day}', 'rest': f'every working paper from {FROM_YEAR} not screened before, {day}'}.get(pend['mode'], f'weekly listing, {day}')); x[14] = p['urls']
    full = [MW.full_row(x, z, ex) for x, z, ex in zip(rows, res, exs)]; assert all(len(f) == len(ROWHEAD) for f in full), (len(full[0]), len(ROWHEAD))
    out = W / f'nber_rows_{stamp}.json'; listed = len(pend['listed_ids']); summ = {'source': 'nber', 'mode': pend['mode'], 'listed': listed, 'new': len(full), **cnt, 'seen_elsewhere': seen_elsewhere, 'sonnet_answers': len(sa), 'decision_answers': len(res) - cnt['ERROR'], 'decider': res[0]['decider'] if res else ''}
    out.write_text(json.dumps({'stamp': stamp, 'summary': summ, 'head': ROWHEAD, 'rows': full}, ensure_ascii=False), encoding='utf-8')
    with DC.locked():
        st = DC.load_state(); n = nstate(st)
        for w in pend['listed_ids']: n['ids'].setdefault(w, 'listed' if pend['first_run'] else day)   # first run: listed papers that are not candidates count as seen
        for r, p in zip(recs, papers):
            n['ids'][r['wid']] = day; n['titles'][r['wid']] = ntitle(r['title'])
            for k in DC.keys_of(p): st['seen'].setdefault(k, day)
        n['waiting'].append(out.name); n['log'] = [x for x in n['log'] if x[0] != day] + [search_row(day, pend['mode'], listed, len(full), cnt, f'{seen_elsewhere} of the new papers already on the seen list by DOI or title (kept); Decision answers {len(res) - cnt["ERROR"]} of {len(full)}; Sonnet answers {len(sa)} of {len(full)}')]
        DC.save_state(st)
    path.unlink(); (DC.DIR / 'log.txt').open('a', encoding='utf-8').write(f"{now.isoformat(timespec='seconds')} nber: {listed} listed, {len(full)} new (include {cnt['include']}, maybe {cnt['maybe']}, exclude {cnt['exclude']}, ERROR {cnt['ERROR']}); {out.name}\n")
    print(json.dumps({'rows_file': str(out), 'new': len(full), **cnt})); return out


def search_row(day, mode, listed, new, cnt, note):
    how = {'keywords': '8 AI phrases x 10 review phrases (config/screening_queries.json), plus the full 2023+ listing', 'backfill': 'every working paper', 'rest': 'full 2023+ listing, every paper not screened before'}.get(mode, 'weekly listing, newest first')
    return [day, 'NBER', f'NBER working papers (nber.org API, at most 1 request per second): {how}', f'from {FROM_YEAR}-01-01', '', listed, '', listed - new if mode == 'weekly' else 0, new, cnt.get('include', 0), cnt.get('maybe', 0), cnt.get('exclude', 0), note]


def run(dry=False, backfill=False, yes=False, rest=False):
    st = DC.load_state(); now = datetime.now(); pf = latest_pending()
    if pf and not dry:
        pend = json.loads(pf.read_text(encoding='utf-8')); print('resuming the unfinished run', pend['stamp'], flush=True)
        if not pend.get('approved_fetch') and not yes: sys.exit('the pending backfill needs --backfill-all or --backfill-rest, with --yes, before its pages are read')
        pend['approved_fetch'] = True
        if any(not r.get('fetched') for r in pend['recs']): pend, pf = finish_fetch(pend, pf)
    else:
        try: r = fetch_stage(st, now, dry, backfill, yes, rest)
        except RuntimeError as e:   # nber.org down for longer than the waits in http_get: say so and exit 0, the Tuesday email job tries once more
            print(f'NBER fetch failed: {e}', flush=True); return
        if r is None: return
        pend, pf = r
        if pf is None:   # weekly check found nothing new: the Search log shows it
            day = now.strftime('%Y-%m-%d')
            with DC.locked():
                st = DC.load_state(); n = nstate(st)
                if not any(x[0] == day for x in n['log']): n['log'].append(search_row(day, 'weekly', len(pend['listed_ids']), 0, {}, 'no new working paper'))
                DC.save_state(st)
            print(json.dumps({'new': 0})); return
    if not pend['recs'] and pend['first_run']: print('no records'); return
    t0 = time.time(); screen_and_write(pend, pf, now); print('screening seconds', round(time.time() - t0))


def rows_out():
    st = DC.load_state(); n = nstate(st); vals = []; ids = []
    for fn in n['waiting']:
        d = json.loads((W / fn).read_text(encoding='utf-8')); assert d['head'] in (ROWHEAD, HEAD + [PPX]); n0 = len(HEAD); vals += [r[:n0] + ['', f"weekly update {d['stamp'][:4]}-{d['stamp'][4:6]}-{d['stamp'][6:8]}", r[n0]] + (r[n0 + 1:] or [''] * len(XTRA)) for r in d['rows']]; ids += [r[HEAD.index('Source id')] for r in d['rows']]   # rows files before 2026-12-19 end at the Perplexity value: the Haiku reason and second-opinion columns stay blank
    print(json.dumps({'tab': TAB, 'append_range': f"'{TAB}'!A1", 'decision_col': 'D', 'jp_col': 'W', 'source_id_col': 'V', 'count': len(vals), 'source_ids': ids, 'values': vals}, ensure_ascii=False))


def confirm():
    with DC.locked():
        st = DC.load_state(); n = nstate(st); k = len(n['waiting']); n['waiting'] = []; n['log_sent'] = len(n['log']); DC.save_state(st)
    print(f'{k} NBER rows file(s) confirmed')


if __name__ == '__main__':
    a = sys.argv[1:]; opt = lambda k: (a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else None)
    if not a or a[0] not in ('run', 'rows', 'confirm', 'waiting'): print(__doc__)
    elif a[0] == 'run':
        if '--dry' not in a: W.mkdir(parents=True, exist_ok=True)
        run('--dry' in a, '--backfill-all' in a, '--yes' in a, '--backfill-rest' in a)
    elif a[0] == 'rows': rows_out()
    elif a[0] == 'confirm': confirm()
    else: st = DC.load_state(); print(json.dumps([str(W / f) for f in (st.get('nber') or {}).get('waiting', [])]))
