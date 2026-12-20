#!/usr/bin/env python3
"""Decision models over the PIRD-OT extractions of the screening sheet (JP asked 2026-12-19: "might decision models run over PIRDOT extractions in each tab").

Until now the decision models (Perplexity Decider 1.3, Liquid d1.3-ultra, Baseten bison; GLiDE runs outside this repo) read the TITLE AND ABSTRACT with the
screening prompt, and the PIRD-OT slots fed only the written rule in pird_decision.py. This script gives the models the extraction itself: the state is the
title plus the six PIRD-OT slots, and the questions are the eligibility criteria of pird_decision.py, one probability question each, plus the 0-3
relevance choice used everywhere else. Nothing here changes the Decision column or the written rule.

  python3 pirdot_decide.py plan [--tab NAME ...]                 reads the tabs (Sheets API, read only), counts the rows with PIRD-OT slots, prints tokens and cost per model; no model call
  python3 pirdot_decide.py run --yes [--models perplexity,liquid,baseten] [--repeats N] [--tab NAME ...] [--limit N] [--cap-usd 5]
                                                                 calls the models (only after JP has approved the run); resumable; answers in WORK/answers.jsonl
  python3 pirdot_decide.py evaluate                              per model and for the vote: agreement with Decision (PIRD-based) and, where JP labelled a row, recall and precision
  python3 pirdot_decide.py staging                               WORK/staging.csv: tab, key, and the new cells (no sheet write)
  python3 pirdot_decide.py write --yes [--tab NAME ...]          writes the new columns BY KEY (picost_guard.plan_writes), then reads them back (picost_guard.read_back); only after JP has approved the write
  python3 pirdot_decide.py selftest                              offline checks of the state text, the decision rule and the write plan

Write safety (2026-12-19, PICOST lesson): every cell is placed by the row's key (never by row position); a key that is missing or repeated refuses the
whole tab; a row whose PIRD-OT slots changed since the run is skipped and listed; after the write the tab is read again and every written cell is compared.
New columns go at the end of each tab, named as in NEW_COLS, so a second write finds them by name.
Keys: ~/.config/lives-ai-raters/.env (decision-model keys and GOOGLE_SERVICE_ACCOUNT_FILE), never printed.
Work directory: ~/.cache/lives-bench/screening/pirdot_decide/"""
import argparse, collections, csv, hashlib, json, os, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

WORK = Path.home() / '.cache/lives-bench/screening/pirdot_decide'
SLOTS = ('P', 'I', 'R', 'D', 'O', 'T')
SLOT_NAMES = {'P': 'Population (research outputs the AI was run on)', 'I': 'Index test (the AI system)', 'R': 'Reference test (what the AI is compared with)',
              'D': 'Diagnosis of interest (the judgement the AI makes)', 'O': 'Outcome (measures and values reported)', 'T': 'Timeframe'}

# Tabs that hold PIRD-OT slots on 2026-12-19 (checked by reading every tab header). Column names differ between tabs, so each tab lists its own.
# key: the column that identifies a row; label: JP's yes/no column, when the tab has one; rule: the written-rule decision column, when there is one.
_PIRD_A = {'P': 'PIRD-OT: Population', 'I': 'PIRD-OT: Index test', 'R': 'PIRD-OT: Reference test', 'D': 'PIRD-OT: Diagnosis of interest', 'O': 'PIRD-OT: Outcome', 'T': 'PIRD-OT: Timeframe'}
TABS = {
    'Screening evidence (PIRD-OT)': {'key': 'Source id', 'title': 'Title', 'slots': {'P': 'P: Population', 'I': 'I: Index test', 'R': 'R: Reference test', 'D': 'D: Diagnosis of interest', 'O': 'O: Outcome', 'T': 'T: Timeframe'}, 'label': None, 'rule': None},
    'Candidates by source: Open Research Europe (all years)': {'key': 'Source id', 'title': 'Title', 'slots': _PIRD_A, 'label': 'JP: relevant? (yes/no)', 'rule': 'Decision (PIRD-based)'},
    'Candidates by source: MetaArXiv (all years)': {'key': 'Source id', 'title': 'Title', 'slots': _PIRD_A, 'label': 'JP: relevant? (yes/no)', 'rule': None},
    'embedded-first-arxiv': {'key': 'arXiv id', 'title': 'Title', 'slots': {k: f'PIRD-OT {k}' for k in SLOTS}, 'label': 'JP: relevant? (yes/no)', 'rule': 'Decision (PIRD-based)'},
    'serendipitious-hits': {'key': 'Record ID', 'title': 'Title', 'slots': _PIRD_A, 'label': 'JP: relevant? (yes/no)', 'rule': 'Decision (PIRD-based)'},
    'Candidates Elicit 2026-11-24 (ranked)': {'key': 'DOI', 'title': 'Title', 'slots': {'P': 'P: Population', 'I': 'I: Index test (task type first)', 'R': 'R: Reference test', 'D': 'D: Diagnosis of interest'}, 'label': 'JP: relevant? (yes/no)', 'rule': None},
}

