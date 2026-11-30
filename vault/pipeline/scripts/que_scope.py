#!/usr/bin/env python3
"""Which drafted nodes the MVP shows: only those that connect to a PRIMARY question (JP, 2026-11-30: "focus just on Primary QUEs ... many CLMs, EVDs, CVTs that don't connect to primary QUEs can be safely ignored for now and not shown in .md files or LIVES").

The tier of each question (primary, secondary, tertiary; Spec - QUE tiers.md) is stored in config/que_tiers.json, keyed by vault citekey and the draft id of the question (Q-Q1). A human confirms every tier.
  QUE  kept when its tier is primary
  EVD  kept when it answers a primary question, or supports (supports_EVD) a kept EVD
  CLM  kept when it answers a primary question, or is supported by a kept EVD
  CVT  kept when it applies to a kept EVD
Nothing is deleted from the run: drafts.json and the extraction still hold every node, so a later run that shows all nodes only has to pass --all-nodes.

  python3 que_scope.py status RUN PAPER_FOLDER CITEKEY    list what is kept and what is left out
  python3 que_scope.py prune [--vault DIR] [--dry]         move the pages of left-out nodes to sysrev/dgraph/archive/<date>-not-primary/ and remove the links to them from the remaining pages
Library: tiers(ck) -> {draft id: tier} or None; scope(nodes, tier_by_id) -> (kept ids, left-out ids); filter_body(text, left_out) -> text without the bullets of left-out nodes."""
import json, re, shutil, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C

FILE = C.CFG / 'que_tiers.json'
LABEL_RE = re.compile(r'^\s*- \[\[(?:(?P<target>[^\]|]+)\|(?P<label>(?P<typ>QUE|EVD|CLM|CVT) (?P<id>[A-Za-z]-[A-Za-z0-9]+))|(?P<raw>[A-Za-z]-[A-Za-z0-9]+)\]\])')   # a resolved link (target|TYPE ID - title) or the model's bare [[E-F1]]


def load():
    return json.loads(FILE.read_text(encoding='utf-8')) if FILE.exists() else {}


def tiers(ck):
    """{draft id of a question: tier} for a paper, or None when no tier was recorded or the proposal is not confirmed by a person."""
    e = load().get(ck); return {q: v['tier'] for q, v in e['questions'].items()} if e and e.get('confirmed_by') else None   # a proposal nobody has confirmed does not count


def scope(nodes, tier_by_id):
    """nodes: {id: node dict}. Returns (kept ids, left-out ids)."""
    prim = {q for q, t in tier_by_id.items() if t == 'primary'}
    kept = {i for i, n in nodes.items() if n['type'] == 'QUE' and i in prim}
    evd = {i for i, n in nodes.items() if n['type'] == 'EVD'}; kept_e = {i for i in evd if set(nodes[i].get('answers_QUE') or []) & prim}
    grew = True
    while grew:
        grew = False
        for i in evd - kept_e:
            if set(nodes[i].get('supports_EVD') or []) & kept_e: kept_e.add(i); grew = True
    kept |= kept_e
    kept |= {i for i, n in nodes.items() if n['type'] == 'CLM' and (set(n.get('answers_QUE') or []) & prim or set(n.get('supports') or []) & kept_e)}
    kept |= {i for i, n in nodes.items() if n['type'] == 'CVT' and set(n.get('applies_to') or []) & kept_e}
    return kept, set(nodes) - kept


def filter_body(text, left_out):
    """Drops each node bullet of a left-out node from an SRC body, with the indented lines under it and one blank line after it."""
    lines = text.split('\n'); out = []; i = 0
    while i < len(lines):
        m = LABEL_RE.match(lines[i])
        if m and (m.group('id') or m.group('raw')) in left_out:
            i += 1
            while i < len(lines) and lines[i].startswith((' ', '\t')) and lines[i].strip(): i += 1
            if i < len(lines) and not lines[i].strip(): i += 1
            continue
        out.append(lines[i]); i += 1
    return '\n'.join(out)


def _paper_nodes(run, paper):
    import call_logger as cl
    return {k: v['node'] for k, v in json.loads((cl.RUNS / run / paper / 'drafts.json').read_text(encoding='utf-8'))['finals'].items()}


