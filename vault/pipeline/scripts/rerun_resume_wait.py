#!/usr/bin/env python3
"""Fetches the Haiku and Sonnet answers of a re-run from the saved job.json files (use after a fetch error, for example when the laptop slept):  python3 rerun_resume_wait.py KEY [KEY ...]"""
import json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import llm_batch as L, llm_sonnet_arxiv as S
R = Path.home() / '.cache/lives-bench/screening'; HERE = Path(__file__).resolve().parent
for key in sys.argv[1:]:
    ho = R / f'llm_abstract_{key}'; so = R / f'llm_sonnet_{key}'
    env = {**os.environ, 'LIVES_LLM_OUT': str(ho), 'LIVES_ABS_ROWS': f'rr_{key}.json'}
    subprocess.run([sys.executable, str(HERE / 'llm_abstract_screen.py'), 'wait'], env=env, check=True)
    job = json.load(open(so / 'job.json'))
    while L.poll_batch(job) == 'running': time.sleep(30)
    res = L.fetch_batch(job); ok = bad = tin = tout = 0
    with open(so / 'answers.jsonl', 'w', encoding='utf-8') as f:
        for i, r in res.items():
            a = S.parse(r.text) if r.ok else None
            if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
            else: bad += 1; print('failed', key, i)
    print(key, 'sonnet answers', ok, 'failed', bad, 'cost USD', round(L.cost(S.MODEL, tin, tout, batch=True), 3), 'finished', time.strftime('%H:%M:%S'), flush=True)
