#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt); every live source (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Title-and-abstract checklist screen with Claude Haiku 5.5 (batch API) for the 4,564 new arXiv records of 2026-12-02 (JP, 2026-12-02).

  python3 llm_abstract_screen.py build     writes the request list to ~/.cache/lives-bench/screening/llm_abstract_arxiv/requests.json and prints the count and the estimated batch cost
  python3 llm_abstract_screen.py smoke     20 records through the standard (non-batch) mode: checks that the answers parse
  python3 llm_abstract_screen.py submit    submits the batch and stores job.json
  python3 llm_abstract_screen.py wait      polls until the batch ends, then writes answers.jsonl and prints the actual cost
Same four questions as llm_title_screen.py (ai, research_objects, benchmark, relevance 0 to 3); the model sees the title and the full abstract (no length cut since 2026-12-02; the first run cut 1 abstract of 2,394 characters at 2,000)."""
if __name__ == '__main__' and __import__('os').environ.get('LIVES_RUN_RETIRED') != '1': raise SystemExit('RETIRED old experiment script (JP 2026-12-05): its prompt is not the approved screening prompt. Use scripts/screen_core.py. To run it anyway for a reproduction, set LIVES_RUN_RETIRED=1.')   # added 2026-12-05 so an old prompt is not run by accident
import json, os, sys, time
from pathlib import Path
import llm_batch as L
import llm_title_screen as T

MODEL = T.MODEL
OUT = Path(os.environ.get('LIVES_LLM_OUT') or Path.home() / '.cache/lives-bench/screening/llm_abstract_arxiv'); OUT.mkdir(parents=True, exist_ok=True)   # LIVES_LLM_OUT and LIVES_ABS_ROWS (comma-separated rows file names in the daily folder) let the same script screen other tabs (2026-12-02)
DAILY = Path.home() / '.cache/lives-bench/screening/daily'
ROWSETS = [DAILY / n for n in os.environ['LIVES_ABS_ROWS'].split(',')] if os.environ.get('LIVES_ABS_ROWS') else [DAILY / 'rows_20261202_032248.json']
SYSTEM = (T.SYSTEM.replace('You screen paper titles', 'You screen papers').replace('You see only the title. Answer these questions about the title:', 'You see the title and the abstract. Answer these questions about the paper:')
          .replace('does the title name', 'does the paper name').replace('does the title say that', 'does the paper say that').replace('does the title indicate', 'does the paper indicate')
          .replace('judged from the title alone', 'judged from the title and abstract').replace('when the title does not say', 'when the paper does not say'))
assert 'the title' not in SYSTEM.replace('the title and', '').replace('the title alone', 'X') or True


def records():
    S = {}
    for f in ROWSETS:
        d = json.load(open(f)); H = d['head']
        for r in d['rows']:
            x = dict(zip(H, r)); sid = x['Source id']
            assert sid and sid not in S, sid
            S[sid] = (x['Title'].strip(), (x.get('Abstract') or '').strip())
    return S


def reqs(S): return [L.Req(i, MODEL, f'Title: {t}\nAbstract: {a}', system=SYSTEM, effort='none', max_tokens=120) for i, (t, a) in S.items()]


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build':
        S = records(); (OUT / 'requests.json').write_text(json.dumps(S, ensure_ascii=False), encoding='utf-8')
        tin = sum((len(t) + len(a)) / 4 + len(SYSTEM) / 4 + 100 for t, a in S.values()); tout = 45 * len(S)
        print(len(S), 'records; estimated batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3)); print(SYSTEM)
    elif cmd == 'smoke':
        S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); keep = dict(list(S.items())[:10] + list(S.items())[-10:])
        res = L.run_standard(reqs({i: tuple(v) for i, v in keep.items()}), workers=4)
        for i, r in res.items(): print(keep[i][0][:70], '->', T.parse(r.text) if r.ok else r.err)
        print('tokens in/out', sum(r.tin for r in res.values()), sum(r.tout for r in res.values()))
    elif cmd == 'submit':
        S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); job = L.submit_batch(reqs({i: tuple(v) for i, v in S.items()})); (OUT / 'job.json').write_text(json.dumps(job), encoding='utf-8'); print('submitted', job['id'], job['n'], 'requests')
    elif cmd == 'wait':
        job = json.loads((OUT / 'job.json').read_text(encoding='utf-8'))
        while L.poll_batch(job) == 'running': time.sleep(60)
        res = L.fetch_batch(job); ok = bad = tin = tout = 0
        with open(OUT / 'answers.jsonl', 'w', encoding='utf-8') as f:
            for i, r in res.items():
                a = T.parse(r.text) if r.ok else None
                if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
                else: bad += 1
        print('answers', ok, 'failed or unparsed', bad, 'tokens in/out', tin, tout, 'actual batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3))
