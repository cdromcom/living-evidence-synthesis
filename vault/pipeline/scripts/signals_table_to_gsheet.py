#!/usr/bin/env python3
"""Workbook (.xlsx, opens in Google Sheets) of the generated Quality Signals tables, one tab per paper (JP, 2026-11-28). Uses src_sections.signals_table and the house style (sheet_style.py).
  python3 signals_table_to_gsheet.py [--out FILE]   papers = the four pilot papers in provenance-quality-signals.json"""
import argparse, re, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import src_sections as X, sheet_style as SS

PAPERS = [('woelfleBenchmarkingHumanAICollaboration2024', 'Woelfle 2024'), ('sarolAssessingCitationIntegrity2024', 'Sarol 2024'), ('bougieGenerativeAdversarialReviews2024a', 'Bougie 2024'), ('tyserAIDrivenReviewSystems2024', 'Tyser 2024')]
HEAD = ['Group', 'Signal', 'Value', 'Where the answer comes from', 'Evidence', 'JP agrees with the value (yes/no)', 'JP note']


def clean(s): return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', re.sub(r'`', '', re.sub(r'\*', '', s))).strip()   # control characters from the PDF text layer cannot go in a worksheet


def table_rows(md, n):
    out = []
    for line in md.splitlines():
        if line.startswith('| ') and '---' not in line:
            c = [clean(x) for x in line.strip().strip('|').split(' | ')]
            if len(c) == n and c[0] not in ('Group', 'Domain', '#'): out.append(c)
    return out


def tables_for(ck):
    paper = X.load_paper(ck); qa, k1 = X.quality_table(paper, {}); tr, k2 = X.tripod_table(paper, {}, len(k1) + 1); sg, _ = X.signals_table(paper, {}, k1, k2, len(k1) + len(k2) + 1)
    return {'appraisal': table_rows(qa, 3), 'tripod': table_rows(tr, 4), 'signals': table_rows(sg, 5)}


KINDS = [('appraisal', 'Quality appraisal', ['Domain and question', 'Rating', 'Evidence']), ('tripod', 'TRIPOD-LLM', ['Item number', 'Item', 'Rating', 'Evidence']), ('signals', 'Quality signals', ['Group', 'Signal', 'Value', 'Where the answer comes from', 'Evidence'])]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default=str(X.VAULT / 'pipeline/misc/evd-validation/quality-signals-table-test/LIVES - Quality appraisal, TRIPOD-LLM and Quality signals tables - 2026-11-28 - four pilot papers.xlsx')); a = ap.parse_args()
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    about = [('Key', 'What it says'), ('What this is', 'The three tables that an SRC page carries, generated for the four pilot papers on 2026-11-28 (12 tabs: Quality appraisal, TRIPOD-LLM and Quality signals for each paper). Nothing here is in the vault or the LIVES app yet.'),
             ('Quality appraisal and TRIPOD-LLM', 'Rated by the models in the 27 Nov run (one Neon rater with a Sol fallback), not the new two-rater setting. Quotes and printed page numbers are in the Evidence column; S-keys such as [S-07] match across the three tabs of one paper.'),
             ('Quality signals', 'Quality appraisal (11 rows) and TRIPOD-LLM (8 rows) values are copied unchanged. Prompt Engineering is a rule on TRIPOD 9a and 6c: Level 1 none, Level 2 some, Level 3 extensive. Seven rows were rated by the models. Live-link, FAIR and statistics rows come from scripts.'),
             ('Caution', 'Sample Size Justification still shows the old power-analysis value. Nothing here has been checked by a person.'),
             ('Live links', 'Links were opened on 2026-11-28 (code, dataset, registration or protocol). A paper with no such link in its main text shows "No link in the paper".'),
             ('Your columns', 'The two yellow columns (JP agrees, JP note) are yours; the script never overwrites them.'),
             ('Source', 'pipeline/scripts/signals_table_to_gsheet.py; table code src_sections.py (quality_table, tripod_table, signals_table)')]
    for r in about: ab.append(r)
    SS.polish_about(ab, key_width=30, text_width=88)
    for ck, tab in PAPERS:
        tb = tables_for(ck)
        for kind, name, head in KINDS:
            ws = wb.create_sheet(f'{name} {tab}'); ws.append(head + ['JP agrees (yes/no)', 'JP note'])
            for r in tb[kind]: ws.append(r + ['', ''])
            SS.polish(ws, jp_from=len(head) + 1); ws.freeze_panes = 'B2'
            dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{chr(65 + len(head))}2:{chr(65 + len(head))}{ws.max_row}')
    wb.save(a.out); print('saved', a.out); print([(ws.title, ws.max_row - 1) for ws in wb])


if __name__ == '__main__': main()
