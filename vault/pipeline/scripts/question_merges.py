#!/usr/bin/env python3
"""Question merging with an LLM and a human decision (JP, 2026-11-28). Embeddings only find candidates; an LLM judges them; a person decides. Nothing merges without status approved.
Where it sits in a run (lives_run.py): right after the extraction (picost and spans), before any node is drafted. The run opens the gate `question_merges`, writes the proposals and keeps going with
the stages that do not depend on questions (quote check, recheck, adjudicate, checks); it stops before `draft` until JP has decided every proposal. Decisions are made early so that the drafted
QUE pages, the SRC links and the claims under each question follow the merged questions.
  1 candidates   EmbeddingGemma 2 (local) on the question wordings of this batch and of every earlier batch (the registry in the file); pairs at 0.88 or more, joined into clusters
  2 judgement    one call to the cheap model of roles.question_merge (Claude Sonnet 5.5) per cluster: true duplicates (same capability, same thing measured, same subject) or only related;
                 a subtle difference means do not merge; it gives a unified wording and one sentence of reason (the cluster prompt of consolidate_questions.py)
  3 human        proposals are written to <run>/question_merge_proposals.tsv and printed; JP decides each: merge (with his own wording if he wants) or keep separate
                 `question_merges.py --decide QM-04 merge [--wording "..."]` or `--decide QM-04 separate`; a pair kept separate is never proposed again
  python3 question_merges.py propose RUN:PAPER [RUN:PAPER ...] [--from-drafts] [--dry]    --from-drafts uses the drafted QUE titles instead of the extraction's wording
  python3 question_merges.py --decide QM-04 merge|separate|drop [--wording "..."] [--note "why"]   drop (JP, 2026-12-06): every question of the group is left out (not relevant); stored in dropped_questions
  python3 question_merges.py --status                                                     prints the groups still waiting for a decision (exit code 1 if any)
node_names.node_stem() and write_nodes.py read the approved groups: the members share one page (the canonical question), every wording is kept as an alias and as a quote on that page."""
import argparse, json, re, sys, csv
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import consolidate_questions as CQ, node_names as N, call_logger as cl, config as C

THRESH = 0.88   # candidate pairs only; the LLM and the human decide
RUNS = cl.RUNS
MODEL = C.role_model(C.ROLES.get('question_merge') or C.ROLES['grouping']); EFFORT = C.role_effort(C.ROLES.get('question_merge') or C.ROLES['grouping'], 'low')


def norm(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()


def load_file():
    return json.loads(N.MERGES_FILE.read_text(encoding='utf-8')) if N.MERGES_FILE.exists() else {'groups': [], 'human_separate': [], 'questions': []}


def save_file(d):
    N.MERGES_FILE.parent.mkdir(parents=True, exist_ok=True); N.MERGES_FILE.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); N._merges.clear()


def questions_of(pairs, from_drafts=False):
    """Questions of the papers of a batch: the extraction's reframed wording (early, before drafting) or the drafted titles. Node ids are 'Q-' plus the source id, as in drafts.json."""
    out = []
    for pr in pairs:
        run, paper = pr.split(':', 1); pdir = RUNS / run / paper
        if from_drafts and (pdir / 'drafts.json').exists():
            for k, v in json.loads((pdir / 'drafts.json').read_text(encoding='utf-8'))['finals'].items():
                if v['node']['type'] == 'QUE': out.append({'paper': paper, 'id': v['node']['id'], 'title': v['node']['title']})
        else:
            for q in json.loads((pdir / 'picost.json').read_text(encoding='utf-8')).get('questions', []):
                out.append({'paper': paper, 'id': 'Q-' + str(q['id']), 'title': q.get('reframed') or q.get('original_wording', '')})
    return out


RULES = ("Rules: use only the questions given, never invent one. Write the unified question for a reader who is not a specialist: everyday words, as general as the members allow, so that many studies can answer it. "
         "Use LLMs and research reports; leave out method, tool, dataset, sample, field and comparison detail. Subtle differences mean do not merge. No em dashes. Short plain sentences.")


def ask(run_id, prompt, max_tokens):
    pv = C.provider_of(MODEL)
    if pv == 'google': return cl.logged_gemini(run_id, 'question-merge-judge', MODEL, CQ.ME, prompt, effort=EFFORT, max_tokens=max_tokens * 4)
    if pv == 'anthropic': return cl.logged_anthropic(run_id, 'question-merge-judge', MODEL, CQ.ME, prompt, effort=EFFORT, max_tokens=max_tokens)
    if pv == 'openai': return cl.logged_openai(run_id, 'question-merge-judge', MODEL, CQ.ME, prompt, effort=EFFORT)
    raise ValueError(f'no route for {MODEL} (provider {pv})')


