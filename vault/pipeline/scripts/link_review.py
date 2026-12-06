#!/usr/bin/env python3
"""A human expert reviews the links between nodes, doubts first, after the models have had their turn (JP, 2026-11-30). Decisions entered in a sheet tab ('Links (review)') are applied to the drafted nodes.

Where it sits in a run (lives_run.py): after drafting (the drafter wrote a one-line reason for every link, prompt draft-nodes-v6), after link_reasons.py has asked Sonnet 5.5 (high effort) to flag links that look wrong or only loosely fit (link_doubts), after the question tiers and the review of node names, and before the content verification stop. The run opens the review stop `link_review`.
Links: an evidence item answers a question (answers_QUE) or supports a primary evidence item (supports_EVD); a claim answers a question (answers_QUE) and rests on evidence (supports); a caveat applies to evidence (applies_to). Only the links of nodes that connect to a primary question are listed.

  python3 link_review.py write RUN             writes <run>/link_review.tsv: one row per link, flagged links first, with the models' reason and doubt and yellow JP columns; the same rows form the tab 'Links (review)' of the review workbook (run_to_gsheet.py)
  python3 link_review.py review RUN [--by NAME]   the person goes through the flagged links in the terminal: Enter = keep, r = remove, c = change the target (type the new id), q = save and stop
  python3 link_review.py apply RUN SOURCE [--gid N]   applies the decisions of the tab or file SOURCE: a local .tsv, .csv or .xlsx, or a link to the Google Sheet (shared by link; --gid picks the tab)
  python3 link_review.py status RUN            counts per decision and the flagged links still open
Decisions (column 'JP: link decision'): keep (the link stands; a corrected reason replaces the model's), remove (the link is deleted from the node), change (the link goes to the id in 'JP: new target id', with the corrected reason; a changed link without a reason is marked needs reason). Every decision is stored in the node (jp_link_review) with who and when; drafts.before-link-review.json keeps the file as it was.
Removing or changing a link can change which nodes connect to a primary question, so apply prints how many nodes are kept before and after. The run goes on after `lives_run.py --resume RUN --approve link_review`, which is refused while a flagged link has no decision."""
import csv, io, json, re, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, que_scope as QS, lives_stages as LS

HEAD = ['run', 'paper', 'from', 'from type', 'from text', 'link', 'to', 'to text', 'reason (model)', 'doubt (model)', 'JP: link decision (keep / remove / change)', 'JP: new target id', 'JP: corrected reason', 'JP: note']
KIND = {'answers_QUE': 'claim to question', 'supports': 'evidence to claim'}   # JP, 2026-12-05: only two kinds of link exist: a CLM supports or refutes a QUE, an EVD supports or refutes a CLM. Other links stored in drafts.json are not reviewed.
FIELD = {'EVD': 'statement', 'CLM': 'statement', 'QUE': 'title', 'CVT': 'limitation'}
OK = ('keep', 'remove', 'change')


def _text(n):
    return n.get(FIELD[n['type']], '') if n else ''


def _kept(M, ck, nodes):
    _, e = QS.entry_for_run(M.m['run_id'], ck)
    return set(nodes) if not e else QS.scope(nodes, {q: v['tier'] for q, v in e['questions'].items()})[0]


def rows(M):
    """One dict per link of a kept node, flagged links first."""
    out = []
    for ck, p in M.m['papers'].items():
        f = M.dir / ck / 'drafts.json'
        if p.get('failed') or not f.exists(): continue
        d = json.loads(f.read_text(encoding='utf-8')); nodes = {i: v['node'] for i, v in d['finals'].items()}; kept = _kept(M, ck, nodes)
        for i, n in nodes.items():
            if i not in kept: continue
            for k in (LS.LINK_KEYS if False else ('answers_QUE', 'supports') if n['type'] == 'CLM' else ()):
                for to in n.get(k) or []:
                    t = nodes.get(to) or {}; dec = (n.get('jp_link_review') or {}).get(to) or {}
                    out.append({'run': M.m['run_id'], 'paper': ck, 'from': i, 'from type': n['type'], 'from text': _text(n), 'link': KIND[k], 'to': to, 'to text': _text(t), 'reason': (n.get('link_reasons') or {}).get(to, ''), 'doubt': (n.get('link_doubts') or {}).get(to, ''), 'dec': dec})
    out.sort(key=lambda r: (not r['doubt'], r['paper'], r['from'], r['to']))
    return out


