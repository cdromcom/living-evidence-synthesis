#!/usr/bin/env python3
"""Redo the number checks of finished runs without extracting again (JP, 2026-12-12): stage 2 (lives_run.stage_spans: spans, numbers, cell checks,
figure_value, table_cell_not_located), stage 9 number check (numbers_on_pages.run_numbers_check, image reader from config numbers_check, Neon by default)
and the recheck stage (GPT-6.2 Sol, batch) for findings that the new stage 2 flags and the old run did not. Stage 1 is not run.

  python3 numbers_redo.py --run-id 2026-12-12_numbers-redo                       every paper of runs/2026-*/ (latest run per paper)
  python3 numbers_redo.py --run-id ID --papers Cheng Adam Woelfle --mode standard --stages spans numbers
  python3 numbers_redo.py --run-id ID --resume                                    go on after a stop (a stage marked done is not run again)
  python3 numbers_redo.py --run-id 2026-12-12_numbers-redo2 --reuse-reads 2026-12-12_numbers-redo --recheck-not-reported-from 2026-12-12_numbers-redo --project
                                                                                  redo 2: stage 2, then the cost projection only; rerun with --resume (same reuse flags kept in the manifest) to submit

Nothing in the old run folders is written. A new run folder runs/<ID>/ gets, per paper, a copy of the old picost.json and crops/, and a manifest whose
paper entries are copies of the old ones (pdf path found again with number_recheck.locate_pdf; old flagged, recheck and disagreements kept as
flagged_before, recheck_before and disagreements_before; source_run names the old run). Flags that stage 2 does not set (quote_differs_from_print from
the stage 3 quote check) are carried over. A paper whose spans are mostly not found (stage 2 stop, over limits.max_span_miss) is kept for the number
check but not rechecked (the pipeline would stop there). Keys: sheets_push.load_env() (never printed). Times and costs: manifest stage_log."""
import argparse, copy, json, shutil, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheets_push, call_logger as cl, decision_models as dm, lives_run as LR, lives_stages as S, numbers_on_pages as NP, pdf_pages as pp, pirdot as PX
from number_recheck import latest_runs, locate_pdf

CARRY = {'quote_differs_from_print'}   # flags set after stage 2 (stage 3 quote check)


def now(): return time.strftime('%Y-%m-%d %H:%M:%S')


def source_runs():
    """latest_runs() without the numbers-redo runs themselves (redo 2 starts from the same extraction runs as redo 1, so 'flagged before' means the same)."""
    out = {}
    for f in sorted(LR.RUNS.glob('2026-*/*/picost.json')):
        run = f.parent.parent; mf = run / 'manifest.json'
        if mf.exists() and str(json.loads(mf.read_text(encoding='utf-8')).get('kind', '')).startswith('numbers redo'): continue
        out[f.parent.name] = run
    return out


def setup(run_id, keys, mode):
    d = LR.RUNS / run_id; d.mkdir(parents=True, exist_ok=True); papers = {}; skipped = {}
    for ck, run in sorted(source_runs().items()):
        if keys and not any(k.lower() in ck.lower() for k in keys): continue
        if run.name == run_id or run.parent != LR.RUNS: continue
        man = json.loads((run / 'manifest.json').read_text(encoding='utf-8')); p = copy.deepcopy(man['papers'][ck]); pdf, note = locate_pdf(p, ck)
        if not pdf: skipped[ck] = {'source_run': run.name, 'why': note}; continue
        (d / ck).mkdir(exist_ok=True); shutil.copy(run / ck / 'picost.json', d / ck / 'picost.json')
        if (run / ck / 'crops').exists() and not (d / ck / 'crops').exists(): shutil.copytree(run / ck / 'crops', d / ck / 'crops')
        ps = json.loads((run / ck / 'picost.json').read_text(encoding='utf-8'))
        p.update(pdf=pdf.replace(str(Path.home()), '~'), pdf_note=note, source_run=run.name, flagged_before=p.get('flagged', []), recheck_before=p.pop('recheck', None), disagreements_before=p.pop('disagreements', []),
                 flags_before={f['id']: f.get('flags', []) for f in ps.get('findings', [])}, stages={k: v for k, v in p.get('stages', {}).items() if k == 'picost'})
        for k in ('failed', 'needs_jp', 'unsure', 'adjudication'): p.pop(k, None)
        papers[ck] = p
    m = {'run_id': run_id, 'created_utc': now(), 'status': 'running', 'kind': 'numbers redo (no extraction)', 'mode': mode, 'cap_usd': LR.CAP, 'spent_usd': 0.0, 'papers': papers, 'skipped_papers': skipped,
         'question': '', 'models': LR.STAGE_MODEL, 'prompts': LR.STAGE_PROMPT, 'stage_log': {}, 'jp_review': 'pending', 'environment': LR.environment()}
    M = LR.Manifest(run_id, m); M.save(); return M


