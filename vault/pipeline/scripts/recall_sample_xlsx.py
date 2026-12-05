#!/usr/bin/env python3
"""Builds the blind labelling workbook from a labelling_wave<N>.csv written by recall_sample.py (house style from sheet_style.py, dropdowns, frozen header and first 3 columns).
  python3 recall_sample_xlsx.py WAVE   -> ~/.cache/lives-bench/screening/recall_sample/labelling_wave<WAVE>.xlsx"""
import csv, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_style as SS
D = Path.home() / '.cache/lives-bench/screening/recall_sample'
wave = sys.argv[1] if len(sys.argv) > 1 else '1'
rows = list(csv.reader(open(D / f'labelling_wave{wave}.csv', newline='', encoding='utf-8')))
wb = Workbook(); ws = wb.active; ws.title = 'Recall sample'
for i, r in enumerate(rows):
    ws.append([int(c) if (i and j == 3 and c.isdigit()) else c for j, c in enumerate(r)])
SS.polish(ws, jp_from=9, max_lines=8)
for col, w in {'A': 9, 'B': 10, 'C': 60, 'D': 7, 'E': 22, 'F': 26, 'G': 30, 'H': 64, 'I': 17, 'J': 34, 'K': 17, 'L': 34}.items(): ws.column_dimensions[col].width = w
ws.freeze_panes = 'D2'
for col in 'IK':
    dv = DataValidation(type='list', formula1='"yes,no,unsure"', allow_blank=True, showErrorMessage=True); ws.add_data_validation(dv); dv.add(f'{col}2:{col}{ws.max_row}')
for r in range(2, ws.max_row + 1):   # the free-text note columns wrap; long URLs stay on one line
    ws.cell(r, 7).alignment = Alignment(horizontal='left', vertical='top', wrap_text=False, indent=1)
wb.save(D / f'labelling_wave{wave}.xlsx'); print('saved', D / f'labelling_wave{wave}.xlsx', ws.max_row - 1, 'records')
