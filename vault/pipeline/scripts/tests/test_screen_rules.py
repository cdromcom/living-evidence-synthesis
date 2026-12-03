"""Offline tests for scripts/screen_rules.py (JP, 2026-12-02). Run: python3 tests/test_screen_rules.py (from scripts/). No network.
Golden check: build_section_g reproduces, cell for cell, the formulas JP validated in the Analysis tab (rows 64-89, saved in tests/golden_g_block_2026-12-02.json)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import screen_rules as R
bad = 0; n_ok = 0
def check(name, cond, detail=''):
    global bad, n_ok
    if cond: n_ok += 1
    else: bad += 1; print('MISMATCH', name, detail)

for y, exp in [('2022', False), ('2023', True), (2024, True), ('2023-05', True), ('', True), (None, True), (' 2019 ', False), ('n.d.', True)]:
    check(f'year_ok {y!r}', R.year_ok(y) is exp)
check('norm', R.norm('The A-I: of 2023!') == 'theai of2023'.replace(' ', '') )
seeds = ['Large language models can accelerate systematic review screening: a pilot study']
T = ['Large Language Models can accelerate systematic review screening - a pilot', 'Large language models can accelerate systematic review screening: a pilot study (v2)', 'Other title', '', 'Large language']
m = R.seed_matches(T, seeds)
check('seed matches by prefix', set(m) == {0, 1}, m)
check('short title is not a seed', 4 not in m and 3 not in m)
check('exact short seed', R.seed_matches(['Short seed'], ['short seed!']) == {0: 'short seed!'})
rq = R.requests(7, 140, 1, 15, 20, 1000)
check('four requests', len(rq) == 4)
check('trim keeps header and data only', rq[3]['deleteDimension']['range']['startIndex'] == 141 and rq[3]['deleteDimension']['range']['endIndex'] == 1000)
check('dropdown ranges', rq[0]['setDataValidation']['range']['startColumnIndex'] == 1 and rq[1]['setDataValidation']['range']['startColumnIndex'] == 15 and rq[0]['setDataValidation']['range']['endRowIndex'] == 141)
check('rule first', rq[2]['addConditionalFormatRule']['index'] == 0 and R.SEED_LABEL in rq[2]['addConditionalFormatRule']['rule']['booleanRule']['condition']['values'][0]['userEnteredValue'])
check('dropdown values', [v['userEnteredValue'] for v in rq[0]['setDataValidation']['rule']['condition']['values']] == ['include', 'maybe', 'exclude', R.SEED_LABEL])
from openpyxl import Workbook
wb = Workbook(); ws = wb.active; ws.append(['Rank', 'Decision', 'Title', 'Year', 'JP: relevant? (yes/no)', 'JP: note'])
ws.append([1, 'include', 'Large language models can accelerate systematic review screening: a pilot study', 2024, '', '']); ws.append([2, 'maybe', 'Other title', 2021, '', ''])
st = R.finish_tab(ws, seeds)
check('finish_tab marks the seed', ws['B2'].value == R.SEED_LABEL and ws['E2'].value == R.SEED_LABEL and ws['B3'].value == 'maybe' and ws['E3'].value in (None, ''), (ws['B2'].value, ws['E2'].value))
check('finish_tab stats', st['data_rows'] == 2 and st['before_2023'] == 1 and len(st['seed_rows']) == 1, st)
check('finish_tab dropdowns', len(ws.data_validations.dataValidation) == 2 and R.SEED_LABEL in ws.data_validations.dataValidation[0].formula1)
check('finish_tab amber fill', ws['C2'].fill.fgColor.rgb.endswith('FFD966'))
G = json.loads((Path(__file__).parent / 'golden_g_block_2026-12-02.json').read_text(encoding='utf-8'))
tab = 'Candidates Elicit 2026-11-24 (ranked)'
M = R.build_section_g(tab, 141, 64, [('EmbeddingGemma 2', 'H'), ('harrier-oss-v1-0.6b', 'J'), ('DNA-VL-STEER-2B', 'L')])
check('block length', len(M) == 26, len(M))
diff = [(64 + i, j) for i in range(26) if i != 1 for j in range(12) if M[i][j] != G[i][j]]
check('block equals the sheet block (rows 64-89 except note row 65)', not diff, diff[:5])
if diff: i, j = diff[0]; print(M[i - 64][j]); print(G[i - 64][j])
print('ok', n_ok, 'bad', bad); sys.exit(1 if bad else 0)
