#!/usr/bin/env python3
"""Question merges across papers, grounded in EmbeddingGemma 2 (JP, 2026-11-28). Run before write_src.py and write_nodes.py for a batch of papers.
Reads the drafted QUE nodes (drafts.json, final titles) of the papers, embeds the titles with EmbeddingGemma 2 (local, same function as consolidate_questions.py) and writes pipeline/provenance/question-merges.json:
  identical wording (same text after normalizing)        status approved   (one question asked twice; no judgement needed)
  cosine similarity 0.95 or more, different wording        status pending    (JP decides; `--approve QM-03`)
  cosine similarity 0.90 to 0.95, different wording        listed under related_not_merged (never merged)
node_names.node_stem() and write_nodes.py read the approved groups: the members share one page (the canonical question; the other wordings become aliases and "Also stated as" quotes).
Existing approvals in the file are kept. Nothing merges without status approved.
  python3 question_merges.py RUN:PAPER_FOLDER [RUN:PAPER_FOLDER ...] [--approve QM-03 ...] [--dry]"""
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import consolidate_questions as CQ, node_names as N, call_logger as cl

NEAR, RELATED = 0.95, 0.90


def norm(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()


def load(pairs):
    qs = []
    for pr in pairs:
        run, paper = pr.split(':', 1)
        for k, v in json.loads((cl.RUNS / run / paper / 'drafts.json').read_text(encoding='utf-8'))['finals'].items():
            n = v['node']
            if n['type'] == 'QUE': qs.append({'paper': paper, 'id': n['id'], 'title': n['title']})
    return qs


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('pairs', nargs='+'); ap.add_argument('--approve', nargs='*', default=[]); ap.add_argument('--dry', action='store_true'); a = ap.parse_args()
    qs = load(a.pairs); S = CQ.embed([q['title'] for q in qs]); old = json.loads(N.MERGES_FILE.read_text(encoding='utf-8')) if N.MERGES_FILE.exists() else {'groups': []}
    key = lambda members: frozenset((m['paper'], m['id']) for m in members); prev = {key(g['members']): g for g in old.get('groups', [])}
    # union-find over pairs that are identical or near
    parent = list(range(len(qs)))
    def find(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(len(qs)):
        for j in range(i + 1, len(qs)):
            if norm(qs[i]['title']) == norm(qs[j]['title']) or S[i][j] >= NEAR: parent[find(i)] = find(j)
    comps = {}
    for i in range(len(qs)): comps.setdefault(find(i), []).append(i)
    groups, n_ = [], 0
    for c in comps.values():
        if len(c) < 2: continue
        n_ += 1; members = [qs[i] for i in c]; ident = len({norm(m['title']) for m in members}) == 1; mn = min(S[i][j] for i in c for j in c if i != j)
        g = prev.get(key(members)) or {'id': f'QM-{n_:02d}', 'status': 'approved' if ident else 'pending', 'basis': ('identical wording' if ident else 'cosine similarity') + f', EmbeddingGemma 2, minimum {mn:.3f}'}
        order = {p.split(':', 1)[1]: i for i, p in enumerate(a.pairs)}; members.sort(key=lambda m: (order[m['paper']], m['id']))
        g.update(members=[{'paper': m['paper'], 'id': m['id'], 'title': m['title']} for m in members], canonical={'paper': members[0]['paper'], 'id': members[0]['id']}, canonical_title=members[0]['title'], similarity_min=round(mn, 3))
        groups.append(g)
    for g in groups:
        if g['id'] in a.approve: g['status'] = 'approved'; g['approved_by'] = 'JP'
    inside = {(m['paper'], m['id']) for g in groups for m in g['members']}; related = []
    for i in range(len(qs)):
        for j in range(i + 1, len(qs)):
            if RELATED <= S[i][j] < NEAR and not ((qs[i]['paper'], qs[i]['id']) in inside and (qs[j]['paper'], qs[j]['id']) in inside and find(i) == find(j)):
                related.append({'similarity': round(S[i][j], 3), 'a': {k: qs[i][k] for k in ('paper', 'id', 'title')}, 'b': {k: qs[j][k] for k in ('paper', 'id', 'title')}})
    related.sort(key=lambda r: -r['similarity']); out = {'model': 'EmbeddingGemma 2', 'thresholds': {'near': NEAR, 'related': RELATED}, 'papers': a.pairs, 'groups': groups, 'related_not_merged': related}
    print(f"{len(qs)} questions, {len(groups)} group(s): " + ', '.join(f"{g['id']} {g['status']}" for g in groups) + f"; {len(related)} related pair(s) not merged")
    if not a.dry: N.MERGES_FILE.parent.mkdir(parents=True, exist_ok=True); N.MERGES_FILE.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding='utf-8'); print('wrote', N.MERGES_FILE)


if __name__ == '__main__':
    main()
