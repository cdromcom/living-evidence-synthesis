#!/usr/bin/env python3
"""Replay a LIVES-DP run from its recorded model answers, without calling any model, and compare the rebuilt outputs with the original (JP, 2026-12-18).

  python3 replay_run.py RUN_ID [--stages picost,recheck,adjudicate]

What it does:
  1. Makes a new run folder runs/<RUN_ID>__replay-<time> with the original's papers (PDF paths, page maps) and an empty stage log.
  2. Answers every model request from the recorded answers: the run's tape.jsonl (runs from 2026-12-18 on record every answer, keyed by the SHA-256 of
     the request content) or, for older runs, answers rebuilt from calls.jsonl and responses/ (matched by paper and stage; only stages with one request
     per paper, which are picost, recheck and adjudicate).
  3. Runs the same code as lives_run.py for those stages (and the free, local spans stage), so the parsing and checks are reproduced, not copied.
  4. Writes replay_report.json and prints, per paper and stage, whether the rebuilt output equals the original.

Limits: older runs did not record quote_check answers by request, so their recheck input (the list of flagged findings) is taken from the original
manifest; the report says so. The PDFs must still be at the paths in the manifest. Nothing is sent to any provider; LIVES_REPLAY_FROM makes
llm_batch and decision_models refuse to call out."""
import argparse, json, os, re, shutil, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl
RUNS = cl.RUNS
ONE_PER_PAPER = ('picost', 'recheck', 'adjudicate')


def tape_from_calls(src, out, stages):
    """Older runs: one tape line per (paper, stage) from calls.jsonl and the saved responses. Returns the number of lines."""
    n = 0; seen = {}
    for line in open(src / 'calls.jsonl', encoding='utf-8'):
        c = json.loads(line)
        if c.get('step') in stages and c.get('response_file'): seen[(c['citekey'], c['step'])] = c   # the last answer for a paper and stage wins
    with open(out, 'w', encoding='utf-8') as f:
        for (ck, st), c in seen.items():
            notes = c.get('notes') or ''; fin = re.search(r'finish=([^;]*)', notes); err = re.search(r'err=(.*)$', notes)
            text = (src / c['response_file']).read_text(encoding='utf-8')
            res = {'id': f'{ck}__{st}', 'ok': True, 'text': text, 'tin': c.get('tokens_in') or 0, 'tout': c.get('tokens_out') or 0,
                   'finish': fin.group(1).strip() if fin else '', 'err': err.group(1).strip() if err else ''}
            f.write(json.dumps({'key': None, 'id': f'{ck}__{st}', 'model': c.get('model_id'), 'res': res}, ensure_ascii=False) + '\n'); n += 1
    return n


