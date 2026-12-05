#!/usr/bin/env python3
"""Where the source PDFs are (JP, 2026-12-05): inside seed-papers and off-shoot-papers/open-data (and closed-data) the PDFs sit in one folder per task type (E1-novelty-assessment, E3-error-detection, ...; folder names start with a task id such as E1, M2 or H1). A paper's supplementary folder sits beside its PDF.
  task_dirs(root)        root plus its task-type folders (the 'unlabeled' folder is left out: its papers are ignored in Stage II)
  find_pdf(root, name)   the PDF called name, wherever it sits under root (None if absent)
  all_pdfs(root)         every report PDF under root, not the Archive folder"""
import re
from pathlib import Path
TASK = re.compile(r'^[EMH]\d-')


def task_dirs(root):
    root = Path(root)
    return [root] + (sorted(d for d in root.iterdir() if d.is_dir() and TASK.match(d.name)) if root.is_dir() else [])


def all_pdfs(root):
    return sorted(p for d in task_dirs(root) for p in d.glob('*.pdf'))


def find_pdf(root, name):
    return next((d / name for d in task_dirs(root) if (d / name).is_file()), None)
