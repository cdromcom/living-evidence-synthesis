#!/usr/bin/env python3
"""Recall sample for the live screening stream (JP, 2026-12-04). Pools every unique screened record from 2023-01-01 on that has BOTH a Perplexity Decider 1.3 relevance and a Sonnet 5.5 relevance, and draws a stratified random sample for blind labelling.

  python3 recall_sample.py pool                 print the pool: records per source, records lacking either value (no file is written)
  python3 recall_sample.py sample [--csv FILE]  draw the sample and write the files in ~/.cache/lives-bench/screening/recall_sample/
  (re-run `sample` after the NBER backfill adds rows: the records already sampled stay; only records new to the pool form a new wave, drawn on their own)

Sources read: (1) rows files written by the screening scripts with both the Perplexity and Sonnet columns (daily/rows_*.json, daily/nber/nber_rows_*.json; Zenodo, NBER); (2) the eight older tabs, whose Perplexity values were added on 2026-12-04 by perplexity_backfill_tabs.py (perp_backfill/records.json and perplexity.jsonl, Sonnet values from merge_work/merged.json); --csv FILE adds a tab exported as CSV (same column names as the candidate tabs).
A record with no Sonnet value (most rows of the older tabs: the embedding vote or an older workflow set aside the Sonnet read) stays in the pool; its stratum comes from Perplexity alone (P = 0 goes to E, P = 1 to M, P >= 2 to I) and its cell is marked noS, so the Sonnet rules are estimated only on the cells that have a Sonnet value.
Excluded: Decision duplicate (the 'dups' lists), seed papers (title match to config/seed_abstracts.json), records before 2023, records with an ERROR or blank Perplexity value; records repeated across tabs (same id, DOI or title start) count once.
Strata (mutually exclusive, P = Perplexity relevance, S = Sonnet relevance):
  E  P = 0 and S = 0 (or no S)                target 200, proportional over sources, floor 10 per source with at least 100 E records
  D1 P >= 1 and S = 0                        target 70  (D: Perplexity above Sonnet's exclusion)
  D2 P = 0 and S >= 1                        target 30, all if fewer (D: Sonnet above Perplexity's exclusion)
  M  P = 1 and S >= 1 (or no S)                target 60  (Perplexity maybe, Sonnet also not exclude)
  I  P >= 2 and S >= 1 (or no S)                target 100 (Perplexity include, Sonnet agrees it is not an exclusion)
A stratum with fewer records than its target is taken whole. Each cell stratum x source x (S or noS) x wave is a simple random sample (ranked by sha256 of seed and record id), so the cell is the unit for the weights.
Seed 20261204. The sample is numbered in random order; the labelling workbook has no model columns, stratum or decision (blind). The join file stays local."""
import collections, csv, hashlib, html, json, math, random, re, sys, glob
from pathlib import Path
SEED = 20261204
HERE = Path(__file__).resolve().parent
SCREEN = Path.home() / '.cache/lives-bench/screening'
OUT = SCREEN / 'recall_sample'
TARGETS = {'E': 200, 'D1': 70, 'D2': 30, 'M': 60, 'I': 100}
PPX = 'Perplexity Decider 1.3 relevance (0-3)'; SON = 'Sonnet 5.5 relevance (0-3)'
LABEL_HEAD = ['Sample id', 'Source', 'Title', 'Year', 'Venue', 'DOI', 'URL', 'Abstract (full)', 'JP: relevant? (yes/no/unsure)', 'JP: note', 'Rater 2: relevant? (yes/no/unsure)', 'Rater 2: note']
JOIN_HEAD = ['sample_id', 'record_id', 'wave', 'source', 'stratum', 'cell', 'Perplexity', 'Sonnet', 'Decision', 'title']


def norm(s): return re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()


def stratum_of(p, s):
    if s is None: return 'E' if p == 0 else 'M' if p == 1 else 'I'   # no Sonnet value: Perplexity alone
    if p == 0 and s == 0: return 'E'
    if p >= 1 and s == 0: return 'D1'
    if p == 0 and s >= 1: return 'D2'
    if p == 1: return 'M'
    return 'I'   # p >= 2 and s >= 1


