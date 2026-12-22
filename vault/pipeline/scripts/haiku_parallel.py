#!/usr/bin/env python3
"""Haiku 5.5 beside the decider every week (JP, 2026-12-15; no end date): rates the day's newly screened records with the same approved prompt, batch mode. Comparison only: it never changes a Decision or the sheet.
  python3 haiku_parallel.py [YYYY-MM-DD]     default today; writes ~/.cache/lives-bench/screening/haiku_parallel/<date>.csv; needs Anthropic API credit; a date without credit can be run later"""
import csv, json, sys, time
from datetime import date
from pathlib import Path
import llm_batch as L, screen_core as S
day = next((a for a in sys.argv[1:] if a[:2] == '20'), date.today().isoformat()); CITES = '--citations' in sys.argv; TAG = day + ('_citations' if CITES else '')   # --citations: the citation-chasing records of the day only (JP, 2026-12-15)
B = Path.home() / '.cache/lives-bench/screening'; W = B / 'haiku_parallel'; W.mkdir(exist_ok=True); R = {}
for f in sorted((B / 'daily').glob(f"rows_{day.replace('-', '')}_*.json")):
    d = json.loads(f.read_text()); ix = {n: i for i, n in enumerate(d['head'])}
    if (d['summary'].get('source') == 'citations') != CITES: continue
    for r in d['rows']: R.setdefault(r[ix['Source id']] or r[ix['Title']], (d['summary'].get('source', ''), r[ix['Title']], r[ix['Abstract']], r[ix['Decision']]))
if not R: print('no screened records for', day); sys.exit(0)
ids = list(R); jf = W / f'{TAG}_job.json'
if jf.exists(): job = json.loads(jf.read_text())
else: job = L.submit_batch([L.Req(i, 'claude-haiku-5-5', f'Title: {R[i][1]}\nAbstract: {R[i][2]}', system=S.prompt_text(), effort='none', max_tokens=1000) for i in ids]); jf.write_text(json.dumps(job))
while L.poll_batch(job) == 'running': time.sleep(30)
res = L.fetch_batch(job); out = {i: (S.parse(r.text) if r.ok else None) for i, r in res.items()}
miss = [i for i in ids if not out.get(i)]; rf = W / f'{TAG}_retry_job.json'   # records without an abstract: Haiku sometimes asks for it instead of rating; ask once more on the title alone
if miss:
    if rf.exists(): rj = json.loads(rf.read_text())
    else: rj = L.submit_batch([L.Req(i, 'claude-haiku-5-5', f"Title: {R[i][1]}\nAbstract: {R[i][2] or '(no abstract is available for this record)'}\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.", system=S.prompt_text(), effort='none', max_tokens=1000) for i in miss]); rf.write_text(json.dumps(rj))
    while L.poll_batch(rj) == 'running': time.sleep(20)
    out.update({i: S.parse(r.text) for i, r in L.fetch_batch(rj).items() if r.ok})
with open(W / f'{TAG}.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['source', 'source_id', 'title', 'decider_decision', 'haiku_relevance', 'haiku_decision', 'haiku_reason', *S.SLOTS, *S.KEYS[1:-1]])
    for i in ids: z = out.get(i); w.writerow([R[i][0], i, R[i][1], R[i][3], z['relevance'] if z else '', S.decision_of(z['relevance'] if z else None), z['reason'] if z else '', *([z['pird'][k] for k in S.SLOTS] + [z[k] for k in S.KEYS[1:-1]] if z else [''] * 12)])
both = [(R[i][3], S.decision_of(out[i]['relevance'])) for i in ids if out.get(i)]
print(f"Haiku comparison {day}: {len(both)} of {len(ids)} rated; Haiku include or maybe where the decider excluded: {sum(a == 'exclude' and b != 'exclude' for a, b in both)}; the reverse: {sum(a != 'exclude' and b == 'exclude' for a, b in both)}")
