#!/usr/bin/env python3
"""Screening-sheet rules that JP set by hand on 2026-11-30 to 2026-12-02, as code so every candidate tab gets them at ingest (JP, 2026-12-02). Pure functions, no network.

  python3 screen_rules.py check FILE.xlsx [--sheet TITLE]     report year gate, seed matches, labels, blank rows of one candidate tab (read only)
  python3 screen_rules.py section-g TAB LAST_ROW START_ROW   JSON rows of Analysis section G for that tab (live formulas, year gate, Option A)

Rules
  1. Year gate: a record with a Year before 2023 is left out of every count in section G of the Analysis tab. It stays in the tab. A blank Year is kept (YEAR_FROM).
  2. Seed marking: a record whose normalized title starts the same as a seed title (the seed papers are the review's own set) gets SEED_LABEL in Decision and in the JP column, a dropdown value, and an amber row fill.
  3. Dropdowns: Decision = include, maybe, exclude, SEED_LABEL. JP column = yes, no, SEED_LABEL.
  4. Blank rows: a tab has exactly its data rows (+ the header). Google Sheets Remove duplicates counts identical blank rows as duplicates (2026-12-02: 469 removed from a 1000-row grid).
  5. Option A (JP, 2026-12-02): in agreement metrics only JP = yes counts as relevant; JP = no counts as not relevant; any other value (blank, SEED_LABEL) is left out. include = yes, maybe/exclude = no for the ensemble.
Section G (build_section_g) writes the same metrics as table C with the year gate, as live formulas. Golden test: tests/test_screen_rules.py."""
import re, sys
SEED_LABEL = 'Not Applicable - seed paper'
YEAR_FROM = 2023
DECISIONS = ['include', 'maybe', 'exclude', SEED_LABEL]
JP_LABELS = ['yes', 'no', SEED_LABEL]
SEED_FILL = {'red': 1.0, 'green': 0.85, 'blue': 0.4}   # amber, FFD966


def norm(t):
    return re.sub(r'[^a-z0-9]', '', (t or '').lower())


def year_ok(y, year_from=YEAR_FROM):
    """True when the record is kept: Year is blank or unreadable (kept, as in the sheet formulas), or its first four characters are not below year_from."""
    s = str(y if y is not None else '').strip()
    if not s: return True
    return s[:4] >= str(year_from)


def seed_titles(seeds):
    """Titles of the seed papers from daily_candidates.seeds() records. The seed names are PDF file names 'Author et al. - 2024 - Title' (cut at about 100 characters), so the author and year prefix is removed."""
    return [re.sub(r'^.*? - (?:19|20)\d\d - ', '', x['title']) for x in seeds]


def seed_matches(titles, seed_titles, n=40):
    """Index -> seed title for every title whose first n normalized characters equal those of a seed title (a title shorter than n matches only a seed with the same whole normalized title)."""
    S = {norm(s)[:n]: s for s in seed_titles if norm(s)}
    return {i: S[norm(t)[:n]] for i, t in enumerate(titles) if norm(t) and norm(t)[:n] in S}


def finish_tab(ws, seed_titles, dec_header='Decision', jp_prefix='JP: relevant'):
    """Apply rules 2 and 3 to a candidate worksheet built by openpyxl (columns found by header name): seed rows get SEED_LABEL in Decision and JP columns and an amber fill, and both columns get the dropdown
    (any earlier dropdown on the sheet is replaced). Returns {'seed_rows': [(sheet_row, title)], 'before_2023': n, 'data_rows': n}. Call after the data rows are written and before saving."""
    from openpyxl.styles import PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    H = [str(c.value or '') for c in ws[1]]; di = H.index(dec_header) + 1; ji = next(i for i, h in enumerate(H) if h.startswith(jp_prefix)) + 1; ti = H.index('Title') + 1; yi = H.index('Year') + 1
    n = ws.max_row - 1; titles = [ws.cell(r, ti).value for r in range(2, n + 2)]; hit = seed_matches(titles, seed_titles); amber = PatternFill('solid', fgColor='FFD966')
    for i in hit:
        r = i + 2; ws.cell(r, di).value = SEED_LABEL; ws.cell(r, ji).value = SEED_LABEL
        for k in range(1, len(H) + 1): ws.cell(r, k).fill = amber
    ws.data_validations.dataValidation = []
    for col, vals in ((di, DECISIONS), (ji, JP_LABELS)):
        dv = DataValidation(type='list', formula1='"' + ','.join(vals) + '"', allow_blank=True, showErrorMessage=False); ws.add_data_validation(dv); dv.add(f'{ws.cell(1, col).column_letter}2:{ws.cell(1, col).column_letter}{n + 1}')
    return {'seed_rows': [(i + 2, titles[i]) for i in hit], 'before_2023': sum(1 for r in range(2, n + 2) if not year_ok(ws.cell(r, yi).value)), 'data_rows': n}