# The criteria of pird_decision.py, asked one at a time (probability that the answer is yes).
QUESTIONS = {
    'ai_index': 'Is the Index test (I) an AI system, such as a large language model, a pretrained language model or an agent built on one, whose output is being tested?',
    'research_report': 'Is the Population (P) made of scholarly research reports (abstracts, preprints, manuscripts, journal articles, conference papers, theses, trial or study reports), and not of code, proofs, grant proposals, student essays, peer review reports alone, ideas, datasets or other material?',
    'quality_judgement': 'Is the Diagnosis of interest (D) a judgement of the quality, validity or correctness of those research reports (for example peer review, risk of bias, reporting-guideline compliance, error detection, replicability), and not finding, screening, extracting from or summarising papers?',
    'reference_standard': 'Is the AI output compared with a reference test (R): human experts, reviewer scores, editorial decisions, inserted errors or another reference standard?',
    'quantitative_outcome': 'Does the Outcome (O) report a quantitative accuracy, agreement, consistency, time or cost measure for the AI against that reference?',
}
RELEVANCE = ('Taken together, how likely is it that this study is a benchmarking experiment of AI evaluating scholarly research reports? '
             '0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible.')
REL_OPTIONS = {'0': 'clearly not eligible', '1': 'unlikely', '2': 'possible', '3': 'likely eligible'}
QSHA = hashlib.sha256(json.dumps([QUESTIONS, RELEVANCE], sort_keys=True).encode()).hexdigest()[:8]   # written next to every answer, so a changed question shows up

NEW_COLS = ['PIRD-OT decision models: decision (vote)', 'PIRD-OT decision models: votes', 'PIRD-OT decision models: weakest criterion', 'PIRD-OT decision models: question set']
EST_TOKENS = 520        # input tokens per call: title and slots average 494 characters on the Screening evidence tab (p95 865), plus about 380 tokens of questions
PRICE_PER_M = {'perplexity': 0.02, 'liquid': 0.042, 'baseten': 0.10}   # decision_models.PRICE_PER_M, list prices of 2026-11-23/27
WORKERS = 6


def state_text(title, slots):
    """The text a decision model reads: the title and the PIRD-OT slots, nothing else (so the models judge the extraction, not the abstract)."""
    lines = [f'Title: {(title or "").strip()}', 'PIRD-OT extraction from the title and abstract:']
    for k in SLOTS:
        if k in slots: lines.append(f'{k}, {SLOT_NAMES[k]}: {(slots.get(k) or "").strip() or "Not reported"}')
    return '\n'.join(lines)


def questions():
    import decision_models as dm
    q = {k: dm.noul(v) for k, v in QUESTIONS.items()}; q['relevance'] = dm.choice(RELEVANCE, REL_OPTIONS); return q


def model_decision(p):
    """include / maybe / exclude from one model's five probabilities, mirroring pird_decision.decide: every criterion must hold for include;
    no AI, no research report or no quality judgement excludes; no reference AND no quantitative outcome excludes; anything else is maybe."""
    if not p or any(p.get(k) is None for k in QUESTIONS): return 'ERROR', None
    weakest = min(QUESTIONS, key=lambda k: p[k])
    if all(p[k] >= 0.5 for k in QUESTIONS): return 'include', weakest
    if min(p['ai_index'], p['research_report'], p['quality_judgement']) < 0.2: return 'exclude', weakest
    if p['reference_standard'] < 0.2 and p['quantitative_outcome'] < 0.2: return 'exclude', weakest
    return 'maybe', weakest


def vote(decisions):
    """Majority of the models that answered; a tie or no majority is maybe; no answer at all is ERROR."""
    d = [x for x in decisions if x != 'ERROR']
    if not d: return 'ERROR'
    c = collections.Counter(d).most_common(); return c[0][0] if c[0][1] * 2 > len(d) else 'maybe'