def parse_subgroups(text):
    """The reply's JSON object, tolerant of text around it, with a check that every subgroup has members."""
    t = text.strip(); t = re.sub(r'^```(?:json)?|```$', '', t, flags=re.M).strip(); i, j = t.find('{'), t.rfind('}')
    if i < 0 or j < i: raise ValueError('no JSON in reply: ' + text[:200])
    o = json.loads(t[i:j + 1])
    if not isinstance(o.get('subgroups'), list) or not all('members' in x for x in o['subgroups']): raise ValueError('reply has no subgroups: ' + text[:200])
    return o['subgroups']


def judge(cluster, run_id, cap_left):
    """One cheap-model call: which questions of the cluster are true duplicates. Returns (subgroups, cost)."""
    listing = '\n'.join(f'{m["key"]} ({m["paper"][:20]}, {m["id"]}): {m["title"]}' for m in cluster)
    prompt = (f'These research questions came from papers. A machine flagged them as possibly the same question.\n{listing}\n\n{RULES}\n'
              'Decide whether they are true duplicates (same capability, same thing measured, same kind of subject) or only related. '
              'If any differ in a subtle way (different task, population, comparison, outcome), split them into separate subgroups instead of merging.\n'
              'Reply with exactly one JSON object and nothing else: {"subgroups":[{"members":["Q001","Q002"],"unified_question":"...","relation":"duplicate"|"related","reason":"one sentence"}]}. '
              'Every key above must appear in exactly one subgroup. A subgroup of one member keeps its own wording as unified_question. For duplicates, unified_question is the most general wording that still fits every member: copy a listed wording only when it already has no method, sample or tool detail; otherwise rewrite it in the form of the canonical phrasings (for example: How accurately can LLMs evaluate research reports alignment with reporting guidelines?). Never merge questions about LLMs with questions about NLP models or language models; keep those in separate subgroups.')
    worst = cl.cost_usd(MODEL, len(prompt) // 3 + 200, 1500) or 0
    if worst > cap_left: sys.exit(f'stopping: worst case ${worst:.3f} would pass the cap')
    for attempt in (1, 2):   # one retry if the reply is not a JSON object
        text, rec = ask(run_id, prompt, 3000)
        try: return parse_subgroups(text), rec.get('cost_usd_est') or 0
        except ValueError:
            if attempt == 2: raise
    


import fcntl, contextlib
@contextlib.contextmanager
def _lock():
    """JP, 2026-12-06: seven runs wrote the shared registry at the same time and overwrote each other's proposals. One writer at a time: the others wait for the lock."""
    N.MERGES_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(str(N.MERGES_FILE) + '.lock', 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try: yield
        finally: fcntl.flock(f, fcntl.LOCK_UN)


def propose(*a, **k):
    with _lock(): return _propose(*a, **k)


def _propose(pairs, from_drafts=False, dry=False, cap_usd=0.10, run_id=None, tsv_dir=None):
    d = load_file(); new = questions_of(pairs, from_drafts); known = {(q['paper'], q['id']) for q in d.get('questions', [])}
    registry = {(q['paper'], q['id']): q for q in d.get('questions', [])}
    for q in new: registry[(q['paper'], q['id'])] = q   # the newest wording wins
    for x in d.get('dropped_questions', []): registry.pop((x['paper'], x['id']), None)   # a question JP dropped is never proposed again
    allq = list(registry.values()); keys = {(q['paper'], q['id']) for q in new}
    S = CQ.embed([q['title'] for q in allq]); decided = {frozenset(map(tuple, p)) for p in d.get('human_separate', [])}
    grouped = {(m['paper'], m['id']) for g in d['groups'] for m in g['members'] if g['status'] in ('approved', 'proposed')}
    parent = list(range(len(allq)))
    def find(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(len(allq)):
        for j in range(i + 1, len(allq)):
            a, b = (allq[i]['paper'], allq[i]['id']), (allq[j]['paper'], allq[j]['id'])
            if a not in keys and b not in keys: continue   # both already seen in an earlier batch
            if frozenset((a, b)) in decided: continue
            if a in grouped and b in grouped: continue
            if norm(allq[i]['title']) == norm(allq[j]['title']) or S[i][j] >= THRESH: parent[find(i)] = find(j)
    comps = {}
    for i in range(len(allq)): comps.setdefault(find(i), []).append(i)
    clusters = [[dict(allq[i], key=f'Q{n:03d}') for n, i in enumerate(c, 1)] for c in comps.values() if len(c) > 1]
    print(f'{len(new)} new questions, {len(allq)} known; {len(clusters)} candidate cluster(s) at similarity {THRESH}')
    if dry: [print('  cluster:', [m['title'] for m in c]) for c in clusters]; return d
    spent = 0.0; run_id = run_id or pairs[0].split(':', 1)[0]; n_ = len(d['groups']); out_related = d.get('related_not_merged', [])
    for c in clusters:
        sgs, cost = judge(c, run_id, cap_usd - spent); spent += cost; byk = {m['key']: m for m in c}
        for sg in sgs:
            ms = [byk[x] for x in sg['members'] if x in byk]
            if len(ms) < 2: continue
            if sg.get('relation') == 'duplicate':
                n_ += 1; first = ms[0]; d['groups'].append({'id': f'QM-{n_:02d}', 'status': 'proposed', 'basis': f"LLM ({C.display(MODEL)}): duplicate; {sg.get('reason', '')}",
                    'members': [{'paper': m['paper'], 'id': m['id'], 'title': m['title']} for m in ms], 'canonical': {'paper': first['paper'], 'id': first['id']}, 'canonical_title': sg.get('unified_question') or first['title']})
            else:
                out_related.append({'llm_reason': sg.get('reason', ''), 'members': [{'paper': m['paper'], 'id': m['id'], 'title': m['title']} for m in ms]})
    d['questions'] = [{'paper': q['paper'], 'id': q['id'], 'title': q['title']} for q in allq]; d['related_not_merged'] = out_related; d['model'] = f'EmbeddingGemma 2 (candidates), {C.display(MODEL)} (judgement)'; d['papers'] = sorted(set(d.get('papers', [])) | set(pairs))
    save_file(d); pend = [g for g in d['groups'] if g['status'] == 'proposed']
    print(f'cost ${spent:.4f}; {len(pend)} proposal(s) wait for a decision')
    write_tsv(d, tsv_dir); return d


def write_tsv(d, tsv_dir=None):
    rows = [g for g in d['groups'] if g['status'] == 'proposed']
    if not rows: return
    f = Path(tsv_dir or N.MERGES_FILE.parent) / 'question_merge_proposals.tsv'
    with open(f, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, delimiter='\t'); w.writerow(['group', 'paper', 'question id', 'wording', 'LLM unified wording', 'LLM reason', 'JP decision (merge / separate)', 'JP wording'])
        for g in rows:
            for k, m in enumerate(g['members']): w.writerow([g['id'], m['paper'], m['id'], m['title'], g['canonical_title'] if k == 0 else '', g['basis'] if k == 0 else '', '', ''])
    print('proposals written to', f); print('\n| Group | Papers and wordings | LLM unified wording |\n| --- | --- | --- |')
    for g in rows: print(f"| {g['id']} | " + '<br>'.join(f"{m['paper'].split('-')[0]} {m['id']}: {m['title']}" for m in g['members']) + f" | {g['canonical_title']} |")


def decide(*a, **k):
    with _lock(): return _decide(*a, **k)


def _decide(gid, verdict, wording=None, note=None):
    d = load_file(); g = next((x for x in d['groups'] if x['id'] == gid), None)
    if not g: sys.exit(f'no group {gid}')
    if verdict == 'merge': g['status'] = 'approved'; g['approved_by'] = 'JP'; g['canonical_title'] = wording or g['canonical_title']
    elif verdict == 'separate':
        g['status'] = 'rejected'; g['rejected_by'] = 'JP'; ms = [(m['paper'], m['id']) for m in g['members']]
        d.setdefault('human_separate', []).extend([[list(a), list(b)] for i, a in enumerate(ms) for b in ms[i + 1:]])   # never proposed again
    elif verdict == 'drop':   # JP, 2026-12-06: the questions are not relevant to the overarching question; que_tier.py sets them to tertiary (left out) and propose() leaves them out of later clusters
        g['status'] = 'dropped'; g['dropped_by'] = 'JP'; g['drop_note'] = note or ''
        known = {(x['paper'], x['id']) for x in d.setdefault('dropped_questions', [])}
        d['dropped_questions'].extend({'paper': m['paper'], 'id': m['id'], 'date': datetime.now().strftime('%Y-%m-%d'), 'by': 'JP', 'why': note or 'dropped at question merging'} for m in g['members'] if (m['paper'], m['id']) not in known)
    else: sys.exit('merge, separate or drop')
    save_file(d); print(gid, '->', g['status'])


def pending(): return [g['id'] for g in load_file().get('groups', []) if g.get('status') == 'proposed']


def propose_for_run(M):
    """Called by lives_run.py after the extraction: proposals for the papers of the run. Returns the ids waiting for JP."""
    pairs = [f"{M.m['run_id']}:{ck}" for ck, p in M.m['papers'].items() if not p.get('failed') and (M.dir / ck / 'picost.json').exists()]
    propose(pairs, tsv_dir=str(M.dir), run_id=M.m['run_id']); return pending()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('cmd', nargs='?', default='', help='propose'); ap.add_argument('pairs', nargs='*')
    ap.add_argument('--from-drafts', action='store_true'); ap.add_argument('--dry', action='store_true'); ap.add_argument('--decide', nargs=2, metavar=('GROUP', 'merge|separate|drop')); ap.add_argument('--wording'); ap.add_argument('--note'); ap.add_argument('--status', action='store_true'); a = ap.parse_args()
    cl.load_env()
    if a.decide: return decide(a.decide[0], a.decide[1], a.wording, a.note)
    if a.status:
        p = pending(); print('waiting for a decision:', ', '.join(p) if p else 'none'); sys.exit(1 if p else 0)
    if a.cmd == 'propose': propose(a.pairs, a.from_drafts, a.dry)
    else: ap.error('propose RUN:PAPER ..., --decide or --status')


if __name__ == '__main__':
    main()
