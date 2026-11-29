#!/usr/bin/env python3
"""Rebuilds sysrev/indexes/DGRAPH-TABLE.md: one row per paper that has node pages in sysrev/dgraph (pages are matched to a paper by their citekey property; a merged question lists every citekey).
Columns: questions, claims, evidence, caveats, each as a link to the page. Written 2026-11-29 (the April table pointed to archived nodes).  python3 build_dgraph_table.py"""
import os, re, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C
DG = C.VAULT / 'sysrev' / 'dgraph'; KINDS = [('questions', 'QUE'), ('claims', 'CLM'), ('evidence', 'EVD'), ('caveats', 'CVT')]


def main():
    rows = {}
    for folder, typ in KINDS:
        for f in sorted(os.listdir(DG / folder)):
            if not f.endswith('.md'): continue
            t = (DG / folder / f).read_text(encoding='utf-8')[:6000]
            cks = re.findall(r'^citekey: (\S+)', t, re.M) + re.findall(r'^  - "paper/(\S+?)"', t, re.M) + re.findall(r'\[\[sysrev/dgraph/source/([^|\]]+)\|', t[:t.find('\ntitle:') if '\ntitle:' in t else 3000])
            for ck in {c.strip('@') for c in cks if c.strip('@')}:
                if not (DG / 'source' / f'{ck}.md').exists(): continue
                rows.setdefault(ck, {k: [] for _, k in KINDS})[typ].append(f'[[sysrev/dgraph/{folder}/{f[:-3]}\\|{f[:-3]}]]')
    n = {k: sum(len(r[k]) for r in rows.values()) for _, k in KINDS}
    out = ['---', 'author: Patel et al.', 'page_type: index_table', 'created: 2026-04-28', f'updated: {datetime.now():%Y-%m-%d}', 'generated_by: pipeline/scripts/build_dgraph_table.py', '---', '', '# Discourse-graph table: paper by node type', '',
           '> [!info] One row per paper that has node pages in sysrev/dgraph (archived nodes are not listed). A merged question appears in the row of every paper that asks it.', '',
           f"**Coverage:** {len(rows)} papers · {n['QUE']} QUE links · {n['CLM']} CLM links · {n['EVD']} EVD links · {n['CVT']} CVT links.", '', '| Paper | QUE (questions) | CLM (claims) | EVD (evidence) | CVT (caveats) |', '| --- | --- | --- | --- | --- |']
    for ck in sorted(rows): out.append(f'| [[sysrev/dgraph/source/{ck}\\|{ck}]] | ' + ' | '.join('<br>'.join(rows[ck][k]) for _, k in KINDS) + ' |')
    (C.VAULT / 'sysrev' / 'indexes' / 'DGRAPH-TABLE.md').write_text('\n'.join(out) + '\n', encoding='utf-8'); print(len(rows), 'papers', n)


if __name__ == '__main__': main()
