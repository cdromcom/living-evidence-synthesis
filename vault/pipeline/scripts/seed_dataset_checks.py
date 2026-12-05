#!/usr/bin/env python3
"""Runs the provenance checks (Dataset check, Dataset FAIRness check, GitHub-hosted data check, links) on every study report PDF in the seed-papers and off-shoot-papers folders (JP, 2026-12-03; not archived-db2023). Does not write to the vault or to provenance-quality-signals.json.
  python3 seed_dataset_checks.py [folder ...]     default folders: seed-papers and off-shoot-papers under ~/Documents/living-synthesis/sysrev/dgraph/source/pdfs; writes ~/.cache/lives-bench/screening/seed_dataset/results.json and summary.csv"""
import csv, json, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'provenance'))
import run_provenance as RP
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parent)); from pdf_dirs import task_dirs, all_pdfs, find_pdf
OUT = Path.home() / '.cache/lives-bench/screening/seed_dataset'; OUT.mkdir(parents=True, exist_ok=True)
ROOT = Path.home() / 'Documents/living-synthesis/sysrev/dgraph/source/pdfs'
FOLDERS = [Path(a).expanduser() for a in sys.argv[1:]] or [d for r in (ROOT / 'seed-papers', ROOT / 'off-shoot-papers', ROOT / 'off-shoot-papers/open-data', ROOT / 'off-shoot-papers/closed-data') for d in task_dirs(r)]
PDFS = {p.name: p for d in FOLDERS for p in sorted(d.glob('*.pdf'))}   # top-level reports only, not supplementary PDFs
SEEDS = list(PDFS)


def one(name):
    t0 = time.time(); p = PDFS[name]
    try: items = RP.collect(str(p), name[:-4][:60], None, None, ()); err = None
    except Exception as e: items, err = [], f'{type(e).__name__}: {str(e)[:200]}'
    return {'pdf': name, 'seconds': round(time.time() - t0, 1), 'error': err, 'items': items}


if __name__ == '__main__':
    t0 = time.time(); print(len(SEEDS), 'study report PDFs', time.strftime('%H:%M:%S'), flush=True)
    with ThreadPoolExecutor(3) as ex: res = list(ex.map(one, SEEDS))
    json.dump(res, open(OUT / 'results.json', 'w'), ensure_ascii=False, indent=1, default=str)
    with open(OUT / 'summary.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['PDF', 'seconds', 'error', 'Data repository status', 'Data repository result', 'Data FAIR status', 'Data FAIR result', 'GitHub data status', 'GitHub data result'])
        for r in res:
            g = {i['id']: i for i in r['items']}; row = [r['pdf'][:150], r['seconds'], r['error'] or '']
            for k in ('data-repo', 'fair-data', 'fair-data-github'): row += [(g.get(k) or {}).get('status', ''), (g.get(k) or {}).get('result', '')[:300]]
            w.writerow(row)
    print('done in', round((time.time() - t0) / 60, 1), 'min', time.strftime('%H:%M:%S'))
