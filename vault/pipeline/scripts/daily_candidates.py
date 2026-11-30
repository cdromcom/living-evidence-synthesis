#!/usr/bin/env python3
"""Daily candidate papers for the screening sheet (JP, 2026-11-30): new papers from Elicit are screened with the three local embedding models and a majority vote, and the rows go to the Google Sheet for a Human Expert to verify.

  python3 daily_candidates.py query [--hour H | --slot N]     print the search for this run as JSON (config/screening_queries.json; the 9, 10, 11 and 12 o'clock runs use slots 0 to 3)
  python3 daily_candidates.py init CSV                        mark the papers of an earlier candidate file (and the seed papers) as seen, so they are not offered again
  python3 daily_candidates.py ingest RESULTS.json [--slot N] [--query-id ID]   RESULTS.json is the Elicit search result ({"papers": [...]}); new papers are scored and written to rows_<stamp>.json
  python3 daily_candidates.py confirm STAMP                   the rows of that stamp are in the sheet; they count as sent
  python3 daily_candidates.py unsent                          rows files not yet confirmed (an earlier append that failed)
  python3 daily_candidates.py status

What it does with a result: drops papers already seen (same DOI, or same normalized title), scores the rest against the seed papers of the vault (screen_papers.py: each model's similarity to its nearest seed, thresholds from the seeds, 2 of 3 votes = include, 1 = maybe, 0 = exclude), and writes
  daily   rows for the sheet tab 'Daily candidates' (include and maybe), best first
  excluded rows for the tab 'Daily excluded' (exclude), kept so that a Human Expert can check what the screen left out (recall)
Columns of both tabs: date added, run, query, decision, votes (of 3), title, year, margin over thresholds, one vote column per model, nearest seed, DOI, venue, URL, authors, abstract (first 500 characters), Elicit id, JP: relevant? (yes/no), JP: note.
State: ~/.cache/lives-bench/screening/daily/ (state.json, rows_*.json, log.txt). Nothing here changes the vault. Embeddings run under the embedding environment (screen_papers.py)."""
import csv, json, os, re, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import screen_papers as SP, citekey_resolver as CR, config as C

DIR = Path.home() / '.cache/lives-bench/screening/daily'; STATE = DIR / 'state.json'
HEAD = ['Date added', 'Run', 'Query', 'Decision', 'Votes (of 3)', 'Title', 'Year', 'Margin over thresholds'] + [f'{m[0]} votes similar' for m in SP.MODELS] + ['Nearest seed (majority model)', 'DOI', 'Venue', 'URL', 'Authors', 'Abstract (first 500 characters)', 'Elicit id', 'JP: relevant? (yes/no)', 'JP: note']


def write_rows(out, stamp, head, daily, excluded, summary):
    """A rows file: valid JSON with one row per line, so that a reader can take it in short pieces."""
    j = lambda x: json.dumps(x, ensure_ascii=False)
    Path(out).write_text('{"stamp": ' + j(stamp) + ', "summary": ' + j(summary) + ', "head": ' + j(head) + ',\n"daily": [\n' + ',\n'.join(j(r) for r in daily) + '\n],\n"excluded": [\n' + ',\n'.join(j(r) for r in excluded) + '\n]}\n', encoding='utf-8')


def load_state():
    return json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {'seen': {}, 'unsent': [], 'runs': []}


def save_state(s):
    DIR.mkdir(parents=True, exist_ok=True); STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding='utf-8')


def keys_of(p):
    """The keys that identify a paper: its DOI and its normalized title."""
    out = []; d = CR.norm_doi(p.get('doi') or ''); t = CR.norm_title(p.get('title') or '')
    if d: out.append('doi:' + d)
    if t: out.append('title:' + t)
    return out


def seeds():
    vault = Path(os.environ.get('LIVES_VAULT') or Path(__file__).resolve().parents[2])
    return SP.vault_seeds(vault)


def queries(hour=None, slot=None):
    q = json.loads((C.CFG / 'screening_queries.json').read_text(encoding='utf-8')); n = len(q['slots'])
    if slot is None: slot = ((hour if hour is not None else datetime.now().hour) - 9) % n   # 9 o'clock = slot 0
    s = q['slots'][slot % n]; return {'slot': slot % n, 'id': s['id'], 'label': s['label'], 'query': s['query'], 'filters': s.get('filters') or {}, 'maxResults': q.get('max_results', 100)}


