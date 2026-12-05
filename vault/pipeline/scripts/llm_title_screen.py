#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt); every live source (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Title-only checklist screen with Claude Haiku 5.5 (batch API), for the records in the tabs DB 2023+ include and DB 2023+ maybe (JP, 2026-12-01).

  python3 llm_title_screen.py build            writes the request list (ids = Source id) to ~/.cache/lives-bench/screening/llm_title/requests.json and prints the count and the estimated cost
  python3 llm_title_screen.py smoke            20 titles through the standard (non-batch) mode: checks that the answers parse
  python3 llm_title_screen.py submit           submits the batch and stores job.json (needs JP's approval first)
  python3 llm_title_screen.py wait             polls until the batch ends, then writes answers.jsonl and prints the actual cost
The model sees the title only. Answers: ai, research_objects, benchmark (yes, no or unclear) and relevance (0 to 3)."""
if __name__ == '__main__' and __import__('os').environ.get('LIVES_RUN_RETIRED') != '1': raise SystemExit('RETIRED old experiment script (JP 2026-12-05): its prompt is not the approved screening prompt. Use scripts/screen_core.py. To run it anyway for a reproduction, set LIVES_RUN_RETIRED=1.')   # added 2026-12-05 so an old prompt is not run by accident
import glob, json, sys, time
from pathlib import Path
import llm_batch as L

MODEL = 'claude-haiku-5-5'
OUT = Path.home() / '.cache/lives-bench/screening/llm_title'; OUT.mkdir(parents=True, exist_ok=True)
DAILY = Path.home() / '.cache/lives-bench/screening/daily'
SYSTEM = """You screen paper titles for a systematic review. Review question: experiments that benchmark AI-assisted research evaluation. Eligible papers study AI systems (large language models, fine-tuned or pretrained language models from 2023 onward, agents) that evaluate research outputs (abstracts, preprints, manuscripts, published papers, peer review, citations or references, research proposals, ethics review materials, course reports, informal benchmarks), and compare them with human experts or another reference standard using quantitative agreement or accuracy measures.
You see only the title. Answer these questions about the title:
ai: does the title name an AI system, large language model, language model or agent that is used or studied? yes, no or unclear.
research_objects: does the title say that the AI evaluates, reviews, screens, scores, checks or assesses research outputs or scholarly documents? Evaluating patient care, student essays, chatbot answers to health questions, code or general text does not count. yes, no or unclear.
benchmark: does the title indicate a comparison with human experts or a reference standard, a benchmark, or measured agreement or accuracy? yes, no or unclear.
relevance: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible, judged from the title alone.
Use unclear when the title does not say. Reply with one JSON object only, for example {"ai":"yes","research_objects":"no","benchmark":"unclear","relevance":1}."""


def records():
    S = {}
    for f in sorted(glob.glob(str(DAILY / 'rows_2026*.json'))):
        d = json.load(open(f)); H = d['head']
        for r in d['rows']:
            x = dict(zip(H, r))
            if x['Source and search'].split(':')[0] not in ('Openalex', 'Pubmed', 'Acl', 'Epmc') or str(x['Year']) < '2023': continue
            v = (x['EmbeddingGemma 2 votes similar'] == 'yes') + (x['harrier-oss-v1-0.6b votes similar'] == 'yes')
            if v >= 1 and x['Source id'] and x['Title']: S[x['Source id']] = x['Title'].strip()
    return S


def reqs(S): return [L.Req(i, MODEL, f'Title: {t}', system=SYSTEM, effort='none', max_tokens=120) for i, t in S.items()]


def parse(text):
    try:
        a = json.loads(text[text.index('{'):text.rindex('}') + 1])
        return {'ai': a.get('ai'), 'research_objects': a.get('research_objects'), 'benchmark': a.get('benchmark'), 'relevance': a.get('relevance')}
    except Exception: return None


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build':
        S = records(); (OUT / 'requests.json').write_text(json.dumps(S, ensure_ascii=False), encoding='utf-8')
        tin = sum(len(t) / 4 + 400 for t in S.values()); tout = 40 * len(S)
        print(len(S), 'records; estimated batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3))
    elif cmd == 'smoke':
        S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); keep = {}
        for i, t in S.items():
            if any(w in t for w in ('SciCoQA', 'Peer Review', 'peer review', 'Citation', 'Hallucination', 'Dental', 'ChatGPT')): keep[i] = t
            if len(keep) >= 20: break
        res = L.run_standard(reqs(keep), workers=4)
        for i, r in res.items(): print(keep[i][:70], '->', parse(r.text) if r.ok else r.err)
        print('tokens in/out', sum(r.tin for r in res.values()), sum(r.tout for r in res.values()))
    elif cmd == 'submit':
        S = json.loads((OUT / 'requests.json').read_text(encoding='utf-8')); job = L.submit_batch(reqs(S)); (OUT / 'job.json').write_text(json.dumps(job), encoding='utf-8'); print('submitted', job['id'], job['n'], 'requests')
    elif cmd == 'wait':
        job = json.loads((OUT / 'job.json').read_text(encoding='utf-8'))
        while L.poll_batch(job) == 'running': time.sleep(60)
        res = L.fetch_batch(job); ok = bad = tin = tout = 0
        with open(OUT / 'answers.jsonl', 'w', encoding='utf-8') as f:
            for i, r in res.items():
                a = parse(r.text) if r.ok else None
                if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
                else: bad += 1
        print('answers', ok, 'failed or unparsed', bad, 'tokens in/out', tin, tout, 'actual batch cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3))
