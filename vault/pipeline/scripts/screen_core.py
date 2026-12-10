#!/usr/bin/env python3
"""The one screening rule for every candidate source (JP, 2026-12-04, evening: new prompt and rating system, for NEW runs only; older records keep the Perplexity-decided Decision they were given).

  Decision = Sonnet 5.5 (batch API only): relevance 2 or 3 include, 1 maybe, 0 exclude, ERROR when Sonnet gave no answer after one retry batch.
  Fallback decider = Perplexity pplx-decider-v1.3 (choice question, title and abstract only). It decides a run only when the estimated Sonnet cost of the run (records x COST_PER_PAPER) is above MAX_SONNET_RUN_USD; then the Sonnet batch is NOT submitted,
  the Sonnet and PIRD-OT columns stay blank, and 'Sonnet cost estimate $X > $10; Perplexity decides this run' is printed and written to <workdir>/screen_log.txt. When Sonnet decides, Perplexity is not run (no second spend) unless also_perplexity=True
  (command line flag --also-perplexity of the scripts that call screen, or the environment variable LIVES_ALSO_PERPLEXITY=1); its relevance then goes to its own column and never changes the Decision.
  The retired steps are the three-embedding-model vote, Haiku and the earlier Perplexity-decides rule.

PROMPT_FILE is the single prompt file (config/screen_prompt_pirdot_2026-12-04.txt, a byte copy of config/screen_prompt_pirdot_v3_candidate_2026-12-10.txt, sha8 24326e90, listed in the approved file; JP approved it 2026-12-10). It is used only if its sha8 (first 8 hex characters of its sha256) is listed in config/screen_prompt_approved.json; otherwise
every screening call stops with REFUSED before any API call is made. OLD_PROMPT_FILE (config/screen_prompt_2026-12-04.txt, sha8 843ec70a) stays for older runs: perplexity_only uses it.
  python3 screen_core.py sha8      prints the sha8 of PROMPT_FILE and whether it is approved

The prompt returns six PIRD-OT slots (P, I, R, D, O, T) plus eight keys (relevance, ai, research_objects, benchmark, study_type, output_evaluated, quantitative_agreement, reason). Every record's six slots are written to <workdir>/pird.jsonl (always; blank slots when
Sonnet gave no answer or did not run), and passed to the row builders in result['pird'] so that NEW tabs can fill the six columns PIRD_HEAD (existing tabs have no such columns: rows are matched to a tab by column name, so the slots are ignored there).
Real batch usage (input tokens, output tokens, cost) of every Sonnet batch result is written to <workdir>/sonnet_usage.json; use it to refresh COST_PER_PAPER.

screen(papers, workdir) -> one dict per paper, in the order given:
  decider ('sonnet' or 'perplexity'), decision (include/maybe/exclude/ERROR), relevance (the decider's 0-3 or None), sonnet (dict of the eight keys, or None), pird (dict P, I, R, D, O, T, or None), perplexity_run (bool), perplexity_relevance (0-3 or None), perplexity_error.
  Sonnet: PROMPT_FILE as the system prompt; the batch job is saved in <workdir>/jobs.json at submit time (a stopped run waits for the same job, and is not cost-checked again); one retry batch for missing answers.
Keys for the decision models: ~/.config/lives-ai-raters/.env (never printed)."""
import hashlib, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
PROMPT_FILE = HERE.parent / 'config' / 'screen_prompt_pirdot_2026-12-04.txt'   # the ONE prompt file for new runs (PIRD-OT prompt, JP 2026-12-04 evening); every screening script reads it through this module
OLD_PROMPT_FILE = HERE.parent / 'config' / 'screen_prompt_2026-12-04.txt'   # the earlier approved prompt: older runs used it (perplexity_only, which catches up the older tabs, still does)
COST_PER_PAPER = 0.0045   # USD per paper for the Sonnet batch with the PIRD-OT prompt: MEASURED from batch usage on 2026-12-05 (Zenodo records USD 0.0045, NBER records USD 0.0036, 30 NBER records with the first prompt USD 0.00303); the old prompt measured USD 0.00167. The higher Zenodo value is used so the USD 10 guard errs on the side of Perplexity. Refresh it from sonnet_usage.json after real runs.
MAX_SONNET_RUN_USD = 10   # USD: if records x COST_PER_PAPER is above this, the Sonnet batch is not submitted and Perplexity decides the run
APPROVED_FILE = HERE.parent / 'config' / 'screen_prompt_approved.json'
MODEL = 'claude-sonnet-5-5'; EFFORT = 'between_tools'
SLOTS = ['P', 'I', 'R', 'D', 'O', 'T']   # the six PIRD-OT slots the prompt returns
PIRD_HEAD = ['PIRD-OT: Population', 'PIRD-OT: Index test', 'PIRD-OT: Reference test', 'PIRD-OT: Diagnosis of interest', 'PIRD-OT: Outcome', 'PIRD-OT: Timeframe']   # the six tab columns, filled on new tabs only
KEYS = ['relevance', 'ai', 'research_objects', 'benchmark', 'study_type', 'output_evaluated', 'quantitative_agreement', 'reason']
YNU = {'type': 'string', 'enum': ['yes', 'no', 'unclear']}
SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': SLOTS + KEYS,   # the reply format the prompt asks for, enforced by the API (harness audit, JP, 2026-12-09); the prompt text and its sha8 are unchanged
          'properties': {**{s: {'type': 'string'} for s in SLOTS}, 'relevance': {'type': 'integer', 'enum': [0, 1, 2, 3]}, 'ai': YNU, 'research_objects': YNU, 'benchmark': YNU,
                         'study_type': {'type': 'string', 'enum': ['evaluation experiment', 'tool or method', 'benchmark dataset', 'survey or review', 'opinion or position', 'other']},
                         'output_evaluated': {'type': 'string'}, 'quantitative_agreement': YNU, 'reason': {'type': 'string'}}}