def same_up_to_later(orig, rep):
    """Deep comparison of the original picost.json with the replay's. Skipped and listed: fields only in the original (later stages such as quote_check,
    checks and verify extend picost.json in place: vision, cell_check, image_check) and fields only in the replay (checks that code newer than the run
    adds, such as statement_check). For 'flags', only flags that both versions of the code can set are compared. Every other value must be equal.
    Returns (same, set of skipped field names)."""
    skipped = set(); diffs = []
    def walk(a, b, path):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in set(a) | set(b):
                if k not in b or b.get(k) is None and a.get(k) is not None: skipped.add(f'{path}{k} (only in the original: added by a later stage)'); continue
                if k not in a or a.get(k) is None: skipped.add(f'{path}{k} (only in the replay: added by newer code)'); continue
                if k == 'flags' and isinstance(a[k], list):
                    if set(a[k]) != set(b[k]): skipped.add(f'{path}flags (differ: {sorted(set(a[k]) ^ set(b[k]))[:3]})')
                    continue
                walk(a[k], b[k], f'{path}{k}.')
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b): diffs.append(f'{path} length {len(a)} vs {len(b)}'); return
            for x, y in zip(a, b): walk(x, y, path)
        elif a != b: diffs.append(f'{path}: {str(a)[:60]} vs {str(b)[:60]}')
    if rep is None: return False, {'no replay output'}
    walk(orig, rep, ''); skipped |= {'DIFFERENT ' + d for d in diffs[:5]}
    return not diffs, {x for x in skipped if not x.startswith('DIFFERENT')} | {x for x in skipped if x.startswith('DIFFERENT')}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('run_id'); ap.add_argument('--stages', default=','.join(ONE_PER_PAPER)); a = ap.parse_args()
    src = RUNS / a.run_id; stages = [s for s in a.stages.split(',') if s]
    if (src / 'code_snapshot.zip').exists() and not os.environ.get('LIVES_REPLAY_SNAPSHOT'):   # runs from 2026-12-18 on: replay with the code, config and prompts of that day
        import tempfile, zipfile, subprocess
        tmp = Path(tempfile.mkdtemp(prefix='lives-replay-')); zipfile.ZipFile(src / 'code_snapshot.zip').extractall(tmp); (tmp / 'pipeline' / 'runs').symlink_to(RUNS)
        print(f'Replaying with the code saved in {a.run_id}/code_snapshot.zip (unpacked in {tmp})')
        env = {**os.environ, 'LIVES_VAULT': str(tmp), 'LIVES_REPLAY_SNAPSHOT': '1'}
        sys.exit(subprocess.call([sys.executable, str(tmp / 'pipeline' / 'scripts' / 'replay_run.py'), *sys.argv[1:]], env=env))
    if not (src / 'manifest.json').exists(): sys.exit(f'No run {a.run_id} in {RUNS}')
    dst_id = f"{a.run_id}__replay-{datetime.now().strftime('%Y%m%d-%H%M%S')}"; dst = RUNS / dst_id; dst.mkdir()
    tape_era = (src / 'tape.jsonl').exists() and (src / 'code_snapshot.zip').exists()   # a run started before 2026-12-18 and resumed later has only a partial tape
    if tape_era: tape = src / 'tape.jsonl'; how = 'tape.jsonl (answers matched by request content only)'; os.environ['LIVES_REPLAY_KEY_ONLY'] = '1'
    else:
        tape = dst / 'tape_from_calls.jsonl'; k = tape_from_calls(src, tape, stages); how = f'rebuilt from calls.jsonl and responses/ ({k} answers, matched by paper and stage)'
    os.environ['LIVES_REPLAY_FROM'] = str(tape); os.environ.pop('LIVES_TAPE', None)
    import lives_run as R   # imported after the environment is set
    orig = json.loads((src / 'manifest.json').read_text())
    keep = ('sha256', 'supplements', 'main_pages', 'supplement_sha256', 'pdf', 'preflight', 'source_pdf')
    papers = {ck: {**{k: p[k] for k in keep if k in p}, 'stages': {}} for ck, p in orig['papers'].items()}
    missing = [ck for ck, p in papers.items() if not Path(R.ex(p['pdf'])).exists()]
    if missing: sys.exit('Refused: these PDFs are not at the paths in the manifest: ' + ', '.join(missing))
    m = {k: orig[k] for k in ('question', 'flag_medium', 'extract_effort', 'mode', 'max_span_miss', 'overrun_factor') if k in orig}
    m.update(run_id=dst_id, replay_of=a.run_id, replay_source=how, created_utc=R.now(), status='replay', cap_usd=1e9, spent_usd=0.0, papers=papers, stage_log={}, models=R.STAGE_MODEL, prompts=R.STAGE_PROMPT, environment=R.environment())
    M = R.Manifest(dst_id, m); M.save(); notes = []
    for st in stages:
        if st == 'recheck':
            if 'spans' not in M.m['stage_log']: R.stage_spans(M, M.dir); M.m['stage_log']['spans'] = {'status': 'done'}
            if tape_era: R.S.stage_quote_check(M, M.m.get('mode', 'batch'))   # its answers are on the tape too
            else:   # older runs: quote_check is not replayable, so the original flagged lists are used
                for ck, p in M.m['papers'].items():
                    spans_only = set(p.get('flagged', [])); p['flagged'] = orig['papers'][ck].get('flagged', [])
                    if not spans_only <= set(p['flagged']): notes.append(f'{ck}: spans stage flagged {sorted(spans_only - set(p["flagged"]))} that the original did not')
                notes.append('recheck input: flagged lists taken from the original manifest (quote_check answers were not recorded by request before 2026-12-18)')
            M.save()
        R.run_stage(st, M, M.m.get('mode', 'batch'))
    rows = []
    for ck, p in M.m['papers'].items():
        o = orig['papers'][ck]
        if 'picost' in stages and (src / ck / 'picost.json').exists():
            a_, b_ = json.loads((src / ck / 'picost.json').read_text()), json.loads((dst / ck / 'picost.json').read_text()) if (dst / ck / 'picost.json').exists() else None
            same, later = same_up_to_later(a_, b_)
            rows.append({'paper': ck, 'output': 'picost.json (extracted findings)', 'same': same, 'original_findings': len(a_.get('findings', [])), 'replay_findings': len((b_ or {}).get('findings', [])), 'fields_added_by_later_stages_not_compared': sorted(later)})
        for key, label in (('disagreements', 'recheck disagreements'), ('adjudication', 'adjudication verdicts')):
            if key in o or key in p: rows.append({'paper': ck, 'output': label, 'same': o.get(key) == p.get(key)})
    import llm_batch as L_
    rep = {'run': a.run_id, 'replay': dst_id, 'answers_from': how, 'stages': stages, 'models_called': 0, 'answers_matched': dict(L_.REPLAY_MATCH), 'notes': notes, 'rows': rows,
           'identical': sum(r['same'] for r in rows), 'compared': len(rows)}
    (dst / 'replay_report.json').write_text(json.dumps(rep, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f"\nReplay of {a.run_id}: {rep['identical']} of {rep['compared']} outputs identical to the original. Answers from {how}. No model was called.")
    for r in rows: print(f"  {'same     ' if r['same'] else 'DIFFERENT'} {r['paper'][:40]:40s} {r['output']}" + (f"  (not compared, added by later stages: {', '.join(r['fields_added_by_later_stages_not_compared'])})" if r.get('fields_added_by_later_stages_not_compared') else ''))
    print(f"  answers matched by request content: {rep['answers_matched']['by_content']}, by request id only (request text may differ): {rep['answers_matched']['by_id']}, missing: {rep['answers_matched']['missing']}")
    for n_ in notes: print('  note:', n_)
    print(f'Report: {dst / "replay_report.json"}')


if __name__ == '__main__':
    main()