def requests(sheet_id, n_rows, dec_col, jp_col, n_cols, grid_rows):
    """Sheets API batchUpdate requests for one candidate tab: dropdowns on Decision and JP columns, amber rule for seed rows (inserted first so it wins over the green/gray/red rules), and delete of every blank row below the data. n_rows = data rows without the header. Column indexes are 0-based."""
    def dv(col, vals): return {'setDataValidation': {'range': {'sheetId': sheet_id, 'startRowIndex': 1, 'endRowIndex': n_rows + 1, 'startColumnIndex': col, 'endColumnIndex': col + 1}, 'rule': {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': v} for v in vals]}, 'showCustomUi': True, 'strict': False}}}
    L = lambda c: chr(65 + c)
    rule = {'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': [{'sheetId': sheet_id, 'startRowIndex': 1, 'endRowIndex': n_rows + 1, 'startColumnIndex': 0, 'endColumnIndex': n_cols}],
            'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=${L(dec_col)}2="{SEED_LABEL}"'}]}, 'format': {'backgroundColor': SEED_FILL}}}}}
    return [dv(dec_col, DECISIONS), dv(jp_col, JP_LABELS), rule,
            {'deleteDimension': {'range': {'sheetId': sheet_id, 'dimension': 'ROWS', 'startIndex': n_rows + 1, 'endIndex': grid_rows}}}]   # grid_rows = current rowCount of the tab; send only when grid_rows > n_rows + 1


def _gate(tab, c0, c1, ycol='E'):
    r = f"'{tab}'!${ycol}${c0}:${ycol}${c1}"
    return f'(1-(LEN({r})>0)*(LEFT({r},4)<"{YEAR_FROM}"))'