OPTIONS = {'0': 'clearly not eligible', '1': 'unlikely', '2': 'possible', '3': 'likely eligible'}
SUFFIX = '\n\nAnswer only the relevance question: choose 0, 1, 2 or 3.'
PPX = 'Perplexity Decider 1.3 relevance (0-3)'   # the tab column; it is the LAST column of every candidate tab (after Merged from tab), so no existing column letter changes
SK = ['Sonnet 5.5 relevance (0-3)', 'Sonnet: names an AI system?', 'Sonnet: AI evaluates research outputs?', 'Sonnet: human or benchmark comparison?', 'Sonnet: study type', 'Sonnet: research output evaluated', 'Sonnet: quantitative agreement reported?', 'Sonnet relevance compared with Haiku', 'Sonnet: reason']   # consulted columns; the 'compared with Haiku' column stays in the header and is written blank
WORKERS = 6   # Perplexity calls at once (the ensemble test of 2026-12-04 made 756 calls in about 100 seconds)


def prompt_sha8(path=None): return hashlib.sha256(Path(path or PROMPT_FILE).read_bytes()).hexdigest()[:8]


def check_prompt_approved(path=None):
    """Refuses (SystemExit, nothing submitted, no API call) unless the sha8 of PROMPT_FILE (or of the file given) is listed in APPROVED_FILE."""
    sha = prompt_sha8(path)
    try: ok = {a['sha8'] for a in json.loads(Path(APPROVED_FILE).read_text(encoding='utf-8'))['approved']}
    except Exception: ok = set()
    if sha not in ok: sys.exit(f'REFUSED: the sha8 of {Path(path or PROMPT_FILE).name} is {sha}, which is not listed in config/screen_prompt_approved.json. JP approves a prompt by adding its sha8 there. Nothing was screened or submitted.')
    return sha


def prompt_text(path=None): check_prompt_approved(path); return Path(path or PROMPT_FILE).read_text(encoding='utf-8').strip()


def decision_of(rel):
    return 'ERROR' if rel is None else ('include' if rel >= 2 else 'maybe' if rel == 1 else 'exclude')


def parse(text):
    """The eight keys plus 'pird' (the six slots as strings, '' when missing) from one Sonnet answer; None when there is no JSON object or the relevance is not 0 to 3. Extra whitespace and code fences around the object are tolerated."""
    try:
        a = json.loads(text[text.index('{'):text.rindex('}') + 1])
        if a.get('relevance') not in (0, 1, 2, 3) or isinstance(a.get('relevance'), bool): return None
        z = {k: a.get(k) for k in KEYS}; z['pird'] = {k: ' '.join(str(a.get(k) or '').split()) for k in SLOTS}; return z
    except Exception: return None


def pird_columns(r):
    """The six PIRD-OT tab values of one screen() result (blank when there are none)."""
    z = r.get('pird') or {}; return [z.get(k, '') for k in SLOTS]


def ppx_cell(r):
    """The Perplexity tab value of one screen() result: blank when Perplexity did not run, 'ERROR' when it gave no answer, else the relevance."""
    return '' if not r.get('perplexity_run') else ('ERROR' if r['perplexity_relevance'] is None else r['perplexity_relevance'])


def perplexity_prompt(text=None):
    """Fallback prompt for the Perplexity choice question: the eligibility paragraph and the Step 2 relevance rules of the approved prompt (title and abstract only)."""
    text = text or prompt_text(); blocks = text.split('\n\n'); elig = text[:text.index('Only the title and the abstract')].strip(); s2 = next(b for b in blocks if b.startswith('Step 2.'))   # the eligibility part includes the not-eligible list of the v2 prompt
    return elig + '\n\nJudge from the title and the abstract only. ' + s2.replace('from the slots', 'from what they say about the AI system (I), the research output (P), the reference standard (R) and the outcome (O)')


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


