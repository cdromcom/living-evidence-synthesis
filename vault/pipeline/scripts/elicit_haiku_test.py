#!/usr/bin/env python3
"""Accuracy check of the Haiku 5.5 abstract screen against JP's yes/no labels on the Elicit 2026-11-24 tab (JP, 2026-12-03).
  python3 elicit_haiku_test.py build    collects title and abstract for the labelled DOIs (Zotero export, corpus, OpenAlex) -> records.json
  python3 elicit_haiku_test.py run      one batch through the same Haiku prompt as the routes; writes answers.jsonl and the agreement table
Labels: elicit_dataset/yes_rows.json (rows with a DOI) and no_rows.json, typed from the sheet column P on 2026-12-03."""
import json, os, sys, time, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parent / 'provenance'))
os.environ.setdefault('LIVES_LLM_OUT', str(Path.home() / '.cache/lives-bench/screening/llm_elicit_labels'))
import llm_abstract_screen as A, llm_batch as L, llm_title_screen as T, _http
R = Path.home() / '.cache/lives-bench/screening'; OUT = A.OUT


def oa_abstract(doi):
    r = _http.fetch('GET', f'https://api.openalex.org/works/doi:{doi}', params={'select': 'title,abstract_inverted_index'}, retries=2)
    try: d = json.loads(r['text'])
    except ValueError: return None
    ix = d.get('abstract_inverted_index')
    if not ix: return None
    w = {}
    for k, ps in ix.items():
        for p in ps: w[p] = k
    return d.get('title') or '', ' '.join(w[i] for i in sorted(w))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build':
        Y = [r[0].lower() for r in json.load(open(R / 'elicit_dataset/yes_rows.json')) if r[0]]; N = [x.lower() for x in json.load(open(R / 'elicit_dataset/no_rows.json'))]
        ab = {}
        for l in open(R / 'zotero-all.jsonl'):
            r = json.loads(l)
            if r.get('doi') and r.get('abstract'): ab[r['doi'].lower()] = (r['title'], r['abstract'])
        for l in open(R / 'all/docs.jsonl'):
            r = json.loads(l)
            if r.get('doi') and r.get('text') and r['doi'].lower() not in ab: ab[r['doi'].lower()] = (r['title'], r['text'])
        rec = {}; miss = []
        for lab, ds in (('yes', Y), ('no', N)):
            for d in ds:
                x = ab.get(d) or oa_abstract(d)
                if x and x[1]: rec[d] = {'label': lab, 'title': x[0], 'abstract': x[1]}
                else: miss.append((lab, d))
        OUT.mkdir(parents=True, exist_ok=True); json.dump({'records': rec, 'missing': miss}, open(OUT / 'records.json', 'w'), ensure_ascii=False)
        print('records', collections.Counter(v['label'] for v in rec.values()), 'no abstract found', collections.Counter(l for l, _ in miss))
    else:
        rec = json.load(open(OUT / 'records.json'))['records']; S = {d: (v['title'], v['abstract']) for d, v in rec.items()}
        job = L.submit_batch(A.reqs(S)); print('submitted', job['id'], job['n'], flush=True)
        while L.poll_batch(job) == 'running': time.sleep(20)
        res = L.fetch_batch(job); ans = {}
        for i, r in res.items():
            a = T.parse(r.text) if r.ok else None
            if a: ans[i] = a
        json.dump(ans, open(OUT / 'answers.json', 'w'))
        tab = collections.Counter((rec[i]['label'], a['relevance']) for i, a in ans.items())
        print('answers', len(ans), 'of', len(rec)); print('JP label x Haiku relevance:')
        for lab in ('yes', 'no'): print(' ', lab, {k: tab[(lab, k)] for k in (3, 2, 1, 0)})
