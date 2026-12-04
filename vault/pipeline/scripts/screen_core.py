#!/usr/bin/env python3
"""The one screening rule for every candidate source (JP, 2026-12-04). Every script that screens title-and-abstract candidates calls screen() here.

  Decision = Perplexity pplx-decider-v1.3 ONLY: relevance 2 or 3 include, 1 maybe, 0 exclude, ERROR when Perplexity gave no answer after one retry.
  Sonnet 5.5 (batch API only, same prompt) reads every paper in the background and is a consulted second opinion in its own columns; it never changes the Decision.
  The retired steps are the three-embedding-model vote, Haiku and Sonnet as the decider.

PROMPT_FILE is the single prompt file. It is used unless the first 8 hex characters of its sha256 (sha8) are listed in config/screen_prompt_approved.json (JP approves a prompt by adding its sha8); otherwise
every screening call stops with REFUSED before any API call is made.
  python3 screen_core.py sha8      prints the sha8 of PROMPT_FILE and whether it is approved

screen(papers, workdir) -> one dict per paper, in the order given:
  perplexity_relevance (0-3 or None), perplexity_error, decision (include/maybe/exclude/ERROR), sonnet (dict of all Sonnet keys, or None when Sonnet gave no answer after the retry batch).
  Perplexity: one choice question 'relevance' (options 0 to 3) with the prompt file text plus 'Answer only the relevance question: choose 0, 1, 2 or 3.' (as screen_decision_ensemble.py did); one retry, else ERROR.
  Sonnet: PROMPT_FILE as the system prompt; the batch job is saved in <workdir>/jobs.json at submit time (a stopped run waits for the same job); one retry batch for missing answers; still missing = blank Sonnet columns, which is NOT an error for the Decision.
Keys for the decision models: ~/.config/lives-ai-raters/.env (never printed)."""
import hashlib, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROMPT_FILE = HERE.parent / 'config' / 'screen_prompt_2026-12-04.txt'   # the ONE prompt file; every screening script reads it through this module
APPROVED_FILE = HERE.parent / 'config' / 'screen_prompt_approved.json'
MODEL = 'claude-sonnet-5-5'; EFFORT = 'between_tools'
KEYS = ['relevance', 'ai', 'research_objects', 'benchmark', 'study_type', 'output_evaluated', 'quantitative_agreement', 'reason']
OPTIONS = {'0': 'clearly not eligible', '1': 'unlikely', '2': 'possible', '3': 'likely eligible'}
SUFFIX = '\n\nAnswer only the relevance question: choose 0, 1, 2 or 3.'
PPX = 'Perplexity Decider 1.3 relevance (0-3)'   # the tab column; it is the LAST column of every candidate tab (after Merged from tab), so no existing column letter changes
SK = ['Sonnet 5.5 relevance (0-3)', 'Sonnet: names an AI system?', 'Sonnet: AI evaluates research outputs?', 'Sonnet: human or benchmark comparison?', 'Sonnet: study type', 'Sonnet: research output evaluated', 'Sonnet: quantitative agreement reported?', 'Sonnet relevance compared with Haiku', 'Sonnet: reason']   # consulted columns; the 'compared with Haiku' column stays in the header and is written blank
WORKERS = 6   # Perplexity calls at once (the ensemble test of 2026-12-04 made 756 calls in about 100 seconds)


def prompt_sha8(path=None): return hashlib.sha256(Path(path or PROMPT_FILE).read_bytes()).hexdigest()[:8]


def check_prompt_approved():
    """Refuses (SystemExit, nothing submitted, no API call) unless the sha8 of PROMPT_FILE is listed in APPROVED_FILE."""
    sha = prompt_sha8()
    try: ok = {a['sha8'] for a in json.loads(Path(APPROVED_FILE).read_text(encoding='utf-8'))['approved']}
    except Exception: ok = set()
    if sha not in ok: sys.exit(f'REFUSED: the sha8 of {Path(PROMPT_FILE).name} is {sha}, which is not listed in config/screen_prompt_approved.json. JP approves a prompt by adding its sha8 there. Nothing was screened or submitted.')
    return sha


def prompt_text(): check_prompt_approved(); return Path(PROMPT_FILE).read_text(encoding='utf-8').strip()


def decision_of(rel):
    return 'ERROR' if rel is None else ('include' if rel >= 2 else 'maybe' if rel == 1 else 'exclude')


def parse(text):
    try:
        a = json.loads(text[text.index('{'):text.rindex('}') + 1]); return {k: a.get(k) for k in KEYS} if a.get('relevance') in (0, 1, 2, 3) else None
    except Exception: return None


