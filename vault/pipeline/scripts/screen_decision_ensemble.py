#!/usr/bin/env python3
"""EXPERIMENT, not the screening rule: the rule is screen_core.screen (JP, 2026-12-04: Perplexity pplx-decider-v1.3 alone decides; Sonnet 5.5 is consulted). This script only compares decision models on JP's labelled Elicit records; it reads the prompt through screen_core.PROMPT_FILE.
Three decision models screen title + abstract with the SAME prompt as Sonnet 5.5 (JP, 2026-12-04), so Sonnet 5.5 can be contrasted with them.
Models: decision_models.MODELS (perplexity pplx-decider-v1.3, liquid d1.3-ultra, baseten bison). The prompt file (screen_core.PROMPT_FILE = config/screen_prompt_2026-12-04.txt) is sent as the
instructions of ONE choice question, 'relevance', with the options 0 to 3. A decision model returns only the chosen option and its probabilities, so the other JSON keys of the
Sonnet prompt (ai, research_objects, benchmark, study_type, output_evaluated, quantitative_agreement, reason) are LOST; only relevance is asked.
Per model: decision include = relevance 2 or 3, maybe = 1, exclude = 0. Combined two ways: mean relevance (include when mean >= 1.5) and majority vote of the decisions
(no majority = maybe). A model with no answer after the retries and one more try is ERROR for that model; ERROR models are left out of the mean and the vote.
  python3 screen_decision_ensemble.py                    dry run: lists the records, the models and the cost estimate; no API call
  python3 screen_decision_ensemble.py --run              calls the APIs, writes the CSV (default ~/.cache/lives-bench/screening/llm_elicit_labels/ensemble_rerun_2026-12-04.csv)
  --repeats N (default 1): each model answers every record N separate times (columns perplexity_r1, perplexity_r2, ...; model mean in <model>_mean)
  python3 screen_decision_ensemble.py --evaluate [--out CSV]   reads the CSV and prints per-run and averaged precision, recall, F1, kappa, dropped JP-no, run-to-run consistency and the ensembles (Sonnet columns sonnet55_old and sonnet55_new, when present, are evaluated too)
Default records: JP's labelled Elicit records dated 2023 or later (llm_elicit_labels/records.json + years.json). Keys: ~/.config/lives-ai-raters/.env, never printed."""
import argparse, collections, csv, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ.setdefault('LIVES_NO_PROBE', '1')   # keep MODELS as written (d1.3-ultra); no probe calls
sys.path.insert(0, str(Path(__file__).resolve().parent))
import decision_models as dm
import screen_core as SC

HERE = Path(__file__).resolve().parent
D = Path.home() / '.cache/lives-bench/screening/llm_elicit_labels'
PROMPT = SC.PROMPT_FILE   # the ONE prompt file (screen_core); the run needs the sha8 in config/screen_prompt_approved.json
OPTIONS = SC.OPTIONS
SUFFIX = SC.SUFFIX
EST_TOKENS = 1100   # input tokens per call, measured on one record (880 to 1010)
KINDS = ('include', 'maybe', 'exclude')


def kind(r): return 'include' if r >= 2 else 'maybe' if r == 1 else 'exclude'


def ask(provider, state, prompt):
    """(relevance int or None, error). Retries inside decide(); one more try after that."""
    q = {'relevance': dm.choice(prompt + SUFFIX, OPTIONS)}; err = None
    for _ in range(2):
        r, err = dm.decide(provider, state, q)
        try:
            c = r['answers']['relevance']['choice']; return int(c), None, (r.get('usage') or {})
        except Exception as e:
            err = err or f'unreadable answer: {str(r)[:200]}'
    return None, err, {}


def combine(rels):
    got = {p: v for p, v in rels.items() if v is not None}
    if not got: return None, 'ERROR', 'ERROR', 'ERROR'
    mean = sum(got.values()) / len(got); cnt = collections.Counter(kind(v) for v in got.values()); top = cnt.most_common()
    vote = top[0][0] if len(top) == 1 or top[0][1] > top[1][1] else 'maybe'
    return round(mean, 3), vote, ('include' if mean >= 1.5 else 'maybe' if mean >= 0.5 else 'exclude'), ''


def load_records(min_year):
    rec = json.load(open(D / 'records.json'))['records']; yrs = json.load(open(D / 'years.json'))
    return {i: v for i, v in rec.items() if int(yrs.get(i) or 0) >= min_year}