def stage_spans(M):
    st = M.m['stage_log'].setdefault('spans', {})
    if st.get('status') == 'done': return
    st['started'] = now(); full = M.m['papers']; halts = {}
    for ck in list(full):
        M.m['papers'] = {ck: full[ck]}; pp._NORM_CACHE.clear() if hasattr(pp, '_NORM_CACHE') else None
        try: LR.stage_spans(M, M.dir)
        except S.Halt as e: halts[ck] = str(e); full[ck]['spans_stop'] = str(e)
        finally: M.m['papers'] = full
        f_ = M.dir / ck / 'picost.json'; ps = json.loads(f_.read_text(encoding='utf-8')); fl = set(full[ck].get('flagged', [])); before = full[ck].get('flags_before', {})
        for f in ps.get('findings', []):
            keep = CARRY & set(before.get(f['id'], []))
            if keep: f['flags'] = sorted(set(f.get('flags', [])) | keep); fl.add(f['id'])
        full[ck]['flagged'] = sorted(fl); f_.write_text(json.dumps(ps, indent=1, ensure_ascii=False), encoding='utf-8')
    st.update(status='done', ended=now(), stops=halts); M.save()


def stage_numbers(M):
    st = M.m['stage_log'].setdefault('numbers_check', {})
    if st.get('status') == 'done': return
    NP.run_numbers_check(M)


def not_reported_rechecked(run_id):
    """{paper: [finding ids]} of the findings rechecked in an earlier redo (recheck_new) whose metrics were 'Not reported' in that run (36 in redo 1)."""
    d = LR.RUNS / run_id; m = json.loads((d / 'manifest.json').read_text(encoding='utf-8')); out = {}
    for ck, p in m['papers'].items():
        ids = [f['id'] for f in (p.get('recheck_new') or {}).get('findings', [])]
        if not ids or not (d / ck / 'picost.json').exists(): continue
        fs = {f['id']: f for f in json.loads((d / ck / 'picost.json').read_text(encoding='utf-8')).get('findings', [])}
        hit = [i for i in ids if i in fs and PX.metrics_text(fs[i]) == 'Not reported']
        if hit: out[ck] = hit
    return out


def recheck_scope(M):
    """Sets each paper's flagged list to what the recheck stage sends: the findings stage 2 flags now and did not flag in the source run, plus the findings
    named by manifest recheck_also ({paper: [ids]}). Keeps the full list in flagged_all."""
    also = M.m.get('recheck_also') or {}
    for ck, p in M.m['papers'].items():
        if 'flagged_all' not in p: p['flagged_all'] = list(p.get('flagged', []))
        new = sorted(set(p['flagged_all']) - set(p.get('flagged_before', [])))
        p['newly_flagged'] = new; p['recheck_also'] = sorted(set(also.get(ck, [])) - set(new))
        p['flagged'] = [] if p.get('spans_stop') else sorted(set(new) | set(also.get(ck, [])))   # a paper stopped at stage 2 is not rechecked
        p.get('stages', {}).pop('recheck', None)
    M.save()


