#!/usr/bin/env python3
"""The one screening rule for every candidate source (JP, 2026-12-04, evening: new prompt and rating system, for NEW runs only; older records keep the Perplexity-decided Decision they were given).

  NOW (JP, 2026-12-21): DECIDER = 'first': Claude Sonnet 5.6 (FIRST_MODEL, effort low, batch API with prompt caching, one retry batch) decides every run with the approved prompt; relevance 2 or 3 include, 1 maybe, 0 exclude. Its answers are in result['first'] and the FPK tab columns. Then Claude Opus 5.6 (SECOND_MODEL, effort medium) gives the second opinion on every include and maybe (FK columns). Perplexity Decider 1.3 still runs beside the first model on every record and decides the records it gives no answer for. Chosen on JP's 447 labels (evals/screening-2026-12-21-models-5-6): recall 85 of 86, precision 0.64 (Haiku 5.5 then Opus 5.5: 84 of 86, 0.60). decider='haiku' still runs the earlier Haiku 5.5 rule.
  SECOND OPINION (JP, 2026-12-19; Opus 5.6 since 2026-12-21): after the first model decides, Opus rates every include (Opus 5.6 since 2026-12-21; Opus 5.5 from 2026-12-19, Fable 5.2 earlier that day) and maybe with the same approved prompt (batch API with prompt caching, effort medium; result['second']); it never changes the Decision; a 0 rating marks the row 'likely no' (grey). Skipped above MAX_SECOND_RUN_USD.
  NOW (JP, 2026-12-17): DECIDER = 'haiku': Haiku 5.5 decides every run with the approved prompt, batch mode, one retry batch (title-only wording); relevance 2 or 3 include, 1 maybe, 0 exclude. Its answers are in result['haiku'] and its PIRD-OT slots in result['pird']. Perplexity Decider 1.3 runs beside it on every record (Perplexity column) and decides the records Haiku gives no answer for (decider 'perplexity (fallback)'). The Sonnet columns stay blank. pird_retro.py passes decider='sonnet' (Sonnet 5.5 explains with PIRD-OT). The text below describes the earlier deciders, kept for a switch back.

  Decision = Sonnet 5.5 (batch API only): relevance 2 or 3 include, 1 maybe, 0 exclude, ERROR when Sonnet gave no answer after one retry batch.
  Fallback decider = Perplexity pplx-decider-v1.3 (choice question, title and abstract only). It decides a run only when the estimated Sonnet cost of the run (records x COST_PER_PAPER) is above MAX_SONNET_RUN_USD; then the Sonnet batch is NOT submitted,
  the Sonnet and PIRD-OT columns stay blank, and 'Sonnet cost estimate $X > $10; Perplexity decides this run' is printed and written to <workdir>/screen_log.txt. When Sonnet decides, Perplexity is not run (no second spend) unless also_perplexity=True
  (command line flag --also-perplexity of the scripts that call screen, or the environment variable LIVES_ALSO_PERPLEXITY=1); its relevance then goes to its own column and never changes the Decision.
  The retired steps are the three-embedding-model vote, Haiku and the earlier Perplexity-decides rule.

PROMPT_FILE is the single prompt file (config/screen_prompt_pirdot_2026-12-04.txt, a byte copy of config/screen_prompt_pirdot_v4_candidate_2026-12-09.txt, sha8 5c92a023, listed in the approved file; JP approved it 2026-12-09). It is used only if its sha8 (first 8 hex characters of its sha256) is listed in config/screen_prompt_approved.json; otherwise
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
DECIDER = 'first'   # JP, 2026-12-21: Sonnet 5.6 decides (FIRST_MODEL), Opus 5.6 gives the second opinion. Before that, since 2026-12-17: DECIDER = 'haiku'   # JP, 2026-12-17: Haiku 5.5 decides every run with the approved prompt (batch mode; eval of 447 JP labels: recall 86 of 88, Sonnet 85 of 88). Before that, since 2026-12-15: JP, 2026-12-15: Perplexity Decider 1.3 decides every run (recall and cost first; no Sonnet call, no Anthropic credit). Set to 'sonnet' to go back to Sonnet 5.5 with the USD 10 guard below.
PPX_MAYBE_CUTOFF = 0.3   # JP, 2026-12-15: a record Perplexity rates 0 becomes maybe when its probabilities of relevance 1, 2 and 3 add up to this or more (recall on JP's 84 labels 0.95 instead of 0.92)
MAX_SONNET_RUN_USD = 10   # USD: if records x COST_PER_PAPER is above this, the Sonnet batch is not submitted and Perplexity decides the run
APPROVED_FILE = HERE.parent / 'config' / 'screen_prompt_approved.json'
MODEL = 'claude-sonnet-5-6'; EFFORT = 'low'   # decider 'sonnet' (pird_retro.py PIRD-OT explanations): Sonnet 5.6 since 2026-12-21 (Sonnet 5.5 with effort between_tools before; 5.6 models always think)
FIRST_MODEL = 'claude-sonnet-5-6'; FIRST_NAME = 'Sonnet 5.6'; FIRST_EFFORT = 'low'; FIRST_MAX_TOKENS = 4000; FIRST_USD_PER_RECORD = 0.0039; MAX_FIRST_RUN_USD = 24   # MAX_FIRST_RUN_USD: JP's cap per batch (USD 24); above it the first-pass batch is not submitted and Perplexity decides the run. JP, 2026-12-21. Effort low: thinking cannot be turned off on the 5.6 models (effort 'none' returns an error). USD per record measured 2026-12-21 (447 records, USD 1.76, batch price)
SECOND_MODEL = 'claude-opus-5-6'; SECOND_NAME = 'Opus 5.6'; SECOND_EFFORT = 'medium'; SECOND_OPINION = True; SECOND_USD_PER_RECORD = 0.0087; MAX_SECOND_RUN_USD = 24   # JP, 2026-12-21: Opus 5.6 (134 records, USD 1.16 at full input price, about 0.70 with the prompt cache). Before that, JP, 2026-12-19: Opus 5.5 gave the second opinion (Fable 5.2 was chosen first the same day, then replaced for cost). USD per record measured 2026-12-19 at full input price (204 records, USD 1.78; with the prompt cache the cost from the token counts is about USD 1.07); 24 = JP's cap per batch
FK_55 = ['Opus 5.5 second opinion (0-3)', 'Opus 5.5: likely no?', 'Opus 5.5: reason', 'Opus 5.5 and Perplexity disagree?']   # rows from 2026-12-19 to 2026-12-21; blank on newer rows
FK = [f'{SECOND_NAME} second opinion (0-3)', f'{SECOND_NAME}: likely no?', f'{SECOND_NAME}: reason', f'{SECOND_NAME} and Perplexity disagree?']   # the second-opinion columns written now
FPK = [f'{FIRST_NAME} relevance (0-3)', f'{FIRST_NAME}: names an AI system?', f'{FIRST_NAME}: AI evaluates research outputs?', f'{FIRST_NAME}: human or benchmark comparison?', f'{FIRST_NAME}: reason']   # the first-pass columns written now (JP, 2026-12-21)
NEW_COLS = FK_55 + FPK + FK   # after HKR at the right end of every candidate tab, in this order
DISAGREE = 'check: models disagree'   # JP, 2026-12-19: Opus rated 0 but Perplexity's probability of relevance 1 to 3 is PPX_MAYBE_CUTOFF (0.3) or more; light orange row   # tab columns, at the end of every candidate tab
FK_NOTES = {'Haiku 5.5 relevance (0-3)': 'Claude Haiku 5.5 (batch API, approved PIRD-OT prompt) rated the paper 0 to 3. Since 2026-12-17 this sets the Decision: 2 or 3 include, 1 maybe, 0 exclude.',
    'Haiku: names an AI system?': 'Haiku answer (yes / no / unclear): does the paper study or use an AI system, language model or agent?',
    'Haiku: AI evaluates research outputs?': 'Haiku answer (yes / no / unclear): does the AI judge the quality of research outputs (not screening, extraction, patient care or student essays)?',
    'Haiku: human or benchmark comparison?': 'Haiku answer (yes / no / unclear): is the AI compared with human experts or another reference standard?',
    'Haiku: reason': "Haiku's one-sentence reason for its relevance rating (added 2026-12-19).",
    'Opus 5.5 second opinion (0-3)': 'Claude Opus 5.5 (batch API, prompt caching, same approved prompt, medium effort) rated the paper 0 to 3. Run only on include and maybe rows, every source, weekly (JP, 2026-12-19). It never changes the Decision. Blank on exclude rows, rows before 2026-12-19, and when Opus gave no answer.',
    'Opus 5.5: likely no?': 'likely no = Opus rated the paper 0. The row turns grey so you can skim it last; the Decision stays as Haiku set it. Test on your labels (2026-12-19): of the 204 papers Haiku sent you, Opus rated 64 as 0 and none of them was relevant (84 of 84 relevant kept, after you relabeled 2 records as no; before that, Opus had set aside those 2); the share of relevant papers among the rest rose from 0.41 to 0.60.',
    'Opus 5.5: reason': "Opus's one-sentence reason for its rating.",
    FPK[0]: f'Claude {FIRST_NAME} (batch API, prompt caching, approved PIRD-OT prompt, effort low) rated the paper 0 to 3. Since 2026-12-21 this sets the Decision: 2 or 3 include, 1 maybe, 0 exclude. Test on your 447 labels (2026-12-21): it sent you 134 records and found 85 of the 86 relevant ones (precision 0.63); Haiku 5.5 sent 204 and found 84. Blank on rows before 2026-12-21.',
    FPK[1]: f'{FIRST_NAME} answer (yes / no / unclear): does the paper study or use an AI system, language model or agent?',
    FPK[2]: f'{FIRST_NAME} answer (yes / no / unclear): does the AI judge the quality of research outputs (not screening, extraction, patient care or student essays)?',
    FPK[3]: f'{FIRST_NAME} answer (yes / no / unclear): is the AI compared with human experts or another reference standard?',
    FPK[4]: f"{FIRST_NAME}'s one-sentence reason for its relevance rating.",
    FK[0]: f'Claude {SECOND_NAME} (batch API, prompt caching, same approved prompt, medium effort) rated the paper 0 to 3. Run only on include and maybe rows, every source, weekly (since 2026-12-21; Opus 5.5 before, in its own columns). It never changes the Decision. Blank on exclude rows, older rows, and when Opus gave no answer.',
    FK[1]: f'likely no = {SECOND_NAME} rated the paper 0. The row turns grey so you can skim it last; the Decision stays as {FIRST_NAME} set it. Test on your 447 labels (2026-12-21): of the 134 papers {FIRST_NAME} sent you, Opus 5.6 rated 2 as 0 and neither was relevant (85 of 85 relevant kept); precision rose from 0.63 to 0.64.',
    FK[2]: f"{SECOND_NAME}'s one-sentence reason for its rating.",
    FK[3]: f'check: models disagree = {SECOND_NAME} rated the paper 0 (likely no) but Perplexity Decider 1.3 gave it a probability of relevance 1 to 3 of 0.3 or more. The row turns light orange instead of grey: look at it before the grey rows.',
    'Opus 5.5 and Perplexity disagree?': 'check: models disagree = Opus rated the paper 0 (likely no) but Perplexity Decider 1.3 gave it a probability of relevance 1 to 3 of 0.3 or more. The row turns light orange instead of grey: look at it before the grey rows. Test on your labels (2026-12-19): 9 of the 64 papers Opus rated 0 got this mark, including both papers Opus set aside while they were still labeled relevant (you later relabeled them no). Costs nothing extra: Perplexity already rates every paper.'}
HKR = ['Haiku 5.5 relevance (0-3)', 'Haiku: names an AI system?', 'Haiku: AI evaluates research outputs?', 'Haiku: human or benchmark comparison?', 'Haiku: reason']   # the Haiku columns of the candidate tabs (the first four already existed; 'Haiku: reason' added 2026-12-19)
HAIKU_MODEL = 'claude-haiku-5-5'; HAIKU_EFFORT = 'none'   # as in haiku_parallel.py and the 2026-12-17 eval
SLOTS = ['P', 'I', 'R', 'D', 'O', 'T']   # the six PIRD-OT slots the prompt returns
PIRD_HEAD = ['PIRD-OT: Population', 'PIRD-OT: Index test', 'PIRD-OT: Reference test', 'PIRD-OT: Diagnosis of interest', 'PIRD-OT: Outcome', 'PIRD-OT: Timeframe']   # the six tab columns, filled on new tabs only
KEYS = ['relevance', 'ai', 'research_objects', 'benchmark', 'study_type', 'output_evaluated', 'quantitative_agreement', 'reason']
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


def prompt_text(path=None):
    check_prompt_approved(path)
    import call_logger as _cl; st = _cl.repo_status(Path(path or PROMPT_FILE))['prompt_state']   # JP, 2026-12-18: the screening prompt must be on GitHub exactly as it is here
    if st != 'committed': raise SystemExit(f'Refused: the screening prompt {Path(path or PROMPT_FILE).name} is not on GitHub as it is in the vault ({st}). Commit and push it, then start again.')
    return Path(path or PROMPT_FILE).read_text(encoding='utf-8').strip()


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
    """(relevance int or None, error text, probability of relevance 1 to 3 or None). Request code as screen_decision_ensemble.py: a dict-type 'choice' question, one retry, else None."""
    if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Perplexity call was refused (the selftest must stub ask_perplexity)')
    os.environ.setdefault('LIVES_NO_PROBE', '1')
    import decision_models as dm
    if not os.environ.get('PERPLEXITY_API_KEY'): dm.load_env()
    q = {'relevance': dm.choice(prompt + SUFFIX, OPTIONS)}; err = None
    for _ in range(2):   # the first try and one retry
        r, err = dm.decide('perplexity', state, q)
        try: a = r['answers']['relevance']; pr = a.get('probabilities'); return int(a['choice']), None, (sum(float(pr.get(k) or 0) for k in '123') if pr else None)
        except Exception: err = err or f'unreadable answer: {str(r)[:200]}'
    return None, err, None


def _ids(papers):
    ids = [(p.get('source_id') or '') for p in papers]
    return ids if len(set(ids)) == len(ids) and all(ids) else [f'row{n}' for n in range(len(papers))]


def record_usage(wd, tag, res, L, model=MODEL):
    """Writes the real input tokens, output tokens and cost (batch price) of one batch result to <wd>/sonnet_usage.json (key = batch tag), so COST_PER_PAPER can be refreshed from it."""
    tin = sum(getattr(r, 'tin', 0) or 0 for r in res.values()); tout = sum(getattr(r, 'tout', 0) or 0 for r in res.values())
    try: cost = L.cost(model, tin, tout, batch=True)
    except Exception: cost = None
    f = Path(wd) / 'sonnet_usage.json'; u = json.loads(f.read_text()) if f.exists() else {}
    u[tag] = {'records': len(res), 'input_tokens': tin, 'output_tokens': tout, 'cost_usd': cost, 'cost_per_record_usd': (cost / len(res) if cost is not None and res else None)}
    f.write_text(json.dumps(u, indent=1), encoding='utf-8')


def sonnet_answers(papers, ids, workdir, L=None, prompt=None, model=MODEL, effort=EFFORT, tag='sonnet', max_tokens=1000):
    """Sonnet 5.5 alone in batch mode (llm_batch only). Returns {id: parsed answer}; ids without an answer after the retry batch are missing."""
    if L is None:
        if os.environ.get('LIVES_OFFLINE'): raise RuntimeError('LIVES_OFFLINE is set: a Sonnet batch call was refused (the selftest must stub sonnet_answers or pass L)')
        import llm_batch as L
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); jf = wd / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
    Q = {i: (p['title'].strip(), (p.get('abstract') or '').strip()) for i, p in zip(ids, papers)}
    extra = '\n\nNo more text can be supplied. Judge from what is given and return only the JSON object.' if tag in ('haiku', 'first', 'second') else ''   # Haiku sometimes asks for a missing abstract instead of rating (haiku_parallel.py retry)
    mk = lambda xs, x='': [L.Req(i, model, f'Title: {Q[i][0]}\nAbstract: {Q[i][1] or ("(no abstract is available for this record)" if tag in ("haiku", "first", "second") else "")}{x}', system=prompt, effort=effort, max_tokens=max_tokens) for i in xs]
    def wait(job, tag):
        while L.poll_batch(job) == 'running': time.sleep(30)
        res = L.fetch_batch(job); record_usage(wd, tag, res, L, model)
        return {i: parse(r.text) for i, r in res.items() if r.ok and parse(r.text)}
    if tag not in jobs: jobs[tag] = L.submit_batch(mk(list(Q))); jf.write_text(json.dumps(jobs), encoding='utf-8'); print(tag, 'batch', jobs[tag]['id'], len(Q), time.strftime('%H:%M:%S'), flush=True)
    out = wait(jobs[tag], tag); print(tag, 'answers', len(out), 'of', len(Q), flush=True); miss = [i for i in Q if i not in out]
    if miss:
        rt = tag + '_retry'
        if rt not in jobs: jobs[rt] = L.submit_batch(mk(miss, extra)); jf.write_text(json.dumps(jobs), encoding='utf-8'); print(tag, 'retry batch', jobs[rt]['id'], len(miss), time.strftime('%H:%M:%S'), flush=True)
        out.update(wait(jobs[rt], rt)); print(tag, 'answers after the second try', len(out), 'of', len(Q), flush=True)
    return out


def second_opinion(papers, ids, out, workdir, L, prompt):
    """JP, 2026-12-19 (Opus 5.6 since 2026-12-21, SECOND_MODEL): Opus rates every include and maybe of the run with the approved prompt (batch API, prompt caching by llm_batch.plan_caching, effort medium). Adds r['second'] = {relevance, reason}
    (None when not run or no answer). The Decision never changes. A failed batch is logged and leaves the second-opinion columns blank; the run goes on. Skipped above MAX_SECOND_RUN_USD."""
    for r in out: r['second'] = None
    sel = [k for k, r in enumerate(out) if r['decision'] in ('include', 'maybe')]
    if not SECOND_OPINION or not sel: return
    est = len(sel) * SECOND_USD_PER_RECORD
    jf = Path(workdir) / 'jobs.json'; started = jf.exists() and 'second' in json.loads(jf.read_text())   # a batch already submitted by a stopped run is waited for, not cost-checked again
    if est > MAX_SECOND_RUN_USD and not started:
        log_line(workdir, f'{SECOND_NAME} second opinion skipped: {len(sel)} records, estimate USD {est:.2f} is above the USD {MAX_SECOND_RUN_USD} cap per batch; the second-opinion columns stay blank'); return
    log_line(workdir, f'{SECOND_NAME} second opinion on {len(sel)} include and maybe records')
    try: so = sonnet_answers([papers[k] for k in sel], [ids[k] for k in sel], workdir, L=L, prompt=prompt, model=SECOND_MODEL, effort=SECOND_EFFORT, tag='second', max_tokens=4000)
    except BaseException as e: log_line(workdir, f'{SECOND_NAME} second-opinion batch failed ({str(e)[:200]}); the second-opinion columns stay blank'); return
    for k in sel:
        z = so.get(ids[k]); out[k]['second'] = {'relevance': z['relevance'], 'reason': z.get('reason', '')} if z else None
    n0 = sum(1 for k in sel if out[k]['second'] and out[k]['second']['relevance'] == 0)
    log_line(workdir, f'{SECOND_NAME} answered {sum(1 for k in sel if out[k]["second"])} of {len(sel)}; {n0} rated 0 (likely no)')


def second_columns(r):
    """The second-opinion tab columns (FK): rating, 'likely no' when the rating is 0, reason, and DISAGREE when the rating is 0 but Perplexity's probability is PPX_MAYBE_CUTOFF or more; blank when the second opinion did not run or gave no answer."""
    z = (r or {}).get('second')
    if not z: return [''] * len(FK)
    dis = DISAGREE if z['relevance'] == 0 and (r.get('perplexity_p') or 0) >= PPX_MAYBE_CUTOFF else ''
    return [z['relevance'], 'likely no' if z['relevance'] == 0 else '', z['reason'], dis]


