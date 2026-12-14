#!/usr/bin/env python3
"""Deprecated wrapper (JP, 2026-12-11): the screening-tab PDF commands of 2026-12-03, merged into find_pdfs.py. "names | rename | missing [--max-fail N] [--tabs a,b] | serp [--tabs a,b] [--cap N]"
run "find_pdfs.py screening ..." unchanged (files in ~/.cache/lives-bench/screening/pdfs). A module that imports fetch_pdfs_more gets find_pdfs (lookup, try_missing, make_name, verify, http and the rest)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import find_pdfs as _m

if __name__ == '__main__':
    print('fetch_pdfs_more.py is deprecated (2026-12-11): it now calls find_pdfs.py screening; use find_pdfs.py.', file=sys.stderr)
    _m.screening_main(sys.argv[1:])
else:
    sys.modules[__name__] = _m
