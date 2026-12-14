#!/usr/bin/env python3
"""Rewrites the 'Seed papers' tab of the screening Google Sheet with the 121 seed papers embedded on 2026-12-08 and their DOI, URL and license evidence (JP, 2026-12-09).

  python3 seed_licenses_to_gsheet.py [--dry]

Reads config/seed_corpus_2026-12-08.json and provenance/seed-paper-licenses.json (made by `paper_license.py seed`). The old tab (27 titles and abstracts) is saved first to
provenance/seed-papers-tab-before-2026-12-09.json. Style from sheet_style.py, a note on every header from config/column_notes.json. Prints the tab URL.
"""
import json, re, sys
from pathlib import Path
SCRIPTS = Path(__file__).resolve().parent; sys.path.insert(0, str(SCRIPTS))
import sheets_push as SP, sheet_style as SS
from openpyxl import Workbook

PIPE = SCRIPTS.parent; SHEET = SP.SHEET; API = SP.API; TAB = 'Seed papers'
HEAD = ['Title', 'Seed group', 'Task', 'First author and year', 'DOI', 'URL', 'License', 'Public screenshots', 'Why', 'License page', 'License quote', 'Evidence', 'Checked', 'In old seed file', 'Abstract or question used']


def rows():
    seed = json.loads((PIPE / 'config' / 'seed_corpus_2026-12-08.json').read_text(encoding='utf-8')); lic = json.loads((PIPE / 'provenance' / 'seed-paper-licenses.json').read_text(encoding='utf-8'))
    order = {'seed': 0, 'open-data': 1, 'closed-data': 2}; out = []
    for i in sorted(seed, key=lambda i: (order.get(i['group'], 9), i['task'], i['title'].lower())):
        v = lic.get(i['pdf'][:-4], {}); m = re.match(r'(.+?) - (\d{4}|n\.d\.) - ', i['pdf'])
        ev = v.get('license_evidence', '')
        out.append([i['title'], i['group'], i['task'], f'{m.group(1)} ({m.group(2)})' if m else '', v.get('doi', ''), v.get('url', ''), v.get('license') or '', v.get('public_screenshots', 'unknown'), v.get('reason', ''),
                    v.get('license_page', ''), v.get('license_quote', ''), ev if v.get('license_quote') else ('not found yet: ' + ev.replace('none: ', '')), v.get('license_checked', ''), 'TRUE' if i.get('in_old_seed_file') else 'FALSE', i.get('abstract', '')])
    return out


def main():
    dry = '--dry' in sys.argv; data = [[re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', str(v)) for v in r] for r in rows()]; n = len(data) + 1   # control characters in some abstracts are not allowed in a sheet
    if dry: print(n, 'rows incl. header; sample:', data[0][:9]); return
    SP.load_env(); s = SP.session()
    meta = s.get(API + '?fields=sheets(properties(sheetId,title,gridProperties))').json(); tab = next(x['properties'] for x in meta['sheets'] if x['properties']['title'] == TAB); sid = tab['sheetId']
    old = s.get(f'{API}/values/{TAB}').json().get('values', []); bak = PIPE / 'provenance' / 'seed-papers-tab-before-2026-12-09.json'
    if not bak.exists(): bak.write_text(json.dumps(old, indent=1, ensure_ascii=False), encoding='utf-8')
    wb = Workbook(); ws = wb.active; ws.append(HEAD); [ws.append(r) for r in data]
    layout = SS.layout_of(ws)
    reqs = [{'updateSheetProperties': {'properties': {'sheetId': sid, 'gridProperties': {'rowCount': max(n, 2), 'columnCount': len(HEAD), 'frozenRowCount': 1}}, 'fields': 'gridProperties.rowCount,gridProperties.columnCount,gridProperties.frozenRowCount'}}]
    r = s.post(API + ':batchUpdate', json={'requests': reqs}); r.raise_for_status()
    s.post(f'{API}/values/{TAB}:clear', json={}).raise_for_status()
    s.put(f'{API}/values/{TAB}!A1?valueInputOption=RAW', json={'values': [HEAD] + data}).raise_for_status()
    # style, row heights (about 15 px per wrapped line, at most 6 lines) and a note on every header
    reqs = SS.sheets_requests(sid, n, layout)
    for ri, row in enumerate(data, start=1):
        lines = max(1, max(min(6, -(-len(str(v)) // max(10, int(layout[c][1]))) ) for c, v in enumerate(row))); reqs.append({'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': ri, 'endIndex': ri + 1}, 'properties': {'pixelSize': 15 * lines + 8}, 'fields': 'pixelSize'}})
    reqs.append({'updateCells': {'range': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': len(HEAD)}, 'rows': [{'values': [{'note': SS.note_for(TAB, h) or ''} for h in HEAD]}], 'fields': 'note'}})
    for c, h in enumerate(HEAD):
        if not SS.note_for(TAB, h): print('NO HEADER NOTE:', TAB, '/', h, file=sys.stderr)
    # colors for the decision column (text only, no dark fills)
    col = HEAD.index('Public screenshots'); rng = {'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': n, 'startColumnIndex': col, 'endColumnIndex': col + 1}
    for word, rgb in (('yes', (0.85, 0.94, 0.85)), ('no', (0.98, 0.86, 0.86)), ('conditional', (1.0, 0.96, 0.84))):
        reqs.append({'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': [rng], 'booleanRule': {'condition': {'type': 'TEXT_EQ', 'values': [{'userEnteredValue': word}]}, 'format': {'backgroundColor': dict(zip(('red', 'green', 'blue'), rgb))}}}}})
    s.post(API + ':batchUpdate', json={'requests': reqs}).raise_for_status()
    for letter, i in (('F', 5), ('J', 9)): s.put(f'{API}/values/{TAB}!{letter}2?valueInputOption=USER_ENTERED', json={'values': [[r[i]] for r in data]}).raise_for_status()   # URL and License page again so the addresses become links
    chk = s.get(f'{API}/values/{TAB}!A1:B3').json().get('values')
    print(f'wrote {len(data)} papers; first rows:', chk)
    print(f'https://docs.google.com/spreadsheets/d/{SHEET}/edit#gid={sid}&range=A1:O{n}')


if __name__ == '__main__': main()
