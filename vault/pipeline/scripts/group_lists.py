#!/usr/bin/env python3
"""Group long link lists on node pages by subtype (JP, 2026-12-21).

A list of six or more linked nodes in one section (a source's Evidence, Claims, Questions or Caveats; a claim's
Supporting Evidence, Refuting Evidence or Caveats; an evidence page's Supports Claim(s) or Caveats; a question's
Supported By or Refuted By) gets two to six
small group headings (#### Label), proposed by Claude Opus 5.5 (effort medium; JP, 2026-12-20: not Sonnet 5.5) from the items' own titles. Nothing is reworded,
dropped or added: every item keeps its line and any callout under it, and only moves under a heading.

Runs after reverse_links.py (which rewrites some of these sections) and before build-graph.mjs.

  python3 group_lists.py --estimate                  how many lists, tokens and cost; no calls
  python3 group_lists.py --propose [--pages N]       ask Opus 5.5 through the batch API; writes pipeline/runs/group-lists/<run>/proposals.json and raw.json
  python3 group_lists.py --apply FILE.json           writes the groups into the vault (only lists still unchanged)

A proposal is applied only if it covers every item exactly once, has 2 to 6 groups of at least 2 items each, and labels
of at most 4 words. Keys come from ~/.config/lives-ai-raters/.env through llm_batch; they are never printed."""
import argparse, json, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signals_common as sc

VAULT = sc.VAULT
DG = VAULT / 'sysrev' / 'dgraph'
RUNS = VAULT / 'pipeline' / 'runs' / 'group-lists'
MODEL = 'claude-opus-5-6'   # JP, 2026-12-21 (Opus 5.5 before)
MIN_ITEMS = 6
SECTIONS = {   # folder -> headings whose lists are grouped
    'source': [r'#{2,3} 📊 Evidence', r'#{2,3} 💡 Claims', r'#{2,3} ❓ Questions', r'#{2,3} 🛑 Caveats'],
    'claims': [r'### Supporting Evidence', r'### Refuting Evidence', r'### Caveats'],
    'evidence': [r'## Supports Claim\(s\)', r'## Refutes Claim\(s\)', r'## Caveats'],
    'questions': [r'## Supported By', r'## Refuted By'],   # a question's claims and evidence (JP, 2026-12-21)
}
ITEM = re.compile(r'^- \[\[[^\]|]+\|(?:[A-Z]{3} )?([A-Z]-[A-Z]?\d+[a-z]?)[^\]]*\]\]')
SYSTEM = ('You group a list of findings, claims, questions or caveats from one research paper into 2 to 6 groups by '
          'subtype (for example by model, task, outcome, bias domain, or kind of limitation). Each group needs at least 2 items. '
          'Labels are 1 to 4 plain words in sentence case. Use every key exactly once and keep the original order inside a group. '
          'Answer with JSON only: {"groups": [{"label": "...", "keys": ["E-F1", ...]}]}.')


def split_blocks(body):
    """Items with the lines that belong to them (blank lines, callouts, indented lines), and the rest: findings with no
    page of their own, a horizontal rule or any other line, which stay together after the groups."""
    items, rest, cur = [], [], None
    for l in body:
        m = ITEM.match(l)
        if m:
            cur = [m.group(1), re.sub(r'^- \[\[[^\]|]+\|', '', l).split(']]')[0], [l]]; items.append(cur); continue
        if cur is not None and (not l.strip() or l.startswith('>') or l.startswith(' ') or l.startswith('\t')):
            cur[2].append(l); continue
        cur = None; rest.append(l)
    return items, rest


def section_end(lines, start, folder):
    """Where a section's list stops: at the next heading of the same or a higher level, or on a question page at the
    next heading of any level, because "### Also asked in" and the other papers' "#### Supported By (Author 2025)"
    follow the first paper's list."""
    level = 6 if folder == 'questions' else len(lines[start]) - len(lines[start].lstrip('#'))
    return next((i for i in range(start + 1, len(lines)) if re.match(r'^(#+)\s', lines[i]) and len(re.match(r'^(#+)', lines[i]).group(1)) <= level), len(lines))


def lists_in(path: Path):
    """(heading line, [(key, title, block lines)]) for each groupable section with MIN_ITEMS or more items and no groups yet."""
    folder = path.parent.name; text = path.read_text(encoding='utf-8'); lines = text.split('\n'); out = []
    for pat in SECTIONS.get(folder, []):
        start = next((i for i, l in enumerate(lines) if re.fullmatch(pat + r'\s*', l)), None)
        if start is None: continue
        end = section_end(lines, start, folder)
        body = lines[start + 1:end]
        if any(l.startswith('#### ') for l in body): continue   # already grouped
        first = next((i for i, l in enumerate(body) if ITEM.match(l)), None)
        if first is None: continue
        items, _ = split_blocks(body[first:])
        if len(items) >= MIN_ITEMS: out.append((lines[start], items))
    return out


def last_groups(text):
    """The groups of the last JSON answer in the reply. A model sometimes writes an answer, notices it broke a rule
    (a one-item group) and writes a corrected one; matching from the first '{' to the last '}' joined both and failed
    (60 of 62 Opus failures, 2026-12-20)."""
    dec, out, i = json.JSONDecoder(), None, 0
    while (j := text.find('{', i)) != -1:
        try: o, e = dec.raw_decode(text[j:]); i = j + e
        except json.JSONDecodeError: i = j + 1; continue
        g = o.get('groups') if isinstance(o, dict) else None
        if isinstance(g, list) and all(isinstance(x, dict) and isinstance(x.get('label'), str) and isinstance(x.get('keys'), list) for x in g): out = g
    return out


