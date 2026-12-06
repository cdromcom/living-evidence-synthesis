#!/usr/bin/env python3
"""Writes the overarching research question page (JP, 2026-11-29) and lists every question page of sysrev/dgraph/questions under it as a sub-question. The question comes from provenance/overarching-rq.json; its source is the project authors (no paper), so the page has no snippet.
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
    return f"[[sysrev/indexes/{rq_stem()}|Overarching RQ - {rq()['short']}?]]"


def q(s): return json.dumps(str(s), ensure_ascii=False)


def main():
    c = rq(); stem = rq_stem(); path = C.VAULT / 'sysrev' / 'indexes' / f'{stem}.md'; old = DG / 'questions' / f'{stem}.md'; old_nid = re.search(r'^nodeID: (\S+)', old.read_text(encoding='utf-8'), re.M).group(1) if old.exists() else None; nid = None
    if old.exists(): old.unlink()   # the page used to be in sysrev/dgraph/questions; it lives in sysrev/indexes since 2026-11-29
    if path.exists():
        m = re.search(r'^nodeID: (\S+)', path.read_text(encoding='utf-8'), re.M); nid = m.group(1) if m else None
    nid = nid or old_nid or SL.uuid7()
    subs = {}   # JP, 2026-12-05: each sub-question is a bullet with the papers that ask it nested under it (it was the other way round: papers as headings)
    for f in sorted(os.listdir(DG / 'questions')):
        if not f.endswith('.md') or f[:-3] == stem: continue
        t = (DG / 'questions' / f).read_text(encoding='utf-8')[:6000]
        cks = sorted(set(re.findall(r'^  - "paper/(\S+?)"', t, re.M))) or sorted(set(re.findall(r'^citekey:\s*(\S+)', t, re.M))) or sorted(set(re.findall(r'\[\[sysrev/dgraph/source/([^|\]]+)', t.split('\n---', 2)[1] if t.startswith('---') else '')))
        subs[f[:-3]] = cks
    out = ['---', 'NodeFormality: draft', 'human_reviewed: yes', 'aliases:', f'  - {q("QUE - " + c["long"])}', f'created: {c["created"]}', 'updated: ' + __import__("datetime").datetime.now().strftime('%Y-%m-%d'), f'nodeID: {nid}',
           f'title: {q(c["short"] + "?")}', f'summary: {q(c["short"] + "? Every question taken from a paper is a sub-question of this one.")}', f'source: {q(c["source"])}', 'cssclasses:', '  - dg-node', 'tags:', '  - "dg/que"', '  - "overarching-rq"', '---', '',
           '## Source', '', c['source'], '', '## Question', '', c['long'], '', '### PIRD-OT', '', '> [!info] The question broken into PIRD-OT elements (population, index test, reference test, diagnosis of interest, outcome, timeframe). It has no snippet, because no paper states it.', '', '| Element | In the question |', '| --- | --- |'] + [f'| {a} | {b} |' for a, b in c['pirdot']] + ['', '## Sub-Questions', '',
           '> [!info] Every question taken from a paper answers part of this question. Each sub-question lists the papers that ask it.', '']
    for name in sorted(subs):
        out += [f'- [[sysrev/dgraph/questions/{name}|{name}]]'] + [f'    - [[sysrev/dgraph/source/{ck}|{ck}]]' for ck in subs[name]] + (['    - (paper not recorded on this page)'] if not subs[name] else [])
    out += ['']
    path.write_text('\n'.join(out), encoding='utf-8'); print(f'wrote {path.name}: {sum(len(v) for v in subs.values())} sub-questions')


if __name__ == '__main__': main()
