#!/usr/bin/env python3
"""PIRD summaries (Population, Index test, Reference test, Diagnosis of interest) from title and abstract (JP, 2026-12-03). Sonnet 5.5, batch API only.

  from elicit_pird import pird
  results, stats = pird([(id, title, abstract), ...], job_dir=Path(...))     ->  ({id: {'P','I','R','D'}}, stats)

An id that fails (batch error, text that is not JSON, a missing key) is sent again in a second batch (retries=1); ids that still fail are left out of `results` and listed in stats['failed'].
stats: n, ok, failed {id: reason}, batches, tin, tout, cost_usd (batch price), started, finished, seconds. With an empty list nothing is submitted. job_<attempt>.json (the batch job) is saved in job_dir at submit.
The weekly job (daily_candidates.py pird) calls this for the new Elicit and Undermind rows whose Decision is include. Command line, for a tab backup CSV (Decision == include):
  python3 elicit_pird.py CSV [OUT_JSON]      writes {title: {P,I,R,D}} (default OUT_JSON: pird.json next to the job files)"""
import csv, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import llm_batch as L
MODEL = 'claude-sonnet-5-5'
JOBS = Path.home() / '.cache/lives-bench/screening/elicit_pird'
SYSTEM = """You fill in a PIRD summary for a paper that evaluates AI-assisted research evaluation (for example LLM peer review, error detection, reviewer assignment, review-quality scoring). Use only the title and abstract.
P (Population): the corpus of manuscripts, proposals or reviews being evaluated, with size, field and year when stated (e.g. 58 open-access phase 3 randomized trials from 2026, paired error-seeded and unmodified).
I (Index test): the AI system, prompt and decision rule under test. Begin with the task type in a few words (e.g. error detection, review generation, score prediction, reviewer-comment classification), then name the models or tools.
R (Reference test): the gold standard the AI output is compared with (e.g. inserted errors, blinded expert adjudication, human reviewer scores, editorial decisions).
D (Diagnosis of interest): the specific manuscript defect or review attribute the AI is meant to detect or judge (e.g. methodological flaws, review helpfulness, novelty).
Each field is one short plain phrase of at most 30 words. If the abstract does not state a field, write "not stated in the abstract". Do not guess.
Answer with a JSON object only: {"P": "...", "I": "...", "R": "...", "D": "..."}"""


def parse(text):
    """The first JSON object in the answer (text before it, such as a code fence, and text after it are ignored); needs the four keys P, I, R, D."""
    a, _ = json.JSONDecoder().raw_decode(text[text.index('{'):])
    if not isinstance(a, dict) or not set('PIRD') <= set(a): raise ValueError('JSON without the keys P, I, R, D')
    return {k: str(a[k]).strip() for k in 'PIRD'}


def pird(items, job_dir=JOBS, retries=1, poll=30, say=print):
    """items: list of (id, title, abstract); ids are strings and unique. Returns (results, stats), see the module text."""
    items = [(str(i), t, a) for i, t, a in items]; todo = {i: (t, a) for i, t, a in items}
    t0 = time.time(); stats = {'n': len(items), 'ok': 0, 'failed': {}, 'batches': 0, 'tin': 0, 'tout': 0, 'cost_usd': 0.0, 'started': time.strftime('%H:%M:%S'), 'finished': '', 'seconds': 0}
    out = {}
    for attempt in range(retries + 1):
        if not todo: break
        job_dir = Path(job_dir); job_dir.mkdir(parents=True, exist_ok=True)
        reqs = [L.Req(i, MODEL, f"Title: {(t or '').strip()}\nAbstract: {(a or '').strip()}", system=SYSTEM, max_tokens=500) for i, (t, a) in todo.items()]
        job = L.submit_batch(reqs); stats['batches'] += 1; (job_dir / f'job_{attempt}.json').write_text(json.dumps({**job, 'started': time.strftime('%H:%M:%S')}), encoding='utf-8')
        say(f'PIRD batch {job["id"]}: {len(reqs)} papers (attempt {attempt + 1})')
        while (s := L.poll_batch(job)) == 'running': time.sleep(poll)
        res = L.fetch_batch(job) if s == 'done' else {}
        bad = {}
        for i in list(todo):
            r = res.get(i)
            if r is None: bad[i] = f'batch {s}'; continue
            stats['tin'] += r.tin; stats['tout'] += r.tout   # tokens of every answer are paid, also those that fail to parse
            try:
                if not r.ok: raise ValueError(r.err or 'no answer')
                out[i] = parse(r.text); todo.pop(i)
            except Exception as e: bad[i] = f'{type(e).__name__}: {str(e)[:100]}'
        stats['failed'] = bad
    stats['ok'] = len(out); stats['cost_usd'] = round(L.cost(MODEL, stats['tin'], stats['tout'], batch=True), 4)
    stats['finished'] = time.strftime('%H:%M:%S'); stats['seconds'] = round(time.time() - t0)
    return out, stats


if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    rs = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['Decision'] == 'include']
    res, st = pird([(str(n), r['Title'], r['Abstract']) for n, r in enumerate(rs)])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else JOBS / 'pird.json'
    out.write_text(json.dumps({rs[int(i)]['Title']: v for i, v in res.items()}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(st, ensure_ascii=False))
