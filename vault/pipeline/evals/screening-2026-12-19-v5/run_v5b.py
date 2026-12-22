#!/usr/bin/env python3
"""Candidate v5 screening prompt test (Claude Opus 5.5 for JP, 2026-12-19). Haiku 5.5, batch mode, same call as screen_core/run_models.py,
on JP's 447 labelled papers (evals/screening-2026-12-17/key.json) plus the 15 Open Research Europe papers that the approved prompt rated 1 or more.
The candidate prompt is not approved, so this test sends it directly and screen_core is not used to screen anything.
  python3 run_v5.py     writes answers_v5b.json"""
import json, re, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import llm_batch as L, screen_core as S
prompt = (HERE.parents[1] / 'config/screen_prompt_pirdot_v5b_candidate_2026-12-19.txt').read_text()
key = json.loads((HERE.parent / 'screening-2026-12-17/key.json').read_text()); papers = {f'k{n:03d}': (o['title'], o['abstract']) for n, o in enumerate(key)}
O = Path.home() / '.cache/lives-bench/screening/ore'; rec = {json.loads(l)['id']: json.loads(l) for l in open(O / 'ore_all.jsonl')}
for r in json.loads((O / 'screen_results.json').read_text()):
    if (r['relevance'] or 0) >= 1: papers['ore:' + r['source_id']] = (rec[r['source_id']]['title'], rec[r['source_id']].get('abstract') or '')
jf = HERE / 'jobs_v5b.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
mk = lambda ids, extra='': [L.Req(re.sub(r'[^A-Za-z0-9_-]', '_', i)[:64], 'claude-haiku-5-5', f"Title: {papers[i][0]}\nAbstract: {papers[i][1] or '(no abstract is available for this record)'}{extra}", system=prompt, effort='none', max_tokens=1000) for i in ids]
back = {re.sub(r'[^A-Za-z0-9_-]', '_', i)[:64]: i for i in papers}
def run(tag, ids, extra=''):
    if tag not in jobs: jobs[tag] = L.submit_batch(mk(ids, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'batch', len(ids), time.strftime('%H:%M:%S'), flush=True)
    while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
    res = L.fetch_batch(jobs[tag]); S.record_usage(HERE, tag, res, L, model='claude-haiku-5-5')
    return {back[i]: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}
print('papers', len(papers), 'prompt sha8', S.prompt_sha8(HERE.parents[1] / 'config/screen_prompt_pirdot_v5b_candidate_2026-12-19.txt'), flush=True)
out = run('haiku', list(papers)); miss = [i for i in papers if i not in out]
if miss: out.update(run('haiku_retry', miss, '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'))
(HERE / 'answers_v5b.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
print('answers', len(out), 'of', len(papers), time.strftime('%H:%M:%S'), flush=True)