def run(a):
    prompt = SC.prompt_text(); recs = load_records(a.min_year); provs = list(dm.MODELS); R = a.repeats
    rate = sum(dm.PRICE_PER_M[p] for p in provs); est = len(recs) * EST_TOKENS * rate * R / 1e6
    print(f'{len(recs)} records, models {dm.MODELS}, prompt {PROMPT.name} ({len(prompt)} characters), {R} repeat(s) per model and record')
    print(f'estimated cost USD {est:.4f} (about {EST_TOKENS} input tokens per call x {len(recs)} records x 3 models x {R} repeats at list prices; cap USD {a.cap})')
    if est > a.cap: sys.exit('estimate is above the cap; stopped')
    if not a.run: print('dry run: no API call. Add --run to call the APIs.'); return
    dm.load_env(); miss = dm.missing_keys(provs)
    if miss: sys.exit('missing key variables: ' + ', '.join(miss))
    t0 = time.strftime('%H:%M:%S'); tin = collections.Counter()
    def one(item):
        i, v = item; state = f"Title: {v['title']}\nAbstract: {v['abstract']}"; out = {}
        for p in provs:
            for r in range(1, R + 1):
                rel, err, u = ask(p, state, prompt); out[(p, r)] = (rel, err); tin[p] += u.get('input_tokens', 0)
        return i, out
    with ThreadPoolExecutor(4) as ex: res = dict(ex.map(one, recs.items()))
    runs = [(p, r) for p in provs for r in range(1, R + 1)]
    cols = ['id', 'title', 'jp_label'] + [f'{p}_r{r}' for p, r in runs] + [f'{p}_mean' for p in provs] + ['mean_relevance', 'vote_decision', 'mean_decision'] + [f'{p}_r{r}_error' for p, r in runs]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(cols)
        for i, v in recs.items():
            pm = {p: [res[i][(p, r)][0] for r in range(1, R + 1) if res[i][(p, r)][0] is not None] for p in provs}
            pmean = {p: (sum(x) / len(x) if x else None) for p, x in pm.items()}; m, vote, md, _ = combine(pmean)   # runs with ERROR are left out of the model mean; a model with all runs ERROR is left out of the combination
            w.writerow([i, v['title'], v['label']] + [('ERROR' if res[i][pr][0] is None else res[i][pr][0]) for pr in runs] + [('ERROR' if pmean[p] is None else round(pmean[p], 3)) for p in provs] + ['ERROR' if m is None else m, vote, md] + [(res[i][pr][1] or '')[:200] for pr in runs])
    cost = sum(tin[p] * dm.PRICE_PER_M[p] / 1e6 for p in provs)
    print(f'wrote {a.out}; started {t0}, finished {time.strftime("%H:%M:%S")}; input tokens {dict(tin)}; cost USD {cost:.4f} (list prices, from usage)')
    print('ERRORs per model (calls):', {p: sum(res[i][(p, r)][0] is None for i in recs for r in range(1, R + 1)) for p in provs})


def kappa(x, y):
    n = len(x); po = sum(a == b for a, b in zip(x, y)) / n; labs = set(x) | set(y)
    pe = sum((x.count(l) / n) * (y.count(l) / n) for l in labs); return (po - pe) / (1 - pe) if pe < 1 else float('nan')


def metrics(jp, sel, ids):
    ok = [i for i in ids if sel.get(i) is not None]; tp = sum(jp[i] and sel[i] for i in ok); fp = sum(not jp[i] and sel[i] for i in ok); fn = sum(jp[i] and not sel[i] for i in ok); tn = sum(not jp[i] and not sel[i] for i in ok)
    P = tp / (tp + fp) if tp + fp else 0; R = tp / (tp + fn) if tp + fn else 0; F = 2 * P * R / (P + R) if P + R else 0
    return {'P': P, 'R': R, 'F1': F, 'kappa': kappa([jp[i] for i in ok], [bool(sel[i]) for i in ok]), 'dropped': tn, 'err': len(ids) - len(ok)}


def fleiss(rows):   # rows: list of lists of binary ratings, same length per row
    n = len(rows[0]); N = len(rows); p1 = sum(sum(r) for r in rows) / (N * n); pe = p1 ** 2 + (1 - p1) ** 2
    Pi = [(sum(r) ** 2 + (n - sum(r)) ** 2 - n) / (n * (n - 1)) for r in rows]; po = sum(Pi) / N
    return (po - pe) / (1 - pe) if pe < 1 else float('nan')


