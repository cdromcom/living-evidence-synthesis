#!/usr/bin/env python3
"""One-time and repeatable: puts the newest rows at the top of every 'Candidates by source: ...' tab of the screening sheet (JP, 2026-12-09).

  python3 sort_candidate_tabs.py [--dry] [tab name ...]

Per tab: (1) backs up all values to ~/.cache/lives-bench/screening/daily/backups/sort_<date>/, (2) turns serial-number dates in Date added and Run back into text,
(3) extends the tab's filter (when it has one) to cover every data row, (4) sorts the data rows: Date added descending, Run descending, then Sonnet relevance and Perplexity relevance descending
(the tabs of the older layout, Europe PMC and Zotero, have a Rank column and the Date added column further right: their rows added since 2026-12-08 are moved to the top, the ranked rows keep their order),
(5) checks that the set of (Source id, Title) pairs is the same before and after and that the dates now run downward.
"""
import json, re, sys, time
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheets_push as P

OUT = Path.home() / '.cache/lives-bench/screening/daily/backups' / f'sort_{datetime.now():%Y-%m-%d}'


def colname(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def main():
    dry = '--dry' in sys.argv; want = [a for a in sys.argv[1:] if not a.startswith('--')]
    P.load_env(); S = P.session(); sh = P.Sheet(S); OUT.mkdir(parents=True, exist_ok=True)
    meta = S.get(P.API, params={'fields': 'sheets(properties(title,sheetId,gridProperties(rowCount,columnCount)),basicFilter)'}).json()['sheets']
    log = []
    for m in meta:
        t = m['properties']['title']; sid = m['properties']['sheetId']
        if not t.startswith('Candidates by source: ') or (want and t not in want): continue
        t0 = time.time(); ncol = m['properties']['gridProperties']['columnCount']
        q = lambda rng: P.API + '/values/' + quote(f"'{t}'!{rng}", safe='')
        vals = S.get(q(f'A1:{colname(ncol)}60000'), params={'valueRenderOption': 'FORMATTED_VALUE'}).json().get('values', [])
        h = vals[0]; body = vals[1:]; n = len(body)
        (OUT / (re.sub(r'[^A-Za-z0-9]+', '-', t) + '.json')).write_text(json.dumps(vals, ensure_ascii=False))
        ix = {x: i for i, x in enumerate(h)}
        sid_col = ix.get('Source id', ix.get('Zotero key')); title_col = ix['Title']; get = lambda r, i: (r[i] if i < len(r) else '')
        while body and not get(body[-1], title_col): body.pop()   # trailing empty rows (a stray 0 or 1 in the last column of some of them) are not data
        n = len(body)
        before = sorted((get(r, sid_col), get(r, title_col)) for r in body)
        old = h[0] == 'Rank'
        print(f'== {t}: {n} data rows, layout {"old (Rank)" if old else "new (Date added first)"}', flush=True)
        if dry: continue
        # (2) serial numbers back to text (only the two leading columns of the new layout)
        if not old:
            fix = []
            for i, r in enumerate(body, 2):
                a, b = get(r, 0), get(r, 1)
                if re.fullmatch(r'\d{5}', a): fix.append((i, (date(1899, 12, 30) + timedelta(days=int(a))).isoformat(), '%02d:%02d' % divmod(round(float(b or 0) * 1440), 60)))
            for i, d, tm in fix: S.put(q(f'A{i}:B{i}'), params={'valueInputOption': 'RAW'}, json={'values': [[d, tm]]}).raise_for_status()
            if fix: print(f'   {len(fix)} serial-number rows turned back into text', flush=True)
        # (3) filter range
        bf = m.get('basicFilter')
        if bf: sh.batch([{'clearBasicFilter': {'sheetId': sid}}])   # a filter that hides values would make the sort skip the hidden rows; it is set again below with the same hidden values
        rng = {'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': n + 1, 'startColumnIndex': 0, 'endColumnIndex': ncol}
        # (4) sort
        if not old:
            specs = [{'dimensionIndex': 0, 'sortOrder': 'DESCENDING'}, {'dimensionIndex': 1, 'sortOrder': 'DESCENDING'}]
            for name in ('Sonnet 5.5 relevance (0-3)', 'Perplexity Decider 1.3 relevance (0-3)'):
                if name in ix: specs.append({'dimensionIndex': ix[name], 'sortOrder': 'DESCENDING'})
            sh.batch([{'sortRange': {'range': rng, 'sortSpecs': specs}}])
            if bf: bf['sortSpecs'] = specs
        else:
            dc = ix['Date added']; new_rows = [i for i, r in enumerate(body) if get(r, dc) >= '2026-12-08']
            if new_rows:
                lo, hi = min(new_rows), max(new_rows)
                if hi - lo + 1 != len(new_rows): raise SystemExit(f'{t}: the rows added since 2026-12-08 are not one block; not moved')
                sh.batch([{'moveDimension': {'source': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': lo + 1, 'endIndex': hi + 2}, 'destinationIndex': 1}}])
                print(f'   {len(new_rows)} rows added since 2026-12-08 moved to the top', flush=True)
        if bf: bf['range']['endRowIndex'] = max(bf['range'].get('endRowIndex', 0), n + 1); sh.batch([{'setBasicFilter': {'filter': bf}}]); print('   filter set again, rows 1 to', bf['range']['endRowIndex'], flush=True)
        # (5) checks
        after = S.get(q(f'A1:{colname(ncol)}60000'), params={'valueRenderOption': 'FORMATTED_VALUE'}).json()['values']
        ab = after[1:]
        while ab and not get(ab[-1], title_col): ab.pop()
        same = sorted((get(r, sid_col), get(r, title_col)) for r in ab) == before and len(ab) == n
        dates = [get(r, 0) for r in ab] if not old else [get(r, ix['Date added']) for r in ab[:12]]
        down = all(dates[i] >= dates[i + 1] for i in range(len(dates) - 1)) if not old else True
        res = f'{t}: rows {n} -> {len(ab)}, (Source id, Title) pairs unchanged: {same}, dates run downward: {down}, top row date {dates[0] if dates else ""}, took {time.time() - t0:.0f} s'
        print('   ' + res, flush=True); log.append(res)
        if not (same and down): raise SystemExit('check failed for ' + t)
    (OUT / 'sort_log.txt').write_text('\n'.join(log))


if __name__ == '__main__': main()
