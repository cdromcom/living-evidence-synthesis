#!/usr/bin/env python3
"""Start and end times for every step of a run, per paper and per batch (JP, 2026-11-28: always timestamp and always report).

  python3 timing.py RUN_ID                       print the report and write runs/<RUN_ID>/timing_report.md
  python3 timing.py mark-start RUN_ID STEP [--paper P]   record a start (for steps done by hand, such as the Drive upload through the connector)
  python3 timing.py mark-end   RUN_ID STEP [--paper P]   record the matching end

Records are lines of runs/<RUN_ID>/timing.jsonl: {step, paper (or null for the whole batch), started, ended, seconds, note}. Steps timed by scripts: src_write, src_judge, src_local (checks and page assembly),
src_paper (all of one paper's SRC work), sheet_build. Steps done through the connector are timed with mark-start and mark-end (sheet_upload, screenshot_upload). The pipeline stages come from the manifest stage_log
(started and ended of each batch stage); a batch stage covers all papers at once, so its per-paper figure is the stage time divided by the number of papers and is labeled 'share'.
In the report, 'publish' is the sum of src_*, sheet_build, sheet_upload and screenshot_upload; 'extract and rate' is the sum of the pipeline stages."""
import argparse, contextlib, json, sys, time
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl

PUBLISH_PREFIXES = ('src_', 'sheet_', 'screenshot_')


def _now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def _file(run):
    return cl.RUNS / run / 'timing.jsonl'


def _append(run, rec):
    f = _file(run); f.parent.mkdir(parents=True, exist_ok=True)
    with f.open('a', encoding='utf-8') as h: h.write(json.dumps(rec, ensure_ascii=False) + '\n')


def record(run, step, started, ended, paper=None, note=''):
    """started and ended are ISO strings; seconds are computed from them."""
    s = (datetime.fromisoformat(ended) - datetime.fromisoformat(started)).total_seconds()
    _append(run, {'step': step, 'paper': paper, 'started': started, 'ended': ended, 'seconds': round(s, 1), 'note': note})


@contextlib.contextmanager
def timed(run, step, paper=None, note=''):
    t0 = _now(); p0 = time.time()
    try: yield
    finally: _append(run, {'step': step, 'paper': paper, 'started': t0, 'ended': _now(), 'seconds': round(time.time() - p0, 1), 'note': note})


def last_seconds(run, step, paper=None):
    f = _file(run)
    for x in reversed(f.read_text(encoding='utf-8').splitlines() if f.exists() else []):
        r = json.loads(x)
        if r['step'] == step and r['paper'] == paper and r['seconds'] is not None: return r['seconds']
    return 0.0


def record_paper(run, paper, step, seconds, note=''):
    """A per-paper line for a step whose time is shared or measured inside a loop; times are ended now, started 'seconds' earlier."""
    e = datetime.now(timezone.utc); _append(run, {'step': step, 'paper': paper, 'started': (e - __import__('datetime').timedelta(seconds=seconds)).isoformat(timespec='seconds'), 'ended': e.isoformat(timespec='seconds'), 'seconds': round(seconds, 1), 'note': note})


def mark(run, step, which, paper=None):
    f = _file(run); recs = [json.loads(x) for x in f.read_text(encoding='utf-8').splitlines()] if f.exists() else []
    if which == 'start': _append(run, {'step': step, 'paper': paper, 'started': _now(), 'ended': None, 'seconds': None, 'note': 'open'}); return
    for r in reversed(recs):
        if r['step'] == step and r['paper'] == paper and r['ended'] is None:
            r['ended'] = _now(); r['seconds'] = round((datetime.fromisoformat(r['ended']) - datetime.fromisoformat(r['started'])).total_seconds(), 1); r['note'] = 'by hand'
            f.write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in recs) + '\n', encoding='utf-8'); return
    raise SystemExit(f'no open start for step {step} paper {paper}')


def _mins(s):
    return '' if s is None else f'{s / 60:.1f}'


def build(run):
    man = json.loads((cl.RUNS / run / 'manifest.json').read_text(encoding='utf-8')); papers = list(man.get('papers', {})); n = max(len(papers), 1)
    recs = [json.loads(x) for x in _file(run).read_text(encoding='utf-8').splitlines()] if _file(run).exists() else []
    stages = []
    for k, v in (man.get('stage_log') or {}).items():
        if v.get('started') and v.get('ended'):
            stages.append((k, (datetime.fromisoformat(v['ended']) - datetime.fromisoformat(v['started'])).total_seconds(), v.get('mode'), (v.get('job') or {}).get('n') or n))
    pipe = sum(s for _, s, _, _ in stages)
    rows = {p: {'publish': 0.0, 'steps': []} for p in papers}; batch_pub = {}
    for r in recs:
        if r['seconds'] is None: continue
        if r['paper'] in rows: rows[r['paper']]['steps'].append((r['step'], r['seconds'], r['started'][:16].replace('T', ' ')))
        else: batch_pub[r['step']] = batch_pub.get(r['step'], 0.0) + r['seconds']
    return man, papers, n, stages, pipe, rows, batch_pub, recs


def report(run):
    man, papers, n, stages, pipe, rows, batch_pub, recs = build(run)
    pipe_share = sum(s / c for _, s, _, c in stages)
    L = [f'# Timing report for {run}', '', f'{len(papers)} paper(s). Minutes unless stated.', '', '## Extract and rate (pipeline stages, whole batch)', '', '| Stage | Mode | Minutes | Papers in the stage | Share per paper |', '| --- | --- | --- | --- | --- |']
    for k, s, m, c in stages: L.append(f'| {k} | {m} | {_mins(s)} | {c} | {_mins(s / c)} |')
    L += [f'| **Total of stage times** |  | **{_mins(pipe)}** |  | **{_mins(pipe_share)}** |', '', 'A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.', '']
    L += ['## Publish (SRC page, review sheet, screenshots)', '', '### Per paper', '', '| Paper | Step | Started (UTC) | Minutes |', '| --- | --- | --- | --- |']
    any_paper = False
    for p, d in rows.items():
        for st, s, t0 in d['steps']: L.append(f'| {p} | {st} | {t0} | {_mins(s)} |'); any_paper = True
    if not any_paper: L.append('| (none recorded) |  |  |  |')
    L += ['', '### Per batch (the whole run)', '', '| Step | Minutes |', '| --- | --- |']
    if batch_pub:
        for st, s in batch_pub.items(): L.append(f'| {st} | {_mins(s)} |')
    else: L.append('| (none recorded) |  |')
    pub = batch_pub.get('src_batch', 0.0) + batch_pub.get('src_regenerate', 0.0) + sum(s for st, s in batch_pub.items() if st.startswith(('sheet_', 'screenshot_')))
    L += ['', f'Publish total (SRC batch, sheet and screenshot steps, whole run): {_mins(pub)} minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.', '']
    txt = '\n'.join(L); (cl.RUNS / run / 'timing_report.md').write_text(txt, encoding='utf-8'); return txt


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('cmd', help='a RUN_ID (print the report), or mark-start / mark-end'); ap.add_argument('run', nargs='?'); ap.add_argument('step', nargs='?'); ap.add_argument('--paper')
    x = ap.parse_args()
    if x.cmd in ('mark-start', 'mark-end'): mark(x.run, x.step, 'start' if x.cmd == 'mark-start' else 'end', x.paper)
    else: print(report(x.cmd))
