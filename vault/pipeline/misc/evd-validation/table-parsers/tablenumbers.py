"""Test harness for vault_table_numbers_block.py: runs the same code with the table-parsers copies of repair_cell_text and table_cells."""
import os, re, sys
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import pymupdf as fitz
fitz.TOOLS.mupdf_display_errors(False)
from tablelib import repair_cell_text
def table_cells(page):   # same as pdf_pages.table_cells
    out=[]; rot=page.rotation
    try:
        if rot: page.set_rotation(0)
        tabs=page.find_tables().tables
    except Exception: return out
    finally:
        if rot: page.set_rotation(rot)
    for tb in tabs:
        rows=[[repair_cell_text((c or '').replace('\n',' ')) for c in row] for row in tb.extract()]
        if any(any(c for c in r) for r in rows): out.append(rows)
    return out
exec(compile(open(os.path.join(here,'vault_table_numbers_block.py')).read(),'vault_table_numbers_block.py','exec'))