def valid(groups, keys):
    flat = [k for g in groups for k in g['keys']]
    return (2 <= len(groups) <= 6 and sorted(flat) == sorted(keys) and len(flat) == len(set(flat))
            and all(len(g['keys']) >= 2 and 1 <= len(g['label'].split()) <= 4 for g in groups))


def apply_groups(path: Path, heading: str, groups):
    text = path.read_text(encoding='utf-8'); lines = text.split('\n')
    sec = next((s for s in lists_in(path) if s[0] == heading), None)
    if not sec: return False
    items = {k: blk for k, _, blk in sec[1]}
    if not valid(groups, list(items)): return False
    start = lines.index(heading); end = section_end(lines, start, path.parent.name)
    body = lines[start + 1:end]
    first = next(i for i, l in enumerate(body) if ITEM.match(l))
    lead = body[:first]   # the info callout or blank lines before the list stay where they are
    # Findings with no page of their own go last, under their own heading; any other line (a rule, a note) stays after them.
    _, rest = split_blocks(body[first:])
    plain = [l for l in rest if l.startswith('- ')]
    new = []
    for g in groups:
        new += [f'#### {g["label"].strip()}', '']
        for k in g['keys']:
            blk = items[k][:]
            while blk and blk[-1].strip() == '': blk.pop()
            new += blk + ['']
    while rest and not rest[0].strip(): rest.pop(0)
    while rest and not rest[-1].strip(): rest.pop()
    if rest:
        new += (['#### More findings', ''] if plain else []) + rest + ['']
    lines[start + 1:end] = lead + new
    path.write_text('\n'.join(lines), encoding='utf-8')
    return True


def pages():
    return sorted(p for f in SECTIONS for p in (DG / f).glob('*.md'))


def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--estimate', action='store_true'); g.add_argument('--propose', action='store_true'); g.add_argument('--apply')
    ap.add_argument('--pages', type=int, default=0, help='with --propose: only the first N pages that have a list to group')
    args = ap.parse_args()
    if args.apply:
        props = json.loads(Path(args.apply).read_text(encoding='utf-8')); n = 0
        for p in props:
            ok = apply_groups(DG / p['page'], p['heading'], p['groups']); n += ok
            print(('applied ' if ok else 'skipped ') + f'{p["page"]} · {p["heading"]}')
        print(f'{n} of {len(props)} lists grouped.'); return
    todo = [(p, h, items) for p in pages() for h, items in lists_in(p)]
    if args.estimate:
        import llm_batch as lb
        tin = sum(len(SYSTEM) // 4 + sum(len(t) for _, t, _ in items) // 4 + 40 for _, _, items in todo); tout = 150 * len(todo)
        print(f'{len(todo)} lists on {len({p for p, _, _ in todo})} pages; about {tin:,} input tokens; about USD {lb.cost(MODEL, tin, tout, batch=True):.2f} with {MODEL} through the batch API, before thinking tokens.'); return
    import llm_batch as lb
    if args.pages:
        keep = []; seen = []
        for p, h, items in todo:
            if p not in seen:
                if len(seen) >= args.pages: break
                seen.append(p)
            keep.append((p, h, items))
        todo = keep
    reqs = [lb.Req(id=f'{i}', model=MODEL, effort='medium', max_tokens=8000, system=SYSTEM,
                   text=f'Section: {h.lstrip("# ")}\n' + '\n'.join(f'{k}: {t}' for k, t, _ in items)) for i, (p, h, items) in enumerate(todo)]
    run = RUNS / time.strftime('%Y%m%d_%H%M%S'); run.mkdir(parents=True, exist_ok=True)
    job = lb.submit_batch(reqs); (run / 'job.json').write_text(json.dumps(job), encoding='utf-8')   # batch API only (JP, 2026-12-20)
    print(time.strftime('%H:%M:%S'), 'submitted batch', job['id'], job['n'], 'requests', flush=True)
    while (st := lb.poll_batch(job)) == 'running':
        print(time.strftime('%H:%M:%S'), 'progress', lb.batch_progress(job), flush=True); time.sleep(60)
    if st == 'failed': sys.exit(f'batch {job["id"]} failed')
    res = lb.fetch_batch(job); props = []
    for i, (p, h, items) in enumerate(todo):
        r = res[str(i)]; groups = last_groups(r.text or '')
        keys = [k for k, _, _ in items]
        props.append({'page': str(p.relative_to(DG)), 'heading': h, 'groups': groups if groups and valid(groups, keys) else None,
                      'items': {k: t for k, t, _ in items}})
    (run / 'raw.json').write_text(json.dumps({f'{p.relative_to(DG)} | {h}': res[str(i)].text if res[str(i)].ok else f'ERROR {res[str(i)].err}'
                                              for i, (p, h, _) in enumerate(todo)}, indent=2, ensure_ascii=False), encoding='utf-8')
    (run / 'proposals.json').write_text(json.dumps([p for p in props if p['groups']], indent=2, ensure_ascii=False), encoding='utf-8')
    bad = [p['page'] for p in props if not p['groups']]
    print(f'{len(props) - len(bad)} of {len(props)} proposals usable; review {run / "proposals.json"}, then --apply it.' + (f' Unusable: {bad}' if bad else ''))


if __name__ == '__main__':
    main()
