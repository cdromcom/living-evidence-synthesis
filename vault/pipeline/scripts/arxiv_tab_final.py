#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt). This is a one-off script of an earlier cycle (embedding or Haiku based); the live sources (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Builds the final arXiv tab (2026-12-02): rows of rows_20261202_032248.json (3-model decisions with the seed abstracts) plus the four Haiku 5.5 columns (title and full abstract, batch) and sorts by Haiku relevance, then decision, then margin. Writes one xlsx with one sheet and prints its path and sha256."""
import hashlib, json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
TITLE = 'Candidates arXiv v4 local snapshot 2026-12-02'
d = json.loads((DC.DIR / 'rows_20261202_032248.json').read_text(encoding='utf-8')); H = d['head']; rows = d['rows']
ans = {}
for l in open(Path.home() / '.cache/lives-bench/screening/llm_abstract_arxiv/answers.jsonl'): j = json.loads(l); ans[j['id']] = j
HK = ['Haiku 5.5 relevance (0-3)', 'Haiku: names an AI system?', 'Haiku: AI evaluates research outputs?', 'Haiku: human or benchmark comparison?']
NH = {HK[0]: 'Claude Haiku 5.5 (batch API, 2026-12-02) read the title and the full abstract and rated the paper: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible for the review question (AI evaluating research outputs, compared with human experts or a reference standard). The tab is sorted by this column first.',
      HK[1]: 'Haiku answer (yes / no / unclear): does the paper name an AI system, language model or agent that is used or studied?', HK[2]: 'Haiku answer (yes / no / unclear): does the AI evaluate, review, screen, score or check research outputs or scholarly documents?', HK[3]: 'Haiku answer (yes / no / unclear): does the paper compare with human experts or a reference standard, or report a benchmark, agreement or accuracy?'}
SK = ['Sonnet 5.5 relevance (0-3)', 'Sonnet: names an AI system?', 'Sonnet: AI evaluates research outputs?', 'Sonnet: human or benchmark comparison?', 'Sonnet: study type', 'Sonnet: research output evaluated', 'Sonnet: quantitative agreement reported?', 'Sonnet relevance compared with Haiku', 'Sonnet: reason']
NS = {SK[0]: 'Claude Sonnet 5.5 (batch API, 2026-12-02 19:29 to 19:33) read the title and full abstract of the include and maybe records (blank for exclude records) without seeing Haiku\'s answers: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible.',
      SK[1]: 'Sonnet answer (yes / no / unclear).', SK[2]: 'Sonnet answer (yes / no / unclear).', SK[3]: 'Sonnet answer (yes / no / unclear).', SK[4]: 'Sonnet: evaluation experiment, tool or method, benchmark dataset, survey or review, opinion or position, other.', SK[5]: 'Sonnet: what kind of research output the AI evaluates (manuscript, abstract, peer review, citation, research idea, protocol, none).', SK[6]: 'Sonnet answer (yes / no / unclear): does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard?',
      SK[7]: 'Computed after both read the records: same = Sonnet and Haiku gave the same relevance; Sonnet higher / lower = Sonnet gave a higher / lower relevance than Haiku (the number of steps is in brackets).', SK[8]: 'Sonnet\'s one-sentence reason for its relevance.'}
SA = {}
_sf = Path.home() / '.cache/lives-bench/screening/llm_sonnet_arxiv/answers.jsonl'
for l in open(_sf): j = json.loads(l); SA[j['id']] = j
head = H[:8] + HK + H[8:] + SK
new = []
for r in rows:
    a = ans[r[17]]; z = SA.get(r[17])
    if z: dlt = z['relevance'] - a['relevance']; sx = [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['study_type'], z['output_evaluated'], z['quantitative_agreement'], 'same' if dlt == 0 else (f'Sonnet higher ({dlt:+d})' if dlt > 0 else f'Sonnet lower ({dlt:+d})'), z['reason']]
    else: sx = [''] * len(SK)
    new.append(r[:8] + [a['relevance'], a['ai'], a['research_objects'], a['benchmark']] + r[8:] + sx)
new.sort(key=lambda r: (-r[8], DC.ORDER[r[3]], -r[7]))
wb = Workbook(); ws = wb.active; ws.title = TITLE; ws.append(head)
notes = dict(DC.NOTES); notes.update(NH); notes.update(NS)
for k, h in enumerate(head, 1):
    c = ws.cell(1, k); c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical='top'); c.comment = Comment(notes.get(h, h), 'candidate update')
    if h.startswith('JP:'): c.fill = PatternFill('solid', fgColor='FFF2CC')
for r in new:
    ws.append(r); fill = PatternFill('solid', fgColor=DC.FILL[r[3]])
    for k in range(1, 23): ws.cell(ws.max_row, k).fill = fill
W = [11, 7, 22, 9, 8, 60, 7, 10, 10, 9, 11, 11, 10, 10, 10, 40, 24, 24, 34, 40, 90, 14, 14, 30, 10, 9, 11, 11, 18, 18, 11, 18, 70]
for k, w in enumerate(W, 1): ws.column_dimensions[ws.cell(1, k).column_letter].width = w
ws.freeze_panes = 'A2'; ws.auto_filter.ref = f'A1:AG{len(new) + 1}'
dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'W2:W{len(new) + 2002}')
out = DC.DIR / 'arxiv_final_tab.xlsx'; wb.save(out)
import collections
print(json.dumps({'xlsx': str(out), 'sha256': hashlib.sha256(out.read_bytes()).hexdigest(), 'rows': len(new), 'head': head, 'with_abstract': sum(1 for r in new if (r[head.index('Abstract')] or '').strip()),
 'haiku': dict(collections.Counter(r[8] for r in new)), 'first3': [[r[8], r[3], r[5][:60]] for r in new[:3]]}, ensure_ascii=False))
