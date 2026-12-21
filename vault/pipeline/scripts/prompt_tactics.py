#!/usr/bin/env python3
"""Code the 11 prompting tactics for every current source (JP, 2026-12-21; plan in docs/plans/prompting-across-sources.md).

Two raters (Gemini 4 Neon, Claude Opus 5.5 at medium effort) code each source from what its SRC page already holds:
TRIPOD-LLM rows 9a (prompt design), 6c (inference settings) and 6d (output), the full quotes behind them, and the
Methods section. GPT-6.2 Sol settles only the tactics where the two disagree. A "used" needs a verbatim quote; a quote
that can't be found in the paper's PDF (PyMuPDF), or in the SRC page's own quotes when the PDF is not on this machine,
becomes "not reported".

  python3 prompt_tactics.py --estimate          token and cost estimate, no calls
  python3 prompt_tactics.py --pilot             5 sources, including the 4 that were hand coded, plus a comparison
  python3 prompt_tactics.py --all               every current source not yet coded (33 on 2026-12-21)
  options: --batch (Anthropic/OpenAI/Gemini batch mode, about half price, up to 24 h), --cap USD (default 10)

Writes lib/promptTactics.generated.json (the Prompts page reads it once it holds every current source) and
pipeline/runs/prompt-tactics/<run>/ with each rater's answer, the settled coding and spot-check.csv: three sources per
batch for JP to check. An error JP marks there stops the next batch (as in spot check A).
Keys come from ~/.config/lives-ai-raters/.env through llm_batch; they are never printed."""
import argparse, csv, json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import llm_batch as lb, signals_common as sc

VAULT = sc.VAULT
REPO = VAULT.parent
OUT_JSON = REPO / 'lib' / 'promptTactics.generated.json'
RUNS = VAULT / 'pipeline' / 'runs' / 'prompt-tactics'
GRAPH = REPO / 'lib' / 'graph-data.generated.json'
RATERS = [('gemini-4-neon', 'high'), ('claude-opus-5-5', 'medium')]
JUDGE = ('gpt-6.2-sol', 'medium')
TACTICS = {
    'zero': 'Zero-shot: the prompt gives no worked example.',
    'one': 'One-shot: the prompt gives exactly one worked example.',
    'few': 'Few-shot: the prompt gives two or more worked examples.',
    'inputIter': 'Input type iterated: the study varies what is given to the model (abstract vs full text, with or without figures, etc.) as a condition.',
    'outputIter': 'Output type iterated: the study varies the requested output format (score vs label vs free text, etc.) as a condition.',
    'role': 'Role playing: the prompt tells the model to act as a person or expert ("You are a reviewer...").',
    'proc': 'Detailed procedure: the prompt spells out steps, criteria or a checklist to follow.',
    'iter': 'Iterations: the same prompt is run more than once per item (repeats, self-consistency, multiple samples).',
    'temp': 'Temperature specified: the paper states the sampling temperature.',
    'reason': 'Reasoning / thinking model: a reasoning model or explicit chain-of-thought / thinking mode is used.',
    'rag': 'Retrieval-augmented: documents or search results are retrieved and added to the prompt.',
}
PILOT_FIXED = 4   # the pilot always includes the sources that were hand coded, so the two codings can be compared
PER_BATCH_SPOT = 3
SCHEMA = {
    'type': 'object', 'additionalProperties': False,
    'required': ['tactics', 'temperature', 'prompt', 'reading'],
    'properties': {
        'tactics': {'type': 'object', 'additionalProperties': False, 'required': list(TACTICS),
                    'properties': {k: {'type': 'object', 'additionalProperties': False, 'required': ['used', 'quote', 'locator'],
                                       'properties': {'used': {'type': 'boolean'}, 'quote': {'type': 'string'}, 'locator': {'type': 'string'}}}
                                   for k in TACTICS}},
        'temperature': {'type': ['string', 'null']},
        'prompt': {'type': 'string'},
        'reading': {'type': 'string'},
    },
}
SYSTEM = ('You code how a research paper prompted large language models. Use only the text given. For each tactic, set used=true only '
          'when the text states it, and copy one short verbatim quote (under 300 characters) and its locator (section, page) that shows it. '
          'Otherwise used=false with an empty quote: not stated counts as not used. temperature is the value as written, or null. '
          'prompt is the most complete verbatim prompt text given, or "". reading is one or two plain sentences on what the coding turns on. '
          'Answer with JSON only, matching the schema.')