def slot_hash(title, slots): return hashlib.sha256(state_text(title, slots).encode()).hexdigest()[:12]


# ---------- reading the sheet ----------
def read_tabs(names):
    import sheets_push as SP
    SP.load_env(); sh = SP.Sheet(SP.session()); out = {}
    for t in names:
        v = sh.get(f"'{t}'!A1:ZZ60000"); out[t] = (v[0], [r + [''] * (len(v[0]) - len(r)) for r in v[1:]])
    return sh, out


def records(tab, head, rows):
    cfg = TABS[tab]; ix = {c: head.index(c) for c in [cfg['key'], cfg['title'], *cfg['slots'].values()] + [x for x in (cfg['label'], cfg['rule']) if x] if c in head}
    missing = [c for c in [cfg['key'], cfg['title'], *cfg['slots'].values()] if c not in ix]
    if missing: raise SystemExit(f'{tab}: columns not found {missing}; the tab changed, so nothing is read from it')
    out = []
    for r in rows:
        slots = {k: r[ix[c]] for k, c in cfg['slots'].items()}
        if not r[ix[cfg['key']]].strip() or not any(v.strip() for v in slots.values()): continue   # no key or no extraction: not sent
        out.append({'tab': tab, 'key': r[ix[cfg['key']]].strip(), 'title': r[ix[cfg['title']]], 'slots': slots, 'hash': slot_hash(r[ix[cfg['title']]], slots),
                    'label': r[ix[cfg['label']]].strip().lower() if cfg['label'] in ix else '', 'rule': r[ix[cfg['rule']]].strip() if cfg['rule'] in ix else ''})
    return out


def plan(tabs):
    _, data = read_tabs(tabs); tot = 0
    for t in tabs:
        rec = records(t, *data[t]); keys = collections.Counter(r['key'] for r in rec); dup = [k for k, n in keys.items() if n > 1]
        print(f'{t}: {len(rec)} rows with PIRD-OT slots' + (f'; {len(dup)} repeated keys (write by key would be refused), e.g. {dup[:3]}' if dup else '')); tot += len(rec)
    print(f'total {tot} rows; questions {QSHA}; about {EST_TOKENS} input tokens per call')
    for m, p in PRICE_PER_M.items(): print(f'  {m}: one pass about USD {tot * EST_TOKENS * p / 1e6:.2f}')
    print(f'  all three models, one pass: about USD {tot * EST_TOKENS * sum(PRICE_PER_M.values()) / 1e6:.2f}; three passes: about USD {3 * tot * EST_TOKENS * sum(PRICE_PER_M.values()) / 1e6:.2f}')


# ---------- calling the models ----------
def run(tabs, models, repeats, limit, cap):
    import decision_models as dm
    os.environ.setdefault('LIVES_NO_PROBE', '1'); dm.load_env()
    miss = dm.missing_keys(models)
    if miss: raise SystemExit(f'missing keys: {miss}')
    WORK.mkdir(parents=True, exist_ok=True); _, data = read_tabs(tabs)
    rec = [r for t in tabs for r in records(t, *data[t])][: limit or None]
    est = len(rec) * repeats * EST_TOKENS * sum(PRICE_PER_M[m] for m in models) / 1e6
    if est > cap: raise SystemExit(f'estimate USD {est:.2f} is above the cap USD {cap}; nothing was called')
    (WORK / 'records.json').write_text(json.dumps(rec, ensure_ascii=False))
    ans = WORK / 'answers.jsonl'; done = set()
    if ans.exists():
        for l in ans.read_text().splitlines():
            a = json.loads(l); done.add((a['tab'], a['key'], a['hash'], a['model'], a['repeat'], a['qsha']))
    jobs = [(r, m, k) for r in rec for m in models for k in range(1, repeats + 1) if (r['tab'], r['key'], r['hash'], m, k, QSHA) not in done]
    print(f'{len(rec)} rows, {len(jobs)} calls to make ({len(done)} already answered), estimate USD {est:.2f}'); lock = threading.Lock(); qs = questions()

    def one(job):
        r, m, k = job; res, err = dm.decide(m, state_text(r['title'], r['slots']), qs); p = {}; rel = None
        if res:
            a = res.get('answers') or {}
            for q in QUESTIONS:
                try: p[q] = float(a[q]['noul'])
                except (KeyError, TypeError, ValueError): p[q] = None
            try: rel = int(a['relevance']['choice'])
            except (KeyError, TypeError, ValueError): rel = None
        line = {'tab': r['tab'], 'key': r['key'], 'hash': r['hash'], 'model': m, 'repeat': k, 'qsha': QSHA, 'p': p, 'relevance': rel, 'error': err, 'usage': (res or {}).get('usage')}
        with lock:
            with ans.open('a') as fh: fh.write(json.dumps(line, ensure_ascii=False) + '\n')
    with ThreadPoolExecutor(WORKERS) as ex: list(ex.map(one, jobs))
    print('done; answers in', ans)