def evaluate(a):
    rows = list(csv.DictReader(open(a.out, encoding='utf-8'))); provs = list(dm.MODELS); ids = [r['id'] for r in rows]; byid = {r['id']: r for r in rows}
    jp = {r['id']: r['jp_label'] == 'yes' for r in rows}; nno = len(jp) - sum(jp.values())
    runs = {p: sorted(c for c in rows[0] if c.startswith(f'{p}_r') and c[len(p) + 2:].isdigit()) for p in provs}
    inc = lambda x: None if x in ('ERROR', '', None) else float(x) >= 2
    print(f'{len(ids)} records: JP yes {sum(jp.values())}, JP no {nno}; include = relevance 2 or 3 per run, mean >= 1.5 for means')
    fmt = lambda m: f"P {m['P']:.2f} R {m['R']:.2f} F1 {m['F1']:.2f} kappa {m['kappa']:.2f} JP-no dropped {m['dropped']} of {nno} ERROR {m['err']}"
    for c in ('sonnet55_old', 'sonnet55_new'):
        if c in rows[0]: print(f'{c:30} ' + fmt(metrics(jp, {i: inc(byid[i][c]) for i in ids}, ids)))
    avg = {k: [] for k in ('P', 'R', 'F1', 'kappa', 'dropped')}; mdec = {}; rundec = {}
    for p in provs:
        ms = [metrics(jp, {i: inc(byid[i][c]) for i in ids}, ids) for c in runs[p]]; rundec[p] = [{i: inc(byid[i][c]) for i in ids} for c in runs[p]]
        print(f'\n{p} ({dm.MODELS[p]}), {len(runs[p])} runs')
        for c, m in zip(runs[p], ms): print(f'  {c:14} ' + fmt(m))
        av = {k: sum(m[k] for m in ms) / len(ms) for k in avg}; print('  average over runs: ' + ', '.join(f"{k} {av[k]:.2f} (min {min(m[k] for m in ms):.2f} max {max(m[k] for m in ms):.2f})" for k in avg))
        for k in avg: avg[k].append(av[k])
        mdec[p] = {i: (None if byid[i][f'{p}_mean'] == 'ERROR' else float(byid[i][f'{p}_mean']) >= 1.5) for i in ids}; print('  from per-record mean >= 1.5: ' + fmt(metrics(jp, mdec[p], ids)))
        ch = [i for i in ids if len({d[i] for d in rundec[p] if d[i] is not None}) > 1]; pk = []
        for x in range(len(runs[p])):
            for y in range(x + 1, len(runs[p])):
                ok = [i for i in ids if rundec[p][x][i] is not None and rundec[p][y][i] is not None]; pk.append(kappa([rundec[p][x][i] for i in ok], [rundec[p][y][i] for i in ok]))
        full = [[int(d[i]) for d in rundec[p]] for i in ids if all(d[i] is not None for d in rundec[p])]
        print(f'  consistency: {len(ch)} of {len(ids)} records change include/not-include between runs; mean pairwise kappa {sum(pk) / len(pk):.2f}; Fleiss kappa {fleiss(full):.2f}')
        cnt = collections.Counter(byid[i][c] for i in ids for c in runs[p]); print('  relevance counts over all runs: ' + ', '.join(f'{v}: {cnt.get(str(v), 0)}' for v in range(4)) + f", ERROR: {cnt.get('ERROR', 0)}")
    print('\naverage across the three models of the per-model run averages: ' + ', '.join(f'{k} {sum(v) / len(v):.2f}' for k, v in avg.items()))
    ens = {i: (None if byid[i]['mean_relevance'] == 'ERROR' else float(byid[i]['mean_relevance']) >= 1.5) for i in ids}
    vote = {i: (lambda v: (sum(v) > len(v) / 2) if v else None)([mdec[p][i] for p in provs if mdec[p][i] is not None]) for i in ids}
    print('ensemble, mean of the three model means >= 1.5: ' + fmt(metrics(jp, ens, ids))); print('ensemble, majority vote of the three model decisions: ' + fmt(metrics(jp, vote, ids)))
    print('\nCohen kappa between rules (include decision):')
    sets = {f'{p} mean': mdec[p] for p in provs}
    for c in ('sonnet55_old', 'sonnet55_new'):
        if c in rows[0]: sets[c] = {i: inc(byid[i][c]) for i in ids}
    names = list(sets)
    for x in range(len(names)):
        for y in range(x + 1, len(names)):
            ok = [i for i in ids if sets[names[x]][i] is not None and sets[names[y]][i] is not None]; print(f'  {names[x]:16} vs {names[y]:16} {kappa([sets[names[x]][i] for i in ok], [sets[names[y]][i] for i in ok]):6.2f}')
    if 'sonnet55_old' in rows[0] and 'sonnet55_new' in rows[0]:
        o = [byid[i]['sonnet55_old'] for i in ids]; n = [byid[i]['sonnet55_new'] for i in ids]
        print(f"Sonnet old vs new: {sum(x != y for x, y in zip(o, n))} records changed relevance, {sum(inc(x) != inc(y) for x, y in zip(o, n))} changed include/not-include")
        sub = [i for i in ids if inc(byid[i]['sonnet55_new'])]; print(f'\nrecords Sonnet new rates >= 2: {len(sub)} (JP yes {sum(jp[i] for i in sub)}); precision and recall on this subset')
        allsets = dict(sets); allsets['ensemble mean'] = ens; allsets['majority vote'] = vote
        for nme, s in allsets.items():
            m = metrics(jp, s, sub); print(f'  {nme:16} precision {m["P"]:.2f} recall {m["R"]:.2f}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--run', action='store_true'); ap.add_argument('--evaluate', action='store_true')
    ap.add_argument('--min-year', type=int, default=2023); ap.add_argument('--cap', type=float, default=5.0); ap.add_argument('--repeats', type=int, default=1)
    ap.add_argument('--out', default=str(D / 'ensemble_rerun_2026-12-04.csv'))
    a = ap.parse_args(); evaluate(a) if a.evaluate else run(a)
