#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the embedding vote, Haiku and Sonnet as the decider are retired; Perplexity decides. The `embed` step now calls DC.score_rows, which is screen_core.screen (Perplexity Decider 1.3 sets the Decision, Sonnet 5.5 is consulted, both in the rows file), and the `llm` step is a no-op. Original text follows.
Re-runs three older tabs with the newest workflow (JP, 2026-12-03): PubMed first 2500 include, PubMed first 2500 maybe, Elicit and Undermind 2026-11-30 2pm.
Each record is embedded with the three models (27 seed abstracts, whole text), screened by Haiku 5.5 (relevance 0-3) and, when the new decision is include or maybe, by Sonnet 5.5 with the final prompt (batch API).

  python3 rerun_tabs_2026-12-03.py embed    reads the tab backups, scores the records, writes rows files rr_<key>.json in the daily folder
  python3 rerun_tabs_2026-12-03.py llm      submits the Haiku and Sonnet batches (job ids are saved at submit time in llm_*_<key>/job.json), waits, writes answers.jsonl files
Then route_tab.py <key> "<tab title>" rr_<key>.json builds the xlsx."""
import re, json, os, subprocess, sys, time, csv, collections
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
BK = Path.home() / '.cache/lives-bench/wt-pr86/vault/pipeline/screening/2026-12-03_gsheet-backup'
R = Path.home() / '.cache/lives-bench/screening'; D = DC.DIR
TABS = {'metaror': None, 'pmincl': 'PubMed_first_2500_include__3_models_.csv', 'pmmaybe': 'PubMed_first_2500_maybe__3_models_.csv', 'eu': 'Candidates_Elicit_and_Undermind_2026-11-30_2pm.csv', 'dbinc': 'DB_2023__include__both_models_.csv'}
HERE = Path(__file__).resolve().parent
rf = lambda key: 'mr_metaror.json' if key == 'metaror' else f'rr_{key}.json'   # MetaROR (82 works) is scored by metaror_rows.py; Sonnet reads all its rows


def old_rows(key):
    rows = list(csv.DictReader(open(BK / TABS[key], encoding='utf-8')))
    if key != 'dbinc': return rows
    # dbinc (2026-12-03): skip the 'superseded' rows, fill abstracts found by db2023_abstracts.py, flag the source of each filled abstract and the rows that stay title-only
    C = R / 'db2023_abstracts'; out = []
    for r in rows:
        if r['Decision'] != 'include': continue
        if len(r['Abstract']) <= 50:
            f = C / (re.sub(r'\W', '_', r['Source id']) + '.json'); x = json.load(open(f)) if f.exists() else {}
            if x.get('abstract'): r['Abstract'] = x['abstract']; r['Source and search'] += f" [abstract from {x['source']}]"
            else: r['Source and search'] += ' [title only: no abstract found]'
        out.append(r)
    return out


def embed():
    assert len(DC.seeds()) == 27
    for key in (sys.argv[2].split(',') if len(sys.argv) > 2 else [k for k in TABS if k not in ('metaror', 'dbinc')]):
        t0 = time.time(); old = old_rows(key); now = datetime.now()
        papers = [{'title': r['Title'], 'abstract': r['Abstract'], 'year': r['Year'], 'doi': r['DOI'], 'venue': r.get('Venue') or '', 'authors': r.get('Authors') or '', 'source_id': r['Source id'], 'urls': r['URL']} for r in old]
        rows, cnt, _ = DC.score_rows(papers, 'rerun', 'x', now)   # screen_core.screen since 2026-12-04 (calls the Perplexity API and submits a Sonnet batch)
        for x, o in zip(rows, old): x[0], x[1], x[2], x[12], x[14], x[18], x[19] = o['Date added'], o['Run'], o['Source and search'], o['DOI'], o['URL'], o['JP: relevant? (yes/no)'], o['JP: note']
        DC.write_rows(D / f'rr_{key}.json', f'rerun_{key}', DC.HEAD, rows, {'rerun': '2026-12-03', 'seeds': '27 abstracts, no text cut', **cnt}, [], [])
        print(key, len(rows), cnt, 'old decisions', dict(collections.Counter(o['Decision'] for o in old)), 'minutes', round((time.time() - t0) / 60, 1), flush=True)


def llm():
    print('retired 2026-12-04: the embed step already screened with screen_core (Perplexity decides, Sonnet 5.5 consulted); nothing to do'); return
    import llm_batch as L, llm_sonnet_arxiv as S
    import screen_core as SCR; SYS = SCR.prompt_text(); jobs = []   # the ONE prompt file via screen_core (2026-12-04)
    for key in (sys.argv[2].split(',') if len(sys.argv) > 2 else [k for k in TABS if k not in ('metaror', 'dbinc')]):
        d = json.load(open(D / rf(key))); H = d['head']; rows = [dict(zip(H, r)) for r in d['rows']]
        ho = R / f'llm_abstract_{key}'; ho.mkdir(exist_ok=True); so = R / f'llm_sonnet_{key}'; so.mkdir(exist_ok=True)
        env = {**os.environ, 'LIVES_LLM_OUT': str(ho), 'LIVES_ABS_ROWS': rf(key)}
        subprocess.run([sys.executable, str(HERE / 'llm_abstract_screen.py'), 'build'], env=env, check=True, stdout=subprocess.DEVNULL)
        subprocess.run([sys.executable, str(HERE / 'llm_abstract_screen.py'), 'submit'], env=env, check=True); t0 = time.strftime('%H:%M:%S')
        todo = {x['Source id']: (x['Title'].strip(), (x.get('Abstract') or '').strip()) for x in rows if key == 'metaror' or x['Decision'] in ('include', 'maybe')}
        job = L.submit_batch([L.Req(i, S.MODEL, f'Title: {t}\nAbstract: {a}', system=SYS, effort=S.EFFORT, max_tokens=700) for i, (t, a) in todo.items()])
        (so / 'job.json').write_text(json.dumps(job), encoding='utf-8'); print(key, 'sonnet submitted', job['id'], len(todo), t0, flush=True); jobs.append((key, ho, so, job, t0))
    for key, ho, so, job, t0 in jobs:
        env = {**os.environ, 'LIVES_LLM_OUT': str(ho), 'LIVES_ABS_ROWS': rf(key)}
        subprocess.run([sys.executable, str(HERE / 'llm_abstract_screen.py'), 'wait'], env=env, check=True)
        while L.poll_batch(job) == 'running': time.sleep(60)
        res = L.fetch_batch(job); ok = bad = tin = tout = 0
        with open(so / 'answers.jsonl', 'w', encoding='utf-8') as f:
            for i, r in res.items():
                a = S.parse(r.text) if r.ok else None
                if a: ok += 1; tin += r.tin; tout += r.tout; f.write(json.dumps({'id': i, **a}, ensure_ascii=False) + '\n')
                else: bad += 1; print('failed', key, i)
        print(key, 'sonnet answers', ok, 'failed', bad, 'cost USD', round(L.cost(S.MODEL, tin, tout, batch=True), 3), 'started', t0, 'finished', time.strftime('%H:%M:%S'), flush=True)


if __name__ == '__main__': {'embed': embed, 'llm': llm}[sys.argv[1]]()