def combined():
    """{(tab, key): {'hash', 'models': {model: decision}, 'weakest': ..., 'vote': ...}} from the answers (mean probability over repeats per model)."""
    acc = collections.defaultdict(lambda: collections.defaultdict(list)); hashes = {}
    for l in (WORK / 'answers.jsonl').read_text().splitlines():
        a = json.loads(l)
        if a['qsha'] != QSHA: continue
        acc[(a['tab'], a['key'])][a['model']].append(a['p']); hashes[(a['tab'], a['key'])] = a['hash']
    out = {}
    for k, per in acc.items():
        dec = {}; weak = collections.Counter()
        for m, ps in per.items():
            ok = [p for p in ps if p and all(p.get(q) is not None for q in QUESTIONS)]
            mean = {q: sum(p[q] for p in ok) / len(ok) for q in QUESTIONS} if ok else None
            dec[m], w = model_decision(mean)
            if w: weak[w] += 1
        out[k] = {'hash': hashes[k], 'models': dec, 'weakest': weak.most_common(1)[0][0] if weak else '', 'vote': vote(list(dec.values()))}
    return out


def evaluate():
    rec = {(r['tab'], r['key']): r for r in json.loads((WORK / 'records.json').read_text())}; c = combined()
    models = sorted({m for v in c.values() for m in v['models']}) + ['vote']
    for m in models:
        agree = n = tp = fn = fp = 0
        for k, v in c.items():
            d = v['vote'] if m == 'vote' else v['models'].get(m)
            if d in (None, 'ERROR'): continue
            r = rec.get(k) or {}
            if r.get('rule') in ('include', 'maybe', 'exclude'): n += 1; agree += (r['rule'] == d)
            kept = d in ('include', 'maybe')
            if r.get('label') == 'yes': tp += kept; fn += (not kept)
            elif r.get('label') == 'no': fp += kept
        rec_ = f'{tp / (tp + fn):.2f}' if tp + fn else 'n/a'; prec = f'{tp / (tp + fp):.2f}' if tp + fp else 'n/a'
        print(f'{m}: agrees with the written rule on {agree} of {n}; JP labels: recall {rec_} ({tp} of {tp + fn}), precision {prec}')


