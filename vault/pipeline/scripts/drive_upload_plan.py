#!/usr/bin/env python3
"""Plans, records and merges the Drive upload of a review workbook's screenshots, split into shards for subagents (JP, 2026-11-28).

A shard is one slice of the file list, handled by one subagent that calls the Drive connector's create_file once per file. Splitting keeps each agent's context small and lets the shards run at the same time.
There is no faster route: Google Drive for desktop is not installed on this computer, and the connector is the only way to put files in Drive.

  python3 drive_upload_plan.py plan RUN [--shards 4] [--links DIR]      list the files, the Drive folders they need, and write runs/<RUN>/drive_upload/shard<i>.json and folders_needed.txt
  python3 drive_upload_plan.py folders RUN                                after the folders exist, read runs/<RUN>/drive_upload/folders.json (path -> Drive folder id) and fill parentId in every shard
  python3 drive_upload_plan.py record RUN SHARD INDEX:ID [INDEX:ID ...]   append results; the id must be 33 characters (a mistyped id is rejected here, not found later)
  python3 drive_upload_plan.py merge RUN                                  write runs/<RUN>/drive_upload/linkmap.json for run_to_gsheet.py --link-map, and list files with no id, two ids or a bad id
  python3 drive_upload_plan.py verify-list RUN SHARD                      print the ids of one shard, for a verification agent to check each with get_file_metadata (title and parent must match)

Each shard entry has: index, rel (<paper>/<kind>/<file>), path (absolute), base64Content ("sha256:<hex>:<absolute path>", the file reference form of create_file), parent (folder path under 05 - Screenshots by run/<RUN>).
Rules for the agents (also in Skill.md): always pass parentId AND contentMimeType "image/png" AND disableConversionToGoogleType true (without them the connector turns each PNG into a Google Doc with OCR text and drops the .png from the title; found 2026-12-06); copy each id from the tool result into `record` without retyping; never upload a file whose index already has a result; report any failure by index.
Order of work: plan, one agent creates the folders (folders_needed.txt) and writes folders.json, folders, N upload agents in parallel, merge, then verify only the shards where merge reported a problem plus one sampled shard."""
import argparse, hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl


def D(run):
    d = cl.RUNS / run / 'drive_upload'; d.mkdir(parents=True, exist_ok=True); return d


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def plan(a):
    links = Path(a.links) if a.links else cl.RUNS / '_links' / a.run
    files = sorted(p for p in links.glob('*/*/*') if p.is_file() and p.name != '.DS_Store')
    ents = []
    for i, p in enumerate(files):
        rel = f'{p.parent.parent.name}/{p.parent.name}/{p.name}'
        ents.append({'index': i, 'rel': rel, 'path': str(p.resolve()), 'base64Content': f'sha256:{sha(p)}:{p.resolve()}', 'parent': f'{p.parent.parent.name}/{p.parent.name}', 'id': None})
    d = D(a.run); n = max(1, a.shards)
    for s in range(n):
        part = [e for e in ents if e['index'] % n == s]; (d / f'shard{s}.json').write_text(json.dumps(part, indent=1), encoding='utf-8')
    folders = sorted({e['parent'] for e in ents} | {e['parent'].split('/')[0] for e in ents})
    (d / 'folders_needed.txt').write_text('\n'.join(folders) + '\n', encoding='utf-8')
    print(f'{len(ents)} file(s) in {n} shard(s); {len(folders)} folder(s) to create under 05 - Screenshots by run/{a.run}/ (folders_needed.txt)')


def shards(run):
    d = D(run); return d, sorted(d.glob('shard*.json'), key=lambda p: int(p.stem[5:]))


def folders(a):
    d, sh = shards(a.run); fm = json.loads((d / 'folders.json').read_text(encoding='utf-8')); miss = set()
    for f in sh:
        part = json.loads(f.read_text(encoding='utf-8'))
        for e in part:
            e['parentId'] = fm.get(e['parent'])
            if not e['parentId']: miss.add(e['parent'])
        f.write_text(json.dumps(part, indent=1), encoding='utf-8')
    print('folders without an id:', sorted(miss) if miss else 'none')


def record(a):
    d = D(a.run); f = d / f'shard{a.shard}.json'; part = json.loads(f.read_text(encoding='utf-8')); by = {e['index']: e for e in part}
    for x in a.pairs:
        i, fid = x.split(':', 1); i = int(i)
        if i not in by: raise SystemExit(f'index {i} is not in shard {a.shard}')
        if len(fid) != 33: raise SystemExit(f'index {i}: id {fid!r} has {len(fid)} characters, not 33; nothing recorded for it')
        by[i].setdefault('ids', []).append(fid); by[i]['id'] = fid
    f.write_text(json.dumps(part, indent=1), encoding='utf-8'); print(f'{sum(1 for e in part if e["id"])} of {len(part)} recorded in shard {a.shard}')


def merge(a):
    d, sh = shards(a.run); m = {}; none = []; dup = []
    for f in sh:
        for e in json.loads(f.read_text(encoding='utf-8')):
            ids = e.get('ids') or []
            if not ids: none.append(e['rel']); continue
            if len(set(ids)) > 1: dup.append((e['rel'], ids))
            m[e['rel']] = f"https://drive.google.com/file/d/{e['id']}/view"
    (d / 'linkmap.json').write_text(json.dumps(m, indent=1), encoding='utf-8')
    print(f'{len(m)} linked; {len(none)} with no id' + (f' (for example {none[:3]})' if none else '') + f'; {len(dup)} with two different ids' + (f' (for example {dup[:2]})' if dup else ''))


def verify_list(a):
    d, _ = shards(a.run)
    for e in json.loads((d / f'shard{a.shard}.json').read_text(encoding='utf-8')):
        if e.get('id'): print(f"{e['id']}\t{e['rel'].split('/')[-1]}\t{e['parentId']}")


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sp = ap.add_subparsers(dest='c', required=True)
    p = sp.add_parser('plan'); p.add_argument('run'); p.add_argument('--shards', type=int, default=4); p.add_argument('--links')
    for n in ('folders', 'merge'): sp.add_parser(n).add_argument('run')
    p = sp.add_parser('record'); p.add_argument('run'); p.add_argument('shard', type=int); p.add_argument('pairs', nargs='+')
    p = sp.add_parser('verify-list'); p.add_argument('run'); p.add_argument('shard', type=int)
    a = ap.parse_args(); {'plan': plan, 'folders': folders, 'record': record, 'merge': merge, 'verify-list': verify_list}[a.c](a)
