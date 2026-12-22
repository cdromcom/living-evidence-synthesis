#!/usr/bin/env python3
"""Screening eval, step 6 (Claude Opus 5.5 for JP, 2026-12-18): Gemini 4 Hydrogen rates the 447 papers of key.json with the approved screening prompt
(sha8 5c92a023), the same input as Haiku 5.5 in run_models.py (system = prompt; Title and Abstract as the user text), batch mode, thinking level low,
one retry batch for missing or unparsable answers. Every answer is also recorded in work_hydrogen/tape.jsonl. Writes answers_hydrogen.json.
  python3 run_hydrogen.py"""
import json, os, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
wd = HERE / 'work_hydrogen'; wd.mkdir(exist_ok=True); os.environ.setdefault('LIVES_TAPE', str(wd / 'tape.jsonl'))
import llm_batch as L, screen_core as S
MODEL = 'gemini-4-hydrogen'; key = json.loads((HERE / 'key.json').read_text()); papers = {f'k{n:03d}': o for n, o in enumerate(key)}
prompt = S.prompt_text(); print('prompt sha8', S.prompt_sha8(), 'seed', L.SEED, flush=True)
jf = wd / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
mk = lambda ids, extra='': [L.Req(i, MODEL, f"Title: {papers[i]['title']}\nAbstract: {papers[i]['abstract'] or '(no abstract is available for this record)'}{extra}", system=prompt, effort='low', max_tokens=4000) for i in ids]
usage = {}
def run(tag, ids, extra=''):
    if tag not in jobs: jobs[tag] = L.submit_batch(mk(ids, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'batch', len(ids), time.strftime('%H:%M:%S'), flush=True)
    while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
    res = L.fetch_batch(jobs[tag])
    usage[tag] = {'tokens_in': sum(r.tin for r in res.values()), 'tokens_out': sum(r.tout for r in res.values()), 'cost_usd': round(sum(L.cost(MODEL, r.tin, r.tout, True) for r in res.values()), 4),
                  'model_versions': sorted({r.model_version for r in res.values() if r.model_version})}
    return {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}
t0 = time.time(); out = run('hydrogen', list(papers)); miss = [i for i in papers if i not in out]
if miss: out.update(run('hydrogen_retry', miss, '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'))
(HERE / 'answers_hydrogen.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
(wd / 'usage.json').write_text(json.dumps({**usage, 'minutes': round((time.time() - t0) / 60, 1)}, indent=1))
print('hydrogen answers', len(out), 'of', len(papers), time.strftime('%H:%M:%S'), json.dumps(usage), flush=True)
