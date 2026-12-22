#!/usr/bin/env python3
"""Ask Claude Opus 5.6 for ideas (design advice or search terms), have GPT-6.3 Astra and Gemini 4 Neon check them, and leave the synthesis to a person.
JP, 2026-12-21: Opus 5.6 replaces Fable 5.2 (and Sol) as the model that gives the advice; Astra and Neon each check Opus's answer without seeing
each other's check; no model merges the ideas. A Human Expert verifies and synthesizes them in synthesis.md. Batch API only (half price), so a run
takes minutes to hours. Every call is logged with call_logger.py. Uses the keys in ~/.config/lives-ai-raters/.env.
  python3 design_consult.py --run-id 2026-12-22-design-consult --prompt pipeline/prompts/design-consult-v2.md
  python3 design_consult.py --run-id 2026-12-22-search-terms --prompt pipeline/prompts/search-terms-consult-v1.md --attach pipeline/config/boolean_searches.json
Writes runs/RUN/proposal-<model>.md, check-<model>.md and synthesis.md (the page the person fills in).
Before 2026-12-21: Fable 5.2 and Sol critiqued, then Opus 5.6 and Sonnet 5.6 each wrote an improved plan (design_consult.py.pre-opus56)."""
import argparse, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, llm_batch as L

ap = argparse.ArgumentParser(); ap.add_argument('--run-id', required=True); ap.add_argument('--prompt', required=True)
ap.add_argument('--attach', nargs='*', default=[], help='files appended to the brief, for example the current search strings')
ap.add_argument('--check', default='pipeline/prompts/consult-check-v1.md')
ap.add_argument('--advise', default='claude-opus-5-6'); ap.add_argument('--checkers', default='gpt-6.3-astra,gemini-4-neon')
ap.add_argument('--cap-usd', type=float, default=5.0); a = ap.parse_args()
EFFORT = 'high'; MAX_TOKENS = 16000


def find(p):
    p = Path(p)
    return p if p.is_absolute() or p.exists() else cl.VAULT.parent / p


def run_batch(req, step, prompt_file):
    """Submit one request as a batch, wait, log it and return its text."""
    job = L.submit_batch([req]); (run_dir / f'job-{step}-{req.model}.json').write_text(str(job))
    while L.poll_batch(job) == 'running': time.sleep(30)
    res = L.fetch_batch(job)[req.id]
    if not res.ok: raise RuntimeError(f'{req.model} {step}: {res.err}')
    cl.record(a.run_id, step, req.model, str(prompt_file), effort=EFFORT, tokens_in=res.tin, tokens_out=res.tout, output_text=res.text, harness='API batch', model_version=res.model_version)
    print(f'{step:15s} {req.model:18s} in {res.tin} out {res.tout} ~${L.cost(req.model, res.tin, res.tout, batch=True):.2f} ({res.model_version})', flush=True)
    return res


brief = find(a.prompt).read_text() + ''.join(f'\n\n# Attached file: {p}\n\n```\n{find(p).read_text()}\n```' for p in a.attach)
check_sys = find(a.check).read_text(); checkers = a.checkers.split(',')
run_dir = cl.RUNS / a.run_id; run_dir.mkdir(parents=True, exist_ok=True)
est = L.cost(a.advise, len(brief) // 3, MAX_TOKENS, batch=True) + sum(L.cost(m, (len(brief) + len(check_sys)) // 3 + MAX_TOKENS, MAX_TOKENS, batch=True) for m in checkers)
print(f'worst-case estimate ${est:.2f} (cap ${a.cap_usd:.2f})')
if est > a.cap_usd: sys.exit('over the cost cap; raise --cap-usd only with JP\'s approval')
t0 = datetime.now().astimezone(); print(f'started {t0:%Y-%m-%d %H:%M:%S}')

prop = run_batch(L.Req(f'{a.run_id}__advise', a.advise, brief, effort=EFFORT, max_tokens=MAX_TOKENS), 'consult-advise', a.prompt)
(run_dir / f'proposal-{a.advise}.md').write_text(prop.text)
bundle = f'# (A) The brief\n\n{brief}\n\n# (B) Proposal from {cl.DISPLAY.get(a.advise, a.advise)}\n\n{prop.text}'
with ThreadPoolExecutor(len(checkers)) as ex:
    checks = dict(zip(checkers, ex.map(lambda m: run_batch(L.Req(f'{a.run_id}__check__{m}', m, bundle, system=check_sys, effort=EFFORT, max_tokens=MAX_TOKENS), 'consult-check', a.check), checkers)))
for m, r in checks.items(): (run_dir / f'check-{m}.md').write_text(r.text)

name = lambda m: cl.DISPLAY.get(m, m)
page = [f'> AI use: proposal by {name(a.advise)} ({prop.model_version}); checks by ' + ' and '.join(f'{name(m)} ({r.model_version})' for m, r in checks.items()) +
        f'; batch API, effort {EFFORT}; {t0:%Y-%m-%d}; prompts {a.prompt} and {a.check}; raw answers in calls.jsonl and responses/. Not yet verified by a person.',
        '', f'# Consultation {a.run_id}', '', '## Human synthesis (to fill in)', '',
        'For each idea: keep, change or drop, and why. Mark where the checkers disagree with the proposal or with each other.', '',
        '| # | Idea (from the proposal) | Astra check | Neon check | Decision and reason |', '|---|---|---|---|---|', '| 1 |  |  |  |  |', '',
        f'## Proposal ({name(a.advise)})', '', prop.text, ''] + sum(([f'## Check by {name(m)}', '', r.text, ''] for m, r in checks.items()), [])
(run_dir / 'synthesis.md').write_text('\n'.join(page))
print(f'ended {datetime.now().astimezone():%Y-%m-%d %H:%M:%S}; for the person: {run_dir / "synthesis.md"}')
