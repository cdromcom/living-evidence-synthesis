#!/usr/bin/env python3
"""Notes the sources that failed in the Tuesday update and re-runs them on Wednesday and Thursday at 15:00 (JP, 2026-12-22).
  python3 rerun_failed.py note            the last step of daily_candidates_run.sh: writes failed_runs.json, prints one line per failure, shows a notification
  python3 rerun_failed.py run [--once]    launchd job edu.lives.rerun-failed, Wednesday and Thursday 15:00: re-runs only what is still missing, screens the new records, sends the rows to the sheet. --once: run on any day
  python3 rerun_failed.py status          what is still missing and what would be done; changes nothing
A source counts as failed when it has no successful search since the day of the latest Tuesday run (read from state.json, so a source that recovered in between is not run again).
A source that failed because usage credits ran out is not re-run; it waits for the next Tuesday run. What still fails on Thursday also waits for Tuesday, whose search window goes back 28 days before the last successful search.
Log: ~/.cache/lives-bench/screening/daily/rerun.log"""
import fcntl, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC, weekly_email as WE

DATABASES = ('pubmed', 'epmc', 'acl', 'openalex'); AI = ('elicit', 'undermind')
CREDITS = re.compile(r'\bcredits?\b|quota|usage limit|hit your .{0,20}limit|payment required|HTTP Error 402', re.I)
CLAUDE_LIMIT = re.compile(r'(usage|weekly|session|5-hour) limit|hit your .{0,20}limit|credit balance is too low', re.I)   # the Claude session itself could not run
NOTE = lambda: DC.DIR / 'failed_runs.json'


def session_reason(code, text):
    """Why Elicit or Undermind failed, from the last message of the Claude session: its line 'FAILED elicit: <error>', else a sentence that names the source and a problem."""
    m = re.findall(rf'^\W*FAILED {code}\W*:\s*(.+)', text, re.I | re.M)
    if m: return m[-1].strip()[:200]
    if CLAUDE_LIMIT.search(text) and not re.search(r'elicit|undermind', text, re.I): return 'Claude usage limit: ' + CLAUDE_LIMIT.search(text).group(0)
    parts = [y for x in re.split(r'[;\n]|\.\s', text) for y in (re.split(r',|\band\b', x) if re.search('elicit', x, re.I) and re.search('undermind', x, re.I) else [x])]   # a sentence about both sources is split, so the credits of one are not read as the other's
    s = [x.strip() for x in parts if re.search(code, x, re.I) and (CREDITS.search(x) or re.search(r'fail|error|not available|not connected', x, re.I))]
    s.sort(key=lambda x: not CREDITS.search(x)); return s[0][:200] if s else ''


def quarterly(lines): return any('quarterly full re-run' in l for l in lines or ())


def failures(date, lines=(), saved=None):
    """[{code, name, reason, credits, searches}] of everything without a successful search since date. saved: reasons noted by an earlier attempt of this week."""
    st = DC.load_state(); log = [r for r in (st.get('boolean') or {}).get('log', []) if r[0] >= date]; out = []; saved = saved or {}
    text = '\n'.join(lines or ()); text = text[text.rfind(' attempt '):] if ' attempt ' in text else ''   # the output of the last Claude session
    dl = DC.DIR / 'log.txt'; fetch = dl.read_text(errors='replace').splitlines() if dl.exists() else []
    plan = DC.plan(); done = {(r['source'], r['query']) for r in st['runs'] if r['stamp'][:8] >= date.replace('-', '')}
    want = {'elicit': [(s['id'], [s['id']]) for s in plan['elicit']], 'undermind': [(s['id'], [f"{s['id']}-p{p}" for p in plan['undermind']['pages']]) for s in plan['undermind']['searches']] + [(f'deep:{n}', [f'deep:{n}']) for n in plan['undermind']['follow_deep_searches']]}
    done = {d for d in done if not d[1].startswith('deep:')} | {('undermind', f'deep:{n}') for n, d in st.get('deep_checked', {}).items() if d >= date}   # monitored searches: marked by daily_candidates.py deep-done, because one without new papers leaves no rows file
    for _, name, code in WE.CATALOG:
        if code == 'citations' or (code == 'ssrn' and quarterly(lines)): continue   # citation chasing runs on Fridays; the quarterly full re-run leaves SSRN out on purpose
        searches = []
        if code in AI:
            searches = [i for i, qs in want[code] if not all((code, q) in done for q in qs)]
            if not searches: continue
            reason = saved.get(code) or session_reason(code, text)
        elif code == 'metaror':
            if any(r[0] >= date for r in (st.get('metaror') or {}).get('log', [])): continue
            reason = saved.get(code, '')
        else:
            mine = [str(r[12]) for r in log if r[1] == name]
            if any(not n.startswith('failed') for n in mine): continue
            old = [l.split('failed: ', 1)[1] for l in fetch if l[:10] >= date and f' {code} boolean v4: failed: ' in l]   # preprint routes before 2026-12-22 wrote their failure only here
            reason = re.sub(r'^failed[^:]*: ', '', mine[-1]) if mine else old[-1] if old else ''
        out.append({'code': code, 'name': name, 'reason': reason or 'no reason recorded', 'credits': bool(CREDITS.search(reason)), 'searches': searches})
    return out


