#!/usr/bin/env python3
"""Puts the packaged weekly rows into the screening Google Sheet through the Sheets API, without a Claude session (JP, 2026-12-08: the session cost money and failed three times on 2026-12-08).

  python3 sheets_push.py [--dry]

Steps: `daily_candidates.py package` (rows of every source tab, duplicates are counted but not written) and `metaror_weekly.py rows`;
for each tab: read the Source id column, skip rows that are already there, append the rest (USER_ENTERED), copy the formats and dropdowns of row 3 to the new rows,
read the Source id column again and check that every new id is there once; then `confirm-all` / `confirm`; then one row in the Update log and the rows of the Search log.
It prints the URL of every tab it changed (JP wants those links). Nothing is written with --dry.

Credential: a Google service account key (JSON file). Put its path in /Users/ppatel/.config/lives-ai-raters/.env as GOOGLE_SERVICE_ACCOUNT_FILE=/path/key.json and share the
spreadsheet with the service account's e-mail address as Editor. Without the key the script says so and exits with 2 (the weekly run then falls back to the Claude session).
"""
import json, os, subprocess, sys, re
from urllib.parse import quote
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent; CFG = json.loads((SCRIPTS.parent / 'config' / 'candidate_sheet_tabs.json').read_text()); SHEET = CFG['sheet_id']
ENV = Path('/Users/ppatel/.config/lives-ai-raters/.env'); API = 'https://sheets.googleapis.com/v4/spreadsheets/' + SHEET


def load_env():
    for l in ENV.read_text().splitlines():
        if '=' in l and not l.lstrip().startswith('#'): k, v = l.split('=', 1); os.environ.setdefault(k.strip(), v.strip().strip('"\''))


def session():
    from google.oauth2 import service_account
    from google.auth.transport.requests import AuthorizedSession
    key = os.environ.get('GOOGLE_SERVICE_ACCOUNT_FILE')
    if not key or not Path(key).exists(): print('no Google service account key: set GOOGLE_SERVICE_ACCOUNT_FILE in', ENV); sys.exit(2)
    cr = service_account.Credentials.from_service_account_file(key, scopes=['https://www.googleapis.com/auth/spreadsheets'])
    return AuthorizedSession(cr)


def script(*a):
    r = subprocess.run([sys.executable, str(SCRIPTS / a[0]), *a[1:]], capture_output=True, text=True, cwd=SCRIPTS)
    if r.returncode: raise SystemExit(f'{a[0]} failed: {r.stderr[-400:]}')
    return r.stdout


def col(n):   # 0-based index to letters
    s = ''
    n += 1
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


class Sheet:
    def __init__(self, S): self.S = S; self.ids = {p['title']: p['sheetId'] for p in (x['properties'] for x in S.get(API, params={'fields': 'sheets.properties(sheetId,title)'}).json()['sheets'])}
    def get(self, rng): r = self.S.get(f"{API}/values/{quote(rng, safe='')}", params={'majorDimension': 'ROWS'}); r.raise_for_status(); return r.json().get('values', [])
    def append(self, tab, vals):
        r = self.S.post(f"{API}/values/{quote(chr(39) + tab + chr(39) + '!A1', safe='')}:append", params={'valueInputOption': 'USER_ENTERED', 'insertDataOption': 'INSERT_ROWS'}, json={'values': vals}); r.raise_for_status(); return r.json()['updates']['updatedRange']
    def batch(self, reqs): r = self.S.post(f'{API}:batchUpdate', json={'requests': reqs}); r.raise_for_status()
    def url(self, tab): return f'https://docs.google.com/spreadsheets/d/{SHEET}/edit?gid={self.ids[tab]}'