def sources():
    """Current SRC nodes from the built graph: id, citekey, author label, year."""
    g = json.loads(GRAPH.read_text(encoding='utf-8')); out = []
    for n in g['nodes']:
        if n['type'] != 'SRC': continue
        ex = n.get('extras') or {}; ck = ex.get('citekey') or n.get('filename')
        names = [x.get('family', '') for x in ex.get('apaAuthors') or [] if isinstance(x, dict)]
        author = (names[0] + (' et al.' if len(names) > 2 else f' & {names[1]}' if len(names) == 2 else '')) if names else ck
        yr = str(ex.get('apaYear') or '')
        out.append({'srcId': n['id'], 'citekey': ck, 'author': author, 'year': int(yr) if yr.isdigit() else None})
    return sorted(out, key=lambda s: s['srcId'])


def page_inputs(ck):
    """The text a rater sees: TRIPOD 9a, 6c, 6d (with their full quotes) and the Methods section."""
    p = sc.SRC_DIR / f'{ck}.md'; t = p.read_text(encoding='utf-8')
    rows = [r for r in sc.parse_table(sc.section(t, 'TRIPOD-LLM reporting'), 'TRIPOD', ck) if r['row'] in ('9a', '9b', '6c', '6d')]
    full = {}
    for line in t.splitlines():   # the S-xx evidence table carries each quote in full
        m = re.match(r'^\|\s*S-\d+\s*\|\s*(9a|9b|6c|6d):', line)
        if m: full.setdefault(m.group(1), []).append(re.sub(r'\[\[[^\]]+\]\]', '', line))
    m = re.search(r'^### 🔬 Methods\s*\n(.*?)(?=^### |\Z)', t, re.M | re.S)
    methods = re.sub(r'<span class="cite" data-cite="([^"]+)">\d+</span>', r' [\1]', m.group(1) if m else '')
    methods = re.sub(r'^>.*$', '', methods, flags=re.M)   # drop screenshot callouts
    parts = [f'TRIPOD {r["row"]} ({r["item"]}): {r["rating"]}. {r["quote"]} [{r["locator"]}]' for r in rows]
    parts += [f'Full quotes for {k}: ' + ' / '.join(v) for k, v in full.items()]
    return '\n'.join(parts) + '\n\nMETHODS\n' + methods.strip(), t


def prompt_for(src, text):
    return (f'Paper: {src["author"]} {src["year"] or ""} ({src["srcId"]}).\n\nTactics:\n' + '\n'.join(f'- {k}: {v}' for k, v in TACTICS.items())
            + f'\n\nJSON schema:\n{json.dumps(SCHEMA)}\n\nTEXT\n{text}')


def _norm(s): return re.sub(r'\W+', ' ', s or '').lower().strip()


def pdf_text(ck):
    try:
        import fitz, pdf_dirs
        p = pdf_dirs.find_pdf(VAULT, ck)
        return ' '.join(pg.get_text() for pg in fitz.open(p)) if p else ''
    except Exception:
        return ''


def quote_found(q, haystacks):
    q = _norm(q)
    return bool(q) and any(q[:160] in h for h in haystacks)


def parse(res):
    if not res.ok: return None
    m = re.search(r'\{.*\}', res.text, re.S)
    try: return json.loads(m.group(0)) if m else None
    except json.JSONDecodeError: return None


