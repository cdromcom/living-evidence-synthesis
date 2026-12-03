#!/usr/bin/env python3
"""Pangram 4.1 bulk API on the abstracts of the Candidates Elicit 2026-11-24 (ranked) tab (JP, 2026-12-01).
  python3 pangram_elicit.py build     joins the tab's DOIs (elicit_dois.txt) to abstracts (Zotero libraries, then Semantic Scholar results); writes items.json; prints word count and cost estimate
  python3 pangram_elicit.py submit    submits the bulk job, stores job.json (bulk id), waits, writes results.json
  python3 pangram_elicit.py resume    waits for the stored bulk id and writes results.json (no new submission, no new charge)
Key: PANGRAM_API_KEY in ~/.config/lives-ai-raters/.env."""
import json, sys, time
from pathlib import Path
import call_logger as cl
cl.load_env()
SC = Path.home() / '.cache/lives-bench/screening'; OUT = SC / 'pangram'; MODEL = 'pangram-4.1'
S2 = Path('/private/tmp/claude-501/-Users-ppatel/cd57cdae-0add-4dd1-a5df-51fae6fcddf8/scratchpad/s2/elicit_s2.json')


def build():
    dois = (OUT / 'elicit_dois.txt').read_text().split(); ab = {}
    for f in ('SysRev-Elicit-2026-11-24-lib1.json', 'SysRev-Elicit-2026-11-24-lib3.json'):
        for z in json.load(open(SC / f)):
            if z.get('doi') and z.get('abstract'): ab[z['doi'].lower()] = z['abstract']
    for k, v in json.load(open(S2)).items(): ab.setdefault(k.lower(), v)
    items = [{'id': d, 'text': ab[d.lower()]} for d in dois if d.lower() in ab]
    (OUT / 'items.json').write_text(json.dumps(items, ensure_ascii=False))
    w = sum(len(i['text'].split()) for i in items); u = sum(-(-len(i['text'].split()) // 100) for i in items)
    print(len(dois), 'DOIs;', len(items), 'abstracts;', w, 'words; USD', round(w * 0.0005, 2), 'to', round(u * 0.05, 2), '(bulk discount 20% not applied)')


def wait():
    from pangram import Pangram
    c = Pangram(); job = json.loads((OUT / 'job.json').read_text()); bid = job['bulk_id']
    for t in range(8):
        try: c.wait_for_bulk(bid); break
        except ValueError as e: print('retry wait', t, e, flush=True); time.sleep(min(2 ** t, 30))
    for t in range(8):
        try: r = c.get_bulk_results(bid); break
        except ValueError as e: print('retry fetch', t, e, flush=True); time.sleep(min(2 ** t, 30))
    (OUT / 'results.json').write_text(json.dumps(r, ensure_ascii=False, default=str)); print('results', len(r['items']), 'items ->', OUT / 'results.json')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build': build()
    elif cmd == 'submit':
        from pangram import Pangram
        items = json.loads((OUT / 'items.json').read_text()); job = Pangram().submit_bulk(items=items, model=MODEL)
        (OUT / 'job.json').write_text(json.dumps(job, default=str)); print('submitted', job['bulk_id'], len(items), 'items', flush=True); wait()
    elif cmd == 'resume': wait()