def rel(v):
    try: return int(str(v).strip()) if str(v).strip() in ('0', '1', '2', '3') else None
    except Exception: return None


def seed_titles():
    d = json.loads((HERE.parent / 'config/seed_abstracts.json').read_text(encoding='utf-8'))
    return {norm(re.sub(r'\.pdf$', '', x['pdf']).split(' - ', 2)[-1])[:60] for x in d if x.get('pdf')}


def load_rows(files, csvs=()):
    """Every record with the needed columns as a dict. Source = the text before ':' in 'Source and search'."""
    recs = []
    for f in files:
        d = json.loads(Path(f).read_text(encoding='utf-8')); H = d.get('head') or []
        if PPX not in H or SON not in H: continue
        for r in d['rows']: recs.append(dict(zip(H, r)))
    for f in csvs:
        with open(f, newline='', encoding='utf-8') as fh: recs += list(csv.DictReader(fh))
    return recs


TAB_LABEL = {'elicit': 'Elicit and Undermind', 'pubmed': 'PubMed', 'epmc': 'Europe PMC', 'arxiv': 'arXiv', 'preprint': 'preprint servers', 'metaror': 'MetaROR', 'zotero': 'Zotero', 'databases': 'databases 2023+'}


def load_tab_rows():
    """Rows of the eight older tabs that now have a Perplexity answer (perp_backfill), with the Sonnet value of merge_work/merged.json (blank when the tab had none)."""
    W = SCREEN / 'perp_backfill'
    if not (W / 'records.json').exists() or not (W / 'perplexity.jsonl').exists(): return []
    recs = json.loads((W / 'records.json').read_text(encoding='utf-8')); ans = {}
    for line in (W / 'perplexity.jsonl').read_text(encoding='utf-8').splitlines():
        try: z = json.loads(line); ans[z['id']] = z
        except Exception: pass
    m = json.loads((SCREEN / 'merge_work/merged.json').read_text(encoding='utf-8')); son = {}
    for tab, v in m.items():
        H = v['head']
        if SON not in H: continue
        sid = H.index('Source id') if 'Source id' in H else H.index('Zotero key'); k = {t: kk for kk, t in [(kk, 'Candidates by source: ' + l) for kk, l in TAB_LABEL.items()]}.get(tab)
        for r in v['rows']: son[f'{k}|{r[sid]}'] = r[H.index(SON)]
    out = []
    for r in recs:
        z = ans.get(r['id'])
        if not z: continue
        out.append({'Source and search': TAB_LABEL[r['key']] + ': tab', 'Decision': r['old_decision'], 'Title': r['title'], 'Year': r['year'], 'Venue': r['venue'], 'DOI': r['doi'], 'URL': r['url'], 'Abstract': r['abstract'],
                    'Source id': r['id'], PPX: '' if z['relevance'] is None else str(z['relevance']), SON: str(son.get(r['id'], ''))})
    return out