def sonnet_columns(z):
    """The nine Sonnet tab columns (SK) of one answer; blank when Sonnet gave none. 'Sonnet relevance compared with Haiku' is always blank (Haiku is retired)."""
    return [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['study_type'], z['output_evaluated'], z['quantitative_agreement'], '', z['reason']] if z else [''] * len(SK)


def ask_perplexity(state, prompt):
    """(relevance int or None, error text). Request code as screen_decision_ensemble.py: a dict-type 'choice' question, one retry, else None."""
    if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Perplexity call was refused (the selftest must stub ask_perplexity)')
    os.environ.setdefault('LIVES_NO_PROBE', '1')
    import decision_models as dm
    if not os.environ.get('PERPLEXITY_API_KEY'): dm.load_env()
    q = {'relevance': dm.choice(prompt + SUFFIX, OPTIONS)}; err = None
    for _ in range(2):   # the first try and one retry
        r, err = dm.decide('perplexity', state, q)
        try: return int(r['answers']['relevance']['choice']), None
        except Exception: err = err or f'unreadable answer: {str(r)[:200]}'
    return None, err


def _ids(papers):
    ids = [(p.get('source_id') or '') for p in papers]
    return ids if len(set(ids)) == len(ids) and all(ids) else [f'row{n}' for n in range(len(papers))]


def sonnet_answers(papers, ids, workdir, L=None, prompt=None):
    """Sonnet 5.5 alone in batch mode (llm_batch only). Returns {id: parsed answer}; ids without an answer after the retry batch are missing."""
    if L is None:
        if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Sonnet batch call was refused (the selftest must stub sonnet_answers or pass L)')
        import llm_batch as L
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); jf = wd / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
    Q = {i: (p['title'].strip(), (p.get('abstract') or '').strip()) for i, p in zip(ids, papers)}
    mk = lambda xs: [L.Req(i, MODEL, f'Title: {Q[i][0]}\nAbstract: {Q[i][1]}', system=prompt, effort=EFFORT, max_tokens=700) for i in xs]
    def wait(job):
        while L.poll_batch(job) == 'running': time.sleep(30)
        return {i: parse(r.text) for i, r in L.fetch_batch(job).items() if r.ok and parse(r.text)}
    if 'sonnet' not in jobs: jobs['sonnet'] = L.submit_batch(mk(list(Q))); jf.write_text(json.dumps(jobs), encoding='utf-8'); print('sonnet batch', jobs['sonnet']['id'], len(Q), time.strftime('%H:%M:%S'), flush=True)
    out = wait(jobs['sonnet']); print('sonnet answers', len(out), 'of', len(Q), flush=True); miss = [i for i in Q if i not in out]
    if miss:
        if 'sonnet_retry' not in jobs: jobs['sonnet_retry'] = L.submit_batch(mk(miss)); jf.write_text(json.dumps(jobs), encoding='utf-8'); print('sonnet retry batch', jobs['sonnet_retry']['id'], len(miss), time.strftime('%H:%M:%S'), flush=True)
        out.update(wait(jobs['sonnet_retry'])); print('sonnet answers after the second try', len(out), 'of', len(Q), flush=True)
    return out


def screen(papers, workdir, L=None, workers=WORKERS):
    """papers: dicts with title, abstract and (ideally) a unique source_id. See the module text. The Sonnet batch is submitted first so that it runs while the Perplexity calls are made."""
    prompt = prompt_text()   # the guard: refuses before any call
    if not papers: return []
    ids = _ids(papers); state = lambda p: f"Title: {p['title'].strip()}\nAbstract: {(p.get('abstract') or '').strip()}"
    import threading
    box = {}; err = []   # the Sonnet batch is submitted and waited for in a thread; its error is re-raised after the Perplexity calls
    def run_sonnet():
        try: box['sa'] = sonnet_answers(papers, ids, workdir, L=L, prompt=prompt)
        except BaseException as e: err.append(e)
    th = threading.Thread(target=run_sonnet); th.start()
    with ThreadPoolExecutor(workers) as ex: pp = list(ex.map(lambda p: ask_perplexity(state(p), prompt), papers))
    th.join()
    if err: raise err[0]
    out = []
    for i, p, (rel, e) in zip(ids, papers, pp): out.append({'source_id': i, 'perplexity_relevance': rel, 'perplexity_error': e or '', 'decision': decision_of(rel), 'sonnet': box['sa'].get(i)})
    return out


if __name__ == '__main__':
    if sys.argv[1:] == ['sha8']:
        s = prompt_sha8(); ok = {a['sha8'] for a in json.loads(APPROVED_FILE.read_text(encoding='utf-8'))['approved']}; print(f'{PROMPT_FILE.name} sha8 {s}: {"approved" if s in ok else "NOT approved"}')
    else: print(__doc__)
