#!/usr/bin/env python3
"""Writes candidates_yuan_screened.csv to the tab 'embedded-first-arxiv' of the screening Google Sheet (JP 2026-12-11), through the service account (sheets_push.session).
Adds two lookup columns from 'Candidates by source: arXiv' (is the paper already there, and JP's label there). House style from sheet_style.sheets_requests,
a note on every header, Decision colors, frozen header. Refuses to overwrite an existing tab of that name."""
import csv, re, sys, urllib.parse
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import sheets_push as S, sheet_style as ST

TAB = 'embedded-first-arxiv'
CSV = HERE.parents[1] / 'docs' / 'arxiv-embedding-map-2026-12-11' / 'candidates_yuan_screened.csv'
S.load_env(); s = S.session(); q = lambda r: S.API + '/values/' + urllib.parse.quote(r)

meta = s.get(S.API, params={'fields': 'sheets.properties(title,sheetId)'}).json()['sheets']
if any(m['properties']['title'] == TAB for m in meta): sys.exit(f'tab {TAB} already exists; nothing written')
old = s.get(q("'Candidates by source: arXiv'!A1:AZ")).json()['values']; h = old[0]
iid, ijp = h.index('Source id'), h.index('JP: relevant? (yes/no)'); seen = {}
for r in old[1:]:
    m = re.search(r'(\d{4}\.\d{4,5})', r[iid] if len(r) > iid else '')
    if m: seen[m.group(1)] = (r[ijp] if len(r) > ijp else '').strip()

rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
ORDER = {'include': 0, 'maybe': 1, 'ERROR': 2, 'exclude': 3}
rows.sort(key=lambda r: (ORDER[r['Decision (PIRD-based)']], r['task'], int(r['rank_in_task'])))
COLS = [  # (header, csv key or function, note)
 ('Decision (PIRD-based)', 'Decision (PIRD-based)', "Include, maybe or exclude from JP's PIRD rule (2026-12-09), applied to Sonnet 5.5's PIRD-OT extraction. include (light green): an AI system is benchmarked against a human or reference standard with a quantitative outcome, and the object it evaluates is a scholarly research report. maybe (light gray): object or benchmark unclear from the abstract, or the object is a part of a report (citations, claims). exclude (light red): a criterion fails. ERROR (orange): Sonnet gave no usable answer after one retry."),
 ('PIRD decision basis', 'PIRD decision basis', 'Which criterion passed or failed, followed by the Sonnet answers the rule read (AI system, judges quality of research outputs, object evaluated, benchmark, quantitative agreement).'),
 ('Task', 'task', 'The seed task folder (E1-E4, H1-H2, M1-M4) whose average Yuan embedding retrieved this paper; unlabeled = the 4 seeds with no task folder.'),
 ('Rank in task', 'rank_in_task', 'Rank of this paper among the arXiv records for its task by cosine similarity to the task average (1 = most similar; up to 100 per task).'),
 ('Title', 'title', 'Title from the Kaggle arXiv snapshot (file date 2026-11-28).'),
 ('Year', 'year_from_id', 'Year of first submission, read from the arXiv id.'),
 ('arXiv id', 'arxiv_id', 'arXiv identifier.'),
 ('URL', 'url', 'arXiv abstract page.'),
 ('Similarity to task average', 'similarity', 'Cosine similarity (Yuan-embedding-2.0-en, title and abstract) between this paper and the average of the seed vectors of its task; higher = closer.'),
 ('Closest seed', 'closest_seed', 'The single seed paper (PDF file name) most similar to this paper.'),
 ('In v3 Boolean hits', lambda r: 'yes' if r['in_v3_boolean_hits'] == '1' else 'no', 'yes = the version 3 Boolean query of the local arXiv snapshot also returned this paper; no = found only by the embedding search.'),
 ("Already in tab 'Candidates by source: arXiv'", lambda r: 'yes' if r['arxiv_id'] in seen else 'no', "yes = this arXiv id is already a row in the tab 'Candidates by source: arXiv' (matched on the Source id column, 2026-12-11)."),
 ('JP label in arXiv tab', lambda r: seen.get(r['arxiv_id'], ''), "JP's yes or no in 'JP: relevant? (yes/no)' of the tab 'Candidates by source: arXiv'; blank = not labelled there or not in that tab."),
 ('Sonnet 5.5 relevance (0-3)', 'Sonnet relevance (0-3)', 'Sonnet 5.5 (batch API, approved PIRD-OT prompt sha8 5c92a023) relevance: 0 clearly not eligible, 1 unlikely, 2 possible, 3 likely eligible. Blank = no answer.'),
 ('Sonnet decision (relevance rule)', 'Sonnet decision (relevance rule)', 'The earlier rule, for comparison only: relevance 2 or 3 include, 1 maybe, 0 exclude. The Decision column above is the one to use.'),
 ('Sonnet: reason', 'Sonnet reason', "Sonnet's one-sentence reason."),
 ('Sonnet: research output evaluated', 'output_evaluated', 'What the AI system evaluates, in Sonnet words (the PIRD object criterion reads this).'),
 ('Sonnet: human or benchmark comparison?', 'benchmark', 'yes / no / unclear: is the AI compared with a human or other reference standard?'),
 ('Sonnet: quantitative agreement reported?', 'quantitative_agreement', 'yes / no / unclear: does the abstract report a quantitative agreement or accuracy measure?'),
 ('Sonnet: study type', 'study_type', 'evaluation experiment, tool or method, benchmark dataset, survey or review, opinion or position, other.'),
] + [(f'PIRD-OT {k}', f'PIRD {k}', t) for k, t in [('P', 'Population: the research outputs evaluated.'), ('I', 'Index test: the AI system.'), ('R', 'Reference standard: the human or other comparison.'), ('D', 'Diagnosis: the judgement made (quality, validity, correctness).'), ('O', 'Outcome: the quantitative measure reported.'), ('T', 'Type of study.')]] + [
 ('Abstract', 'abstract', 'Abstract from the Kaggle arXiv snapshot.'),
 ('JP: relevant? (yes/no)', lambda r: '', 'Human Expert label (JP): yes or no. Blank = not yet labelled.'),
 ('JP: note', lambda r: '', 'Human Expert note (JP), optional.')]
