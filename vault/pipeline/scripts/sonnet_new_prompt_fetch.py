#!/usr/bin/env python3
"""Re-fetches the two finished batches of sonnet_new_prompt_run.py (its fetch failed with a network read error after the laptop slept) and writes the answers files. Batch ids are from sonnet_new.log."""
import json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); os.environ.setdefault('LIVES_LLM_NO_SEEDS', '1')
import llm_batch as L, llm_sonnet_arxiv as S
from openpyxl import load_workbook
R = Path.home() / '.cache/lives-bench/screening'; DAILY = R / 'daily'
d = json.load(open(DAILY / 'rows_20261202_032248.json')); H = d['head']
arx = [dict(zip(H, r))['Source id'] for r in d['rows'] if dict(zip(H, r))['Decision'] in ('include', 'maybe')]
ws = load_workbook(DAILY / 'route_tab_routes.xlsx', read_only=True).worksheets[0]
rt = [r[21] for r in ws.iter_rows(min_row=2, values_only=True) if r[3] in ('include', 'maybe') and r[33] == 'no']
for name, ids, bid in (('arxiv', arx, 'msgbatch_01CAu5cFAGrhnUsm2N3DFsFG'), ('routes', rt, 'msgbatch_014FJMF7uMrycskd5TH69V2m')):
    job = {'provider': 'anthropic', 'model': S.MODEL, 'ids': {i: L._safe_id(i) for i in ids}, 'id': bid, 'n': len(ids)}
    for k in range(5):
        try: res = L.fetch_batch(job); break
        except Exception as e: print('retry', e); time.sleep(10)
    ok = bad = tin = tout = 0; out = R / f'llm_sonnet2_{name}'
    with open(out / 'answers.jsonl', 'w', encoding='utf-8') as f:
        for i, r in res.items():
            a = S.parse(r.text) if r.ok else None
            if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
            else: bad += 1; print('failed', name, i, r.err if not r.ok else 'unparsed')
    print(name, 'answers', ok, 'failed', bad, 'tokens in/out', tin, tout, 'cost USD', round(L.cost(S.MODEL, tin, tout, batch=True), 3), flush=True)
