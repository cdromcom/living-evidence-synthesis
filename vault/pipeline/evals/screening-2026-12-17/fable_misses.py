#!/usr/bin/env python3
"""Screening eval, step 4 (Claude Opus 5.5 for JP, 2026-12-17): Claude Fable 5.2 rates the relevant papers that Sonnet 5.5 or Haiku 5.5 rated 0, with the same approved prompt, batch mode, effort high.
Writes answers_fable_misses.json."""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import llm_batch as L, screen_core as S
key = json.loads((HERE / 'key.json').read_text()); K = {f'k{n:03d}': o for n, o in enumerate(key)}
A = {m: json.loads((HERE / f'answers_{m}.json').read_text()) for m in ('sonnet', 'haiku')}
ids = [i for i in K if K[i]['relevant'] and any(A[m][i]['relevance'] == 0 for m in A)]
print(len(ids), 'missed papers:', ids, flush=True)
jf = HERE / 'work_fable_job.json'
job = json.loads(jf.read_text()) if jf.exists() else L.submit_batch([L.Req(i, 'claude-fable-5-2', f"Title: {K[i]['title']}\nAbstract: {K[i]['abstract']}", system=S.prompt_text(), effort='high', max_tokens=16000) for i in ids])
jf.write_text(json.dumps(job)); print('batch submitted', time.strftime('%H:%M:%S'), flush=True)
while L.poll_batch(job) == 'running': time.sleep(20)
res = L.fetch_batch(job); out = {}
for i in ids:
    r = res.get(i); z = S.parse(r.text) if r and r.ok else None
    out[i] = {'title': K[i]['title'], 'sonnet': A['sonnet'][i]['relevance'], 'haiku': A['haiku'][i]['relevance'], 'fable': z['relevance'] if z else None, 'fable_reason': z['reason'] if z else (r.err if r else 'no result'), 'tin': getattr(r, 'tin', 0), 'tout': getattr(r, 'tout', 0)}
(HERE / 'answers_fable_misses.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
tin = sum(o['tin'] for o in out.values()); tout = sum(o['tout'] for o in out.values())
print(f"cost at batch price: ${(tin * 8 + tout * 40) / 1e6 / 2:.3f}  ({tin} in, {tout} out)", time.strftime('%H:%M:%S'))
for i, o in out.items(): print(f"{i} sonnet {o['sonnet']} haiku {o['haiku']} fable {o['fable']} | {o['title'][:80]}\n    {o['fable_reason']}")