def record_usage(wd, tag, res, L):
    """Writes the real input tokens, output tokens and cost (batch price) of one batch result to <wd>/sonnet_usage.json (key = batch tag), so COST_PER_PAPER can be refreshed from it."""
    tin = sum(getattr(r, 'tin', 0) or 0 for r in res.values()); tout = sum(getattr(r, 'tout', 0) or 0 for r in res.values())
    try: cost = L.cost(MODEL, tin, tout, batch=True)
    except Exception: cost = None
    f = Path(wd) / 'sonnet_usage.json'; u = json.loads(f.read_text()) if f.exists() else {}
    u[tag] = {'records': len(res), 'input_tokens': tin, 'output_tokens': tout, 'cost_usd': cost, 'cost_per_record_usd': (cost / len(res) if cost is not None and res else None)}
    f.write_text(json.dumps(u, indent=1), encoding='utf-8')


def sonnet_answers(papers, ids, workdir, L=None, prompt=None):
    """Sonnet 5.5 alone in batch mode (llm_batch only). Returns {id: parsed answer}; ids without an answer after the retry batch are missing."""
    if L is None:
        if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Sonnet batch call was refused (the selftest must stub sonnet_answers or pass L)')
        import llm_batch as L
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); jf = wd / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
    Q = {i: (p['title'].strip(), (p.get('abstract') or '').strip()) for i, p in zip(ids, papers)}
    mk = lambda xs: [L.Req(i, MODEL, f'Title: {Q[i][0]}\nAbstract: {Q[i][1]}', system=prompt, effort=EFFORT, max_tokens=1000, schema=SCHEMA) for i in xs]
    def wait(job, tag):
        while L.poll_batch(job) == 'running': time.sleep(30)
        res = L.fetch_batch(job); record_usage(wd, tag, res, L)
        return {i: parse(r.text) for i, r in res.items() if r.ok and parse(r.text)}
    if 'sonnet' not in jobs: jobs['sonnet'] = L.submit_batch(mk(list(Q))); jf.write_text(json.dumps(jobs), encoding='utf-8'); print('sonnet batch', jobs['sonnet']['id'], len(Q), time.strftime('%H:%M:%S'), flush=True)
    out = wait(jobs['sonnet'], 'sonnet'); print('sonnet answers', len(out), 'of', len(Q), flush=True); miss = [i for i in Q if i not in out]
    if miss:
        if 'sonnet_retry' not in jobs: jobs['sonnet_retry'] = L.submit_batch(mk(miss)); jf.write_text(json.dumps(jobs), encoding='utf-8'); print('sonnet retry batch', jobs['sonnet_retry']['id'], len(miss), time.strftime('%H:%M:%S'), flush=True)
        out.update(wait(jobs['sonnet_retry'], 'sonnet_retry')); print('sonnet answers after the second try', len(out), 'of', len(Q), flush=True)
    return out


def log_line(wd, msg):
    print(msg, flush=True); Path(wd).mkdir(parents=True, exist_ok=True)
    with open(Path(wd) / 'screen_log.txt', 'a', encoding='utf-8') as fh: fh.write(time.strftime('%Y-%m-%d %H:%M:%S ') + msg + '\n')