def what_next(f): return 'out of usage credits, skipped until the next Tuesday run' if f['credits'] else 're-run on Wednesday and Thursday at 15:00'
def line(f): return f"FAILED {f['name']}" + (f" ({', '.join(f['searches'])})" if f['searches'] else '') + f": {f['reason']}. Next: {what_next(f)}"
def notify(msg): subprocess.run(['osascript', '-e', 'on run a\ndisplay notification (item 1 of a) with title "LIVES failed sources" sound name "Glass"\nend run', msg], capture_output=True)
def load_note(date):
    j = json.loads(NOTE().read_text()) if NOTE().exists() else {}
    return j if j.get('date') == date else {'date': date, 'failed': [], 'attempts': []}
def save_note(j): NOTE().write_text(json.dumps(j, indent=1, ensure_ascii=False), encoding='utf-8')


def leftovers():
    """What Tuesday left undone after the searches; a re-run always finishes it."""
    n = sum(len(p.read_text(encoding='utf-8').splitlines()) for p in (DC.DIR / 'pending.jsonl', DC.DIR / 'pending.inflight.jsonl') if p.exists()); w = sum(v or 0 for v in WE.waiting().values())
    return ([f'{n} records not screened yet'] if n else []) + ([f'{w} rows files not in the sheet yet'] if w else [])


def note():
    seg = WE.segment(); F = failures(seg[0], seg[2]); j = load_note(seg[0]); left = leftovers(); j.update(noted=f'{datetime.now():%F %T}', failed=F, left=left); save_note(j)
    print('\n'.join([line(f) for f in F] + [f'FAILED {x}. Next: finished on Wednesday at 15:00' for x in left]) or 'no failed sources', flush=True)
    if F or left: notify('; '.join([f"{f['name']}: {what_next(f)}" for f in F] + left))


def rerun_cmds(F, full):
    """[(codes, command, seconds)] of the re-runs that need no Claude session."""
    codes = [f['code'] for f in F]; x = ['--full'] if full else []; S = lambda n: [WE.PY, str(WE.SCRIPTS / n), 'run']; out = []
    db = [c for c in codes if c in DATABASES]; pre = [c for c in codes if c not in DATABASES + AI + ('metaror',)]
    if db: out.append((db, S('boolean_search.py') + ['--sources', ','.join(db)] + x, 21600 if full else 5400))
    if pre: out.append((pre, S('preprint_weekly.py') + ['--only', ','.join(pre)] + x, 43200 if full else 7200))
    if 'metaror' in codes: out.append((['metaror'], S('metaror_weekly.py'), 7200))
    return out


def session(F, date):
    """Elicit and Undermind: the same headless Claude session as on Tuesday, limited to the searches that are missing."""
    cmd = WE.session_cmd(f'Weekly update {date} (re-run of failed searches)', 'claude-sonnet-5-6')
    cmd[2] += ('\nRE-RUN MODE: do steps 2 to 6 only, then stop. Run ONLY these searches and no others (a name that starts with deep: is a monitored search of step 5; skip step 5 when none is listed): ' + '; '.join(f"{f['code']}: {', '.join(f['searches'])}" for f in F)
               + '. After each monitored search has answered and its papers (if any) are ingested, run the script command deep-done "<name>", also when it returned no papers; do not run it for a search that failed. Do NOT run package, do NOT write to the Google Sheet and do NOT run confirm-all: a script does that after you. For every source with a failed search (Elicit or Undermind), add one line to your last message in exactly this form: FAILED elicit: <the error text> or FAILED undermind: <the error text>. Keep words such as credits or quota; rerun_failed.py reads the line.')
    # without ANTHROPIC_API_KEY (loaded from .env by an import) the session uses the same Claude sign-in as on Tuesday
    try: r = subprocess.run(cmd, capture_output=True, text=True, timeout=2400, cwd='/tmp', env={k: v for k, v in os.environ.items() if k != 'ANTHROPIC_API_KEY'}); return r.stdout + r.stderr
    except subprocess.TimeoutExpired: return '\n'.join(f"FAILED {f['code']}: the Claude session timed out after 40 minutes" for f in F)