def run_calls(reqs, batch):
    if not batch: return lb.run_standard(reqs)
    jobs = {}
    for model in {r.model for r in reqs}: jobs[model] = lb.submit_batch([r for r in reqs if r.model == model])
    out = {}
    for model, job in jobs.items():
        while not lb.poll_batch(job): time.sleep(60)
        out.update(lb.fetch_batch(job))
    return out


def spend(results, batch):
    return sum(lb.cost(k.split('|')[1], r.tin, r.tout, batch) for k, r in results.items() if r.ok)


def estimate(srcs):
    tin = sum(len(prompt_for(s, page_inputs(s['citekey'])[0])) // 4 + len(SYSTEM) // 4 for s in srcs); tout = 1500 * len(srcs)
    usd = sum(lb.cost(m, tin, tout) for m, _ in RATERS) + lb.cost(JUDGE[0], tin * 0.3, tout * 0.3)
    return tin, usd


def code(srcs, args, run_dir):
    texts = {s['srcId']: page_inputs(s['citekey']) for s in srcs}
    reqs = [lb.Req(id=f'{s["srcId"]}|{m}', model=m, text=prompt_for(s, texts[s['srcId']][0]), system=SYSTEM, effort=e, max_tokens=4000, schema=SCHEMA if m.startswith('claude') else None)
            for s in srcs for m, e in RATERS]
    res = run_calls(reqs, args.batch); used_usd = spend(res, args.batch)
    (run_dir / 'raters.jsonl').write_text('\n'.join(json.dumps({'id': k, 'ok': r.ok, 'text': r.text, 'err': r.err, 'model_version': r.model_version}) for k, r in res.items()), encoding='utf-8')
    if used_usd > args.cap: sys.exit(f'Stopped: raters cost USD {used_usd:.2f}, over the USD {args.cap} cap. Nothing written.')
    answers = {s['srcId']: [parse(res.get(f'{s["srcId"]}|{m}')) for m, _ in RATERS] for s in srcs}
    disputes = []
    for s in srcs:
        a, b = answers[s['srcId']]
        if a and b:
            diff = [k for k in TACTICS if a['tactics'][k]['used'] != b['tactics'][k]['used']]
            if diff: disputes.append((s, diff))
    jreqs = [lb.Req(id=f'{s["srcId"]}|{JUDGE[0]}', model=JUDGE[0], effort=JUDGE[1], max_tokens=3000, system=SYSTEM,
                    text=prompt_for(s, texts[s['srcId']][0]) + f'\n\nTwo raters disagree on: {", ".join(diff)}. Code every tactic; the others will be taken from the raters.')
             for s, diff in disputes]
    jres = run_calls(jreqs, args.batch) if jreqs else {}
    used_usd += spend(jres, args.batch)
    if used_usd > args.cap: sys.exit(f'Stopped: run cost USD {used_usd:.2f}, over the USD {args.cap} cap. Nothing written.')
    coded = []
    for s in srcs:
        a, b = answers[s['srcId']]; j = parse(jres.get(f'{s["srcId"]}|{JUDGE[0]}')) if jres else None
        if not (a and b): coded.append({**s, 'error': 'a rater gave no usable answer; needs a person'}); continue
        page = texts[s['srcId']][1]; hay = [_norm(page), _norm(pdf_text(s['citekey']))]
        tactics, quotes = [], {}
        for k in TACTICS:
            pick = a['tactics'][k] if a['tactics'][k]['used'] == b['tactics'][k]['used'] else (j or a)['tactics'][k]
            if pick['used'] and quote_found(pick['quote'], hay): tactics.append(k); quotes[k] = {'quote': pick['quote'], 'locator': pick['locator']}
        temp = (j or a).get('temperature') if 'temp' in tactics else None
        coded.append({**s, 'tactics': tactics, 'temperature': temp, 'prompt': a.get('prompt') or b.get('prompt') or '',
                      'reading': a.get('reading', ''), 'quotes': quotes, 'settled': [k for d, diff in disputes if d['srcId'] == s['srcId'] for k in diff]})
    (run_dir / 'coded.json').write_text(json.dumps(coded, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'Coded {len(coded)} sources, {len(disputes)} settled by {JUDGE[0]}; cost about USD {used_usd:.2f}.')
    return coded, used_usd


def spot_sheet(coded, run_dir):
    """Three sources per batch for JP: the one with most settled disagreements, the one with fewest tactics, and one more."""
    ok = [c for c in coded if 'tactics' in c]
    pick = sorted(ok, key=lambda c: -len(c['settled']))[:1] + sorted(ok, key=lambda c: len(c['tactics']))[:1]
    pick += [c for c in ok if c not in pick][:PER_BATCH_SPOT - len(pick)]
    with open(run_dir / 'spot-check.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['srcId', 'author', 'year', 'tactics', 'settled_by_judge', 'quotes', 'JP: correct? (yes / error + note)'])
        for c in pick: w.writerow([c['srcId'], c['author'], c['year'], ', '.join(c['tactics']), ', '.join(c['settled']), json.dumps(c['quotes'], ensure_ascii=False), ''])
    return pick


def merge_out(coded):
    cur = json.loads(OUT_JSON.read_text(encoding='utf-8')) if OUT_JSON.exists() else []
    by = {c['srcId']: c for c in cur}
    for c in coded:
        if 'tactics' in c: by[c['srcId']] = {k: c[k] for k in ('srcId', 'author', 'year', 'tactics', 'temperature', 'prompt', 'reading', 'quotes')}
    OUT_JSON.write_text(json.dumps(sorted(by.values(), key=lambda c: c['srcId']), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def compare_hand(coded):
    """Pilot: agreement with the hand coding in lib/promptTactics.ts for the sources both cover."""
    ts = (REPO / 'lib' / 'promptTactics.ts').read_text(encoding='utf-8')
    hand = {m.group(1): set(re.findall(r'"(\w+)"', m.group(2))) for m in re.finditer(r'"srcId": "(SRC-\d+)",.*?"tactics": \[(.*?)\]', ts, re.S)}
    lines = []
    for c in coded:
        if c['srcId'] in hand and 'tactics' in c:
            h, m = hand[c['srcId']], set(c['tactics'])
            lines.append(f'{c["srcId"]}: agree on {11 - len(h ^ m)}/11; hand only {sorted(h - m)}, models only {sorted(m - h)}')
    return lines


def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--estimate', action='store_true'); g.add_argument('--pilot', action='store_true'); g.add_argument('--all', action='store_true')
    ap.add_argument('--batch', action='store_true'); ap.add_argument('--cap', type=float, default=10.0); args = ap.parse_args()
    srcs = sources()
    done = {c['srcId'] for c in json.loads(OUT_JSON.read_text(encoding='utf-8'))} if OUT_JSON.exists() else set()
    if args.estimate:
        tin, usd = estimate(srcs); print(f'{len(srcs)} sources, about {tin:,} input tokens per rater; about USD {usd:.2f} at list prices, half that with --batch.'); return
    ts = (REPO / 'lib' / 'promptTactics.ts').read_text(encoding='utf-8'); hand = set(re.findall(r'"srcId": "(SRC-\d+)"', ts))
    if args.pilot: todo = [s for s in srcs if s['srcId'] in hand][:PILOT_FIXED]; todo += [s for s in srcs if s not in todo][:5 - len(todo)]
    else: todo = [s for s in srcs if s['srcId'] not in done]
    if not todo: print('Every current source is already coded.'); return
    run_dir = RUNS / time.strftime('%Y%m%d_%H%M%S'); run_dir.mkdir(parents=True, exist_ok=True)
    coded, _ = code(todo, args, run_dir); merge_out(coded); pick = spot_sheet(coded, run_dir)
    if args.pilot:
        for line in compare_hand(coded): print(line)
    print('Spot-check these three in', run_dir / 'spot-check.csv', ':', ', '.join(f'{c["srcId"]} ({c["author"]})' for c in pick))


if __name__ == '__main__':
    main()
