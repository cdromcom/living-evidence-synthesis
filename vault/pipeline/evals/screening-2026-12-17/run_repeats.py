#!/usr/bin/env python3
"""Repeat-run check of Claude Haiku 5.5 screening (TRAILS C.1 and B.2; JP, 2026-12-21; about $0.25 approved).
Three new batch runs, submitted together, on the 447 records of key.json with the approved prompt and the settings of run_models.py
(effort 'none', max_tokens 1000, one retry batch on the title alone). The 2026-12-17 run (answers_haiku.json) is compared as a fourth run.
  python3 run_repeats.py          submit (or pick up) the three runs, wait, then score
Writes answers_haiku_rep1..3.json, repeats_usage.json and repeats_scores.json; prints a summary."""
import json, sys, time
from collections import Counter
from itertools import combinations
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import llm_batch as L, screen_core as S
key = json.loads((HERE / 'key.json').read_text()); papers = {f'k{n:03d}': o for n, o in enumerate(key)}; ids = list(papers)
prompt = S.prompt_text(); assert S.prompt_sha8() == '5c92a023', S.prompt_sha8()
RETRY = '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.'
RUNS = ['rep1', 'rep2', 'rep3']; wd = HERE / 'work_haiku_repeats'; wd.mkdir(exist_ok=True); jf = wd / 'jobs.json'
jobs = json.loads(jf.read_text()) if jf.exists() else {}
mk = lambda xs, extra='': [L.Req(i, 'claude-haiku-5-5', f"Title: {papers[i]['title']}\nAbstract: {papers[i]['abstract'] or '(no abstract is available for this record)'}{extra}", system=prompt, effort='none', max_tokens=1000) for i in xs]
def submit(tag, xs, extra=''):
    if tag not in jobs: jobs[tag] = L.submit_batch(mk(xs, extra)); jf.write_text(json.dumps(jobs)); print(tag, 'submitted', len(xs), time.strftime('%H:%M:%S'), flush=True)
def collect(tag):
    while L.poll_batch(jobs[tag]) == 'running': time.sleep(30)
    res = L.fetch_batch(jobs[tag]); print(tag, 'done', time.strftime('%H:%M:%S'), flush=True)
    use = {'in': sum(r.tin for r in res.values()), 'out': sum(r.tout for r in res.values()), 'versions': dict(Counter(getattr(r, 'model_version', '') for r in res.values()))}
    return {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}, use
t0 = time.strftime('%Y-%m-%d %H:%M:%S'); print('start', t0, flush=True)
for r in RUNS: submit(r, ids)
out, usage = {}, {}
for r in RUNS:
    f = HERE / f'answers_haiku_{r}.json'
    if f.exists(): out[r] = json.loads(f.read_text()); continue
    a, usage[r] = collect(r); miss = [i for i in ids if i not in a]
    if miss: submit(r + '_retry', miss, RETRY); b, usage[r + '_retry'] = collect(r + '_retry'); a.update(b)
    out[r] = a; f.write_text(json.dumps(a, indent=1, ensure_ascii=False))
price = lambda u: (u['in'] * 0.1 + u['out'] * 0.5) / 1e6 * 0.5   # Haiku 5.5 list price, batch half price (config/models.json)
for u in usage.values(): u['cost_usd'] = round(price(u), 4)
(wd / 'repeats_usage.json').write_text(json.dumps(usage, indent=1))
out = {'dec17': json.loads((HERE / 'answers_haiku.json').read_text()), **out}
def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n; ca, cb = Counter(a), Counter(b)
    pe = sum(ca[c] * cb[c] for c in set(a) | set(b)) / n / n; return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0
def fleiss(rows):
    n, m = len(rows), len(rows[0]); cats = sorted({c for r in rows for c in r}); cnt = [[r.count(c) for c in cats] for r in rows]
    P = sum((sum(x * x for x in c) - m) / (m * (m - 1)) for c in cnt) / n; p = [sum(c[j] for c in cnt) / (n * m) for j in range(len(cats))]
    Pe = sum(x * x for x in p); return round((P - Pe) / (1 - Pe), 3)
both = [i for i in ids if all(out[r].get(i) for r in out)]; names = list(out)
views = {'relevance 0-3': lambda z: z['relevance'], 'decision (include, maybe, exclude)': lambda z: S.decision_of(z['relevance']), 'sent to JP (relevance 1-3)': lambda z: z['relevance'] >= 1}
res = {'start': t0, 'end': time.strftime('%Y-%m-%d %H:%M:%S'), 'records_rated_by_all_runs': len(both), 'of': len(ids), 'usage': usage, 'views': {}, 'per_run': {}, 'changed_records': []}
for v, f in views.items():
    res['views'][v] = {'pairwise_kappa': {f'{a} vs {b}': kappa([f(out[a][i]) for i in both], [f(out[b][i]) for i in both]) for a, b in combinations(names, 2)},
                       'fleiss_kappa_new_runs': fleiss([[f(out[r][i]) for r in RUNS] for i in both]), 'fleiss_kappa_all_four': fleiss([[f(out[r][i]) for r in names] for i in both]),
                       'records_with_any_change_new_runs': sum(len({f(out[r][i]) for r in RUNS}) > 1 for i in both), 'records_with_any_change_all_four': sum(len({f(out[r][i]) for r in names}) > 1 for i in both)}
for r in names:
    got = [i for i in ids if out[r].get(i)]; rel = [i for i in got if papers[i]['relevant']]; sent = [i for i in got if out[r][i]['relevance'] >= 1]
    res['per_run'][r] = {'rated': len(got), 'recall': f"{sum(papers[i]['relevant'] for i in sent)} of {len(rel)}", 'sent_to_JP': len(sent), 'relevant_missed': [papers[i]['title'][:90] for i in rel if out[r][i]['relevance'] < 1]}
for i in both:
    rs = {r: out[r][i]['relevance'] for r in names}
    if len({x >= 1 for x in rs.values()}) > 1: res['changed_records'].append({'id': i, 'relevant_by_JP': papers[i]['relevant'], 'title': papers[i]['title'][:110], 'relevance_by_run': rs})
(HERE / 'repeats_scores.json').write_text(json.dumps(res, indent=1, ensure_ascii=False))
print(json.dumps({k: res[k] for k in ('start', 'end', 'records_rated_by_all_runs', 'views', 'per_run')}, indent=1, ensure_ascii=False))
print('records whose sent-to-JP status changed across the four runs:', len(res['changed_records']))
for c in res['changed_records'][:8]: print(' ', c)
print('usage', json.dumps(usage))
