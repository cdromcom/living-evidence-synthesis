#!/usr/bin/env python3
"""Archive the current discourse-graph nodes (QUE, CLM, EVD, CVT) before a new run writes a new set (JP, 2026-11-28: keep the most recent set live, keep the older set
quickly reachable in an archives folder). Nothing is deleted.
  sysrev/dgraph/archive/<label>/{questions,claims,evidence,caveats}/  the older pages, same file names
  sysrev/dgraph/archive/<label>/manifest.json                         date, counts, and per page: file, nodeID, title, sha256
  sysrev/dgraph/archive/<label>/stray-empty-files/                    zero-byte .md files found in the node folders
The app and the pipeline scripts read the four node folders without going into subfolders, so the archive folder is not read as live nodes.
  python3 archive_dgnodes.py --label before-27-seed-run            copy the current nodes into the archive (the live pages stay)
  python3 archive_dgnodes.py --label before-27-seed-run --move     move them (the node folders are empty until the new run writes pages)
  python3 archive_dgnodes.py --list                                 show the archives with their date and page counts
  python3 archive_dgnodes.py --label X --dry                        show what would happen"""
import argparse, hashlib, json, os, re, shutil, sys
from datetime import datetime
from pathlib import Path

VAULT = Path(os.environ.get('LIVES_VAULT') or Path(__file__).resolve().parents[2])
DG = VAULT / 'sysrev' / 'dgraph'
DIRS = ('questions', 'claims', 'evidence', 'caveats')


def meta(p):
    t = p.read_text(encoding='utf-8'); m = re.match(r'---\n(.*?)\n---', t, re.S); fm = m.group(1) if m else ''
    g = lambda k: (re.search(rf'^{k}:\s*(.+)$', fm, re.M) or [None, None])[1]
    return {'file': p.name, 'nodeID': g('nodeID'), 'title': g('title') or p.stem, 'sha256': hashlib.sha256(t.encode()).hexdigest()}


def archive(label, move=False, dry=False):
    dest = DG / 'archive' / label
    if dest.exists() and any(dest.iterdir()): sys.exit(f'{dest} already has files; choose another label')
    pages, stray = {}, []
    for d in DIRS:
        for p in sorted((DG / d).glob('*.md')):
            if p.stat().st_size == 0: stray.append((d, p)); continue
            pages.setdefault(d, []).append(p)
    n = sum(len(v) for v in pages.values()); print(f"{n} pages and {len(stray)} empty files found; archive folder: {dest}")
    if dry: return
    man = {'label': label, 'created': datetime.now().strftime('%Y-%m-%d %H:%M'), 'mode': 'move' if move else 'copy', 'counts': {d: len(v) for d, v in pages.items()}, 'pages': {}}
    for d, ps in pages.items():
        (dest / d).mkdir(parents=True, exist_ok=True)
        for p in ps:
            man['pages'].setdefault(d, []).append(meta(p)); shutil.copy2(p, dest / d / p.name)
            if move: p.unlink()
    for d, p in stray:
        (dest / 'stray-empty-files').mkdir(parents=True, exist_ok=True); shutil.move(str(p), dest / 'stray-empty-files' / f'{d}__{p.name}')
    man['stray_empty_files'] = len(stray)
    (dest / 'manifest.json').write_text(json.dumps(man, indent=1, ensure_ascii=False)); print(f"archived {n} pages ({'moved' if move else 'copied'}); manifest written")


def list_archives():
    for m in sorted((DG / 'archive').glob('*/manifest.json')):
        j = json.loads(m.read_text()); print(f"{m.parent.name}: {j['created']}, {j['mode']}, {sum(j['counts'].values())} pages {j['counts']}, {j.get('stray_empty_files', 0)} empty files")


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('--label'); ap.add_argument('--move', action='store_true'); ap.add_argument('--dry', action='store_true'); ap.add_argument('--list', action='store_true')
    a = ap.parse_args()
    if a.list: list_archives()
    elif a.label: archive(a.label, a.move, a.dry)
    else: ap.error('give --label or --list')
