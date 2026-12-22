#!/usr/bin/env python3
"""Second-opinion test (Claude Opus 5.5 for JP, 2026-12-19). JP: "get a second opinion from Opus 5.5 or even Fable 5.2 for the rows Haiku 5.5 labels include and maybe".
Runs the approved prompt (screen_core.PROMPT_FILE, sha8 5c92a023) on the papers of JP's 447 labels that Haiku 5.5 rated 1 to 3 (evals/screening-2026-12-17/answers_haiku.json), batch mode, effort medium.
  python3 run_second.py opus|fable     writes answers_<which>.json"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import llm_batch as L, screen_core as S
which = sys.argv[1]; model = {'opus': 'claude-opus-5-5', 'fable': 'claude-fable-5-2'}[which]
E = HERE.parent / 'screening-2026-12-17'; key = json.loads((E / 'key.json').read_text()); H = json.loads((E / 'answers_haiku.json').read_text())
papers = {f'k{n:03d}': o for n, o in enumerate(key) if H.get(f'k{n:03d}', {}).get('relevance', 0) >= 1}
S.check_prompt_approved(); prompt = S.prompt_text(); print(which, 'papers', len(papers), 'prompt sha8', S.prompt_sha8(), flush=True)
jf = HERE / f'jobs_{which}.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
mk = lambda ids, extra='': [L.Req(i, model, f"Title: {papers[i]['title']}\nAbstract: {papers[i]['abstract'] or '(no abstract is available for this record)'}{extra}", system=prompt, effort='medium', max_tokens=4000) for i in ids]
def run(tag, ids, extra=''):
    if tag not in jobs: jobs[tag] = L.submit_batch(mk(ids, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'batch', len(ids), time.strftime('%H:%M:%S'), flush=True)
    while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
    res = L.fetch_batch(jobs[tag]); S.record_usage(HERE, f'{which}_{tag}', res, L, model=model)
    return {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}
out = run('main', list(papers)); miss = [i for i in papers if i not in out]
if miss: out.update(run('retry', miss, '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'))
(HERE / f'answers_{which}.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
print(which, 'answers', len(out), 'of', len(papers), time.strftime('%H:%M:%S'), flush=True)