def build_pool(recs):
    """(pool list, report dict). pool: one dict per unique record with integer P and S."""
    seeds = seed_titles(); seen = set(); pool = []; rep = {}
    for r in recs:
        src = (r.get('Source and search') or '').split(':')[0].strip() or 'unknown'
        x = rep.setdefault(src, {'rows': 0, 'duplicate': 0, 'seed': 0, 'before_2023': 0, 'lack_perplexity': 0, 'repeated_record': 0, 'pooled': 0, 'pooled_without_sonnet': 0, 'examples_lacking': []})
        x['rows'] += 1
        if (r.get('Decision') or '') == 'duplicate': x['duplicate'] += 1; continue
        t = html.unescape(r.get('Title') or '').strip()
        if norm(t)[:60] in seeds: x['seed'] += 1; continue
        try: yr = int(str(r.get('Year') or '')[:4])
        except Exception: yr = 0
        if yr < 2023: x['before_2023'] += 1; continue
        p, s = rel(r.get(PPX)), rel(r.get(SON))
        if p is None:
            x['lack_perplexity'] += 1
            if len(x['examples_lacking']) < 3: x['examples_lacking'].append(f"{r.get('Source id')} P={r.get(PPX)!r} S={r.get(SON)!r} {t[:50]}")
            continue
        rid = r.get('Source id') or (r.get('DOI') or '') or norm(t)
        keys = {k for k in (rid, 'doi:' + (r.get('DOI') or '').lower() if r.get('DOI') else None, 't:' + norm(t)[:80]) if k}
        if keys & seen: x['repeated_record'] += 1; continue
        seen |= keys; x['pooled'] += 1; x['pooled_without_sonnet'] += (s is None)
        pool.append({'id': rid, 'source': src, 'P': p, 'S': s, 'decision': r.get('Decision') or '', 'title': t, 'year': yr, 'venue': r.get('Venue') or '', 'doi': r.get('DOI') or '', 'url': r.get('URL') or '', 'abstract': html.unescape(r.get('Abstract') or '')[:49000]})
    return pool, rep


def allocate(n_total, ns, floor_min=0, floor_from=100):
    """Split n_total over cells (dict key -> N): all if they fit, else a floor per cell with at least floor_from records, then proportional (largest remainder), at most N each, at least 1 for a non-empty cell."""
    tot = sum(ns.values())
    if tot <= n_total: return dict(ns)
    a = {k: (min(floor_min, N) if N >= floor_from else 0) for k, N in ns.items()}
    left = n_total - sum(a.values()); free = {k: N - a[k] for k, N in ns.items()}; ft = sum(free.values())
    share = {k: left * free[k] / ft for k in ns}
    for k in ns: a[k] += int(share[k])
    rem = n_total - sum(a.values())
    for k in sorted(ns, key=lambda k: share[k] - int(share[k]), reverse=True):
        if rem <= 0: break
        if a[k] < ns[k]: a[k] += 1; rem -= 1
    for k, N in ns.items():
        if N > 0 and a[k] == 0: a[k] = 1
    return a


def rank(rid): return hashlib.sha256(f'{SEED}|{rid}'.encode()).hexdigest()


def draw(pool, wave, share_of_stratum):
    """cells: {cell: {'stratum','source','sonnet','wave','N','n','ps'}} and the list of sampled records. share_of_stratum[st] = this wave's share of the stratum's records over all waves (1.0 for the first wave).
    The stratum target is split over sources first (floor 10 for E, per source with at least 100 records), then inside a source over the cells S (has a Sonnet value) and noS in proportion to their size (at least 1 for a non-empty cell)."""
    by = {}
    for r in pool: by.setdefault((stratum_of(r['P'], r['S']), r['source'], 'noS' if r['S'] is None else 'S'), []).append(r)
    cells = {}; picked = []
    for st, tgt in TARGETS.items():
        n_st = max(1, round(tgt * share_of_stratum.get(st, 1.0))) if share_of_stratum.get(st, 1.0) > 0 else 0
        ns = {}
        for (s2, src, fl), v in by.items():
            if s2 == st: ns[src] = ns.get(src, 0) + len(v)
        if not ns: continue
        al = allocate(n_st, ns, floor_min=10 if st == 'E' else 0)
        for src, n in al.items():
            fl_n = {fl: len(by[(st, src, fl)]) for fl in ('S', 'noS') if (st, src, fl) in by}; a2 = allocate(n, fl_n)
            for fl, k in a2.items():
                recs = sorted(by[(st, src, fl)], key=lambda r: rank(r['id']))[:k]; c = f'{st}|{src}|{fl}|w{wave}'
                grp = by[(st, src, fl)]
                cells[c] = {'stratum': st, 'source': src, 'sonnet': fl, 'wave': wave, 'N': len(grp), 'n': len(recs), 'ps': dict(collections.Counter(f"{q['P']},{'NA' if q['S'] is None else q['S']}" for q in grp))}
                picked += [(c, r) for r in recs]
    return cells, picked


