#!/usr/bin/env python3
"""Resume a run for only some of its papers, without paying again for the papers that finished (JP, 2026-11-28).
  python3 resume_subset.py prepare RUN_ID PAPER [PAPER ...]   backs up the run folder, moves the other papers (and the run-level stage files) into manifest['stash'] and a stash folder, clears 'failed' on the named papers and resets the stage log
  python3 lives_run.py --resume RUN_ID                        then runs the stages for the named papers only
  python3 resume_subset.py merge RUN_ID                       puts the stashed papers, stage log, events and run-level files back next to the new ones
Reason: lives_run.py skips a stage that is marked done, so a plain resume never reaches a paper that failed an early stage."""
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import call_logger as cl
RUN_FILES = ['stage_*.json', 'verification.json', 'numbers_check.json']

def paths(run):
    rd = cl.RUNS / run; return rd, rd / '_stash', cl.RUNS / '_backup' / f'{run}_before_subset_resume'

def prepare(run, keep):
    rd, st, bk = paths(run)
    if bk.exists(): sys.exit(f'backup exists: {bk}')
    shutil.copytree(rd, bk); m = json.loads((rd / 'manifest.json').read_text()); st.mkdir(exist_ok=True)
    stash = {k: m['papers'].pop(k) for k in list(m['papers']) if k not in keep}
    m['stash'] = {'papers': stash, 'stage_log': m['stage_log'], 'events': m['events'], 'spent_usd': m['spent_usd'], 'status': m['status']}
    for k in keep: m['papers'][k].pop('failed', None); m['papers'][k].pop('needs_jp', None)
    m['stage_log'] = {}; m['events'] = []; m['status'] = 'running'
    for pat in RUN_FILES:
        for f in rd.glob(pat): shutil.move(str(f), str(st / f.name))
    (rd / 'manifest.json').write_text(json.dumps(m, indent=1, ensure_ascii=False)); print('prepared; kept', keep, '; stashed', list(stash), '; backup', bk)

def merge(run):
    rd, st, bk = paths(run); m = json.loads((rd / 'manifest.json').read_text()); s = m.pop('stash')
    m['papers'] = {**s['papers'], **m['papers']}
    m['stage_log_subset_resume'] = m['stage_log']; m['stage_log'] = {**s['stage_log'], **{k: v for k, v in m['stage_log'].items()}}
    m['events'] = s['events'] + [{'t': e['t'], 'msg': '[resume of Bougie and Tyser only] ' + e['msg']} if isinstance(e, dict) else e for e in m['events']]
    (rd / 'manifest.json').write_text(json.dumps(m, indent=1, ensure_ascii=False)); print('manifest merged; spent', m['spent_usd'])
    for f in sorted(st.glob('*.json')):
        new = rd / f.name; old = json.loads(f.read_text())
        if not new.exists(): shutil.copy(f, new); print('restored', f.name); continue
        cur = json.loads(new.read_text())
        if isinstance(old, dict) and isinstance(cur, dict): json.dump({**old, **cur}, open(new, 'w'), indent=1, ensure_ascii=False); print('merged dict', f.name, len(old), '+', len(cur))
        elif isinstance(old, list) and isinstance(cur, list): json.dump(old + cur, open(new, 'w'), indent=1, ensure_ascii=False); print('merged list', f.name, len(old), '+', len(cur))
        else: print('NOT merged (unknown shape)', f.name)

if __name__ == '__main__':
    cmd, run, *rest = sys.argv[1:]; prepare(run, rest) if cmd == 'prepare' else merge(run)
