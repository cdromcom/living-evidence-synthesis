#!/usr/bin/env python3
"""Writes the overarching research question page (JP, 2026-11-29) and lists every question page of the vault under it as a sub-question. The question comes from provenance/overarching-rq.json; its source is the project authors (no paper), so the page has no snippet.
Every QUE page that write_nodes.py writes links to this page (property overarchingRQ and a section Overarching Question); this script writes the page they point to. Run by write_nodes.py at the end; also  python3 write_overarching_rq.py"""
import json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, node_names as N, src_layout as SL

CFG = Path(__file__).resolve().parents[1] / 'provenance' / 'overarching-rq.json'
DG = C.VAULT / 'sysrev' / 'dgraph'


def rq():
    return json.loads(CFG.read_text(encoding='utf-8'))


def rq_stem():
    return 'QUE - ' + N.clean(rq()['short']).rstrip('?. ')


def rq_link():
    return f"[[sysrev/dgraph/questions/{rq_stem()}|Overarching RQ - {rq()['short']}?]]"


def q(s): return json.dumps(str(s), ensure_ascii=False)


def main():
    c = rq(); stem = rq_stem(); path = DG / 'questions' / f'{stem}.md'; nid = None
    if path.exists():
        m = re.search(r'^nodeID: (\S+)', path.read_text(encoding='utf-8'), re.M); nid = m.group(1) if m else None
    nid = nid or SL.uuid7()
    subs = {}
    for f in sorted(os.listdir(DG / 'questions')):
        if not f.endswith('.md') or f[:-3] == stem: continue
        t = (DG / 'questions' / f).read_text(encoding='utf-8')[:6000]; test = 'status: "test, not validated"' in t
        cks = sorted(set(re.findall(r'^  - "paper/(\S+?)"', t, re.M))) if test else []
        key = ', '.join(cks) if cks else 'Older questions (not rebuilt in the pilot run)'
        subs.setdefault(key, []).append(f[:-3])
    out = ['---', 'NodeFormality: draft', 'human_reviewed: yes', 'aliases:', f'  - {q("QUE - " + c["long"])}', f'created: {c["created"]}', 'updated: ' + __import__("datetime").datetime.now().strftime('%Y-%m-%d'), f'nodeID: {nid}',
           f'title: {q(c["short"] + "?")}', f'summary: {q(c["short"] + "? Every question taken from a paper is a sub-question of this one.")}', f'source: {q(c["source"])}', 'tags:', '  - "dg/que"', '  - "overarching-rq"', '---', '',
           '## Source', '', c['source'], '', '## Question', '', c['long'], '', '### Snippet: Quote(s) & Screenshots', '', '> [!info] No snippet is available. This is the project\'s own question; no paper states it.', '', '## Sub-Questions', '',
           '> [!info] Every question taken from a paper answers part of this question. Grouped by paper.', '']
    for key in sorted(subs, key=lambda k: (k.startswith('Older'), k)):
        out += [f'### {key}', ''] + [f'- [[sysrev/dgraph/questions/{s}|{s}]]' for s in subs[key]] + ['']
    path.write_text('\n'.join(out), encoding='utf-8'); print(f'wrote {path.name}: {sum(len(v) for v in subs.values())} sub-questions')


if __name__ == '__main__': main()
