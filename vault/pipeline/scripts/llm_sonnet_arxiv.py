#!/usr/bin/env python3
"""CONSULTED SECOND OPINION (JP, 2026-12-04: Perplexity Decider 1.3 decides through screen_core.screen; Sonnet 5.5 never sets the Decision). Claude Sonnet 5.5 reads the title and full abstract of the 493 arXiv records with decision include or maybe (2026-12-02) plus the 27 seed abstracts (known eligible, a check), and gives its own judgments (JP, 2026-12-02).

  python3 llm_sonnet_arxiv.py build | smoke | submit | wait
The prompt is the one shared file config/screen_prompt_2026-12-04.txt (screen_core.PROMPT_FILE). Sonnet does not see Haiku's answers (independent read; Haiku is retired). Outputs in ~/.cache/lives-bench/screening/llm_sonnet_arxiv/."""
import json, os, sys, time
from pathlib import Path
import llm_batch as L
import llm_title_screen as T
import screen_core as SCR

MODEL = SCR.MODEL
OUT = Path(os.environ.get('LIVES_LLM_OUT') or Path.home() / '.cache/lives-bench/screening/llm_sonnet_arxiv'); OUT.mkdir(parents=True, exist_ok=True)   # LIVES_LLM_OUT and LIVES_ABS_ROWS: see llm_abstract_screen.py
DAILY = Path.home() / '.cache/lives-bench/screening/daily'
ROWSETS = [DAILY / n for n in os.environ['LIVES_ABS_ROWS'].split(',')] if os.environ.get('LIVES_ABS_ROWS') else [DAILY / 'rows_20261202_032248.json']
SEEDS = Path(__file__).resolve().parents[1] / 'config' / 'seed_abstracts.json'
EFFORT = SCR.EFFORT
SYSTEM = SCR.PROMPT_FILE.read_text(encoding='utf-8').strip()   # the ONE prompt file (config/screen_prompt_2026-12-04.txt); the older hard-coded prompt was removed 2026-12-04; submitting needs the sha8 in config/screen_prompt_approved.json (SCR.prompt_text)
KEYS = SCR.KEYS


def records():
    S = {}
    for f in ROWSETS:
        d = json.load(open(f)); H = d['head']
        for r in d['rows']:
            x = dict(zip(H, r))
            if x['Decision'] in ('include', 'maybe'): S[x['Source id']] = (x['Title'].strip(), (x.get('Abstract') or '').strip())
    for k, s in ([] if os.environ.get('LIVES_LLM_NO_SEEDS') else enumerate(json.load(open(SEEDS)), 1)): S[f'seed{k:02d}'] = (s['pdf'][:-4], s['abstract'])   # seeds: the title is the file name, a check only
    return S


def reqs(S): SYS = SCR.prompt_text(); return [L.Req(i, MODEL, f'Title: {t}\nAbstract: {a}', system=SYS, effort=EFFORT, max_tokens=700) for i, (t, a) in S.items()]   # the guard: refused unless the prompt's sha8 is approved


parse = SCR.parse


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build':
        S = records(); (OUT / 'requests.json').write_text(json.dumps(S, ensure_ascii=False), encoding='utf-8')
        tin = sum((len(t) + len(a)) / 3 + len(SYSTEM) / 3 for t, a in S.values()); print(len(S), 'records (incl. 27 seeds); estimated batch cost USD', round(L.cost(MODEL, tin, 150 * len(S), batch=True), 3))
    elif cmd == 'smoke':
        S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); keep = dict(list(S.items())[:3] + list(S.items())[-2:])
        res = L.run_standard(reqs({i: tuple(v) for i, v in keep.items()}), workers=2)
        for i, r in res.items(): print(i, '->', (parse(r.text) or r.text[:300]) if r.ok else r.err)
        print('tokens in/out', sum(r.tin for r in res.values()), sum(r.tout for r in res.values()))
    elif cmd == 'submit':
        S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); job = L.submit_batch(reqs({i: tuple(v) for i, v in S.items()})); (OUT / 'job.json').write_text(json.dumps(job), encoding='utf-8'); (OUT / 'submitted.txt').write_text(time.strftime('%Y-%m-%d %H:%M:%S')); print('submitted', job['id'], job['n'], 'requests', time.strftime('%H:%M:%S'))
    elif cmd == 'wait':
        job = json.loads((OUT / 'job.json').read_text(encoding='utf-8'))
        while L.poll_batch(job) == 'running': time.sleep(60)
        res = L.fetch_batch(job); ok = bad = tin = tout = 0
        with open(OUT / 'answers.jsonl', 'w', encoding='utf-8') as f:
            for i, r in res.items():
                a = parse(r.text) if r.ok else None
                if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
                else: bad += 1; print('failed', i, (r.err if not r.ok else r.text[:200]))
        (OUT / 'finished.txt').write_text(time.strftime('%Y-%m-%d %H:%M:%S')); print('answers', ok, 'failed or unparsed', bad, 'tokens in/out', tin, tout, 'actual batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3), time.strftime('%H:%M:%S'))
