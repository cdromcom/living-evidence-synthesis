#!/usr/bin/env python3
"""RETIRED per JP 2026-12-05 (old experiment prompt; the screening prompt is config/screen_prompt_pirdot_2026-12-04.txt through screen_core.py). Sonnet 5.5 against JP's Elicit labels with 'research proposals' removed from the list of research outputs (JP, 2026-12-03). Same reworded prompt as variant A of elicit_sonnet_fewshot.py otherwise; all 111 labelled records; batch."""
if __name__ == '__main__' and __import__('os').environ.get('LIVES_RUN_RETIRED') != '1': raise SystemExit('RETIRED old experiment script (JP 2026-12-05): its prompt is not the approved screening prompt. Use scripts/screen_core.py. To run it anyway for a reproduction, set LIVES_RUN_RETIRED=1.')   # added 2026-12-05 so an old prompt is not run by accident
import json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); os.environ.setdefault('LIVES_LLM_NO_SEEDS', '1')
import llm_batch as L, llm_sonnet_arxiv as S
D = Path.home() / '.cache/lives-bench/screening/llm_elicit_labels'
rec = json.load(open(D / 'records.json'))['records']; yr = json.load(open(D / 'years.json')); old = json.load(open(D / 'sonnet_answers.json')); A = json.load(open(D / 'sonnet_variants.json'))
P = json.load(open(D / 'sonnet_no_proposals.json'))['answers']; SYS = A['system_prompt_A']; assert 'research proposals, ' in SYS and 'ethics review materials, course reports, ' in SYS; SYS = SYS.replace('research proposals, ', '', 1).replace('ethics review materials, course reports, ', '', 1)
job = L.submit_batch([L.Req(d, S.MODEL, f"Title: {v['title']}\nAbstract: {v['abstract']}", system=SYS, effort=S.EFFORT, max_tokens=700) for d, v in rec.items()]); t0 = time.strftime('%H:%M:%S'); print('submitted', job['id'], len(rec), t0, flush=True)
while L.poll_batch(job) == 'running': time.sleep(30)
res = L.fetch_batch(job); ans = {}; tin = tout = 0
for i, r in res.items():
    a = S.parse(r.text) if r.ok else None
    if a: ans[i] = a; tin += r.tin; tout += r.tout
    else: print('failed', i)
json.dump({'system_prompt': SYS, 'answers': ans}, open(D / 'sonnet_no_proposals_ethics_course.json', 'w'), ensure_ascii=False)
print('answers', len(ans), 'cost', round(L.cost(S.MODEL, tin, tout, batch=True), 3), 'started', t0, 'finished', time.strftime('%H:%M:%S'))
def met(ids, f):
    ty = [d for d in ids if rec[d]['label'] == 'yes']; tn = [d for d in ids if rec[d]['label'] == 'no']; tp = sum(f(d) for d in ty); fp = sum(f(d) for d in tn); P = tp / (tp + fp) if tp + fp else 0; R = tp / len(ty)
    return f"yes {len(ty)} no {len(tn)} | TP {tp} FP {fp} FN {len(ty)-tp} TN {len(tn)-fp} | precision {P:.2f} recall {R:.2f} specificity {(len(tn)-fp)/len(tn):.2f} F1 {2*P*R/(P+R) if P+R else 0:.2f} accuracy {(tp+len(tn)-fp)/len(ids):.2f}"
for scope, keep in (('all labelled', lambda d: True), ('2023 onward', lambda d: yr.get(d, 0) >= 2023)):
    ids = [d for d in ans if keep(d)]
    for thr in (3, 2):
        print(scope, f'>= {thr}  no proposals :', met(ids, lambda d: ans[d]['relevance'] >= thr))
        print(scope, f'>= {thr}  proposals only dropped:', met(ids, lambda d: P[d]['relevance'] >= thr))
        print(scope, f'>= {thr}  original prompt  :', met(ids, lambda d: old[d]['relevance'] >= thr))
print('changed relevance vs proposals-only-dropped:')
for d in ans:
    a0 = P[d]['relevance']
    if ans[d]['relevance'] != a0: print(' ', yr.get(d), rec[d]['label'], a0, '->', ans[d]['relevance'], rec[d]['title'][:80])
