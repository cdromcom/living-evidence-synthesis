#!/usr/bin/env python3
"""Nested list of the whole discourse graph: QUE > CLM > EVD > CVT (JP, 2026-12-06). Reads the front matter of every page in sysrev/dgraph/{questions,claims,evidence,caveats}; no model call, no network.
Links used: CLM supports_QUE / refutes_QUE, EVD supports_CLM / refutes_CLM, CVT appliesTo (EVD). A node reachable from several parents is listed under each. Nodes with no parent are listed at the end.
  python3 build_dgraph_nested.py [--out sysrev/indexes/dgraph-2026-12-06.md]"""
import argparse, re, sys
from collections import defaultdict
from datetime import date
from pathlib import Path
VAULT = Path.home() / 'living-synthesis'
DG = VAULT / 'sysrev' / 'dgraph'
FOLDERS = {'QUE': 'questions', 'CLM': 'claims', 'EVD': 'evidence', 'CVT': 'caveats'}
LINK = re.compile(r'\[\[([^\]|]+)(?:\|([^\]]*))?\]\]')


def front(p):
    t = p.read_text(encoding='utf-8'); m = re.match(r'---\n(.*?)\n---', t, re.S)
    d = {}; key = None
    for line in (m.group(1) if m else '').split('\n'):
        if re.match(r'^[A-Za-z_]+:', line):
            key, v = line.split(':', 1); v = v.strip(); d[key] = [] if v == '' else v.strip('"'); continue
        if key and line.strip().startswith('- '):
            if not isinstance(d.get(key), list): d[key] = []
            d[key].append(line.strip()[2:].strip().strip('"'))
    return d


def targets(v):
    out = []
    for s in (v if isinstance(v, list) else [v]):
        for m in LINK.finditer(s or ''): out.append(m.group(1))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('--out', default=str(VAULT / 'sysrev' / 'indexes' / 'dgraph-2026-12-06.md')); a = ap.parse_args()
    nodes = {}   # link target (path without .md) -> info
    for typ, folder in FOLDERS.items():
        for p in sorted((DG / folder).glob(f'{typ} - *.md')):
            f = front(p); tgt = f'sysrev/dgraph/{folder}/{p.stem}'
            src = (targets(f.get('source') or '') or [''])[0]; srclabel = ''
            m = LINK.search(f.get('source') or '')
            if m and m.group(2): srclabel = m.group(2)
            nodes[tgt] = dict(typ=typ, id=f.get('draftID', ''), title=f.get('title') or p.stem[6:], src=srclabel, tier=f.get('evd_tier', ''), f=f)
    children = defaultdict(list); parents = defaultdict(set)   # parent target -> [(child target, 'supports'|'refutes')]
    for t, n in nodes.items():
        f = n['f']
        if n['typ'] == 'CLM':
            for k, rel in (('supports_QUE', 'supports'), ('refutes_QUE', 'refutes')):
                for q in targets(f.get(k)):
                    if q in nodes: children[q].append((t, rel)); parents[t].add(q)
        if n['typ'] == 'EVD':
            for k, rel in (('supports_CLM', 'supports'), ('refutes_CLM', 'refutes')):
                for c in targets(f.get(k)):
                    if c in nodes: children[c].append((t, rel)); parents[t].add(c)
        if n['typ'] == 'CVT':
            for e in targets(f.get('appliesTo')):
                if e in nodes: children[e].append((t, 'applies')); parents[t].add(e)

    def line(t, rel, depth):
        n = nodes[t]; tag = {'refutes': ' (refutes)', 'applies': ''}.get(rel, '')
        extra = f" · {n['tier']}" if n['typ'] == 'EVD' and n['tier'] else ''
        return '    ' * depth + f"- [[{t}|{n['typ']} {n['id']} · {n['title']}]]{tag} ({n['src']}{extra})"

    out = []
    def walk(t, rel, depth, seen):
        out.append(line(t, rel, depth))
        for c, r in sorted(children.get(t, []), key=lambda x: nodes[x[0]]['title'].lower()):
            if c not in seen: walk(c, r, depth + 1, seen | {t})

    ques = sorted((t for t, n in nodes.items() if n['typ'] == 'QUE'), key=lambda t: nodes[t]['title'].lower())
    counts = {k: sum(1 for n in nodes.values() if n['typ'] == k) for k in FOLDERS}
    head = f"""---
page_type: index/discourse-graph
created: {date.today().isoformat()}
generated_by: pipeline/scripts/build_dgraph_nested.py
vault: living-synthesis
status: "test, not validated"
human_verified: no
---

# Discourse graph, nested view ({date.today().isoformat()})

**Inventory.** {counts['QUE']} QUE · {counts['CLM']} CLM · {counts['EVD']} EVD · {counts['CVT']} CVT, from {len({n['src'] for n in nodes.values()})} papers (pilot batch 02 and batch 04 runs, the E1 novelty run and the seven overnight runs). Every page is marked "test, not validated" and no person has read all of them.

**How to read it.** Each question (QUE) lists the claims (CLM) that answer it, each claim lists its evidence (EVD, with its tier), and each evidence lists the caveats (CVT) that apply to it. "(refutes)" marks a link that argues against the parent. The text in brackets is the paper. A node with several parents appears under each of them (so counts below are larger than the inventory). Nodes that have no parent are at the end.

---

"""
    for q in ques: walk(q, 'supports', 0, frozenset())
    tree = '\n'.join(out)
    orphans = []
    for typ in ('CLM', 'EVD', 'CVT'):
        for t, n in sorted(nodes.items(), key=lambda x: x[1]['title'].lower()):
            if n['typ'] == typ and not parents.get(t): orphans.append(line(t, 'supports', 0))
    # a node is also orphaned from the top if it is only reachable from a node that is itself an orphan: reported separately
    reach = set()
    def mark(t):
        if t in reach: return
        reach.add(t)
        for c, _ in children.get(t, []): mark(c)
    for q in ques: mark(q)
    unreach = [t for t, n in nodes.items() if t not in reach]
    tail = f"\n\n---\n\n## Nodes with no parent in the tree ({len(orphans)})\n\n" + ('\n'.join(orphans) if orphans else '_None._')
    tail += f"\n\n## Nodes not reachable from any question ({len(unreach)} of {len(nodes)})\n\nThese pages exist but no question lists them through a chain of links (for example a claim whose question was left out, with its evidence).\n\n" + ('\n'.join(line(t, 'supports', 0) for t in sorted(unreach, key=lambda t: (nodes[t]['typ'], nodes[t]['title'].lower()))) if unreach else '_None._')
    Path(a.out).write_text(head + tree + tail + '\n', encoding='utf-8')
    print(f"wrote {a.out}: {len(out)} tree lines, {len(orphans)} nodes without a parent, {len(unreach)} not reachable; inventory {counts}")


if __name__ == '__main__': main()
