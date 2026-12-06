#!/usr/bin/env python3
"""Content verification workbook for a run (JP, 2026-12-05): one row per listed node (QUE, EVD, CLM, CVT) with text, quote, page, links, checks, links to the source crops in Drive, and JP's columns.
  python3 content_verify_to_gsheet.py RUN_ID OUT.xlsx [--linkmap runs/RUN/drive_upload/linkmap.json]
The crops are uploaded first (drive_upload_plan.py with --links DIR holding <paper short>/crops/<file>); the linkmap gives each crop's Drive id. JP's earlier decision (recorded in drafts.json) is shown in the Status column."""
import json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_style as SS, content_verify as CV, lives_run as R

HEAD = ['Paper', 'Node type', 'Node id', 'Text', 'Quote from the paper', 'PDF page', 'Links', 'Automatic checks', 'Source crops', 'Status', 'JP: content accurate? (yes / partly / no)', 'JP: corrected text', 'JP: note']


def build(run, out, linkmap):
    M = R.Manifest(run); lm = json.loads(Path(linkmap).read_text(encoding='utf-8')) if linkmap and Path(linkmap).exists() else {}
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    for r in [('Content verification', f'Run {run}: the QUE, EVD, CLM and CVT nodes that connect to a primary question'),
              ('What this is', 'One row per node. Check that the text says what the paper says: numbers, the quote and its page, the claim or caveat against the source crop, and the links.'),
              ('Status', 'JP spot-checked the content on 2026-12-05 and accepted it for now. A full validation is planned; the three yellow columns are for that.'),
              ('What to do', 'Pick yes, partly or no in the first yellow column. For partly or no, write the corrected text in the second. Add a note if you like. Do not rename tabs or columns.'),
              ('Source crops', 'Each link opens the full-size screenshot in Drive.'),
              ('Afterwards', 'Tell Claude when you are done. Claude applies the decisions with content_verify.py apply and reruns what depends on them.')]: ab.append(r)
    ws = wb.create_sheet('Nodes'); ws.append(HEAD)
    for r in CV.rows(M):
        short = r['paper'].split('-')[0]; names = [p.name for p in r['images']]; fid = lm.get(f'{short}/crops/{names[0]}') if names else None   # the linkmap holds the full Drive URL of each file
        label = (names[0] + (f' (+{len(names) - 1} more in the Drive folder)' if len(names) > 1 else '')) if names else ''
        crops = f'=HYPERLINK("{fid}","{label}")' if fid else label   # one cell holds one link: the first crop; the others are in the paper's folder
        d = r['dec'] or {}; status = ('JP accepted for now (spot check, 2026-12-05)' if d.get('decision') == 'accurate' else d.get('decision', ''))
        ws.append([short, r['type'], r['id'], r['text'], r['quote'], r['page'], r['links'], r['checks'], crops, status, '', '', ''])
    dv = DataValidation(type='list', formula1='"yes,partly,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'K2:K{ws.max_row}')
    SS.polish(ws, jp_from=11); SS.polish_about(ab); ws.freeze_panes = 'D2'
    for col, w in (('D', 60), ('E', 60), ('G', 44), ('H', 36), ('I', 30), ('J', 30), ('L', 50), ('M', 40)): ws.column_dimensions[col].width = w
    wb.save(out)


if __name__ == '__main__':
    a = sys.argv[1:]; build(a[0], a[1], a[a.index('--linkmap') + 1] if '--linkmap' in a else None); print('wrote', a[1])