def first_columns(r):
    """The five first-pass tab columns (FPK) of one result; blank when the first model (FIRST_MODEL) gave no answer or did not run."""
    z = (r or {}).get('first')
    return [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['reason']] if z else [''] * len(FPK)


def haiku_columns(r):
    """The five Haiku tab columns (HKR) of one result; blank when Haiku gave no answer."""
    z = (r or {}).get('haiku')
    return [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['reason']] if z else [''] * len(HKR)


def log_line(wd, msg):
    print(msg, flush=True); Path(wd).mkdir(parents=True, exist_ok=True)
    with open(Path(wd) / 'screen_log.txt', 'a', encoding='utf-8') as fh: fh.write(time.strftime('%Y-%m-%d %H:%M:%S ') + msg + '\n')


def screen(papers, workdir, L=None, workers=WORKERS, also_perplexity=None, decider=None):
    """papers: dicts with title, abstract and (ideally) a unique source_id. See the module text: Sonnet 5.5 decides unless the estimated cost is above MAX_SONNET_RUN_USD (then Perplexity decides and Sonnet is not run)."""
    prompt = prompt_text()   # the guard: refuses before any call
    if not papers: return []
    dec = decider or DECIDER   # pird_retro.py passes 'sonnet' (Sonnet 5.5 explains with PIRD-OT; JP 2026-12-17)
    if also_perplexity is None: also_perplexity = '--also-perplexity' in sys.argv or bool(os.environ.get('LIVES_ALSO_PERPLEXITY'))
    ids = _ids(papers); state = lambda p: f"Title: {p['title'].strip()}\nAbstract: {(p.get('abstract') or '').strip()}"
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True); jf = wd / 'jobs.json'; est = len(papers) * COST_PER_PAPER
    started = jf.exists() and 'sonnet' in json.loads(jf.read_text())   # a Sonnet batch already submitted by a stopped run is waited for, not cost-checked again
    sonnet_decides = dec == 'sonnet' and (started or est <= MAX_SONNET_RUN_USD)
    if dec in ('first', 'haiku'):   # JP, 2026-12-21: 'first' = Sonnet 5.6 decides (FIRST_MODEL); 'haiku' = the rule of 2026-12-17 to 2026-12-21. JP, 2026-12-17: Haiku 5.5 decided and Perplexity Decider 1.3 runs beside it on every record (a mixture of models); Perplexity is the fallback when Haiku gives no answer
        fm, fe, fmt, ft, fname = (HAIKU_MODEL, HAIKU_EFFORT, 1000, 'haiku', 'Haiku 5.5') if dec == 'haiku' else (FIRST_MODEL, FIRST_EFFORT, FIRST_MAX_TOKENS, 'first', FIRST_NAME)
        fest = len(papers) * (FIRST_USD_PER_RECORD if ft == 'first' else 0.0002); fstarted = jf.exists() and ft in json.loads(jf.read_text())
        over = ft == 'first' and fest > MAX_FIRST_RUN_USD and not fstarted
        log_line(wd, f'{fname} cost estimate USD {fest:.2f} is above the USD {MAX_FIRST_RUN_USD} cap per batch; Perplexity Decider 1.3 decides this run ({len(papers)} records)' if over else f'{fname} decides this run, Perplexity Decider 1.3 runs beside it and is the fallback ({len(papers)} records)')
        import threading
        box = {'ha': {}}; err = []
        def run_haiku():
            if over: return
            try: box['ha'] = sonnet_answers(papers, ids, workdir, L=L, prompt=prompt, model=fm, effort=fe, tag=ft, max_tokens=fmt)
            except BaseException as e: err.append(e)
        th = threading.Thread(target=run_haiku); th.start()
        pprompt = perplexity_prompt(prompt)
        with ThreadPoolExecutor(workers) as ex: pp = list(ex.map(lambda p: ask_perplexity(state(p), pprompt), papers))
        th.join()
        if err: log_line(wd, f'{fname} batch failed ({str(err[0])[:200]}); Perplexity decides every record of this run')
        out = []; nfb = 0
        for i, (prel, e, *q) in zip(ids, pp):
            z = box['ha'].get(i); pq = q[0] if q else None
            if z: rel, d, who, raised = z['relevance'], decision_of(z['relevance']), ft, False
            else:
                raised = prel == 0 and pq is not None and pq >= PPX_MAYBE_CUTOFF; rel, who = prel, 'perplexity (fallback)'; d = 'maybe' if raised else decision_of(prel); nfb += 1
            out.append({'source_id': i, 'decider': who, 'relevance': rel, 'decision': d, 'perplexity_p': pq, 'raised_by_cutoff': raised, 'sonnet': None, 'haiku': ({k: z.get(k) for k in KEYS} if z and ft == 'haiku' else None), 'first': ({k: z.get(k) for k in KEYS} if z and ft == 'first' else None), 'first_model': fm,
                        'pird': (z.get('pird') if z else None) or None, 'perplexity_run': True, 'perplexity_relevance': prel, 'perplexity_error': e or ''})
        if nfb: log_line(wd, f'{nfb} records had no {fname} answer; Perplexity decided them (fallback)')
        second_opinion(papers, ids, out, workdir, L, prompt)
        with open(wd / 'pird.jsonl', 'a', encoding='utf-8') as fh:
            for i, p, r in zip(ids, papers, out): fh.write(json.dumps({'id': i, 'title': p['title'].strip(), 'decider': r['decider'], 'relevance': r['relevance'], 'decision': r['decision'], 'perplexity_relevance': r['perplexity_relevance'], 'perplexity_p': r['perplexity_p'], **{k: (r['pird'] or {}).get(k, '') for k in SLOTS}}, ensure_ascii=False) + '\n')
        return out
    if dec == 'perplexity': log_line(wd, f'Perplexity Decider 1.3 decides this run ({len(papers)} records; JP, 2026-12-15)')
    elif not sonnet_decides: log_line(wd, f'Sonnet cost estimate ${est:.2f} > ${MAX_SONNET_RUN_USD:g}; Perplexity decides this run')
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
    for i, p, (prel, e, *q) in zip(ids, papers, pp):
        pq = q[0] if q else None; raised = not sonnet_decides and prel == 0 and pq is not None and pq >= PPX_MAYBE_CUTOFF
        z = box['sa'].get(i) if sonnet_decides else None; rel = (z['relevance'] if z else None) if sonnet_decides else prel
        out.append({'source_id': i, 'decider': 'sonnet' if sonnet_decides else 'perplexity', 'relevance': rel, 'decision': 'maybe' if raised else decision_of(rel), 'perplexity_p': pq, 'raised_by_cutoff': raised, 'sonnet': ({k: z.get(k) for k in KEYS} if z else None), 'pird': (z.get('pird') if z else None) or None,
                    'perplexity_run': run_ppx, 'perplexity_relevance': prel if run_ppx else None, 'perplexity_error': (e or '') if run_ppx else ''})
    with open(wd / 'pird.jsonl', 'a', encoding='utf-8') as fh:   # the six slots of every record, blank when there are none
        for i, p, r in zip(ids, papers, out): fh.write(json.dumps({'id': i, 'title': p['title'].strip(), 'decider': r['decider'], 'relevance': r['relevance'], 'decision': r['decision'], 'perplexity_relevance': r['perplexity_relevance'], 'perplexity_p': r['perplexity_p'], **{k: (r['pird'] or {}).get(k, '') for k in SLOTS}}, ensure_ascii=False) + '\n')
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