def cmd_pool(csvs):
    recs = load_rows(sorted(glob.glob(str(SCREEN / 'daily/rows_*.json')) + glob.glob(str(SCREEN / 'daily/nber/nber_rows_*.json'))), csvs) + load_tab_rows()
    pool, rep = build_pool(recs)
    print(f'records read {len(recs)}; unique pooled records with a Perplexity value {len(pool)} (of them without a Sonnet value: {sum(1 for r in pool if r["S"] is None)})')
    for s, x in rep.items(): print(f' {s}: ' + ', '.join(f'{k} {v}' for k, v in x.items() if k != 'examples_lacking') + (f"; examples lacking a value: {x['examples_lacking']}" if x['examples_lacking'] else ''))
    from collections import Counter
    print('strata:', dict(Counter(stratum_of(r['P'], r['S']) for r in pool)))
    return pool, rep


def cmd_sample(csvs):
    pool, rep = cmd_pool(csvs)
    OUT.mkdir(parents=True, exist_ok=True)
    jf = OUT / 'join.csv'; sf = OUT / 'strata.json'
    old = list(csv.DictReader(open(jf, newline='', encoding='utf-8'))) if jf.exists() else []
    meta = json.loads(sf.read_text()) if sf.exists() else {'seed': SEED, 'targets': TARGETS, 'cells': {}, 'waves': []}
    have = {o['record_id'] for o in old}; wave = len(meta['waves']) + 1
    new = [r for r in pool if r['id'] not in have]
    if wave > 1 and not new: print('no records new to the pool; nothing to add'); return
    allN = {st: 0 for st in TARGETS}
    for r in pool: allN[stratum_of(r['P'], r['S'])] += 1
    newN = {st: 0 for st in TARGETS}
    for r in new: newN[stratum_of(r['P'], r['S'])] += 1
    share = {st: (newN[st] / allN[st] if allN[st] else 0) for st in TARGETS}
    cells, picked = draw(new, wave, share)
    random.Random(SEED + wave).shuffle(picked)
    n0 = len(old); labrows = []; joinrows = []
    for i, (c, r) in enumerate(picked, n0 + 1):
        sid = f'S{i:04d}'
        labrows.append([sid, r['source'], r['title'], r['year'], r['venue'], r['doi'], r['url'], r['abstract'], '', '', '', ''])
        joinrows.append({'sample_id': sid, 'record_id': r['id'], 'wave': wave, 'source': r['source'], 'stratum': cells[c]['stratum'], 'cell': c, 'Perplexity': r['P'], 'Sonnet': 'NA' if r['S'] is None else r['S'], 'Decision': 'include' if r['P'] >= 2 else 'maybe' if r['P'] == 1 else 'exclude', 'title': r['title']})
    with open(jf, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, JOIN_HEAD); w.writeheader(); w.writerows(old + joinrows)
    with open(OUT / f'labelling_wave{wave}.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(LABEL_HEAD); w.writerows(labrows)
    meta['cells'].update(cells); meta['waves'].append({'wave': wave, 'pool_records_new': len(new), 'new_N': newN, 'sampled': len(picked)})
    meta['pool_N_all_waves'] = allN; sf.write_text(json.dumps(meta, indent=1), encoding='utf-8')
    print(f'wave {wave}: sampled {len(picked)} of {len(new)} new pool records; cells (N pooled, n sampled):')
    for c, v in cells.items(): print(f'  {c}: N {v["N"]}, n {v["n"]}')
    print('files in', OUT)


if __name__ == '__main__':
    a = sys.argv[1:]; csvs = [a[i + 1] for i, x in enumerate(a) if x == '--csv']
    if a[:1] == ['pool']: cmd_pool(csvs)
    elif a[:1] == ['sample']: cmd_sample(csvs)
    else: print(__doc__)
