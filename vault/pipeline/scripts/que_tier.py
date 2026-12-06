#!/usr/bin/env python3
"""Question tiers: a model proposes them, a person decides which questions are primary (shown) and which are left out (JP, 2026-11-30).

  python3 que_tier.py propose RUN_ID [--cap-usd 0.5]   Sonnet 5.5, one batch for every paper of the run (prompt que-tier-v2: the reason is written before the tier); stores the proposals in config/que_tiers.json with confirmed_by null.
                                                        lives_run.py calls this after the drafting stage and then stops at the review stop question_tiers.
  python3 que_tier.py review RUN_ID [--by NAME]         the person goes through every question in the terminal: Enter keeps the proposed tier, p / s / t sets primary / secondary / tertiary, w shows the wording in the paper,
                                                        q saves and stops. After each paper the person confirms the tiers (or not); a confirmed paper is written with confirmed_by.
  python3 que_tier.py confirm CITEKEY NAME             confirm by hand after editing the tiers in the file
  python3 que_tier.py status RUN_ID                     list each paper's tiers and whether they are confirmed

Only primary questions, and the evidence, claims and caveats that connect to them, are written to the vault and shown on LIVES (que_scope.py). Everything stays in the run's drafts.json and in the review workbook (Drafts tab, columns 'Question tier' and 'On LIVES').
que_scope.tiers() ignores an unconfirmed entry, so write_src.py and write_nodes.py stop before any paid call until a person has confirmed (or --all-nodes is given)."""
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, call_logger as cl, llm_batch as L, que_scope as QS, citekey_resolver as CR, write_src as WS

STAGE = 'question_tier'; PROMPT_FILE = 'pipeline/prompts/que-tier-v2.md'; ROLE = C.ROLES['question_tier']; MODEL = C.role_model(ROLE); EFFORT = C.role_effort(ROLE, 'medium'); MAX_TOKENS = 16000
NAME = {'p': 'primary', 's': 'secondary', 't': 'tertiary'}


def _papers(M):
    return [ck for ck, p in M.m['papers'].items() if not p.get('failed') and 'picost' in p.get('stages', {}) and (M.dir / ck / 'drafts.json').exists()]


def _save(d):
    QS.FILE.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')


def propose_run(M, cap=1.0):   # JP, 2026-12-06: $1.00 (was $0.50), as the other helpers
    """One Sonnet batch for the papers of the run that have no entry yet; an entry that exists (proposed or confirmed) is left alone. Returns the list of papers proposed."""
    run = M.m['run_id']; todo = {}; reqs = {}; dirs = {}
    mf = C.VAULT / 'pipeline' / 'provenance' / 'question-merges.json'
    DROPPED = {(x['paper'], x['id']): x.get('why', '') for x in json.loads(mf.read_text(encoding='utf-8')).get('dropped_questions', [])} if mf.exists() else {}
    rq = json.loads((C.VAULT / 'pipeline' / 'provenance' / 'overarching-rq.json').read_text(encoding='utf-8'))
    for k in _papers(M):
        if QS.entry_for_run(run, k)[0]: continue
        inp = WS.load_inputs(run, k); nodes = inp['nodes']
        ques = [{'id': i, 'wording': n.get('title') or n.get('original_wording'), 'evidence_answering_it': sum(1 for e in nodes.values() if e['type'] == 'EVD' and i in (e.get('answers_QUE') or []))} for i, n in nodes.items() if n['type'] == 'QUE']
        if not ques: continue
        todo[k] = (inp, ques); dirs[k] = inp['paper_dir']
        text = 'OVERARCHING_RQ\n' + json.dumps({'long': rq['long'], 'pirdot': rq['pirdot']}, ensure_ascii=False) + '\n\nQUESTIONS\n' + json.dumps(ques, ensure_ascii=False)
        reqs[k] = L.Req(f'{k}__{STAGE}', MODEL, text, system=WS.system_prompt(PROMPT_FILE), effort=EFFORT, max_tokens=MAX_TOKENS)
    if not reqs: print('question tiers: every paper of this run has an entry already'); return []
    t0 = datetime.now(timezone.utc); res, _, secs = WS.run_stage(run, STAGE, MODEL, EFFORT, PROMPT_FILE, reqs, dirs, MAX_TOKENS, cap); d = QS.load(); done = []
    for k, (inp, ques) in todo.items():
        try: ans = json.loads(re.search(r'\{.*\}', res[k].text, re.S).group(0))['questions']
        except Exception: print(f'question tiers: no usable answer for {k}; propose again or edit the file by hand'); continue
        miss = [q['id'] for q in ques if q['id'] not in ans]
        if miss: print(f'question tiers: the model gave no tier for {miss} in {k}; nothing stored for this paper'); continue
        r = CR.resolve(inp['picost']['paper'], k); ck = r['citekey'] or k
        d[ck] = {'run': run, 'paper_folder': k, 'confirmed_by': None, 'proposed_by': f'{MODEL}, que-tier-v2', 'questions': {q['id']: ans[q['id']] for q in ques}}; done.append(k)
        for q, v in d[ck]['questions'].items():   # a question JP dropped at question merging is proposed as tertiary (left out), with his reason
            if (k, q) in DROPPED: v.update({'tier': 'tertiary', 'dropped': True, 'reason': 'Dropped by JP at question merging: ' + DROPPED[(k, q)]})
    _save(d)
    M.m.setdefault('stage_log', {})[STAGE] = {'status': 'done', 'mode': 'batch', 'started': t0.isoformat(timespec='seconds'), 'ended': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'job': {'n': len(reqs)},
                                              'note': 'proposed by que_tier.py; a person confirms the tiers at the review stop question_tiers'}; M.save()
    print(f'question tiers proposed for {len(done)} paper(s) in {QS.FILE}')
    return done


