#!/usr/bin/env python3
"""RETIRED per JP 2026-12-05 (old experiment prompt; the screening prompt is config/screen_prompt_pirdot_2026-12-04.txt through screen_core.py). PIRD columns for the Included rows of the Elicit 2026-11-24 tab (JP, 2026-12-03). Sonnet 5.5, batch API, title + abstract only.
  python3 elicit_pird.py submit   builds requests from the tab backup (Decision == include), saves job.json
  python3 elicit_pird.py fetch    waits, writes pird.json {title: {P, I, R, D}}"""
if __name__ == '__main__' and __import__('os').environ.get('LIVES_RUN_RETIRED') != '1': raise SystemExit('RETIRED old experiment script (JP 2026-12-05): its prompt is not the approved screening prompt. Use scripts/screen_core.py. To run it anyway for a reproduction, set LIVES_RUN_RETIRED=1.')   # added 2026-12-05 so an old prompt is not run by accident
import csv, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import llm_batch as L
BK = Path.home() / '.cache/lives-bench/wt-pr86/vault/pipeline/screening/2026-12-03_gsheet-backup/Candidates_Elicit_2026-11-24__ranked_.csv'
OUT = Path.home() / '.cache/lives-bench/screening/elicit_pird'; OUT.mkdir(exist_ok=True)
MODEL = 'claude-sonnet-5-6'   # JP, 2026-12-21 (Sonnet 5.5 before); effort low because thinking cannot be turned off on 5.6 models
SYSTEM = """You fill in a PIRD summary for a paper that evaluates AI-assisted research evaluation (for example LLM peer review, error detection, reviewer assignment, review-quality scoring). Use only the title and abstract.
P (Population): the corpus of manuscripts, proposals or reviews being evaluated, with size, field and year when stated (e.g. 58 open-access phase 3 randomized trials from 2026, paired error-seeded and unmodified).
I (Index test): the AI system, prompt and decision rule under test. Begin with the task type in a few words (e.g. error detection, review generation, score prediction, reviewer-comment classification), then name the models or tools.
R (Reference test): the gold standard the AI output is compared with (e.g. inserted errors, blinded expert adjudication, human reviewer scores, editorial decisions).
D (Diagnosis of interest): the specific manuscript defect or review attribute the AI is meant to detect or judge (e.g. methodological flaws, review helpfulness, novelty).
Each field is one short plain phrase of at most 30 words. If the abstract does not state a field, write "not stated in the abstract". Do not guess.
Answer with a JSON object only: {"P": "...", "I": "...", "R": "...", "D": "..."}"""

def rows(): return [r for r in csv.DictReader(open(BK, encoding='utf-8')) if r['Decision'] == 'include']

def submit():
    rs = rows(); t0 = time.strftime('%H:%M:%S')
    job = L.submit_batch([L.Req(str(i), MODEL, f"Title: {r['Title'].strip()}\nAbstract: {r['Abstract'].strip()}", system=SYSTEM, effort='low', max_tokens=4000) for i, r in enumerate(rs)])
    (OUT / 'job.json').write_text(json.dumps({**job, 'started': t0}), encoding='utf-8'); print('submitted', job['id'], len(rs), t0)

def fetch():
    job = json.load(open(OUT / 'job.json')); rs = rows()
    while L.poll_batch(job) == 'running': time.sleep(30)
    res = L.fetch_batch(job); out = {}; bad = 0; tin = tout = 0
    for i, r in res.items():
        try:
            t = r.text; a = json.loads(t[t.index('{'):t.rindex('}') + 1]); assert set(a) >= set('PIRD')
            out[rs[int(i)]['Title']] = {k: a[k] for k in 'PIRD'}; tin += r.tin; tout += r.tout
        except Exception as e: bad += 1; print('failed', i, rs[int(i)]['Title'][:60], e)
    json.dump(out, open(OUT / 'pird.json', 'w'), ensure_ascii=False, indent=1)
    print('ok', len(out), 'failed', bad, 'cost USD', round(L.cost(MODEL, tin, tout, batch=True), 3), 'started', job['started'], 'finished', time.strftime('%H:%M:%S'))

{'submit': submit, 'fetch': fetch}[sys.argv[1]]()