def build_section_g(tab, last_row, r0, models, votes_col='C', year_col='E', jp_col='P', rank_col='A', n_models=3):
    """The block of section G (rows r0 .. r0+25: title, note, counts, table G, G2), 12 columns wide, as a list of rows of strings and numbers. tab = candidate tab title, last_row = last data row in that tab,
    models = [(name, column letter of 'votes similar')] in sheet order. Row r0+1 (the note) is a placeholder; the G3 static block (correlations, AUC) is not generated here because it is computed from the data."""
    q = f"'{tab}'"; rg = lambda col: f"{q}!${col}$2:${col}${last_row}"; g = _gate(tab, 2, last_row, year_col)
    P = rg(jp_col); pad = lambda row: row + [''] * (12 - len(row))
    rows = [pad([f'G. Same metrics as table C, only records published on or after {YEAR_FROM}-01-01 ({tab}; live formulas)'])]
    rows.append(pad(['(note: fill in with the counts of the day)']))
    t = r0 + 3
    rows += [pad(['Measure', 'Records']),
             pad(['Records in the tab', f"=COUNTA({q}!${rank_col}$2:${rank_col}${last_row})"]),
             pad([f'Left out (Year before {YEAR_FROM})', f'=SUMPRODUCT((LEN({rg(year_col)})>0)*(LEFT({rg(year_col)},4)<"{YEAR_FROM}"))']),
             pad([f'Kept (Year {YEAR_FROM} or later, or no Year)', f'=B{t}-B{t + 1}']),
             pad(['Kept and rated yes', f'=SUMPRODUCT({g}*({P}="yes"))']),
             pad(['Kept and rated no', f'=SUMPRODUCT({g}*({P}="no"))']), pad([])]
    head = r0 + 9; rows.append(pad(['Method', 'True positives', 'False negatives', 'False positives', 'True negatives', 'Labeled', 'Recall', 'Specificity', 'Precision', 'F1 (include class)', 'F1 (exclude class)', 'Macro-F1']))
    meths = [(n, f'{rg(c)}="yes"') for n, c in models] + [(f'Majority (2 of {n_models})', f'{rg(votes_col)}*1>=2'), (f'Lenient (1 or more of {n_models})', f'{rg(votes_col)}*1>=1'), (f'Strict ({n_models} of {n_models})', f'{rg(votes_col)}*1={n_models}')]
    for k, (name, pos) in enumerate(meths):
        r = head + 1 + k
        cnt = lambda lab, neg: f'=SUMPRODUCT({g}*({P}="{lab}")*' + (f'(1-({pos})))' if neg else f'({pos}))')
        rows.append(pad([name, cnt('yes', 0), cnt('yes', 1), cnt('no', 0), cnt('no', 1), f'=B{r}+C{r}+D{r}+E{r}', f'=IF(B{r}+C{r}=0,"",B{r}/(B{r}+C{r}))', f'=IF(E{r}+D{r}=0,"",E{r}/(E{r}+D{r}))', f'=IF(B{r}+D{r}=0,"",B{r}/(B{r}+D{r}))',
                         f'=IF(OR(G{r}="",I{r}=""),"",IF(G{r}+I{r}=0,"",2*G{r}*I{r}/(G{r}+I{r})))', f'=IF(OR(H{r}="",E{r}+C{r}=0),"",IF(H{r}+E{r}/(E{r}+C{r})=0,"",2*H{r}*(E{r}/(E{r}+C{r}))/(H{r}+E{r}/(E{r}+C{r}))))', f'=IF(OR(J{r}="",K{r}=""),"",(J{r}+K{r})/2)']))
    rows.append(pad([]))
    rows.append(pad(['G2. Accuracy and agreement on the same records (live formulas from table G)']))
    rows.append(pad(['Method', 'Accuracy', "Cohen's kappa", 'Phi correlation', 'Micro-F1 (same as accuracy)', 'Macro-F1']))
    for k, (name, _) in enumerate(meths):
        r = head + 1 + k; x = r0 + 19 + k; a = f'(B{r}+E{r})/F{r}'; pe = f'(((B{r}+D{r})*(B{r}+C{r})+(C{r}+E{r})*(D{r}+E{r}))/F{r}^2)'
        rows.append(pad([name, f'=IF(F{r}=0,"",{a})', f'=IF(F{r}=0,"",({a}-{pe})/(1-{pe}))', f'=IF(F{r}=0,"",(B{r}*E{r}-D{r}*C{r})/SQRT((B{r}+D{r})*(B{r}+C{r})*(E{r}+D{r})*(E{r}+C{r})))', f'=B{x}', f'=L{r}']))
    rows.append(pad([]))
    return rows


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'check':
        from openpyxl import load_workbook
        wb = load_workbook(a[1], read_only=True); ws = wb[a[a.index('--sheet') + 1]] if '--sheet' in a else wb.worksheets[0]
        rows = list(ws.iter_rows(values_only=True)); H = [h or '' for h in rows[0]]; data = [r for r in rows[1:]]
        blank = sum(1 for r in data if not any(c not in (None, '') for c in r)); d = [r for r in data if any(c not in (None, '') for c in r)]
        yi, ti = H.index('Year'), H.index('Title'); ji = next(i for i, h in enumerate(H) if h.startswith('JP: relevant')); di = H.index('Decision')
        old = [r for r in d if not year_ok(r[yi])]; bad = [r[ji] for r in d if r[ji] not in (None, '') + tuple(JP_LABELS)]
        print({'tab': ws.title, 'data_rows': len(d), 'blank_rows': blank, 'year_before_2023': len(old), 'examples_before_2023': [(r[ti] or '')[:50] + ' (' + str(r[yi]) + ')' for r in old[:3]],
               'seed_label_rows': sum(1 for r in d if r[di] == SEED_LABEL), 'unexpected_jp_values': bad[:4]})
    elif len(a) >= 4 and a[0] == 'section-g':   # section-g TAB LAST_ROW START_ROW [--models "Name:H,Name:J,Name:L"]: JSON rows for the Analysis tab (write with update_values, USER_ENTERED, range A{START_ROW}:L)
        import json
        ms = [tuple(x.split(':')) for x in a[a.index('--models') + 1].split(',')] if '--models' in a else [('EmbeddingGemma 2', 'H'), ('harrier-oss-v1-0.6b', 'J'), ('DNA-VL-STEER-2B', 'L')]
        print(json.dumps(build_section_g(a[1], int(a[2]), int(a[3]), ms), ensure_ascii=False))
    else: print(__doc__)