def status(run, paper, ck):
    t = tiers(ck)
    if t is None: raise SystemExit(f'no question tiers for {ck} in {FILE}: run que_tier.py {run} {paper} {ck}, check the proposal, and have a human confirm it')
    nodes = _paper_nodes(run, paper); kept, out = scope(nodes, t)
    for typ in ('QUE', 'EVD', 'CLM', 'CVT'):
        ids = sorted(i for i, n in nodes.items() if n['type'] == typ)
        print(f"{typ}: {sum(1 for i in ids if i in kept)} of {len(ids)} kept; left out: {', '.join(i for i in ids if i in out) or 'none'}")


def _fm(path):
    t = path.read_text(encoding='utf-8')[:3000]
    return {k: (re.search(rf'^{k}:\s*"?([^"\n]+?)"?\s*$', t, re.M) or [None, ''])[1] for k in ('draftID', 'citekey')}


def left_out_pages(vault):
    """[(folder, stem, id, paper citekey)] of the pages of every left-out node of the papers in que_tiers.json. An EVD, CLM or CVT page is found by its front matter (draftID and citekey), since its file name is made from a headline that the audit no longer holds; a QUE page is found by node_names.node_stem, and a merged question page stays while any member is kept."""
    import node_names as N
    dg = vault / 'sysrev' / 'dgraph'; fm = {}
    for folder in ('evidence', 'claims', 'caveats'):
        for pth in (dg / folder).glob('*.md'): f = _fm(pth); fm[(folder, f['citekey'], f['draftID'])] = pth.stem
    drop = []; keep_q = set()
    for ck, e in load().items():
        nodes = _paper_nodes(e['run'], e['paper_folder'])
        for i, n in nodes.items(): n['_paper'] = e['paper_folder']
        kept, out = scope(nodes, {q: v['tier'] for q, v in e['questions'].items()})
        for i, n in nodes.items():
            folder = N.FOLDER[n['type']]
            if n['type'] == 'QUE':
                if i in kept: keep_q.add(N.node_stem(n))
                else: drop.append((folder, N.node_stem(n), i, ck))
            elif i in out and (folder, ck, i) in fm: drop.append((folder, fm[(folder, ck, i)], i, ck))
    return [d for d in drop if not (d[0] == 'questions' and d[1] in keep_q)]


def prune(vault, dry):
    dg = vault / 'sysrev' / 'dgraph'; day = datetime.now().strftime('%Y-%m-%d'); arc = dg / 'archive' / f'{day}-not-primary'; gone = left_out_pages(vault); moved = []
    for folder, stem, i, ck in gone:
        p = dg / folder / f'{stem}.md'
        if not p.exists(): continue
        moved.append((folder, stem, i))
        if not dry: (arc / folder).mkdir(parents=True, exist_ok=True); shutil.move(str(p), str(arc / folder / p.name))
    dead = {f'sysrev/dgraph/{f}/{s}' for f, s, _ in moved}; ids = {i for _, _, i in moved}; edited = 0
    for p in list(dg.rglob('*.md')) + list((vault / 'sysrev' / 'indexes').glob('*.md')):
        if 'archive' in p.parts: continue
        lines = p.read_text(encoding='utf-8').split('\n'); out = []; k = 0; ch = False
        while k < len(lines):
            l = lines[k]
            if re.match(r'^\s*- ', l) and any(f'[[{d}|' in l or f'[[{d}]]' in l for d in dead):
                ind = len(l) - len(l.lstrip()); k += 1; ch = True
                while k < len(lines) and lines[k].strip() and len(lines[k]) - len(lines[k].lstrip()) > ind: k += 1   # its nested children
                if k < len(lines) and not lines[k].strip() and out and not out[-1].strip(): k += 1
                continue
            out.append(l); k += 1
        if ch:
            edited += 1
            if not dry: p.write_text('\n'.join(out), encoding='utf-8')
    print(f"{'would move' if dry else 'moved'} {len(moved)} page(s) to {arc.relative_to(vault)}: " + ', '.join(f'{f}/{s[:40]}' for f, s, _ in moved[:4]) + (' ...' if len(moved) > 4 else '') + f"; links removed in {edited} remaining page(s)")
    return moved


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['status']: status(*a[1:4])
    elif a[:1] == ['prune']:
        v = Path(a[a.index('--vault') + 1]) if '--vault' in a else C.VAULT; prune(v, '--dry' in a)
    else: print(__doc__)
