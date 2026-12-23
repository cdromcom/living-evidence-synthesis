#!/usr/bin/env python3
"""Email report after every Tuesday weekly update (JP, 2026-12-08), to the address in ~/.config/lives-ai-raters/email_to.txt, signed LIVES-DP Agent, whatever the result.
Run by launchd (edu.lives.weekly-email) every 15 minutes; it does nothing until a report is due. A report is due when
  - the latest weekly run has written its 'end' line (finished, with or without problems);
  - the run process has disappeared with no 'end' line for 30 minutes (stopped early);
  - it is Tuesday after 17:00 and no run started today (did not run, for example the Mac was off at 15:00).
After a finished run, and before the email, this script (1) re-runs Europe PMC (boolean_search.py retries a failing source up to 3 times), screens the new records, and starts the Elicit/Undermind session again when rows are still waiting for the sheet (JP, 2026-12-08);
(2) verifies the data in several ways: coverage, accuracy, plausibility, screening integrity and delivery; (3) sends one email with tables (sources by type, window searched, records found, screening hits, failures with causes and fixes, data-quality checks) and links to the Google Sheet tabs, styled like the LIVES web app (turtle logo, cream paper, forest green, Source Serif 4 and Inter with fallbacks).
One email per run date (marker email_sent_YYYY-MM-DD.txt, written only after HEY accepted the message). If HEY fails, the HTML is saved in .../emails/ and a notification is shown.
  python3 weekly_email.py [--dry-run] [--force] [--skip-post]   --dry-run writes the HTML to .../emails/ and prints the subject, sends nothing, runs no post-run steps; --force skips the due check; --skip-post skips the re-run and the sheet session (checks only)."""
import os as _os; _os.environ.setdefault('LIVES_EMBED_COMPARE', '1'); _os.environ.setdefault('LIVES_EMBED_MODEL', 'gemma')   # same comparison column as the weekly run (JP, 2026-12-08)
import base64, difflib, fcntl, html, json, random, re, shlex, statistics, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent; sys.path.insert(0, str(SCRIPTS))
DIR = Path.home() / '.cache/lives-bench/screening/daily'; LOG = DIR / 'run.log'; OUT = DIR / 'emails'; ASSETS = SCRIPTS.parent / 'assets'
TO = (Path.home() / '.config/lives-ai-raters/email_to.txt').read_text().strip(); HEY = str(Path.home() / '.local/bin/hey'); PY = sys.executable
START = re.compile(r'^(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d) start \((.*)\)'); END = re.compile(r'^(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d) end \(exit (\d+)\)')
SHEET = json.loads((SCRIPTS.parent / 'config/candidate_sheet_tabs.json').read_text())
# (type, name as written in the Boolean log, source code)
CATALOG = [('Bibliographic databases', 'PubMed', 'pubmed'), ('Bibliographic databases', 'Europe PMC', 'epmc'), ('Bibliographic databases', 'ACL Anthology', 'acl'), ('Bibliographic databases', 'OpenAlex', 'openalex'),
           ('Preprint servers', 'PsyArXiv', 'psyarxiv'), ('Preprint servers', 'OSF Preprints and other OSF servers', 'osf'), ('Preprint servers', 'Crossref preprint prefixes', 'crossref'), ('Preprint servers', 'bioRxiv', 'biorxiv'),
           ('Preprint servers', 'medRxiv', 'medrxiv'), ('Preprint servers', 'HAL', 'hal'), ('Preprint servers', 'SSRN', 'ssrn'), ('Preprint servers', 'Open Research Europe', 'ore'), ('Data and software repository', 'Zenodo', 'zenodo'), ('Peer-review platform', 'OpenReview', 'openreview'),
           ('Evaluated works', 'MetaROR', 'metaror'), ('AI search tools', 'Elicit', 'elicit'), ('AI search tools', 'Undermind', 'undermind'), ('Citation chasing', 'Citation chasing (OpenAlex and Semantic Scholar)', 'citations')]
TAB = {'elicit': 'Elicit and Undermind', 'undermind': 'Elicit and Undermind', 'pubmed': 'PubMed', 'epmc': 'Europe PMC', 'acl': 'databases 2023+', 'openalex': 'databases 2023+', 'zenodo': 'Zenodo', 'openreview': 'OpenReview', 'ssrn': 'SSRN', 'nber': 'NBER', 'metaror': 'MetaROR', 'citations': 'Citation chasing',
       **{r: 'preprint servers' for r in ('psyarxiv', 'osf', 'crossref', 'biorxiv', 'medrxiv', 'hal', 'ore')}}
e = lambda s: html.escape(str(s))


def running(): return subprocess.run(['pgrep', '-f', 'daily_candidates_run.sh'], capture_output=True).returncode == 0
def tab_url(tab):
    g = SHEET['tabs'].get(tab); return f"https://docs.google.com/spreadsheets/d/{SHEET['sheet_id']}/edit" + (f'#gid={g}' if g else '')


def segment():
    if not LOG.exists(): return None
    L = LOG.read_text(errors='replace').splitlines(); idx = [i for i, l in enumerate(L) if START.match(l)]
    if not idx: return None
    m = START.match(L[idx[-1]]); return m.group(1), m.group(2), L[idx[-1]:]


def run_cmd(args, timeout):
    t0 = time.time()
    try: r = subprocess.run(args, capture_output=True, text=True, timeout=timeout, cwd=str(SCRIPTS)); return r.returncode, (r.stdout + r.stderr), time.time() - t0
    except subprocess.TimeoutExpired: return 124, f'timed out after {timeout} s', time.time() - t0


