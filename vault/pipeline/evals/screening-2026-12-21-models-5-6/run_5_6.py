#!/usr/bin/env python3
"""Screening test of the models released 2026-12-21 (Claude Opus 5.5 for JP, 2026-12-21; JP approved about $4).
Approved prompt (config/screen_prompt_pirdot_2026-12-04.txt, sha8 5c92a023), batch API, JP's 447 labelled records (screening-2026-12-17/key.json):
  Sonnet 5.6, first pass on all 447 records, effort low (thinking cannot be turned off on the 5.6 models; Sonnet 5.5 ran with thinking between tools).
  Opus 5.6, second opinion on the 204 records Haiku 5.5 sent to JP on 2026-12-17, effort medium (as Opus 5.5 on 2026-12-19).
Both batches are submitted together. One retry batch for records without a parsable answer.
  python3 run_5_6.py      writes answers_sonnet56.json, answers_opus56.json, sonnet_usage.json, log.txt"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import llm_batch as L, screen_core as S
E = HERE.parent / 'screening-2026-12-17'; key = json.loads((E / 'key.json').read_text()); H = json.loads((E / 'answers_haiku.json').read_text())
papers = {f'k{n:03d}': o for n, o in enumerate(key)}
S.check_prompt_approved(); prompt = S.prompt_text(); assert S.prompt_sha8() == '5c92a023', S.prompt_sha8()
RUNS = {'sonnet56': ('claude-sonnet-5-6', 'low', list(papers)),
        'opus56': ('claude-opus-5-6', 'medium', [i for i in papers if H[i]['relevance'] >= 1])}
RETRY = '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'
jf = HERE / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
def mk(name, ids, extra=''):
    model, effort, _ = RUNS[name]
    return [L.Req(i, model, f"Title: {papers[i]['title']}\nAbstract: {papers[i]['abstract'] or '(no abstract is available for this record)'}{extra}", system=prompt, effort=effort, max_tokens=4000) for i in ids]
def submit(tag, name, ids, extra=''):
    if tag not in jobs: jobs[tag] = L.submit_batch(mk(name, ids, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'submitted', len(ids), time.strftime('%Y-%m-%d %H:%M:%S'), flush=True)
def collect(tag, name):
    while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
    res = L.fetch_batch(jobs[tag]); S.record_usage(HERE, tag, res, L, model=RUNS[name][0])
    bad = [(i, r.err) for i, r in res.items() if not r.ok][:4]
    print(tag, 'done', time.strftime('%Y-%m-%d %H:%M:%S'), 'ok', sum(r.ok for r in res.values()), 'of', len(res), 'examples of failures', bad, flush=True)
    return {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}
print('start', time.strftime('%Y-%m-%d %H:%M:%S'), 'prompt sha8', S.prompt_sha8(), {k: len(v[2]) for k, v in RUNS.items()}, flush=True)
for name, (_, _, ids) in RUNS.items(): submit(name, name, ids)
for name, (_, _, ids) in RUNS.items():
    f = HERE / f'answers_{name}.json'
    if f.exists(): continue
    out = collect(name, name); miss = [i for i in ids if i not in out]
    if miss: submit(name + '_retry', name, miss, RETRY); out.update(collect(name + '_retry', name))
    f.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8'); print(name, 'answers', len(out), 'of', len(ids), flush=True)
print('end', time.strftime('%Y-%m-%d %H:%M:%S'), flush=True)
