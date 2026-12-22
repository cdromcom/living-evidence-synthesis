#!/usr/bin/env python3
"""Reminds JP of scheduled jobs that were missed because the Mac was off (JP, 2026-12-05). launchd does not run a calendar job later when the Mac was powered off at its time.
Run at login and every hour by the launchd job edu.lives.missed-jobs-check. For each job in config/scheduled_jobs.json the latest scheduled time is compared with the job's completion file; a job that has not completed since that time, is not running, and was due at least 15 minutes ago gets a macOS notification now, and again at every hourly check until it has completed or JP skips it.
  python3 missed_jobs.py check [--dry-run] [--now 'YYYY-MM-DD HH:MM']   notify (or only print) the jobs that are overdue
  python3 missed_jobs.py skip JOB_ID                                      JP decides not to run the missed occurrence: the reminders stop until the next scheduled time
  python3 missed_jobs.py status                                           print every job: last scheduled time, last completion, overdue or not
  python3 missed_jobs.py on-week JOB_ID                                   exit 0 when today is a scheduled day of the job (every_weeks), else 1: read by the job's own script"""
import json, subprocess, sys
from datetime import datetime, timedelta
from pathlib import Path
CFG = Path(__file__).resolve().parents[1] / 'config/scheduled_jobs.json'
SKIP = Path.home() / '.cache/lives-bench/missed_jobs'; SKIP.mkdir(parents=True, exist_ok=True)
FMT = '%Y-%m-%d %H:%M:%S'


def last_due(j, now):
    d = now.replace(hour=j['hour'], minute=j['minute'], second=0, microsecond=0)
    d -= timedelta(days=(d.weekday() + 1 - j['weekday']) % 7)
    if d > now: d -= timedelta(days=7)
    start = datetime.strptime(j['start'], '%Y-%m-%d').date(); every = j.get('every_weeks', 1)   # every_weeks 2: only the weeks 0, 2, 4 ... after start (JP, 2026-12-17)
    while every > 1 and d.date() >= start and ((d.date() - start).days // 7) % every: d -= timedelta(days=7)
    return d if d.date() >= datetime.strptime(j['start'], '%Y-%m-%d').date() else None


def read_time(p):
    p = Path(str(p)).expanduser()
    try: return datetime.strptime(p.read_text().strip()[:19], FMT)
    except Exception: return None


def state(j, now):
    due = last_due(j, now)
    if not due: return dict(due=None, done=None, overdue=False, why='not started yet')
    done = read_time(j['done_file']); skipped = read_time(SKIP / f"skip_{j['id']}.txt")
    ok = any(t and t >= due for t in (done, skipped))
    running = subprocess.run(['pgrep', '-f', j.get('running_pattern', '@@none@@')], capture_output=True).returncode == 0
    overdue = (not ok) and (not running) and now >= due + timedelta(minutes=15)
    return dict(due=due, done=done, overdue=overdue, why='running' if running and not ok else 'completed or skipped' if ok else 'waiting 15 minutes' if not overdue else 'overdue')


def main(a):
    cmd = a[0] if a else 'status'; jobs = json.loads(CFG.read_text())['jobs']
    now = datetime.strptime(a[a.index('--now') + 1], '%Y-%m-%d %H:%M') if '--now' in a else datetime.now()
    if cmd == 'on-week':
        j = next(x for x in jobs if x['id'] == a[1]); d = last_due(j, now.replace(hour=23, minute=59)); sys.exit(0 if d and (now.date() - d.date()).days < 7 else 1)   # the scheduled Friday, or a late launchd catch-up within the same week
    if cmd == 'skip':
        (SKIP / f'skip_{a[1]}.txt').write_text(now.strftime(FMT)); print('skipped until the next scheduled time:', a[1]); return
    for j in jobs:
        s = state(j, now); line = f"{j['id']}: due {s['due']}, last completion {s['done']}, {s['why']}"
        if cmd == 'status' or '--dry-run' in a: print(line)
        if cmd == 'check' and s['overdue']:
            msg = f"Missed: {j['label']} was due {s['due']:%a %d %b %H:%M} and has not completed. Run: {j.get('how_to_run', '')}  (or: missed_jobs.py skip {j['id']})"
            if '--dry-run' in a: print('  would notify:', msg)
            else: subprocess.run(['osascript', '-e', f'display notification "{msg}" with title "LIVES missed job" sound name "Glass"'])


if __name__ == '__main__': main(sys.argv[1:])
