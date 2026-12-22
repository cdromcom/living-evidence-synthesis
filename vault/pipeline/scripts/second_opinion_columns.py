#!/usr/bin/env python3
"""JP, 2026-12-21: also adds the Opus 5.5 columns kept for older rows, then the Sonnet 5.6 first-pass and Opus 5.6 second-opinion columns (screen_core.NEW_COLS); 'likely no' and 'models disagree' rules use the Opus 5.6 columns.
Earlier: adds the Haiku and the Opus 5.5 second-opinion columns to the 16 candidate tabs (JP, 2026-12-19: second opinion on Haiku's include and maybe rows in the weekly runs; Fable 5.2 first, Opus 5.5 since the same day).
For each tab of config/candidates-by-source-heads.json: the columns of screen_core.HKR + FK that the tab lacks are added at its right end (after the Perplexity column, so no existing
column letter changes), with the header format of the Perplexity header, a note on each header, and one rule at the top of the tab's color rules: a row whose 'Opus 5.5: likely no?'
cell says 'likely no' is grey (CCCCCC); the JP columns keep their color. The heads file is updated to match. Refuses a tab whose live header differs from the heads file. A tab not made yet in the sheet gets the columns in the heads file only.
  python3 second_opinion_columns.py [--dry]     add the columns
  python3 second_opinion_columns.py rename      rename the Fable 5.2 headers to Opus 5.5 (2026-12-19)"""