def write(M):
    rs = rows(M); tsv = M.dir / 'link_review.tsv'
    with open(tsv, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, delimiter='\t'); w.writerow(HEAD)
        for r in rs: w.writerow([r['run'], r['paper'], r['from'], r['from type'], r['from text'], r['link'], r['to'], r['to text'], r['reason'], r['doubt'], r['dec'].get('decision', ''), '', r['dec'].get('reason', ''), r['dec'].get('note', '')])
    print(f"{len(rs)} link(s), {sum(bool(r['doubt']) for r in rs)} flagged by the models: {tsv}")
    return len(rs)


def _load(M, ck):
    f = M.dir / ck / 'drafts.json'; return f, json.loads(f.read_text(encoding='utf-8'))


def _backup(M, ck, f):
    bk = M.dir / ck / 'drafts.before-link-review.json'
    if not bk.exists(): bk.write_text(f.read_text(encoding='utf-8'), encoding='utf-8')


def decide(M, ck, frm, to, decision, new_to='', reason='', note='', by='a human expert'):
    """Applies one decision to the node `frm` of paper `ck`; returns a short description or raises ValueError."""
    f, d = _load(M, ck); _backup(M, ck, f); fin = d['finals']
    if frm not in fin: raise ValueError(f'{frm} is not a node of {ck}')
    n = fin[frm]['node']; day = datetime.now().strftime('%Y-%m-%d'); rec = {'decision': decision, 'by': by, 'date': day, 'note': note}
    keys = [k for k in LS.LINK_KEYS if to in (n.get(k) or [])]
    if not keys: raise ValueError(f'{frm} has no link to {to}')
    if decision == 'keep':
        if reason: n.setdefault('link_reasons', {})[to] = reason; rec['reason'] = reason
    elif decision == 'remove':
        for k in keys: n[k] = [x for x in n[k] if x != to]
        (n.get('link_reasons') or {}).pop(to, None)
    elif decision == 'change':
        if new_to not in fin: raise ValueError(f'new target {new_to} is not a node of {ck}')
        need = {'answers_QUE': 'QUE', 'supports_EVD': 'EVD', 'supports': 'EVD', 'applies_to': 'EVD'}
        if any(fin[new_to]['node']['type'] != need[k] for k in keys): raise ValueError(f"{new_to} is a {fin[new_to]['node']['type']}; this link needs a {' or '.join(sorted({need[k] for k in keys}))}")
        for k in keys: n[k] = [new_to if x == to else x for x in n[k]]
        lr = n.setdefault('link_reasons', {}); old = lr.pop(to, ''); lr[new_to] = reason or (old + ' [needs a new reason]' if old else 'needs a reason'); rec.update(new_target=new_to, reason=reason or 'needs a reason')
    else: raise ValueError(f'unknown decision {decision!r}')
    (n.get('link_doubts') or {}).pop(to, None); n.setdefault('jp_link_review', {})[to] = rec; n['link_checked'] = True
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); return f'{frm} -> {to}: {decision}' + (f' {new_to}' if decision == 'change' else '')


def open_doubts(M):
    """The flagged links that have no decision yet, as 'paper-prefix FROM -> TO'."""
    return [f"{r['paper'][:12]} {r['from']} -> {r['to']}" for r in rows(M) if r['doubt'] and (r['dec'].get('decision') not in OK)]


def all_decided(M):
    left = open_doubts(M); return not left, left


def _kept_count(M):
    n = 0
    for ck, p in M.m['papers'].items():
        f = M.dir / ck / 'drafts.json'
        if p.get('failed') or not f.exists(): continue
        d = json.loads(f.read_text(encoding='utf-8')); nodes = {i: v['node'] for i, v in d['finals'].items()}; n += len(_kept(M, ck, nodes))
    return n


