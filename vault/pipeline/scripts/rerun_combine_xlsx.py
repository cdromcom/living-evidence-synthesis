#!/usr/bin/env python3
"""Combines the candidate sheets of the 2026-12-03 re-run and MetaROR into one xlsx (one upload and one conversion to Google Sheets), adds the MetaROR metadata columns, and prints Sonnet counts per tab.
  python3 rerun_combine_xlsx.py     writes ~/.cache/lives-bench/screening/daily/rerun_tabs_2026-12-03.xlsx"""
import copy, json, sys, hashlib
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
D = Path.home() / '.cache/lives-bench/screening/daily'; EX = json.load(open(Path.home() / '.cache/lives-bench/screening/metaror/extra.json'))
KEYS = ['pmincl', 'pmmaybe', 'eu', 'metaror']; out = Workbook(); out.remove(out.active)
XH = ['MetaROR DOI', 'MetaROR page', 'MetaROR published', 'Preprint first published', 'Preprint link', 'Peer reviews on MetaROR', 'Author response on MetaROR?', 'Another version with the same title on MetaROR?']
XN = ['DOI of the evaluation page on MetaROR (10.70744/...).', 'Link to the MetaROR evaluation page (editorial assessment, peer reviews, author response).', 'Date the evaluation was published on MetaROR.', 'Date the work was first published as a preprint (as stated on the MetaROR page).', 'Link to the preprint or version of record given on the MetaROR page.', 'Number of peer reviews listed on the MetaROR page.', 'yes if the page lists an author response.', 'yes if another record in this tab has the same title (a second version of the work was evaluated).']
for k in KEYS:
    src = load_workbook(D / f'route_tab_{k}.xlsx'); s = src.worksheets[0]; t = out.create_sheet(s.title)
    for row in s.iter_rows():
        for c in row:
            n = t.cell(c.row, c.column, c.value)
            if c.has_style: n.font = copy.copy(c.font); n.fill = copy.copy(c.fill); n.alignment = copy.copy(c.alignment)
            if c.comment: n.comment = Comment(c.comment.text, c.comment.author)
    for col, dim in s.column_dimensions.items(): t.column_dimensions[col].width = dim.width
    t.freeze_panes = 'A2'; t.auto_filter.ref = s.auto_filter.ref
    dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); t.add_data_validation(dv); dv.add(f'W2:W{s.max_row + 2000}')
    hd = [c.value for c in t[1]]; sid = hd.index('Source id') + 1; sr = hd.index('Sonnet 5.5 relevance (0-3)') + 1; hr = hd.index('Haiku 5.5 relevance (0-3)') + 1
    if k == 'metaror':
        for j, (h, n) in enumerate(zip(XH, XN)):
            col = len(hd) + 1 + j; c = t.cell(1, col, h); c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top'); c.comment = Comment(n, 'candidate update'); t.column_dimensions[c.column_letter].width = 26 if j != 1 and j != 4 else 48
        for r in range(2, t.max_row + 1):
            for j, v in enumerate(EX[t.cell(r, sid).value]): t.cell(r, len(hd) + 1 + j, v)
        t.auto_filter.ref = f'A1:{t.cell(1, len(hd) + len(XH)).column_letter}{t.max_row}'
    rows = [[t.cell(r, c).value for c in (hr, sr, 4)] for r in range(2, t.max_row + 1)]
    sv = [r[1] for r in rows if r[1] not in (None, '')]
    print(k, t.title[:60], t.max_row - 1, 'rows | Sonnet answered', len(sv), '| Sonnet>=2:', sum(1 for v in sv if v >= 2), '| Sonnet 3:', sum(1 for v in sv if v == 3), '| Haiku>=2:', sum(1 for r in rows if r[0] not in (None, '') and r[0] >= 2))
o = D / 'rerun_tabs_2026-12-03.xlsx'; out.save(o); print(o, hashlib.sha256(o.read_bytes()).hexdigest()[:16], round(o.stat().st_size / 1e6, 2), 'MB')