def init(csv_path):
    st = load_state(); csv.field_size_limit(10 ** 9); n = 0; day = datetime.now().strftime('%Y-%m-%d')
    for r in csv.DictReader(open(csv_path, encoding='utf-8-sig')):
        for k in keys_of({'doi': r.get('DOI'), 'title': r.get('Title')}): st['seen'].setdefault(k, day); n += 1
    for sd in seeds():
        for k in keys_of(sd): st['seen'].setdefault(k, day)
    save_state(st); print(f'{len(st["seen"])} keys marked as seen')


def ingest(results, slot=None, query_id=''):
    d = json.loads(Path(results).read_text(encoding='utf-8')); ps = d['papers'] if isinstance(d, dict) else d; st = load_state(); now = datetime.now(); stamp = now.strftime('%Y%m%d_%H%M'); new = []; dup = 0
    for p in ps:
        if not (p.get('title') or '').strip(): continue
        ks = keys_of(p)
        if any(k in st['seen'] for k in ks): dup += 1; continue
        new.append(p)
        for k in ks: st['seen'][k] = now.strftime('%Y-%m-%d')   # also within this result: one row per paper
    sd = seeds(); rows_d = []; rows_x = []; cnt = {'include': 0, 'maybe': 0, 'exclude': 0}
    if new:
        texts = [SP.text_of(p['title'], (p.get('abstract') or '')) for p in new]; res, th, _ = SP.score(texts, [SP.text_of(s['title'], s['abstract']) for s in sd]); names = [m[0] for m in SP.MODELS]
        for p, r in sorted(zip(new, res), key=lambda t: -t[1]['score']):
            nn = max(set(r['nearest'].values()), key=list(r['nearest'].values()).count); cnt[r['decision']] += 1; au = p.get('authors') or ''
            if isinstance(au, list): au = ', '.join(au)
            au = re.sub(r"^\[|\]$|'", '', str(au))[:200]; doi = CR.norm_doi(p.get('doi') or '')
            url = (f'https://doi.org/{doi}' if doi else '') or next(iter(re.findall(r'https?://[^\s\',\]]+', str(p.get('urls') or ''))), '') or str(p.get('fullTextUrl') or '').replace('None', '')
            row = [now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), query_id or '', r['decision'], r['votes'], p['title'].strip(), str(p.get('year') or ''), round(r['score'], 3)] + ['yes' if r['sims'][n] >= th[n] else 'no' for n in names] + [sd[nn]['title'][:100], doi, str(p.get('venue') or '').replace('None', ''), url, au, (p.get('abstract') or '')[:500], str(p.get('elicitId') or ''), '', '']
            (rows_x if r['decision'] == 'exclude' else rows_d).append(row)
    DIR.mkdir(parents=True, exist_ok=True); out = DIR / f'rows_{stamp}.json'
    write_rows(out, stamp, HEAD, rows_d, rows_x, {'papers_in_result': len(ps), 'already_seen': dup, 'new': len(new), **cnt})
    st['unsent'].append(stamp); st['runs'].append({'stamp': stamp, 'slot': slot, 'query': query_id, 'in_result': len(ps), 'new': len(new), **cnt}); save_state(st)
    with open(DIR / 'log.txt', 'a', encoding='utf-8') as f: f.write(f"{now.isoformat(timespec='seconds')} slot {slot} {query_id}: {len(ps)} in result, {dup} seen, {len(new)} new (include {cnt['include']}, maybe {cnt['maybe']}, exclude {cnt['exclude']}); rows {out.name}\n")
    print(json.dumps({'rows_file': str(out), 'stamp': stamp, 'daily_rows': len(rows_d), 'excluded_rows': len(rows_x), 'in_result': len(ps), 'already_seen': dup, 'new': len(new), **cnt}))


def confirm(stamp):
    st = load_state(); st['unsent'] = [s for s in st['unsent'] if s != stamp]; save_state(st); print('confirmed', stamp)


def main(a):
    if not a or a[0] not in ('query', 'init', 'ingest', 'confirm', 'unsent', 'status'): print(__doc__); return
    opt = lambda k: (a[a.index(k) + 1] if k in a else None)
    if a[0] == 'query': print(json.dumps(queries(int(opt('--hour')) if opt('--hour') else None, int(opt('--slot')) if opt('--slot') else None), ensure_ascii=False))
    elif a[0] == 'init': init(a[1])
    elif a[0] == 'ingest': ingest(a[1], int(opt('--slot')) if opt('--slot') else None, opt('--query-id') or '')
    elif a[0] == 'confirm': confirm(a[1])
    elif a[0] == 'unsent': print(json.dumps([str(DIR / f'rows_{s}.json') for s in load_state()['unsent']]))
    else:
        st = load_state(); print(json.dumps({'seen': len(st['seen']), 'unsent': st['unsent'], 'runs': st['runs'][-8:]}, indent=1))


if __name__ == '__main__':
    main(sys.argv[1:])
