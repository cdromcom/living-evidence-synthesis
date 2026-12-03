#!/usr/bin/env python3
"""Builds the xlsx for one route of the preprint servers (JP, 2026-12-02): a candidates sheet (rows of the ingest file, Haiku 5.5 columns, Sonnet 5.5 columns, sorted by Haiku relevance, then decision, then margin) and a duplicates sheet.

  python3 route_tab.py ROUTE "TAB TITLE" ROWS_FILE[,ROWS_FILE]      (Haiku answers: ~/.cache/lives-bench/screening/llm_abstract_<ROUTE>/answers.jsonl; Sonnet: llm_sonnet_<ROUTE>/answers.jsonl, optional)
Prints a JSON line with the xlsx path, its sha256 and row counts. Column layout is the same as the arXiv tab: JP columns at W and X, Sonnet columns at Y to AG."""
import collections, hashlib, json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
route, TITLE, files = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
R = Path.home() / '.cache/lives-bench/screening'
H0 = None; rows = []; dups = []
for fn in files:
    d = json.loads((DC.DIR / fn).read_text(encoding='utf-8')); H0 = H0 or d['head']; rows += d['rows']; dups += d.get('dups', [])
def load(p):
    return {json.loads(l)['id']: json.loads(l) for l in open(p)} if Path(p).exists() else {}
ans = load(R / f'llm_abstract_{route}/answers.jsonl'); SA = load(R / f'llm_sonnet_{route}/answers.jsonl')
HK = ['Haiku 5.5 relevance (0-3)', 'Haiku: names an AI system?', 'Haiku: AI evaluates research outputs?', 'Haiku: human or benchmark comparison?']
SK = ['Sonnet 5.5 relevance (0-3)', 'Sonnet: names an AI system?', 'Sonnet: AI evaluates research outputs?', 'Sonnet: human or benchmark comparison?', 'Sonnet: study type', 'Sonnet: research output evaluated', 'Sonnet: quantitative agreement reported?', 'Sonnet relevance compared with Haiku', 'Sonnet: reason']
NOTES = dict(DC.NOTES)
NOTES.update({HK[0]: 'Claude Haiku 5.5 (batch API) read the title and the full abstract and rated the paper: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible for the review question. The tab is sorted by this column first.', HK[1]: 'Haiku answer (yes / no / unclear).', HK[2]: 'Haiku answer (yes / no / unclear).', HK[3]: 'Haiku answer (yes / no / unclear).',
    SK[0]: 'Claude Sonnet 5.5 (batch API) read the title and the full abstract of the include and maybe records (blank for exclude records) without seeing Haiku\'s answers: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible.', SK[1]: 'Sonnet answer (yes / no / unclear).', SK[2]: 'Sonnet answer (yes / no / unclear).', SK[3]: 'Sonnet answer (yes / no / unclear).',
    SK[4]: 'Sonnet: evaluation experiment, tool or method, benchmark dataset, survey or review, opinion or position, other.', SK[5]: 'Sonnet: what kind of research output the AI evaluates.', SK[6]: 'Sonnet answer (yes / no / unclear): does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard?', SK[7]: 'same = Sonnet and Haiku gave the same relevance; higher / lower = Sonnet gave a higher / lower relevance (steps in brackets).', SK[8]: 'Sonnet\'s one-sentence reason.',
    'Venue': 'The server or repository (and, for Zenodo and HAL, the record type in brackets).'})
head = H0[:8] + HK + H0[8:] + SK; new = []; miss = 0
for r in rows:
    a = ans.get(r[17]); z = SA.get(r[17])
    if not a: miss += 1; a = {'relevance': '', 'ai': '', 'research_objects': '', 'benchmark': ''}
    if z and a['relevance'] != '': dl = z['relevance'] - a['relevance']; sx = [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['study_type'], z['output_evaluated'], z['quantitative_agreement'], 'same' if dl == 0 else (f'Sonnet higher ({dl:+d})' if dl > 0 else f'Sonnet lower ({dl:+d})'), z['reason']]
    else: sx = [''] * len(SK)
    new.append(r[:8] + [a['relevance'], a['ai'], a['research_objects'], a['benchmark']] + r[8:] + sx)
new.sort(key=lambda r: (-(r[8] if r[8] != '' else -1), DC.ORDER[r[3]], -r[7]))
wb = Workbook(); ws = wb.active; ws.title = TITLE; ws.append(head)
for k, h in enumerate(head, 1):
    c = ws.cell(1, k); c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top'); c.comment = Comment(NOTES.get(h, h), 'candidate update')
    if h.startswith('JP:'): c.fill = PatternFill('solid', fgColor='FFF2CC')
for r in new:
    ws.append(r); fill = PatternFill('solid', fgColor=DC.FILL[r[3]])
    for k in range(1, 23): ws.cell(ws.max_row, k).fill = fill
for k, w in enumerate([11, 7, 22, 9, 8, 60, 7, 10, 10, 9, 11, 11, 10, 10, 10, 40, 24, 24, 34, 40, 90, 14, 14, 30, 10, 9, 11, 11, 18, 18, 11, 18, 70], 1): ws.column_dimensions[ws.cell(1, k).column_letter].width = w
ws.freeze_panes = 'A2'; ws.auto_filter.ref = f'A1:AG{len(new) + 1}'
dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'W2:W{len(new) + 2002}')
dt = TITLE.replace('Candidates', 'Duplicates', 1)
dh = ['Date', 'Source and search', 'Title', 'DOI', 'Why it is a duplicate', 'First seen', 'Matched record (title start or DOI)']
wd = wb.create_sheet(dt); wd.append(dh)
for k, h in enumerate(dh, 1): c = wd.cell(1, k); c.font = Font(bold=True)
for r in dups: wd.append(r)
for k, w in enumerate([11, 24, 70, 26, 40, 11, 50], 1): wd.column_dimensions[wd.cell(1, k).column_letter].width = w
wd.freeze_panes = 'A2'
out = DC.DIR / f'route_tab_{route}.xlsx'; wb.save(out)
print(json.dumps({'xlsx': str(out), 'sha256': hashlib.sha256(out.read_bytes()).hexdigest(), 'rows': len(new), 'dups': len(dups), 'without_haiku': miss, 'with_abstract': sum(1 for r in new if (r[20] or '').strip()), 'decisions': dict(collections.Counter(r[3] for r in new)), 'haiku': dict(collections.Counter(r[8] for r in new)), 'tab': TITLE, 'dup_tab': dt}))
