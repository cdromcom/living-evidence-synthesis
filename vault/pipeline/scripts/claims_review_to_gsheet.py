#!/usr/bin/env python3
"""Review workbook for claims (CLM) that JP has not yet decided (JP, 2026-11-29): one row per claim with the current wording, the proposed wording, the verbatim quote with its page and section, a link to the
screenshot of the quote, the evidence the claim rests on, and JP's columns (a dropdown decision, his own wording, a note). Built with sheet_style.polish (house style), written as .xlsx, uploaded to Drive as a Google Sheet.
  python3 claims_review_to_gsheet.py SPEC.json OUT.xlsx
SPEC.json: {"title": "...", "rows": [{"paper": "Sarol 2024", "id": "C-C1", "current": "...", "proposed": "...", "quote": "...", "where": "p. 6, Results", "shot_url": "https://drive...", "evidence": ["E-F4: ..."], "answers": ["Q-Q1"], "note": "..."}]}
Reading JP's answers afterwards: read the 'JP decision', 'JP wording' and 'JP note' columns of the sheet; apply with apply_claim_rewrites.py (accept proposed or JP wording) and the drop option."""
import json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_style as SS

OPTIONS = ['Accept proposed', 'Keep current', 'Use my wording', 'Drop this claim', 'Discuss']
HEAD = ['Paper', 'Claim', 'Current wording', 'Proposed wording', 'Characters (proposed)', 'Quote from the paper (verbatim)', 'Page and section', 'Screenshot of the quote', 'Evidence the claim rests on', 'Questions it answers', 'Note from Claude', 'JP decision', 'JP wording (if "Use my wording")', 'JP note']


def build(spec, out):
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    for r in [('Claims review', spec.get('title', '')),
              ('What this is', 'Claims (CLM) whose wording you have not yet decided. Each row shows the current wording, the proposed wording, the quote from the paper that grounds the claim (verbatim, with page and section) and a link to the screenshot of that quote.'),
              ('What to do', 'Pick a decision in the yellow column JP decision (dropdown): Accept proposed, Keep current, Use my wording (then write it in JP wording), Drop this claim, or Discuss. Add a note if you want. Do not rename tabs or columns.'),
              ('How to judge', 'A claim abstracts over its evidence: general, one focus (one task or capability), no statistics, roughly 10 to 200 characters. The quote must state the conclusion at the level of the claim; if the quote is a specific result, the claim is an evidence item in the making.'),
              ('Afterwards', 'Tell Claude when you are done. Claude reads the three yellow columns, applies the decisions to the drafts, and rebuilds the SRC and node pages.')]: ab.append(r)
    ws = wb.create_sheet('Claims'); ws.append(HEAD)
    for i, r in enumerate(spec['rows'], start=2):
        ws.append([r['paper'], r['id'], r['current'], r['proposed'], len(r['proposed']), r['quote'], r['where'], f'=HYPERLINK("{r["shot_url"]}","open screenshot")' if r.get('shot_url') else '', '\n'.join(r.get('evidence', [])), ', '.join(r.get('answers', [])), r.get('note', ''), '', '', ''])
    dv = DataValidation(type='list', formula1='"' + ','.join(OPTIONS) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'L2:L{ws.max_row}')
    SS.polish(ws, jp_from=12); SS.polish_about(ab); ws.freeze_panes = 'C2'
    for col, w in (('C', 44), ('D', 44), ('F', 60), ('I', 60), ('K', 48)): ws.column_dimensions[col].width = w
    wb.save(out)


if __name__ == '__main__':
    build(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')), sys.argv[2]); print('wrote', sys.argv[2])