def all_confirmed(M):
    """(True when every paper of the run has confirmed tiers, the papers that do not)."""
    out = []
    for k in _papers(M):
        ck, e = QS.entry_for_run(M.m['run_id'], k)
        if not e or not e.get('confirmed_by'): out.append(k)
    return not out, out


def _show(inp, e):
    nodes = inp['nodes']; kept, left = QS.scope(nodes, {q: v['tier'] for q, v in e['questions'].items()})
    c = lambda t: sum(1 for i in kept if nodes[i]['type'] == t); a = lambda t: sum(1 for n in nodes.values() if n['type'] == t)
    print(f"  shown on LIVES with these tiers: QUE {c('QUE')} of {a('QUE')}, EVD {c('EVD')} of {a('EVD')}, CLM {c('CLM')} of {a('CLM')}, CVT {c('CVT')} of {a('CVT')}")


def review(M, by=None, ask=input):
    """The person goes through the proposed tiers. Returns True when every paper of the run is confirmed. ask(prompt) is input() unless a test passes another function."""
    run = M.m['run_id']
    try:
        by = by or ask('Your name (recorded with the confirmation): ').strip() or 'a human expert'
        for k in _papers(M):
            ck, e = QS.entry_for_run(run, k)
            if not e or e.get('confirmed_by'): continue
            inp = WS.load_inputs(run, k); nodes = inp['nodes']; p = inp['picost']['paper']
            print(f"\n=== {str(p.get('authors', ''))[:60]} {p.get('year', '')}: {str(p.get('title', ''))[:80]}\nPrimary = shown on LIVES. Secondary and tertiary = extracted and listed in the review workbook, not shown.")
            for q, v in e['questions'].items():
                n = nodes.get(q, {}); ev = sum(1 for x in nodes.values() if x['type'] == 'EVD' and q in (x.get('answers_QUE') or []))
                while True:
                    print(f"\n{q}  [{v['tier']}]  {n.get('title') or n.get('original_wording')}\n   why: {v.get('reason', '')}" + (f"  (supports {v['supports_QUE']})" if v.get('supports_QUE') else '') + f"\n   {ev} evidence item(s) answer it")
                    r = ask('   Enter = keep, p/s/t = set primary/secondary/tertiary, w = wording in the paper, q = save and stop: ').strip().lower()
                    if r == '': break
                    if r in NAME:
                        v['tier'] = NAME[r]; v['reason'] = (v.get('reason', '') + f' [tier set by {by}]').strip(); break
                    if r == 'w': print('   ' + str(n.get('original_wording'))); continue
                    if r == 'q':
                        d = QS.load(); d[ck] = e; _save(d); print('saved; the run stays at the review stop'); return False
            _show(inp, e)
            if ask('Confirm these tiers for this paper? [Y/n] ').strip().lower() in ('', 'y', 'yes'): e['confirmed_by'] = f"{by}, {datetime.now().strftime('%Y-%m-%d')}"
            d = QS.load(); d[ck] = e; _save(d)
    except EOFError:
        print('\nno terminal input: review the tiers later with: python3 que_tier.py review ' + run); return False
    return all_confirmed(M)[0]


def main(a):
    import lives_run as LR
    if not a or (a[0] != 'confirm' and len(a) < 2): print(__doc__); return
    if a[:1] == ['confirm']:
        d = QS.load(); d[a[1]]['confirmed_by'] = a[2]; _save(d); print('confirmed', a[1]); return
    M = LR.Manifest(a[1]); cl.load_env()
    if a[0] == 'propose': propose_run(M, float(a[a.index('--cap-usd') + 1]) if '--cap-usd' in a else 1.0)
    elif a[0] == 'review':
        if review(M, a[a.index('--by') + 1] if '--by' in a else None): print(f'every paper of {M.m["run_id"]} is confirmed; resume the run with: python3 lives_run.py --resume {M.m["run_id"]} --approve question_tiers')
    elif a[0] == 'status':
        for k in _papers(M):
            ck, e = QS.entry_for_run(M.m['run_id'], k)
            print(k, '->', ck or 'no entry', '|', ('confirmed by ' + e['confirmed_by']) if e and e.get('confirmed_by') else ('proposed, not confirmed' if e else '-'), '|', {q: v['tier'] for q, v in (e or {}).get('questions', {}).items()})
    else: print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