def read_table(source, gid=None):
    """Rows (dicts) of a .tsv, .csv or .xlsx file, or of a Google Sheet shared by link (the tab with --gid)."""
    import screen_papers as SP
    if re.match(r'^https?://', str(source)) and 'docs.google.com/spreadsheets' in source:
        m = re.search(r'/d/([\w-]+)', source); g = gid or (re.search(r'gid=(\d+)', source) or [None, '0'])[1]; src = f'https://docs.google.com/spreadsheets/d/{m.group(1)}/export?format=csv&gid={g}'
        import urllib.request
        data = urllib.request.urlopen(urllib.request.Request(src, headers={'User-Agent': 'lives-link-review'}), timeout=60).read().decode('utf-8-sig')
        if data.lstrip().lower().startswith('<!doctype html'): raise SystemExit('the link returned a sign-in page; share the sheet with "anyone with the link" or download the tab as .csv and give the file')
        return list(csv.DictReader(io.StringIO(data)))
    path = SP.fetch(str(source)); tabs = SP.read_tabs(path); name = next((n for n in tabs if 'link' in n.lower()), next(iter(tabs))); return tabs[name]


def apply(M, source, gid=None, by='a human expert'):
    before = _kept_count(M); n = 0; errs = []
    for r in read_table(source, gid):
        dec = (r.get('JP: link decision (keep / remove / change)') or '').strip().lower()
        if dec not in OK or (r.get('run') and r['run'] != M.m['run_id']): continue   # a sheet can hold the links of several runs; each run applies its own rows
        try: decide(M, r['paper'], r['from'], r['to'], dec, (r.get('JP: new target id') or '').strip(), (r.get('JP: corrected reason') or '').strip(), (r.get('JP: note') or '').strip(), by); n += 1
        except (ValueError, KeyError) as e: errs.append(f"{r.get('from')} -> {r.get('to')}: {e}")
    after = _kept_count(M); ok, left = all_decided(M)
    print(f'{n} decision(s) applied; kept nodes {before} -> {after}; ' + ('every flagged link has a decision' if ok else f'{len(left)} flagged link(s) still open: ' + ', '.join(left[:6])) + (f'; {len(errs)} row(s) not applied: ' + '; '.join(errs[:4]) if errs else ''))
    return ok


def review(M, by=None, ask=input):
    try:
        by = by or ask('Your name (recorded with each decision): ').strip() or 'a human expert'
        for r in rows(M):
            if not r['doubt'] or r['dec'].get('decision') in OK: continue
            while True:
                print(f"\n{r['paper'][:28]}  {r['from']} ({r['from type']}) {r['link']} {r['to']}\n  from: {r['from text']}\n  to:   {r['to text']}\n  reason: {r['reason']}\n  DOUBT:  {r['doubt']}")
                a = ask('  Enter = keep, r = remove, c = change the target, s = skip, q = save and stop: ').strip().lower()
                if a == 's': break
                if a == 'q': print('saved; the run stays at the review stop'); return False
                if a in ('', 'k'): decide(M, r['paper'], r['from'], r['to'], 'keep', by=by); break
                if a == 'r': decide(M, r['paper'], r['from'], r['to'], 'remove', note=ask('  Note (optional): ').strip(), by=by); break
                if a == 'c':
                    new = ask('  New target id: ').strip()
                    try: decide(M, r['paper'], r['from'], r['to'], 'change', new, ask('  Reason for the new link: ').strip(), by=by); break
                    except ValueError as e: print('  ' + str(e)); continue
    except EOFError:
        print('\nno terminal input: review the links later with: python3 link_review.py review ' + M.m['run_id']); return False
    return all_decided(M)[0]


def status(M):
    tot = {}; rs = rows(M)
    for r in rs: k = r['dec'].get('decision') or ('flagged, open' if r['doubt'] else 'not reviewed'); tot[k] = tot.get(k, 0) + 1
    print(tot)


if __name__ == '__main__':
    import lives_run as LR
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(0)
    M = LR.Manifest(a[1]); cl.load_env()
    if a[0] == 'write': write(M)
    elif a[0] == 'review':
        if review(M, a[a.index('--by') + 1] if '--by' in a else None): print(f'every flagged link has a decision; resume the run with: python3 lives_run.py --resume {M.m["run_id"]} --approve link_review')
    elif a[0] == 'apply': apply(M, a[2], a[a.index('--gid') + 1] if '--gid' in a else None, a[a.index('--by') + 1] if '--by' in a else 'a human expert')
    elif a[0] == 'status': status(M)
    else: print(__doc__)