import json, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import screen_core as SCR, sheets_push as S
HF = HERE.parent / 'config' / 'candidates-by-source-heads.json'; NEW = SCR.HKR + SCR.NEW_COLS; GREY = 'CCCCCC'; ORANGE = 'FCE5CD'   # NEW (JP, 2026-12-21): adds the Sonnet 5.6 first-pass and Opus 5.6 second-opinion columns;   # light orange (JP, 2026-12-19) for 'check: models disagree'
def rgb(h): return {'red': int(h[:2], 16) / 255, 'green': int(h[2:4], 16) / 255, 'blue': int(h[4:], 16) / 255}
dry = '--dry' in sys.argv; heads = json.loads(HF.read_text()); S.load_env(); s = S.session()
meta = {x['properties']['title']: x['properties'] for x in s.get(S.API, params={'fields': 'sheets.properties(sheetId,title,gridProperties)'}).json()['sheets']}
plan = {}
def add():
    global heads
    absent = [t for t in heads if t not in meta]   # tabs not made yet in the sheet: only the heads file changes, so they are made with the new columns
    for tab, H in heads.items():
        if tab in absent: plan[tab] = [c for c in NEW if c not in H]; continue
        time.sleep(4)   # Sheets allows 60 reads a minute per user (429 on 2026-12-21)
        live = s.get(S.API + '/values/' + S.quote(f"'{tab}'!1:1")).json().get('values', [[]])[0]
        if live != H: sys.exit(f'{tab}: the live header differs from {HF.name} (live {len(live)} columns, file {len(H)}); nothing written')
        plan[tab] = [c for c in NEW if c not in H]
    print(json.dumps({t: m for t, m in plan.items()}, indent=0))
    if dry: return
    for tab, miss in plan.items():
        if not miss: continue
        if tab in absent: heads[tab] = heads[tab] + miss; HF.write_text(json.dumps(heads, indent=1, ensure_ascii=False) + '\n', encoding='utf-8'); print(f'{tab}: not in the sheet yet; heads file only', flush=True); continue
        H = heads[tab]; p = meta[tab]; sid = p['sheetId']; nc = p['gridProperties']['columnCount']; nr = p['gridProperties']['rowCount']; c0 = len(H)
        rng = lambda r0, r1, a, b: {'sheetId': sid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': a, 'endColumnIndex': b}
        req = []
        if nc < c0 + len(miss): req.append({'appendDimension': {'sheetId': sid, 'dimension': 'COLUMNS', 'length': c0 + len(miss) - nc}})
        req.append({'copyPaste': {'source': rng(0, nr, c0 - 1, c0), 'destination': rng(0, nr, c0, c0 + len(miss)), 'pasteType': 'PASTE_FORMAT'}})   # the format of the Perplexity column
        req.append({'updateCells': {'range': rng(0, 1, c0, c0 + len(miss)), 'rows': [{'values': [{'userEnteredValue': {'stringValue': h}, 'note': SCR.FK_NOTES[h]} for h in miss]}], 'fields': 'userEnteredValue,note'}})
        for k, h in enumerate(miss):
            req.append({'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': c0 + k, 'endIndex': c0 + k + 1}, 'properties': {'pixelSize': 360 if h.endswith('reason') else 170 if h == SCR.FK[3] else 130}, 'fields': 'pixelSize'}})
        H2 = H + miss; fl = H2.index(SCR.FK[1]); jp = [i for i, h in enumerate(H2) if h.startswith('JP: ')]
        parts, a = [], 0
        for j in sorted(jp) + [len(H2)]:
            if j > a: parts.append(rng(1, nr, a, j))
            a = j + 1
        if SCR.FK[1] in miss: req.append({'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': parts, 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=${S.col(fl)}2="likely no"'}]}, 'format': {'backgroundColor': rgb(GREY)}}}}})
        if SCR.FK[3] in miss: req.append({'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': parts, 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=${S.col(H2.index(SCR.FK[3]))}2="{SCR.DISAGREE}"'}]}, 'format': {'backgroundColor': rgb(ORANGE)}}}}})   # index 0, so light orange wins over grey
        b = s.post(S.API + ':batchUpdate', json={'requests': req}); assert b.ok, (tab, b.text[:400]); time.sleep(4)
        live = s.get(S.API + '/values/' + S.quote(f"'{tab}'!1:1")).json()['values'][0]; assert live == H2, (tab, live[-6:])
        heads[tab] = H2; HF.write_text(json.dumps(heads, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        print(f'{tab}: added {len(miss)} columns {S.col(c0)} to {S.col(c0 + len(miss) - 1)}; https://docs.google.com/spreadsheets/d/{S.SHEET}/edit#gid={sid}', flush=True)


def rename(old=('Fable 5.2 second opinion (0-3)', 'Fable 5.2: likely no?', 'Fable 5.2: reason')):
    """JP, 2026-12-19: the second opinion changed from Fable 5.2 to Opus 5.5. Renames the three header cells (same columns, so the grey rule still points at the right column) and their notes, on every live tab and in the heads file."""
    for tab, H in heads.items():
        if not set(old) <= set(H): continue
        H2 = [SCR.FK_55[old.index(h)] if h in old else h for h in H]
        if tab in meta:
            live = s.get(S.API + '/values/' + S.quote(f"'{tab}'!1:1")).json().get('values', [[]])[0]
            if live != H: sys.exit(f'{tab}: the live header differs from {HF.name}; nothing written')
            sid = meta[tab]['sheetId']; req = []
            for h in old:
                c = H.index(h); nh = SCR.FK_55[old.index(h)]
                req.append({'updateCells': {'range': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': c, 'endColumnIndex': c + 1}, 'rows': [{'values': [{'userEnteredValue': {'stringValue': nh}, 'note': SCR.FK_NOTES[nh]}]}], 'fields': 'userEnteredValue,note'}})
            b = s.post(S.API + ':batchUpdate', json={'requests': req}); assert b.ok, (tab, b.text[:300])
            assert s.get(S.API + '/values/' + S.quote(f"'{tab}'!1:1")).json()['values'][0] == H2, tab
        heads[tab] = H2; HF.write_text(json.dumps(heads, indent=1, ensure_ascii=False) + '\n', encoding='utf-8'); print(f'{tab}: renamed to Opus 5.5' + ('' if tab in meta else ' (heads file only)'), flush=True)


if __name__ == '__main__': rename() if 'rename' in sys.argv else add()