val = lambda c, r: c(r) if callable(c) else r[c]
data = [[c[0] for c in COLS]] + [[val(c[1], r) for c in COLS] for r in rows]

add = s.post(S.API + ':batchUpdate', json={'requests': [{'addSheet': {'properties': {'title': TAB, 'gridProperties': {'rowCount': len(data) + 5, 'columnCount': len(COLS), 'frozenRowCount': 1}}}}]}).json()
gid = add['replies'][0]['addSheet']['properties']['sheetId']
w = s.put(q(f"'{TAB}'!A1"), params={'valueInputOption': 'RAW'}, json={'values': data}).json(); assert w.get('updatedRows') == len(data), w

layout = []
for i, (head, _, _) in enumerate(COLS):
    vals = [d[i] for d in data[1:]]; k = 'text' if head in ('Abstract', 'PIRD decision basis', 'Sonnet: reason', 'Title') else ST.kind_of(vals)
    if head.startswith('JP'): k = 'brief'
    layout.append((k, min(ST.width_for(k, head, vals), 58), head.startswith('JP')))
reqs = ST.sheets_requests(gid, len(data), layout)
rng = lambda r0, r1, c0, c1: {'sheetId': gid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': c0, 'endColumnIndex': c1}
for word, color in [('include', (0.85, 0.94, 0.83)), ('maybe', (0.90, 0.90, 0.90)), ('exclude', (0.96, 0.80, 0.80)), ('ERROR', (1.0, 0.80, 0.55))]:
    reqs.append({'addConditionalFormatRule': {'rule': {'ranges': [rng(1, len(data), 0, 1)], 'booleanRule': {'condition': {'type': 'TEXT_EQ', 'values': [{'userEnteredValue': word}]}, 'format': {'backgroundColor': dict(zip(('red', 'green', 'blue'), color))}}}, 'index': 0}})
reqs.append({'updateDimensionProperties': {'range': {'sheetId': gid, 'dimension': 'ROWS', 'startIndex': 1, 'endIndex': len(data)}, 'properties': {'pixelSize': 64}, 'fields': 'pixelSize'}})
reqs.append({'updateCells': {'range': rng(0, 1, 0, len(COLS)), 'rows': [{'values': [{'note': c[2]} for c in COLS]}], 'fields': 'note'}})
reqs.append({'setDataValidation': {'range': rng(1, len(data), len(COLS) - 2, len(COLS) - 1), 'rule': {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': 'yes'}, {'userEnteredValue': 'no'}]}, 'showCustomUi': True, 'strict': False}}})
reqs.append({'setBasicFilter': {'filter': {'range': rng(0, len(data), 0, len(COLS))}}})
r = s.post(S.API + ':batchUpdate', json={'requests': reqs}); assert r.ok, r.text[:500]

back = s.get(q(f"'{TAB}'!G2:G")).json()['values']; ids = [x[0] for x in back if x]
assert len(ids) == len(rows) == len(set(ids)), (len(ids), len(rows))
c = {}
for d in data[1:]: c[d[0]] = c.get(d[0], 0) + 1
print('rows', len(ids), c, 'already in arXiv tab', sum(d[11] == 'yes' for d in data[1:]), 'JP labels there', {v: sum(d[12] == v for d in data[1:]) for v in ('yes', 'no')})
print(f'https://docs.google.com/spreadsheets/d/{S.SHEET}/edit?gid={gid}')