def waiting():
    out = {}
    for k, cmd in (('rows files for the sheet', ['daily_candidates.py', 'waiting-for-tab']), ('MetaROR rows files', ['metaror_weekly.py', 'waiting']), ('NBER rows files', ['nber_weekly.py', 'waiting'])):
        rc, o, _ = run_cmd([PY, str(SCRIPTS / cmd[0])] + cmd[1:], 120)
        try: out[k] = len(json.loads(o.strip().splitlines()[-1]))
        except Exception: out[k] = None
    return out


def session_cmd(title, model):
    """The headless Claude session command, built from daily_candidates_run.sh so that the two never drift apart."""
    sh = (SCRIPTS / 'daily_candidates_run.sh').read_text(); m = re.search(r'--allowedTools (.*?) \\\n', sh) or re.search(r'--allowedTools (.*)\n', sh)
    tools = shlex.split(m.group(1).replace('$SCRIPTS', str(SCRIPTS)))
    prompt = f"Update label: {title}\n" + (SCRIPTS.parent / 'prompts/daily-candidates-v1.md').read_text()
    return ['claude', '-p', prompt, '--model', model, '--max-turns', '80', '--allowedTools'] + tools


def _session(date, model):
    t0 = time.time()
    try:
        r = subprocess.run(session_cmd(f'Weekly update {date} (re-run)', model), capture_output=True, text=True, timeout=2400, cwd='/tmp')
        with LOG.open('a') as f: f.write(f"{datetime.now():%F %T} post-run sheet session ({model}) exit {r.returncode}\n{r.stdout[-1500:]}\n")
        return r.returncode, time.time() - t0
    except subprocess.TimeoutExpired: return 124, time.time() - t0



