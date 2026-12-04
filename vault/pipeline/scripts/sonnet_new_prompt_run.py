#!/usr/bin/env python3
"""CONSULTED SECOND OPINION (JP, 2026-12-04: Perplexity decides; Sonnet 5.5 is consulted and never sets the Decision). Sonnet 5.5 with the shared prompt (screen_core.PROMPT_FILE) on the include and maybe records of the arXiv tab (all) and the preprint-servers tab (seen before = no), one batch each.
The prompt: the review-question wording without 'You screen papers', and with research proposals, ethics review materials and course reports removed from the list of research outputs (tested on JP's Elicit labels: elicit_sonnet_noethics.py).
  python3 sonnet_new_prompt_run.py     writes ~/.cache/lives-bench/screening/llm_sonnet2_{arxiv,routes}/answers.jsonl and sonnet_prompt_2026-12-03.txt"""
import json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); os.environ.setdefault('LIVES_LLM_NO_SEEDS', '1')
import llm_batch as L, llm_sonnet_arxiv as S
from openpyxl import load_workbook
R = Path.home() / '.cache/lives-bench/screening'; DAILY = R / 'daily'
import screen_core as SCR
SYS = SCR.prompt_text()   # the ONE prompt file via screen_core (2026-12-04; the cached sonnet_no_proposals_ethics_course.json is no longer read and the 2026-12-03 config prompt is no longer written)
d = json.load(open(DAILY / 'rows_20261202_032248.json')); H = d['head']; arx = {}
for r in d['rows']:
    x = dict(zip(H, r))
    if x['Decision'] in ('include', 'maybe'): arx[x['Source id']] = (x['Title'].strip(), (x.get('Abstract') or '').strip())
ws = load_workbook(DAILY / 'route_tab_routes.xlsx', read_only=True).worksheets[0]; rt = {}
for r in ws.iter_rows(min_row=2, values_only=True):
    if r[3] in ('include', 'maybe') and r[33] == 'no': rt[r[21]] = ((r[5] or '').strip(), (r[20] or '').strip())
print('arXiv', len(arx), 'routes', len(rt), flush=True)
jobs = {}
for name, S_ in (('arxiv', arx), ('routes', rt)):
    out = R / f'llm_sonnet2_{name}'; out.mkdir(exist_ok=True)
    jobs[name] = (out, L.submit_batch([L.Req(i, S.MODEL, f'Title: {t}\nAbstract: {a}', system=SYS, effort=S.EFFORT, max_tokens=700) for i, (t, a) in S_.items()]), time.strftime('%H:%M:%S')); print(name, 'submitted', jobs[name][1]['id'], len(S_), jobs[name][2], flush=True)
for name, (out, job, t0) in jobs.items():
    while L.poll_batch(job) == 'running': time.sleep(30)
    res = L.fetch_batch(job); ok = bad = tin = tout = 0
    with open(out / 'answers.jsonl', 'w', encoding='utf-8') as f:
        for i, r in res.items():
            a = S.parse(r.text) if r.ok else None
            if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
            else: bad += 1; print('failed', name, i)
    print(name, 'answers', ok, 'failed', bad, 'tokens in/out', tin, tout, 'cost USD', round(L.cost(S.MODEL, tin, tout, batch=True), 3), 'started', t0, 'finished', time.strftime('%H:%M:%S'), flush=True)