def project(M):
    """Cost projection before anything is submitted (numbers redo 2): Neon reads that cannot be reused (formula: expected and worst case) and the recheck
    requests (formula, and a projection from the tokens per finding that redo 1's recheck used, when M.m reuse_reads_from names it)."""
    reads = NP.collect_reads(M); reads.pop(None, None); reused = NP.reuse_reads(M, reads); new = {k: v for k, v in reads.items() if k not in reused}
    model = NP.NCFG.get('neon_model', 'gemini-4-neon'); it = int(NP.NCFG.get('image_tokens_estimate', 2500)); mt = int(NP.NCFG.get('neon_max_tokens', 12000)); batch = M.m['mode'] == 'batch'
    tin = sum(it * len(e['images']) + 400 for e in new.values())
    neon = {'reads': len(reads), 'reused': len(reused), 'new': len(new), 'new_ids': sorted(new), 'expected_usd': round(NP.L.cost(model, tin, 3000 * len(new), batch), 3), 'worst_usd': round(NP.L.cost(model, tin, mt * len(new), batch), 3)}
    flagged = {ck: list(p.get('flagged', [])) for ck, p in M.m['papers'].items()}
    recheck_scope(M); reqs = LR.build('recheck', M, M.dir); w, e = LR.stage_cost(reqs, batch)
    nf = sum(len(p['flagged']) for p in M.m['papers'].values()); rc = {'requests': len(reqs), 'findings': nf, 'formula_expected_usd': round(e, 3), 'formula_worst_usd': round(w, 3)}
    src = M.m.get('reuse_reads_from')
    if src:
        m1 = json.loads((LR.RUNS / src / 'manifest.json').read_text(encoding='utf-8')); n1 = sum(len((p.get('recheck_new') or {}).get('findings', [])) for p in m1['papers'].values())
        a1 = m1['stage_log'].get('recheck', {}).get('actual_usd') or 0
        if n1: rc['usage_projection_usd'] = round(a1 / n1 * nf * 1.15, 3); rc['basis'] = f'{src}: ${a1} for {n1} findings, times {nf} findings, plus 15% for the statement and numbers now sent'
    for ck, p in M.m['papers'].items(): p['flagged'] = flagged[ck]; p.pop('flagged_all', None); p.pop('newly_flagged', None); p.pop('recheck_also', None)
    M.save()
    return {'neon': neon, 'recheck': rc}


def stage_recheck(M, mode):
    st = M.m['stage_log'].get('recheck', {})
    if st.get('status') == 'done': return
    P = M.m['papers']; recheck_scope(M)
    try: LR.run_stage('recheck', M, mode)
    finally:
        for ck, p in P.items():
            p['recheck_new'] = p.pop('recheck', None); p['disagreements_new'] = p.pop('disagreements', [])
            p['flagged'] = p['flagged_all']
        M.save()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--run-id', required=True); ap.add_argument('--papers', nargs='*'); ap.add_argument('--mode', choices=['batch', 'standard'], default='batch')
    ap.add_argument('--stages', nargs='*', default=['spans', 'numbers', 'recheck'], choices=['spans', 'numbers', 'recheck']); ap.add_argument('--resume', action='store_true')
    ap.add_argument('--reuse-reads', metavar='RUN', help="an earlier redo whose Neon reads (and Liquid statement-check answers) are reused, at no cost, wherever this run's crop images are byte for byte the same")
    ap.add_argument('--recheck-not-reported-from', metavar='RUN', help="also recheck the findings that RUN rechecked while their metrics were 'Not reported' (36 in redo 1)")
    ap.add_argument('--project', action='store_true', help='after stage 2 (spans), print the cost projection of the Neon reads and the recheck and stop; nothing is submitted')
    a = ap.parse_args(); sheets_push.load_env(); cl.load_env(); dm.load_env()
    if a.resume: M = LR.Manifest(a.run_id); M.m['status'] = 'running'
    else:
        if (LR.RUNS / a.run_id / 'manifest.json').exists(): sys.exit(f'{a.run_id} exists: use --resume or another --run-id')
        M = setup(a.run_id, a.papers, a.mode)
    if a.reuse_reads: M.m['reuse_reads_from'] = a.reuse_reads
    if a.recheck_not_reported_from: M.m['recheck_also'] = not_reported_rechecked(a.recheck_not_reported_from); M.m['recheck_also_from'] = a.recheck_not_reported_from
    M.save()
    if a.project:
        stage_spans(M); pr = project(M); M.m['projection'] = pr; M.m['status'] = 'projected'; M.save(); print(json.dumps(pr, indent=1)); return
    print(f"{a.run_id}: {len(M.m['papers'])} papers, skipped {list(M.m.get('skipped_papers', {}))}", flush=True)
    try:
        if 'spans' in a.stages: stage_spans(M); print('spans', M.m['stage_log']['spans'], flush=True)
        if 'numbers' in a.stages: stage_numbers(M); print('numbers', {k: v for k, v in M.m['stage_log']['numbers_check'].items() if k != 'neon_job'}, flush=True)
        if 'recheck' in a.stages: stage_recheck(M, M.m['mode']); print('recheck', {k: v for k, v in M.m['stage_log'].get('recheck', {}).items() if k != 'job'}, flush=True)
        M.m['status'] = 'done'; M.save()
    except S.Halt as e:
        M.m['status'] = 'stopped'; M.m['stop_reason'] = str(e); M.save(); print('STOPPED:', e); sys.exit(1)
    print('spent', M.m['spent_usd'])


if __name__ == '__main__': main()