HEADS = json.loads((SCRIPTS.parent / 'config/candidates-by-source-heads.json').read_text())
colname = lambda i: (chr(64 + i // 26) if i >= 26 else '') + chr(65 + i % 26)


def sheet_check(date, rows):
    """Read-only check through the Sheets API (JP, 2026-12-15): every source id of today must be in its tab exactly once. New rows are at the top of the tabs since 2026-12-09, so the whole Source id column is read."""
    import sheets_push as SP
    per = {}
    for r in rows:
        sid = str(r.get('Source id', '')).strip(); tab = TAB.get(r['src'])
        if sid and tab: per.setdefault('Candidates by source: ' + tab, set()).add(sid)
    if not per: return {'status': 'skipped', 'detail': 'No source ids from today were available to look for in the sheet.'}
    SP.load_env(); sh = SP.Sheet(SP.session()); lines = []; bad = 0
    for tab, ids in sorted(per.items()):
        c = colname(sh.get(f"'{tab}'!A1:BZ1")[0].index('Source id')); have = [str(r[0]) for r in sh.get(f"'{tab}'!{c}2:{c}60000") if r]
        miss = [i for i in ids if have.count(i) != 1]; bad += len(miss); lines.append(f"{tab.replace('Candidates by source: ', '')}: {len(ids) - len(miss)} of {len(ids)} ids found once" + (f" (not: {', '.join(miss[:2])})" if miss else ''))
    return {'status': 'pass' if not bad else 'check', 'detail': '; '.join(lines)}


# ---------------------------------------------------------------- post-run steps
def post_steps(date):
    P = {'started': datetime.now().strftime('%F %T'), 'steps': []}
    def step(name, fn):
        t0 = datetime.now()
        try: d = fn()
        except Exception as ex: d = {'ok': False, 'detail': f'script error: {type(ex).__name__}: {str(ex)[:150]}'}
        d.update(name=name, start=t0.strftime('%H:%M:%S'), end=datetime.now().strftime('%H:%M:%S')); P['steps'].append(d); return d
    def epmc():
        rc, o, s = run_cmd([PY, str(SCRIPTS / 'boolean_search.py'), 'run', '--sources', 'epmc'], 5400)
        att = re.findall(r'attempt (\d) failed: (.*)', o); line = next((l for l in o.splitlines() if l.startswith('Europe PMC:')), '')
        return {'ok': bool(line) and 'failed' not in line, 'detail': (line or o[-300:])[:300], 'attempts': att}
    step('Europe PMC re-run (Boolean search, up to 3 attempts)', epmc)
    def screen():
        rc, o, s = run_cmd([PY, str(SCRIPTS / 'daily_candidates.py'), 'screen-pending', '--max', '2000'], 7200)
        return {'ok': rc == 0, 'detail': (o.strip().splitlines() or [''])[-1][:200]}
    step('Screening of the records found by the re-run', screen)
    w = waiting()
    if any(v for v in w.values() if v):
        def push():   # JP, 2026-12-15: through the Sheets API like the main run; the Claude session could not upload (2026-12-08)
            rc, o, _ = run_cmd([PY, str(SCRIPTS / 'sheets_push.py')], 1800)
            with LOG.open('a') as f: f.write(f"{datetime.now():%F %T} post-run sheets_push.py exit {rc}\n{o[-1500:]}\n")
            return {'ok': rc == 0, 'detail': (next((l for l in o.splitlines() if l.startswith('package:')), '') or o[-200:])[:200]}
        step('Rows of the re-run added to the Google Sheet (sheets_push.py)', push); w = waiting()
    def prisma():   # living PRISMA 2020 flow diagram: sheet tab "PRISMA 2020 flow" and runs/prisma/<date>/ (JP, 2026-12-10)
        rc, o, s = run_cmd([PY, str(SCRIPTS / 'prisma_flow.py')], 900)
        return {'ok': rc == 0, 'detail': (o.strip().splitlines() or [''])[-1][:200]}
    step('PRISMA 2020 flow diagram update', prisma)
    def zotero():   # JP "include" records to the OASIS Lab Zotero folder SysRev-LLMApp (JP, 2026-12-10)
        rc, o, s = run_cmd([PY, str(SCRIPTS / 'zotero_push.py'), '--apply'], 900)
        line = next((l for l in o.splitlines() if l.startswith('JP include records')), '') or (o.strip().splitlines() or [''])[-1]
        return {'ok': rc == 0, 'detail': line[:200]}
    step('Zotero push of JP include records', zotero)
    def zpdfs():   # PDFs for JP include items without one: free routes of find_pdfs.py, then fetchpdf, uploaded as Zotero attachments (JP, 2026-12-10)
        rc, o, s = run_cmd([PY, str(SCRIPTS / 'zotero_push.py'), 'pdfs', '--apply'], 7200)   # 7200 since fetchpdf was added (JP 2026-12-11)
        line = next((l for l in o.splitlines() if l.startswith('PDFs:')), '') or (o.strip().splitlines() or [''])[-1]
        return {'ok': rc == 0, 'detail': line[:200]}
    step('Zotero PDFs for JP include records', zpdfs)
    P['waiting_after'] = w
    D0 = day_data(date)
    try: P['sheet'] = sheet_check(date, D0['rows'])
    except Exception as ex: P['sheet'] = {'status': 'check', 'detail': f'script error: {type(ex).__name__}: {str(ex)[:120]}'}
    P['steps'].append({'name': 'Read-only check of the Google Sheet tabs', 'ok': P['sheet']['status'] == 'pass', 'detail': P['sheet']['detail'][:200], 'start': '', 'end': ''})
    P['ended'] = datetime.now().strftime('%F %T'); return P


# ---------------------------------------------------------------- data of the day
def day_data(date):
    import daily_candidates as DC
    st = DC.load_state(); d = {'boolean': {}, 'failed_rows': [], 'screen': {}, 'rows': [], 'state': st}; stamp = date.replace('-', '')
    for r in st['boolean']['log']:
        if r[0] == date:
            if str(r[12]).startswith('failed'): d['failed_rows'].append(r)
            o = d['boolean'].get(r[1]); r = list(r)
            if o and not str(o[12]).startswith('failed'): r = [*o[:5], max(o[5], r[5]), *o[6:8], o[8] + r[8], *o[9:]]   # JP, 2026-12-15: a re-run after a good run adds its new records (39 Europe PMC records were reported as 0)
            d['boolean'][r[1]] = r   # a later row for the same source (the re-run) replaces the failed one
    lg = DIR / 'log.txt'
    if lg.exists():
        for l in lg.read_text(errors='replace').splitlines():
            m = re.match(rf'^{date}T\S+ (\S+) (.+?): screened (\d+) deferred \(include (\d+), maybe (\d+), exclude (\d+), ERROR (\d+)\)', l)
            if m:
                s = d['screen'].setdefault(m.group(1), dict(screened=0, include=0, maybe=0, exclude=0, ERROR=0))
                for k, v in zip(('screened', 'include', 'maybe', 'exclude', 'ERROR'), m.groups()[2:]): s[k] += int(v)
    for f in sorted(DIR.glob(f'rows_{stamp}_*.json')):
        try: j = json.loads(f.read_text()); h_ = j['head']; ix = {n: i for i, n in enumerate(h_)}
        except Exception: continue
        src = j.get('summary', {}).get('source', '')
        for r in j.get('rows', []): d['rows'].append({'src': src, **{k: (r[ix[k]] if k in ix and ix[k] < len(r) else '') for k in ('Title', 'Year', 'DOI', 'Abstract', 'Decision', 'URL', 'Source id', 'Authors', 'Venue')}})
    for r in st['runs']:   # Elicit and Undermind are screened without deferral
        if r['stamp'].startswith(stamp) and r['source'] in ('elicit', 'undermind'):   # several searches a day: add them up (a first version kept only the first search)
            z = d['screen'].setdefault(r['source'], dict(screened=0, include=0, maybe=0, exclude=0, ERROR=0, new=0))
            for k, k2 in (('screened', 'new'), ('include', 'include'), ('maybe', 'maybe'), ('exclude', 'exclude'), ('ERROR', 'ERROR'), ('new', 'new')): z[k] += r.get(k2, 0)
    return d


def norm(s): return re.sub(r'[^a-z0-9]+', ' ', str(s).lower()).strip()


def get_json(url, timeout=20):
    req = urllib.request.Request(url, headers={'User-Agent': 'lives-dp-weekly-check/1.0'})
    with urllib.request.urlopen(req, timeout=timeout) as r: return json.loads(r.read().decode())


def verify(date, D, post):
    C = []; add = lambda area, check, method, status, detail: C.append(dict(area=area, check=check, method=method, status=status, detail=detail))
    st = D['state']; B = D['boolean']; today = datetime.strptime(date, '%Y-%m-%d'); hist = {}
    for r in st['boolean']['log']:
        if r[0] < date and not str(r[12]).startswith('failed') and r[5] != '': hist.setdefault(r[1], []).append((r[0], r[3], r[5], r[8]))
    # --- coverage
    expect = [n for t, n, c in CATALOG if c not in ('nber', 'metaror', 'elicit', 'undermind', 'citations')]   # citation chasing runs on Fridays (citation_chase_run.sh), not in the Tuesday run
    miss = [n for n in expect if n not in B]; bad = [n for n in expect if n in B and str(B[n][12]).startswith('failed')]
    add('Coverage', 'Every database, preprint server and repository returned a result today', f"Compared the {len(expect)} expected sources with today's rows in the Boolean search log", 'pass' if not miss and not bad else 'fail',
        f'{len(expect) - len(miss) - len(bad)} of {len(expect)} sources returned a result.' + (f' Missing: {", ".join(miss)}.' if miss else '') + (f' Failed: {", ".join(bad)}.' if bad else ''))
    gaps = []
    for s, last in st['boolean']['last_run'].items():
        if s == 'arxiv' or not last: continue
        g = (today - datetime.strptime(last, '%Y-%m-%d')).days
        if g > 1: gaps.append(f'{s} last completed {last} ({g} days ago)')
    add('Coverage', 'No gap between the last completed search and today', 'Read the last-completed date of each database search from the saved state', 'pass' if not gaps else 'fail', 'All database searches completed today.' if not gaps else '; '.join(gaps) + '. Records published in that gap may be missing.')
    odd = []
    for n, r in B.items():
        if str(r[12]).startswith('failed') or r[5] == '': continue
        hh = [x[2] for x in hist.get(n, []) if str(x[1]).startswith('new since') == str(r[3]).startswith('new since') or n == 'ACL Anthology']
        if len(hh) >= 2:
            med = statistics.median(hh)
            if med > 0 and (r[5] < 0.2 * med or r[5] > 5 * med): odd.append(f'{n}: {r[5]} records today against a median of {med:g} in {len(hh)} earlier runs')
    zero = [n for n, r in B.items() if r[5] == 0 and not str(r[12]).startswith('failed')]
    add('Coverage', 'Records found today are in the usual range for each source', "Compared today's count with the median of earlier runs of the same source and window type (flag below 0.2 times or above 5 times)", 'pass' if not odd else 'check',
        ('Counts are in range.' + (f' Zero records: {", ".join(zero)} (can be right for a quiet week).' if zero else '')) if not odd else '; '.join(odd[:4]) + (f' (+{len(odd) - 4} more)' if len(odd) > 4 else ''))
    # --- accuracy and plausibility
    rows = D['rows']; n = len(rows)
    if n:
        comp = {k: sum(1 for r in rows if str(r[k]).strip()) for k in ('Title', 'Year', 'Abstract')}; doi_ok = sum(1 for r in rows if re.match(r'^10\.\d{4,9}/\S+$', str(r['DOI']).strip()))
        low = [k for k, v in comp.items() if v / n < 0.8]
        add('Accuracy', 'Each new record has the fields the screening needs', f'Read the {n} screened rows of today for title, year and abstract', 'pass' if not low else 'check',
            f'Title {comp["Title"]}/{n}, year {comp["Year"]}/{n}, abstract {comp["Abstract"]}/{n}, well-formed DOI {doi_ok}/{n}.' + (f' Below 80%: {", ".join(low)}.' if low else ''))
        samp = {}; rnd = random.Random(date)
        for r in rows:
            if re.match(r'^10\.\d{4,9}/\S+$', str(r['DOI']).strip()) and str(r['Title']).strip(): samp.setdefault(r['src'], []).append(r)
        pick = [x for s, L in sorted(samp.items()) for x in rnd.sample(L, min(3, len(L)))][:36]; ok = bad_ = nocheck = 0; ex = []
        for r in pick:
            doi = str(r['DOI']).strip(); t = None
            for u in (f'https://api.crossref.org/works/{urllib.parse.quote(doi)}', f'https://api.datacite.org/dois/{urllib.parse.quote(doi)}'):
                try:
                    j = get_json(u); t = ((j['message'].get('title') or [''])[0]) if 'message' in j else j['data']['attributes']['titles'][0]['title']; break
                except urllib.error.HTTPError as hx:
                    if hx.code != 404: break
                except Exception: break
                time.sleep(0.4)
            if not t: nocheck += 1; continue
            sim = difflib.SequenceMatcher(None, norm(t), norm(r['Title'])).ratio()
            if sim >= 0.85: ok += 1
            else: bad_ += 1; ex.append(f'"{str(r["Title"])[:55]}" ({r["src"]}) against registry title "{t[:55]}" (similarity {sim:.2f})')
        chk = ok + bad_
        add('Accuracy', 'The identifier of each sampled record points to the same paper', f'Looked up {len(pick)} sampled DOIs (up to 3 per source) in Crossref and DataCite and compared titles (match at similarity 0.85 or more)',
            ('check' if chk and ok / chk < 0.9 else 'pass') if chk else 'skipped', f'{ok} of {chk} checked records matched; {nocheck} could not be looked up (network error or DOI not found in either registry).' + (' Mismatches: ' + ' | '.join(ex[:3]) if ex else ''))
        yr = datetime.now().year; outy = [r for r in rows if str(r['Year']).strip().isdigit() and not (2023 <= int(r['Year']) <= yr + 1)]
        add('Plausibility', 'Publication years fall in the search window (2023 to next year)', f'Read the year of the {n} screened rows', 'pass' if not outy else 'check', 'All years in range.' if not outy else f'{len(outy)} records outside 2023-{yr + 1}, for example "{str(outy[0]["Title"])[:60]}" ({outy[0]["Year"]}, {outy[0]["src"]}).')
        tt = {}
        for r in rows: tt.setdefault(norm(r['Title']), []).append(r['src'])
        dup = {t: s for t, s in tt.items() if t and len(s) > 1}
        add('Plausibility', "No paper appears twice among today's new records", "Compared normalized titles across all of today's screened rows", 'pass' if not dup else 'check', 'No repeated titles.' if not dup else f'{len(dup)} titles appear more than once, for example "{next(iter(dup))[:60]}" in {", ".join(next(iter(dup.values())))}.')
    else:
        add('Accuracy', 'Each new record has the fields the screening needs', "Read today's screened rows", 'skipped', 'No screened rows were found for today, so no record-level check could run.')
    # --- screening integrity
    S = D['screen']; err = sum(v.get('ERROR', 0) for v in S.values()); tot = sum(v['screened'] for v in S.values()); dec = {k: sum(v.get(k, 0) for v in S.values()) for k in ('include', 'maybe', 'exclude')}
    add('Screening', 'Every screened record has a decision and none ended in ERROR', 'Summed include, maybe, exclude and ERROR from the screening log and compared with the number screened', 'pass' if err == 0 and sum(dec.values()) == tot else 'fail',
        f'{tot} records screened: include {dec["include"]}, maybe {dec["maybe"]}, exclude {dec["exclude"]}, ERROR {err}.' + ('' if sum(dec.values()) + err == tot else f' The decisions add up to {sum(dec.values()) + err}, not {tot}.'))
    prev = [r for r in st['runs'] if r['stamp'] < date.replace('-', '') and (r.get('include', 0) + r.get('maybe', 0) + r.get('exclude', 0)) > 0]
    if prev and tot >= 50:
        pt = sum(r['include'] + r['maybe'] + r['exclude'] for r in prev); rate_p = sum(r['include'] for r in prev) / pt; rate_t = dec['include'] / tot
        add('Screening', 'The include rate is in line with earlier runs', f"Compared today's include share with {len(prev)} earlier screened runs (flag above 3 times the earlier rate)", 'pass' if rate_t <= max(3 * rate_p, 0.02) else 'check', f'Today {rate_t:.1%} included ({dec["include"]} of {tot}); earlier runs {rate_p:.1%} ({sum(r["include"] for r in prev)} of {pt}).')
    sb = sum(r[8] for r in B.values() if str(r[12]) == '' and isinstance(r[8], int))
    add('Screening', 'Records screened match records queued as new', 'Compared the new-record counts in the Boolean log with the screening log (which can also contain earlier leftovers)', 'pass' if tot >= sb else 'check', f'{sb} new records queued by the Boolean searches today; {tot} screened.')
    # --- delivery
    w = (post or {}).get('waiting_after') or waiting(); left = {k: v for k, v in w.items() if v}
    add('Delivery', 'All screened rows were handed to the Google Sheet session', 'Counted rows files still waiting for a tab in the saved state', 'pass' if not left else 'fail', 'No rows files are waiting.' if not left else '; '.join(f'{v} {k} still waiting' for k, v in left.items()) + '. They stay in the saved state and go out with the next session.')
    sh = (post or {}).get('sheet')
    if sh: add('Delivery', 'Today\'s rows are present in their Google Sheet tabs', 'Every source id of today was looked up in the Source id column of its tab through the Sheets API (read only)', sh['status'], sh['detail'])
    else: add('Delivery', 'Today\'s rows are present in their Google Sheet tabs', 'The read-only sheet session runs only in the full post-run mode', 'skipped', 'Not run in this mode (dry run or --skip-post).')
    return C


# ---------------------------------------------------------------- failures and fixes
def failures_and_fixes(date, lines, D, post):
    F = []   # (source, what, why, fix, result)
    for r in D['failed_rows']:
        n = r[1]; fixed = n in D['boolean'] and not str(D['boolean'][n][12]).startswith('failed'); why = re.sub(r'^failed[^:]*: ', '', str(r[12]))
        why = 'HTTP 503, the service was temporarily unavailable' if '503' in why else why[:140]
        pe = [s for s in (post or {}).get('steps', []) if s['name'].startswith('Europe PMC')] if n == 'Europe PMC' else []
        fix = 'Re-ran the search after the weekly run ended. boolean_search.py now retries a failing source up to 3 times (waits 60 s, then 120 s).' if n == 'Europe PMC' else 'Retried automatically (up to 3 attempts).'
        res = f'Recovered: {D["boolean"][n][5]} records fetched, {D["boolean"][n][8]} new.' if fixed else 'Not recovered. It is re-run on Wednesday and Thursday at 15:00 (rerun_failed.py).'
        if pe and pe[0].get('attempts') and not fixed: res += ' Attempt log: ' + '; '.join(f'attempt {a}: {m[:60]}' for a, m in pe[0]['attempts'])
        F.append((n, 'The search returned 0 records', why, fix, res))
    pend = []
    for l in lines or []:
        m = re.match(r'^(retry \d+) (.*)', l)
        if m: pend.append(m.group(2))
        elif pend and l.startswith('{"rows_file"'):
            try: src = json.loads(l).get('source', '?')
            except Exception: src = '?'
            kinds = {}
            for c in pend:
                k = 'DNS lookup failed (network name resolution)' if 'nodename' in c else ('HTTP ' + re.search(r'HTTP Error (\d+)', c).group(1)) if 'HTTP Error' in c else 'download cut short (IncompleteRead)' if 'IncompleteRead' in c else c[:50]
                kinds[k] = kinds.get(k, 0) + 1
            F.append((src, 'Temporary errors while fetching: ' + '; '.join(f'{v} x {k}' for k, v in kinds.items()), 'Network drop or server limit (the log does not name the source; attributed by line order)', 'The fetch code retried each request automatically (up to 4 times).', 'Recovered: the source then returned its records.')); pend = []
        elif l.startswith('Sonnet cost'): pend = []
    ll = lines or []
    for i, l in enumerate(ll):
        m = re.match(r'^sonnet answers (\d+) of (\d+)', l)
        if m and int(m.group(1)) < int(m.group(2)):
            nxt = next((x for x in ll[i + 1:i + 4] if x.startswith('sonnet answers after the second try')), '')
            F.append(('Screening (Sonnet 5.5 batch)', f'{int(m.group(2)) - int(m.group(1))} of {m.group(2)} records had no answer in the first batch', 'The batch returned fewer answers than questions', 'Sent the unanswered records in a retry batch.', (f'Recovered: all {m.group(2)} records had an answer after the retry.') if nxt else 'Not confirmed in the log.'))
    for s in (post or {}).get('steps', []):
        if s['name'].startswith('Sheet session') and not s.get('ok'): F.append(('Google Sheet session', s['detail'], 'The headless Claude session ended with an error', 'Started it again (Sonnet 5.6, then Opus 5.6).', 'See the Delivery check below.'))
    for l in ll:
        if 'rows not sent yet' in l: F.append(('Google Sheet session', l[20:200], 'The session stopped before sending every rows file', 'The script starts the session up to 3 times (the last one with Opus 5.6).', 'See the Delivery check below.'))
    return F


# ---------------------------------------------------------------- html
FORE, PAPER, INK, CARD, BORDER, MUTED, WASH, SURF = '#14532d', '#faf7f0', '#1a1410', '#ffffff', '#e7e2d6', '#6b6660', '#e6efe0', '#f3eee2'
HF = "'Source Serif 4',Georgia,'Times New Roman',serif"; BF = "Inter,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
STAT = {'pass': ('&#10003; Pass', '#e6efe0'), 'check': ('&#9650; Check', '#fbe3b5'), 'fail': ('&#10007; Failed', '#f4c7c3'), 'skipped': ('&ndash; Not checked', '#ece7da')}


def table(head, rows):
    th = ''.join(f'<th style="text-align:left;padding:7px 9px;background:{WASH};color:{FORE};font-family:{HF};font-size:13px;border-bottom:2px solid {FORE}">{h_}</th>' for h_ in head)
    body = ''
    for i, r in enumerate(rows):
        bg = CARD if i % 2 == 0 else SURF; body += '<tr>' + ''.join(f'<td style="padding:6px 9px;border-bottom:1px solid {BORDER};background:{bg};vertical-align:top;font-size:13px">{c}</td>' for c in r) + '</tr>'
    return f'<table cellspacing="0" cellpadding="0" style="border-collapse:collapse;width:100%;border:1px solid {BORDER};margin:6px 0 14px"><tr>{th}</tr>{body}</table>'


def pill(status): t, bg = STAT[status]; return f'<span style="display:inline-block;padding:2px 8px;border-radius:9999px;background:{bg};color:{INK};font-size:12px;font-weight:600;white-space:nowrap">{t}</span>'
def h(t): return f'<h2 style="font-family:{HF};font-weight:600;font-size:18px;letter-spacing:-0.015em;margin:26px 0 4px;color:{FORE}">{t}</h2>'
def ul(items): return '<ul style="margin:6px 0 10px;padding-left:20px">' + ''.join(f'<li style="margin:3px 0">{i}</li>' for i in items) + '</ul>'


def window(r, date):
    w = str(r[3]); m = re.search(r'new since (\d{4}-\d\d-\d\d)', w)
    if m: return f'{m.group(1)} to {date}'
    m = re.match(r'(\d{4}-\d\d-\d\d) to (\d{4}-\d\d-\d\d)', w); return f'{m.group(1)} to {m.group(2)}' if m else w


def citation_friday(date, D):
    """The citation runs of the 7 days before this e-mail (Fridays at 14:00): (last day, counts at the Search log positions 8 to 10, include rows)."""
    lo = (datetime.strptime(date, '%Y-%m-%d') - timedelta(days=7)).strftime('%F'); log = [r for r in D['state']['boolean']['log'] if r[1].startswith('Citation chasing') and lo < r[0] < date]   # the runs after the last Tuesday; the run of 2026-12-15 had its own e-mail (JP, 2026-12-15)
    if not log: return None, None, []
    rows = {r['Source id']: r for d in sorted({r[0] for r in log}) for r in day_data(d)['rows'] if r['src'] == 'citations'}; dec = [r['Decision'] for r in rows.values()]
    return log[-1][0], [*[''] * 8, len(rows), dec.count('include'), dec.count('maybe')], [r for r in rows.values() if r['Decision'] == 'include']


def sheet_rows(rows):
    """{source id: row number in its tab}, read through the Sheets API when the e-mail is written; {} when the sheet cannot be read (the links then open the tab)."""
    try:
        import sheets_push as SP
        SP.load_env(); sh = SP.Sheet(SP.session()); out = {}
        for tab in {TAB[r['src']] for r in rows}:
            t = 'Candidates by source: ' + tab; c = SP.col(sh.get(f"'{t}'!A1:BZ1")[0].index('Source id')); at = {str(x[0]): n for n, x in enumerate(sh.get(f"'{t}'!{c}1:{c}60000"), 1) if x}
            out.update({r['Source id']: at[r['Source id']] for r in rows if TAB[r['src']] == tab and r['Source id'] in at})
        return out
    except Exception as ex: print('row links not available:', str(ex)[:150], file=sys.stderr); return {}


def include_table(rows):
    """Every include row with its metadata (JP, 2026-12-15): title linked to the paper, authors, venue, year, DOI, and a link to its row in the sheet."""
    if not rows: return ''
    at = sheet_rows(rows); c = 'padding:7px 12px 7px 0;border-bottom:1px solid #ccc;vertical-align:top;'; h = ''.join(f'<td style="padding:3px 12px 4px 0;font-style:italic;border-bottom:1px solid #000">{t}</td>' for t in ('', 'Paper', 'Year', 'Google Sheet')); out = []
    clean = lambda v: '' if v in (None, 'None', 'nan', 'Unknown Journal') else ' '.join(html.unescape(re.sub(r'<[^>]+>', '', str(v))).split())
    for n, r in enumerate(sorted(rows, key=lambda r: (TAB[r['src']], clean(r['Title']).lower())), 1):
        doi = clean(r['DOI']); url = clean(r['URL']) or (f'https://doi.org/{doi}' if doi else ''); au, ven = clean(r['Authors']), clean(r['Venue'])
        m = re.match(r'(.*?)\s*\bBy (.+?)(?: PDF \S+)?$', ven)   # Undermind puts 'Journal By Author, ..., and Author PDF ✓' into the venue
        if m and not au: ven, au = m.group(1).replace('Unknown Journal', '').strip(), m.group(2)
        if len(au) > 90: au = au[:90].rsplit(',', 1)[0] + ' et al.'
        meta = '. '.join(x.rstrip('.') for x in (au, ven) if x); row = at.get(r['Source id']); tab = TAB[r['src']]; link = tab_url(tab) + (f'&range=A{row}' if row else ''); t = e(clean(r['Title'])); t = f'<a href="{e(url)}" style="color:#000">{t}</a>' if url else t
        sub = '<br>'.join(x for x in (e(meta), f'DOI: {e(doi)}' if doi else '') if x)
        out.append(f'<tr><td style="{c}text-align:right">{n}</td><td style="{c}">{t}' + (f'<br><span style="font-size:14px;color:#444">{sub}</span>' if sub else '') + f'</td><td style="{c}">{e(clean(r["Year"]))}</td><td style="{c}"><a href="{link}" style="color:#000">{e(tab)}{f", row {row}" if row else ""}</a></td></tr>')
    return f'<p style="margin:20px 0 4px;font-weight:bold">Include ({len(rows)})</p><table cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:16px;margin:0 0 8px"><tr>{h}</tr>{"".join(out)}</table><p style="margin:0 0 18px;font-size:14px;color:#444">Row numbers are from when this email was written. New rows go to the top of a tab, so they change after the next run.</p>'


def build(kind, date, start, lines, D, post, checks):
    """Short, results-only e-mail set in the manner of Butterick's Practical Typography (JP, 2026-12-08): one serif face at 17 px, line height 1.4, a measure of about 65 characters,
    numbers right-aligned in a table with rules only above and below, no colored boxes, no logo, no bold except the headings."""
    fails = failures_and_fixes(date, lines, D, post) if D else []; nfail = [c for c in (checks or []) if c['status'] == 'fail']
    S = D['screen'] if D else {}; rows = []; tot_new = tot_inc = tot_may = 0; cday, crow, cinc = citation_friday(date, D) if D else (None, None, []); mlog = {r[0] for r in (D['state'].get('metaror') or {}).get('log', [])} if D else set()
    import rerun_failed as RF; miss = {f['code']: f for f in RF.failures(date, lines)} if D else {}   # JP, 2026-12-22: failed sources and what happens next
    for typ, name, code in CATALOG:
        r = D['boolean'].get(name) if D else None; sc = S.get(code, {}); tab = TAB[code]
        if r: new = r[8] if isinstance(r[8], int) else 0; note = 'failed' if str(r[12]).startswith('failed') else ''
        elif code in ('elicit', 'undermind', 'metaror'): new = sc.get('new', 0); note = '' if sc or (code == 'metaror' and date in mlog) else 'not run'
        elif code == 'citations': new = 0; note = 'runs on Fridays at 14:00'
        else: new = 0; note = 'not run'
        if code in miss: note = 'out of credits' if miss[code]['credits'] else 'failed'
        inc, may = sc.get('include', 0), sc.get('maybe', 0)
        if code == 'citations': rows.append((name, tab, crow[8] if crow else 0, crow[9] if crow else 0, crow[10] if crow else 0, 'runs on Fridays at 14:00' + (f'; last finished {cday}' if cday else '; the last run did not finish'))); continue   # not part of the Tuesday totals
        tot_new += new; tot_inc += inc; tot_may += may; rows.append((name, tab, new, inc, may, note))
    c3 = DIR.parent / f'haiku_parallel/{date}_comparison.txt'; cmp3 = f'<p style="margin:8px 0 0">{html.escape(c3.read_text())}</p>' if c3.exists() else ''   # Perplexity, Haiku and GLiDE side by side (JP, 2026-12-15)
    if kind == 'notrun': subject = f'LIVES-DP weekly update, {date}: did not run'; lead = 'The weekly update did not start at 15:00. The Mac was probably off or asleep.'
    else:
        subject = f'LIVES-DP weekly update, {date}: {tot_new:,} new, {tot_inc} include, {tot_may} maybe' + (' (stopped early)' if kind == 'stopped' else '')
        lead = f'{tot_new:,} new records. {'Perplexity Decider 1.3' if any(l.startswith('Perplexity Decider 1.3 decides') for l in lines or []) else 'Sonnet 5.5'} marked {tot_inc} include and {tot_may} maybe.' + (' The run stopped early.' if kind == 'stopped' else '')
    F = "Charter,'Bitstream Charter','Sitka Text',Cambria,Georgia,serif"; cell = 'padding:3px 14px 3px 0;border:0;'
    th = ''.join(f'<td style="{cell}text-align:{a};font-style:italic;border-bottom:1px solid #000;padding-bottom:4px">{t}</td>' for t, a in (('Source', 'left'), ('New', 'right'), ('Include', 'right'), ('Maybe', 'right'), ('', 'left')))
    tr = ''.join(f'<tr><td style="{cell}"><a href="{tab_url(tab)}" style="color:#000">{e(name)}</a></td><td style="{cell}text-align:right">{new:,}</td><td style="{cell}text-align:right">{inc}</td><td style="{cell}text-align:right">{may}</td><td style="{cell}">{note}</td></tr>' for name, tab, new, inc, may, note in rows)
    tbl = f'<table cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:16px;font-variant-numeric:tabular-nums;border-bottom:1px solid #000;margin:10px 0 18px"><tr>{th}</tr>{tr}</table>'
    inct = include_table([r for r in D['rows'] if r['Decision'] == 'include'] + cinc) if D and kind != 'notrun' else ''
    fl = ''.join(f'<p style="margin:0 0 6px">{e(f[0])}: {e(f[1])}. {e(f[4])}</p>' for f in fails if f[0] not in {x['name'] for x in miss.values()})
    fl += ''.join(f'<p style="margin:0 0 6px">{e(f["name"])}: {e(f["reason"])}. {e(RF.what_next(f)[0].upper() + RF.what_next(f)[1:])}.</p>' for f in miss.values())
    ck = f'<p style="margin:0 0 6px">Data check failed: {e("; ".join(c["check"] for c in nfail))}.</p>' if nfail else ''
    more = f'<p style="margin:14px 0 0"><a href="https://docs.google.com/spreadsheets/d/{SHEET["sheet_id"]}/edit" style="color:#000">Screening Google Sheet</a>, <a href="{tab_url("Weekly model comparison")}" style="color:#000">Weekly model comparison</a>, <a href="{tab_url("Update log")}" style="color:#000">Update log</a>, and <a href="{tab_url("Search log")}" style="color:#000">Search log</a></p>'
    body = f"""<div style="font-family:{F};font-size:17px;line-height:1.4;color:#000;max-width:46em;margin:0 auto;padding:20px 16px">
<p style="margin:0 0 14px;font-size:19px;font-weight:bold">LIVES-DP weekly update, {date}</p>
<p style="margin:0">{lead}</p>{cmp3}{tbl}{inct}{fl}{ck}{more}
<p style="margin:22px 0 0">LIVES-DP Agent</p></div>"""
    return subject, body


def send(subject, body, date):
    OUT.mkdir(parents=True, exist_ok=True); f = OUT / f'weekly_{date}.html'; f.write_text(body, encoding='utf-8')
    r = subprocess.run([HEY, 'compose', '--to', TO, '--subject', subject, '--message-html', body], capture_output=True, text=True)
    if r.returncode == 0: (DIR / f'email_sent_{date}.txt').write_text(datetime.now().strftime('%F %T') + '\n'); print('sent', subject); return True
    subprocess.run(['osascript', '-e', f'display notification "Weekly email not sent; saved as {f.name}" with title "LIVES-DP Agent"'], capture_output=True)
    print('send failed', r.stderr[:300], file=sys.stderr); return False


def main(a):
    OUT.mkdir(parents=True, exist_ok=True); lk = open(DIR / 'weekly_email.lock', 'w')
    try: fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: return
    now = datetime.now(); seg = segment(); today = now.strftime('%F'); kind = None
    if seg and seg[0] >= (now - timedelta(days=3)).strftime('%F') and not (DIR / f'email_sent_{seg[0]}.txt').exists():
        if any(END.match(l) for l in seg[2]): kind = 'finished'
        elif not running() and LOG.exists() and now - datetime.fromtimestamp(LOG.stat().st_mtime) > timedelta(minutes=30): kind = 'stopped'
        if '--force' in a and not kind: kind = 'finished'
    elif now.weekday() == 1 and now.hour >= 17 and (not seg or seg[0] != today) and not (DIR / f'email_sent_{today}.txt').exists() and today >= '2026-12-08': kind = 'notrun'; seg = (today, '15:00', None)
    if not kind: return
    date, start, lines = seg; D = post = checks = None; pf = DIR / f'post_{date}.json'
    if kind != 'notrun':
        if pf.exists() and '--dry-run' not in a: j = json.loads(pf.read_text()); post, checks = j.get('post'), j.get('checks')
        if checks is None:
            if kind == 'finished' and '--skip-post' not in a and '--dry-run' not in a:
                try: post = post_steps(date)
                except Exception as ex: post = {'started': '', 'ended': datetime.now().strftime('%F %T'), 'steps': [{'name': 'Post-run steps', 'ok': False, 'detail': f'script error: {ex}', 'start': '', 'end': ''}]}
            D = day_data(date)
            try: checks = verify(date, D, post)
            except Exception as ex: checks = [dict(area='Coverage', check='Data checks ran', method='verify()', status='fail', detail=f'script error: {type(ex).__name__}: {str(ex)[:200]}')]
            if '--dry-run' not in a: pf.write_text(json.dumps({'post': post, 'checks': checks}, default=str))
        D = D or day_data(date)
    subject, body = build(kind, date, start, lines, D, post, checks)
    if '--dry-run' in a: (OUT / f'weekly_{date}_dryrun.html').write_text(body, encoding='utf-8'); print(subject); return
    send(subject, body, date)


if __name__ == '__main__': main(sys.argv[1:])
