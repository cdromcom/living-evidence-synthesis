#!/usr/bin/env python3
"""Claude Sonnet 5.5 reads the title and full abstract of the 493 arXiv records with decision include or maybe (2026-12-02) plus the 27 seed abstracts (known eligible, a check), and gives its own judgments (JP, 2026-12-02).

  python3 llm_sonnet_arxiv.py build | smoke | submit | wait
Sonnet does not see Haiku's answers (independent read); agreement with Haiku is computed afterwards. Outputs in ~/.cache/lives-bench/screening/llm_sonnet_arxiv/."""
import json, os, sys, time
from pathlib import Path
import llm_batch as L
import llm_title_screen as T

MODEL = 'claude-sonnet-5-5'
OUT = Path(os.environ.get('LIVES_LLM_OUT') or Path.home() / '.cache/lives-bench/screening/llm_sonnet_arxiv'); OUT.mkdir(parents=True, exist_ok=True)   # LIVES_LLM_OUT and LIVES_ABS_ROWS: see llm_abstract_screen.py
DAILY = Path.home() / '.cache/lives-bench/screening/daily'
ROWSETS = [DAILY / n for n in os.environ['LIVES_ABS_ROWS'].split(',')] if os.environ.get('LIVES_ABS_ROWS') else [DAILY / 'rows_20261202_032248.json']
SEEDS = Path(__file__).resolve().parents[1] / 'config' / 'seed_abstracts.json'
EFFORT = 'between_tools'
SYSTEM = """You screen papers for a systematic review. Review question: experiments that benchmark AI-assisted research evaluation. Eligible papers study AI systems (large language models, fine-tuned or pretrained language models from 2023 onward, agents) that evaluate research outputs (abstracts, preprints, manuscripts, published papers, peer review, citations or references, research proposals, ethics review materials, course reports, informal benchmarks), and compare them with human experts or another reference standard using quantitative agreement or accuracy measures.
You see the title and the abstract only. Judge from them; use unclear when they do not say. Reply with one JSON object only, with these keys:
relevance: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible.
ai: does the paper study or use an AI system, language model or agent? yes, no or unclear.
research_objects: does the AI evaluate, review, screen, score, check or assess research outputs or scholarly documents (not patient care, student essays, chatbot answers or general text)? yes, no or unclear.
benchmark: does the paper compare with human experts or a reference standard, or report a benchmark, agreement or accuracy? yes, no or unclear.
study_type: one of "evaluation experiment" (an AI evaluator compared with humans or a reference standard), "tool or method" (a new system, with or without an evaluation), "benchmark dataset", "survey or review", "opinion or position", "other".
output_evaluated: what kind of research output the AI evaluates (for example "manuscript", "abstract", "peer review", "citation", "research idea", "protocol", "none").
quantitative_agreement: does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard? yes, no or unclear.
reason: one sentence of at most 25 words that says why you chose the relevance.
Example: {"relevance":2,"ai":"yes","research_objects":"yes","benchmark":"unclear","study_type":"tool or method","output_evaluated":"manuscript","quantitative_agreement":"no","reason":"Builds a reviewer agent for manuscripts but the abstract reports no human comparison."}"""
KEYS = ['relevance', 'ai', 'research_objects', 'benchmark', 'study_type', 'output_evaluated', 'quantitative_agreement', 'reason']


def records():
    S = {}
    for f in ROWSETS:
        d = json.load(open(f)); H = d['head']
        for r in d['rows']:
            x = dict(zip(H, r))
            if x['Decision'] in ('include', 'maybe'): S[x['Source id']] = (x['Title'].strip(), (x.get('Abstract') or '').strip())
    for k, s in ([] if os.environ.get('LIVES_LLM_NO_SEEDS') else enumerate(json.load(open(SEEDS)), 1)): S[f'seed{k:02d}'] = (s['pdf'][:-4], s['abstract'])   # seeds: the title is the file name, a check only
    return S


def reqs(S): return [L.Req(i, MODEL, f'Title: {t}\nAbstract: {a}', system=SYSTEM, effort=EFFORT, max_tokens=700) for i, (t, a) in S.items()]


def parse(text):
    try:
        a = json.loads(text[text.index('{'):text.rindex('}') + 1]); return {k: a.get(k) for k in KEYS} if a.get('relevance') in (0, 1, 2, 3) else None
    except Exception: return None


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
