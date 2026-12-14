#!/usr/bin/env python3
"""Deprecated wrapper (JP, 2026-12-11): the old PDF fetcher of 2026-12-01, merged into find_pdfs.py. "get LIST [--out DIR]" runs "find_pdfs.py run LIST --out DIR", "adopt FOLDER [--out DIR]" runs
"find_pdfs.py collect DIR --downloads FOLDER --ask --any-age", "status" runs "find_pdfs.py status DIR" (default DIR ~/Documents/sysrevMA/pdfs-staging). A module that imports fetch_pdfs gets find_pdfs
(load_env and the rest). See find_pdfs.py for the routes, the DOI cache, versions and the supplements list."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import find_pdfs as _m

if __name__ == '__main__':
    print('fetch_pdfs.py is deprecated (2026-12-11): it now calls find_pdfs.py; use find_pdfs.py run | collect | status.', file=sys.stderr)
    _m.fetch_pdfs_main(sys.argv[1:])
else:
    sys.modules[__name__] = _m