def run(once=False):
    now = datetime.now(); say = lambda *a: print(f'{datetime.now():%F %T}', *a, flush=True)
    if now.weekday() not in (2, 3) and not once: say('skipped: re-runs are on Wednesday and Thursday'); return
    seg = WE.segment(); tuesday = f'{now - timedelta(days=(now.weekday() - 1) % 7):%F}'
    if not seg or seg[0] < tuesday: say(f'nothing to re-run: no weekly run since {tuesday} (missed_jobs.py reminds about a missed run)'); return
    lk = open(DC.DIR / 'weekly_email.lock', 'w')   # shared with weekly_email.py: its post-run steps and a re-run never work on the state at the same time
    for k in range(20):
        try: fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB); break
        except OSError: time.sleep(30)
    else: say('stopped: weekly_email.py or another re-run is still working'); return
    if WE.running() or subprocess.run(['pgrep', '-f', 'citation_chase_run.sh'], capture_output=True).returncode == 0: say('stopped: a weekly run or citation chasing is still working'); return
    date = seg[0]; j = load_note(date); saved = {f['code']: f['reason'] for f in j['failed'] if f['code'] in AI and f['reason'] != 'no reason recorded'}
    F = failures(date, seg[2], saved); todo = [f for f in F if not f['credits']]
    for f in F: say(line(f))
    waiting = leftovers()
    if not todo and not waiting: say('nothing to re-run'); return
    say('re-running:', ', '.join(f['name'] for f in todo) or 'only screening and the sheet (records were still waiting)')
    subprocess.run(['open', '-na', 'Brave Browser', '--args', '--new-window', WE.tab_url('')], capture_output=True)   # JP: the sheet opens when a screening run starts and when it ends
    for codes, cmd, secs in rerun_cmds(todo, quarterly(seg[2])):
        rc, o, s = WE.run_cmd(cmd, secs); say(f"{', '.join(codes)}: exit {rc} after {s:.0f} s\n{o[-3000:]}")
    ai = [f for f in todo if f['code'] in AI]
    if ai:
        o = session(ai, date); say('Claude session:\n' + o[-3000:])
        for f in ai: saved[f['code']] = session_reason(f['code'], o)
    ok = True
    for name, cmd, secs in (('screening', ['daily_candidates.py', 'screen-pending', '--max', '2000'], 7200), ('sheet', ['sheets_push.py'], 1800)):
        rc, o, s = WE.run_cmd([WE.PY, str(WE.SCRIPTS / cmd[0])] + cmd[1:], secs); ok &= rc == 0; say(f'{name}: exit {rc} after {s:.0f} s\n{o[-3000:]}')
    url = re.findall(r'^OPEN: (\S+)', o, re.M); subprocess.run(['open', '-na', 'Brave Browser', '--args', '--new-window', url[-1] if url else WE.tab_url('')], capture_output=True)
    still = failures(date, seg[2], saved); names = {f['code'] for f in still}; good = [f['name'] for f in todo if f['code'] not in names]
    j['failed'] = still; j['attempts'].append({'at': f'{now:%F %T}', 'tried': [f['name'] for f in todo], 'recovered': good, 'screened_and_sent': ok}); save_note(j)
    msg = f"Recovered: {', '.join(good) or 'none'}. Still failed: {', '.join(f['name'] for f in still) or 'none'}." + ('' if ok else ' Screening or the sheet failed; see rerun.log.')
    say(msg); notify(msg)


def main(a):
    if a and a[0] == 'note': note()
    elif a and a[0] == 'run': run('--once' in a)
    elif a and a[0] == 'status':
        seg = WE.segment(); j = load_note(seg[0]); saved = {f['code']: f['reason'] for f in j['failed'] if f['code'] in AI and f['reason'] != 'no reason recorded'}
        F = failures(seg[0], seg[2], saved); print(f'Weekly run of {seg[0]}'); print('\n'.join(map(line, F)) or 'no failed sources')
        for c, cmd, _ in rerun_cmds([f for f in F if not f['credits']], quarterly(seg[2])): print('would run:', ' '.join(cmd))
    else: print(__doc__)


if __name__ == '__main__': main(sys.argv[1:])
