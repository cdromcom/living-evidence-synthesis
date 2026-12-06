#!/usr/bin/env python3
"""Adds the linked nodes to the front matter of an SRC page (JP, 2026-12-05): the node IDs of every QUE, EVD, CLM and CVT of the paper as the properties queNodes, evdNodes, clmNodes and cvtNodes (one 'draftID: nodeID' line per node). Reads the node pages written by write_nodes.py, so it runs after it (write_nodes.py calls it at the end). Safe to run again: it replaces what it wrote before.
Usage: python3 src_node_props.py CITEKEY [CITEKEY ...]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import config as C

DG = C.VAULT / 'sysrev/dgraph'; SRC = DG / 'source'
KINDS = [('questions', 'queNodes', 'QUE'), ('evidence', 'evdNodes', 'EVD'), ('claims', 'clmNodes', 'CLM'), ('caveats', 'cvtNodes', 'CVT')]
KEYS = [k for _, k, _ in KINDS]


def _fm(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    return m.group(1) if m else ''


def nodes_of(citekey):
    """{prop key: [(draftID, nodeID, full name)]} from the node pages tagged paper/<citekey>."""
    out = {k: [] for k in KEYS}
    for folder, key, _ in KINDS:
        for f in sorted((DG / folder).glob('*.md')):
            h = _fm(f.read_text(encoding='utf-8')[:12000])
            if f'"paper/{citekey}"' not in h and not re.search(rf'^citekey:\s*{re.escape(citekey)}\s*$', h, re.M): continue
            nid = re.search(r'^nodeID:\s*(\S+)', h, re.M); did = re.search(r'^draftID:\s*(\S+)', h, re.M); al = re.search(r'^aliases:\s*\n\s+- "?(.*?)"?\s*$', h, re.M)
            if nid and al: out[key].append((did.group(1) if did else '', nid.group(1), al.group(1).replace('\\"', '"')))
    return out


def _q(s):
    return json.dumps(s, ensure_ascii=False)


def apply(citekey, dry=False):
    f = SRC / f'{citekey}.md'; t = f.read_text(encoding='utf-8'); m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: raise SystemExit(f'{f.name}: no front matter')
    lines = m.group(1).split('\n'); nd = nodes_of(citekey)
    # drop what an earlier run wrote: the four node properties and the aliases
    out = []; i = 0
    while i < len(lines):
        l = lines[i]
        if re.match(r'^(%s):' % '|'.join(KEYS), l):
            i += 1
            while i < len(lines) and lines[i].startswith('  '): i += 1
            continue
        if l.startswith('aliases:'):
            i += 1   # SRC pages carry no aliases (JP, 2026-12-05)
            while i < len(lines) and lines[i].startswith('  '): i += 1
            continue
        out.append(l); i += 1
    for _, key, _ in KINDS:
        if nd[key]: out += [f'{key}:'] + [f'  - {_q(d + ": " + n)}' for d, n, _ in nd[key]]
    new = '---\n' + '\n'.join(out) + '\n---\n' + t[m.end():]
    if not dry: f.write_text(new, encoding='utf-8')
    return {k: len(v) for k, v in nd.items()}


if __name__ == '__main__':
    for ck in sys.argv[1:]: print(ck, apply(ck))