def push(sh, tab, vals, idcol, ids, ncols, urls, text_ab=True):
    if text_ab: vals = [[('\'' + str(r[0]) if re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(r[0])) else r[0]), ('\'' + str(r[1]) if len(r) > 1 and re.fullmatch(r'\d{2}:\d{2}', str(r[1])) else (r[1] if len(r) > 1 else ''))] + list(r[2:]) for r in vals]   # JP, 2026-12-09: Date added and Run stay text like the older rows (USER_ENTERED turned them into serial numbers 46365 and 0.79)
    have = {r[0] for r in sh.get(f"'{tab}'!{idcol}2:{idcol}60000") if r}
    if ids and all(i in have for i in ids): print(f'{tab}: all {len(ids)} rows are already there (added by an earlier attempt)'); urls.append((tab, sh.url(tab))); return True   # JP, 2026-12-15: a run that stopped between tabs can be finished
    old = [i for i in ids if i in have]
    if old: print(f'{tab}: {len(old)} of {len(ids)} rows skipped, their source ids are already in the tab: {old[:5]}'); vals = [v for v, i in zip(vals, ids) if i not in have]; ids = [i for i in ids if i not in have]   # JP, 2026-12-15: skip these and add the rest (a newer title or version of a listed record stopped the whole tab)
    sid = sh.ids[tab]; bf = next((x.get('basicFilter') for x in sh.S.get(API, params={'fields': 'sheets(properties.sheetId,basicFilter)'}).json()['sheets'] if x['properties']['sheetId'] == sid), None)
    if bf: sh.batch([{'clearBasicFilter': {'sheetId': sid}}])
    rng = sh.append(tab, vals); first = int(''.join(c for c in rng.split('!')[1].split(':')[0] if c.isdigit())); last = first + len(vals) - 1
    sid = sh.ids[tab]; src = {'sheetId': sid, 'startRowIndex': 2, 'endRowIndex': 3, 'startColumnIndex': 0, 'endColumnIndex': ncols}; dst = {'sheetId': sid, 'startRowIndex': first - 1, 'endRowIndex': last, 'startColumnIndex': 0, 'endColumnIndex': ncols}
    sh.batch([{'copyPaste': {'source': src, 'destination': dst, 'pasteType': 'PASTE_FORMAT'}}, {'copyPaste': {'source': src, 'destination': dst, 'pasteType': 'PASTE_DATA_VALIDATION'}}])
    # JP, 2026-12-09: the newest rows go to the top of the tab (rows 2 and down). A filter that hides values would make the move skip hidden rows, so it is cleared and set again with the same hidden values and a range that covers every data row.
    if first > 2: sh.batch([{'moveDimension': {'source': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': first - 1, 'endIndex': last}, 'destinationIndex': 1}}])
    cf = next(x for x in sh.S.get(API, params={'fields': 'sheets(properties(sheetId,gridProperties.rowCount),conditionalFormats)'}).json()['sheets'] if x['properties']['sheetId'] == sid)   # JP, 2026-12-15: rows added to an empty tab pushed the Decision colors below the data; set them back to row 2 and down
    for k, r in enumerate(cf.get('conditionalFormats', [])):
        v = r.get('booleanRule', {}).get('condition', {}).get('values', [{}])[0].get('userEnteredValue', ''); m = re.fullmatch(r'(=\$[A-Z]+)\d+(=".*")', v)
        if m and r['ranges'][0].get('startRowIndex', 0) > 1:
            r['booleanRule']['condition']['values'][0]['userEnteredValue'] = f'{m[1]}2{m[2]}'; [g.update(startRowIndex=1, endRowIndex=cf['properties']['gridProperties']['rowCount']) for g in r['ranges']]; sh.batch([{'updateConditionalFormatRule': {'index': k, 'sheetId': sid, 'rule': r}}])
    if bf: bf['range']['endRowIndex'] = max(bf['range'].get('endRowIndex', 0), last); sh.batch([{'setBasicFilter': {'filter': bf}}])
    after = [r[0] for r in sh.get(f"'{tab}'!{idcol}2:{idcol}60000") if r]; miss = [i for i in ids if after.count(i) != 1]
    if miss: raise SystemExit(f'{tab}: {len(miss)} source ids not found exactly once after the append, for example {miss[:3]}')
    print(f'{tab}: {len(vals)} rows added (at rows {first} to {last}, then moved to the top, rows 2 to {len(vals) + 1})'); urls.append((tab, sh.url(tab))); return True


def main():
    dry = '--dry' in sys.argv; load_env(); urls = []
    pk = json.loads(script('daily_candidates.py', 'package'))
    mr = json.loads(script('metaror_weekly.py', 'rows'))
    print(f"package: {pk['rows']} new rows in {len(pk['appends'])} tabs, {pk['duplicates']} duplicates (not written); MetaROR rows: {mr['count']}")
    if dry: print('dry run: nothing written'); return
    from openpyxl import load_workbook
    sh = Sheet(session()); ok = True
    if pk['appends']:
        wb = load_workbook(pk['xlsx'], read_only=True)
        for a in pk['appends']:
            rows = [[('' if v is None else v) for v in r] for r in list(wb[a['temp_sheet']].iter_rows(values_only=True))[1:]]
            ok &= push(sh, a['tab'], rows, a['source_id_col'], a['source_ids'], a['columns'], urls)
    if mr['count']: ok &= push(sh, mr['tab'], mr['values'], mr['source_id_col'], mr['source_ids'], len(mr['values'][0]), urls, text_ab=False)
    if not ok: raise SystemExit('some tabs were not appended; nothing confirmed')
    if pk['appends'] or pk['search_rows'] or pk['log_row']: script('daily_candidates.py', 'confirm-all')
    if mr['count']: script('metaror_weekly.py', 'confirm')
    if pk['search_rows']: sh.append('Search log', pk['search_rows']); urls.append(('Search log', sh.url('Search log')))
    if pk['log_row']: sh.append('Update log', [pk['log_row']]); urls.append(('Update log', sh.url('Update log')))
    print('TABS CHANGED:'); [print(f'  {t}: {u}') for t, u in urls]
    if urls: print('OPEN:', urls[0][1])   # the run script opens only this one tab in the browser (JP, 2026-12-08); all links are printed above


if __name__ == '__main__': main()