def screen(papers, workdir, L=None, workers=WORKERS, also_perplexity=None):
    """papers: dicts with title, abstract and (ideally) a unique source_id. See the module text: Sonnet 5.5 decides unless the estimated cost is above MAX_SONNET_RUN_USD (then Perplexity decides and Sonnet is not run)."""
    prompt = prompt_text()   # the guard: refuses before any call
    if not papers: return []
    if also_perplexity is None: also_perplexity = '--also-perplexity' in sys.argv or bool(os.environ.get('LIVES_ALSO_PERPLEXITY'))
    ids = _ids(papers); state = lambda p: f"Title: {p['title'].strip()}\nAbstract: {(p.get('abstract') or '').strip()}"
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); jf = wd / 'jobs.json'; est = len(papers) * COST_PER_PAPER
    started = jf.exists() and 'sonnet' in json.loads(jf.read_text())   # a Sonnet batch already submitted by a stopped run is waited for, not cost-checked again
    sonnet_decides = started or est <= MAX_SONNET_RUN_USD
    if not sonnet_decides: log_line(wd, f'Sonnet cost estimate ${est:.2f} > ${MAX_SONNET_RUN_USD:g}; Perplexity decides this run')
    else: log_line(wd, f'Sonnet cost estimate ${est:.2f} for {len(papers)} records (limit ${MAX_SONNET_RUN_USD:g}); Sonnet 5.5 decides this run' + ('; Perplexity also runs (--also-perplexity)' if also_perplexity else ''))
    run_ppx = (not sonnet_decides) or also_perplexity
    import threading
    box = {'sa': {}}; err = []   # the Sonnet batch is submitted and waited for in a thread; its error is re-raised after the Perplexity calls
    def run_sonnet():
        try: box['sa'] = sonnet_answers(papers, ids, workdir, L=L, prompt=prompt)
        except BaseException as e: err.append(e)
    th = None
    if sonnet_decides: th = threading.Thread(target=run_sonnet); th.start()
    pp = [(None, '')] * len(papers)
    if run_ppx:
        pprompt = prompt if sonnet_decides else perplexity_prompt(prompt)
        with ThreadPoolExecutor(workers) as ex: pp = list(ex.map(lambda p: ask_perplexity(state(p), pprompt), papers))
    if th: th.join()
    if err: raise err[0]
    out = []
    for i, p, (prel, e) in zip(ids, papers, pp):
        z = box['sa'].get(i) if sonnet_decides else None; rel = (z['relevance'] if z else None) if sonnet_decides else prel
        out.append({'source_id': i, 'decider': 'sonnet' if sonnet_decides else 'perplexity', 'relevance': rel, 'decision': decision_of(rel), 'sonnet': ({k: z.get(k) for k in KEYS} if z else None), 'pird': (z.get('pird') if z else None) or None,
                    'perplexity_run': run_ppx, 'perplexity_relevance': prel if run_ppx else None, 'perplexity_error': (e or '') if run_ppx else ''})
    with open(wd / 'pird.jsonl', 'a', encoding='utf-8') as fh:   # the six slots of every record, blank when there are none
        for i, p, r in zip(ids, papers, out): fh.write(json.dumps({'id': i, 'title': p['title'].strip(), 'decider': r['decider'], 'relevance': r['relevance'], **{k: (r['pird'] or {}).get(k, '') for k in SLOTS}}, ensure_ascii=False) + '\n')
    return out


def perplexity_only(papers, workdir, workers=WORKERS, on_progress=None):
    """Perplexity Decider 1.3 ONLY (no Sonnet call, no batch): for catching up the older tabs (JP, 2026-12-04). Same prompt guard, same question, one retry then ERROR as ask_perplexity.
    papers: dicts with 'id', 'title', 'abstract'. Resumable: every answer is appended to <workdir>/perplexity.jsonl as {id, relevance, error, usage}; ids already in the file are skipped.
    Returns {id: {'relevance': 0-3 or None, 'error': text, 'usage': response usage dict or None}}."""
    prompt = prompt_text(OLD_PROMPT_FILE)   # the guard: refuses before any call; the OLD prompt, because this catches up the older tabs
    import threading, decision_models as dm
    if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Perplexity call was refused')
    os.environ.setdefault('LIVES_NO_PROBE', '1')
    if not os.environ.get('PERPLEXITY_API_KEY'): dm.load_env()
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); f = wd / 'perplexity.jsonl'; lock = threading.Lock(); done = {}
    if f.exists():
        for line in f.read_text(encoding='utf-8').splitlines():
            try: z = json.loads(line); done[z['id']] = z
            except Exception: pass
    todo = [p for p in papers if p['id'] not in done]; count = {'calls': 0, 'n': 0}
    def one(p):
        q = {'relevance': dm.choice(prompt + SUFFIX, OPTIONS)}; state = f"Title: {p['title'].strip()}\nAbstract: {(p.get('abstract') or '').strip()}"; rel = None; err = None; usage = None
        for _ in range(2):   # the first try and one retry
            r, err = dm.decide('perplexity', state, q)
            with lock: count['calls'] += 1
            try: rel = int(r['answers']['relevance']['choice']); err = None; usage = r.get('usage'); break
            except Exception: err = err or f'unreadable answer: {str(r)[:200]}'
        z = {'id': p['id'], 'relevance': rel, 'error': err or '', 'usage': usage}
        with lock:
            with open(f, 'a', encoding='utf-8') as fh: fh.write(json.dumps(z, ensure_ascii=False) + '\n')
            done[p['id']] = z; count['n'] += 1
            if on_progress and count['n'] % 500 == 0: on_progress(count['n'], len(todo), count['calls'])
    with ThreadPoolExecutor(workers) as ex: list(ex.map(one, todo))
    done['__calls__'] = {'calls_this_run': count['calls']}
    return done


if __name__ == '__main__':
    if sys.argv[1:] == ['sha8']:
        s = prompt_sha8(); ok = {a['sha8'] for a in json.loads(APPROVED_FILE.read_text(encoding='utf-8'))['approved']}; print(f'{PROMPT_FILE.name} sha8 {s}: {"approved" if s in ok else "NOT approved"}')
    else: print(__doc__)