def staging():
    c = combined(); p = WORK / 'staging.csv'
    with p.open('w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['tab', 'key', 'hash'] + NEW_COLS)
        for (t, k), v in sorted(c.items()): w.writerow([t, k, v['hash'], *cells(v)])
    print('wrote', p, len(c), 'rows')


def cells(v): return [v['vote'], '; '.join(f'{m} {d}' for m, d in sorted(v['models'].items())), v['weakest'], QSHA]


# ---------- writing by key ----------
def write(tabs):
    import picost_guard as G, sheets_push as SP
    c = combined(); sh, data = read_tabs(tabs)
    for t in tabs:
        head, rows = data[t]; cfg = TABS[t]; cur = {r['key']: r['hash'] for r in records(t, head, rows)}
        mine = {k: v for (tt, k), v in c.items() if tt == t}
        stale = [k for k, v in mine.items() if cur.get(k) != v['hash']]
        if stale: print(f'{t}: {len(stale)} rows skipped because their PIRD-OT slots changed since the run (or the row is gone), e.g. {stale[:3]}')
        todo = {k: v for k, v in mine.items() if k not in stale}
        if not todo: print(f'{t}: nothing to write'); continue
        add = [h for h in NEW_COLS if h not in head]
        if add:   # header cells first, at the end of the row; the grid gets the extra columns first, because a values write past the grid is refused
            start = len(head)
            grid = next(x['properties'] for x in sh.S.get(SP.API, params={'fields': 'sheets.properties(sheetId,title,gridProperties.columnCount)'}).json()['sheets'] if x['properties']['title'] == t)
            short = start + len(add) - grid['gridProperties']['columnCount']
            if short > 0: sh.batch([{'appendDimension': {'sheetId': grid['sheetId'], 'dimension': 'COLUMNS', 'length': short}}])
            rng = f"'{t}'!{SP.col(start)}1:{SP.col(start + len(add) - 1)}1"
            r = sh.S.put(f"{SP.API}/values/{SP.quote(rng, safe='')}", params={'valueInputOption': 'RAW'}, json={'values': [add]}); r.raise_for_status()
            head = head + add; rows = [x + [''] * len(add) for x in rows]
        ix = G.index_by_key(head, rows, [cfg['key']])   # refuses the whole tab on a repeated key
        ups = [{'key': (k,), 'col': h, 'old': rows[ix[(k,)] - 2][head.index(h)], 'new': val}
               for k, v in todo.items() for h, val in zip(NEW_COLS, cells(v))]
        plan_ = G.plan_writes(head, rows, [cfg['key']], ups)   # refuses the whole tab on a missing key or a cell that changed since it was read
        body = [{'range': f"'{t}'!{SP.col(ci)}{ri}", 'values': [[val]]} for ri, ci, val in plan_]
        for i in range(0, len(body), 500):
            r = sh.S.post(f'{SP.API}/values:batchUpdate', json={'valueInputOption': 'RAW', 'data': body[i:i + 500]}); r.raise_for_status()
        h2, rows2 = read_tabs([t])[1][t]; bad = G.read_back(h2, rows2, [cfg['key']], ups)
        print(f'{t}: wrote {len(plan_)} cells for {len(todo)} rows; read back: ' + ('all match' if not bad else f'{len(bad)} cells differ, e.g. {bad[:3]}'))
        if bad: raise SystemExit('read-back failed; stop and check the tab')


def selftest():
    s = state_text('T', {'P': 'manuscripts', 'I': 'GPT-4', 'R': '', 'D': 'risk of bias', 'O': 'kappa 0.4', 'T': 'Not reported'})
    assert 'R, Reference test (what the AI is compared with): Not reported' in s and s.startswith('Title: T')
    hi = {q: 0.9 for q in QUESTIONS}
    assert model_decision(hi)[0] == 'include'
    assert model_decision({**hi, 'research_report': 0.1})[0] == 'exclude'
    assert model_decision({**hi, 'reference_standard': 0.1, 'quantitative_outcome': 0.1})[0] == 'exclude'
    assert model_decision({**hi, 'quantitative_outcome': 0.3}) == ('maybe', 'quantitative_outcome')
    assert model_decision(None)[0] == 'ERROR'
    assert vote(['include', 'include', 'exclude']) == 'include' and vote(['include', 'exclude']) == 'maybe' and vote(['ERROR']) == 'ERROR'
    import picost_guard as G
    head = ['Source id', 'X']; rows = [['a', ''], ['b', '']]
    assert G.plan_writes(head, rows, ['Source id'], [{'key': ('b',), 'col': 'X', 'old': '', 'new': 'include'}]) == [(3, 1, 'include')]
    try: G.plan_writes(head, rows + [['a', '']], ['Source id'], [{'key': ('a',), 'col': 'X', 'new': 'y'}]); raise AssertionError('repeated key not refused')
    except ValueError: pass
    print('selftest ok; question set', QSHA)


def main(argv):
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['plan', 'run', 'evaluate', 'staging', 'write', 'selftest'])
    ap.add_argument('--tab', action='append'); ap.add_argument('--models', default='perplexity,liquid,baseten'); ap.add_argument('--repeats', type=int, default=1)
    ap.add_argument('--limit', type=int); ap.add_argument('--cap-usd', type=float, default=5.0); ap.add_argument('--yes', action='store_true')
    a = ap.parse_args(argv); tabs = a.tab or list(TABS)
    unknown = [t for t in tabs if t not in TABS]
    if unknown: raise SystemExit(f'unknown tabs {unknown}; known: {list(TABS)}')
    if a.cmd in ('run', 'write') and not a.yes: raise SystemExit(f'{a.cmd} needs --yes (JP approves model calls and sheet writes)')
    {'plan': lambda: plan(tabs), 'run': lambda: run(tabs, a.models.split(','), a.repeats, a.limit, a.cap_usd), 'evaluate': evaluate, 'staging': staging,
     'write': lambda: write(tabs), 'selftest': selftest}[a.cmd]()


if __name__ == '__main__':
    main(sys.argv[1:])
