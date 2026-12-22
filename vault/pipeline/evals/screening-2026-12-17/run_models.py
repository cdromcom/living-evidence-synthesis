#!/usr/bin/env python3
"""Screening eval, step 2 (Claude Opus 5.5 for JP, 2026-12-17): Sonnet 5.5 and Haiku 5.5 rate every paper in key.json with the approved screening prompt, batch mode,
exactly as screen_core.py (Sonnet) and haiku_parallel.py (Haiku) call them. Writes answers_sonnet.json and answers_haiku.json. JP approved about $3 on 2026-12-17.
  python3 run_models.py sonnet|haiku"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import llm_batch as L, screen_core as S
which = sys.argv[1]; key = json.loads((HERE / 'key.json').read_text()); papers = {f'k{n:03d}': o for n, o in enumerate(key)}
prompt = S.prompt_text(); print('prompt sha8', S.prompt_sha8(), flush=True)
if which == 'sonnet':
    out = S.sonnet_answers([{'title': o['title'], 'abstract': o['abstract'], 'source_id': i} for i, o in papers.items()], list(papers), HERE / 'work_sonnet', L, prompt)
else:
    wd = HERE / 'work_haiku'; wd.mkdir(exist_ok=True); jf = wd / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
    mk = lambda ids, extra='': [L.Req(i, 'claude-haiku-5-5', f"Title: {papers[i]['title']}\nAbstract: {papers[i]['abstract'] or '(no abstract is available for this record)'}{extra}", system=prompt, effort='none', max_tokens=1000) for i in ids]
    def run(tag, ids, extra=''):
        if tag not in jobs: jobs[tag] = L.submit_batch(mk(ids, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'batch', len(ids), time.strftime('%H:%M:%S'), flush=True)
        while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
        res = L.fetch_batch(jobs[tag]); S.record_usage(wd, tag, res, L) if hasattr(S, 'record_usage') else None
        return {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}
    out = run('haiku', list(papers)); miss = [i for i in papers if i not in out]
    if miss: out.update(run('haiku_retry', miss, '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'))
(HERE / f'answers_{which}.json').write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8')
print(which, 'answers', len(out), 'of', len(papers), time.strftime('%H:%M:%S'), flush=True)
