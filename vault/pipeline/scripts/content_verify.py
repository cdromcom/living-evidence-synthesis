#!/usr/bin/env python3
"""Human verification of the CONTENT of the kept nodes against the paper (JP, 2026-11-30). JP is the human in the loop: before the quality-signal run starts and before any SRC page is drafted, he checks that what the
nodes say is what the paper says, so only accurate content is fed to the next stages.

Where it sits in a run (lives_run.py): after the drafting stage, the question tiers (que_tier.py) and the review of node names (node_review.py). The run opens the review stop `content_verification`, writes the two files below, and waits.
node_review checks the wording of the names; this stop checks the content: the numbers, the quote and its page, the claim or caveat against the source crop, and the links to the questions.
Only nodes that connect to a primary question are listed (que_scope.py), so the work is limited to what LIVES will show; with --all-nodes in earlier phases every node is listed.

  python3 content_verify.py write RUN            writes <run>/content_verification.tsv (for a sheet) and <run>/content_verification.html (read-only page: text, quote, page, links, checks and the source crops side by side)
  python3 content_verify.py review RUN [--by NAME]   the person goes through the nodes in the terminal: Enter = accurate; p = partly (type the corrected text); n = not accurate (type the corrected text, or leave it empty to send the node back for a rewrite);
                                                 o = open the source crops; s = skip for now; q = save and stop. A correction replaces the node text (status 'content corrected by JP'); every decision is stored in drafts.json (jp_content).
  python3 content_verify.py apply RUN FILE.tsv   apply the decisions entered in the TSV (columns JP: content accurate?, JP: corrected text, JP: note)
  python3 content_verify.py status RUN           counts per decision
The run goes on after `python3 lives_run.py --resume RUN --approve content_verification`, which is refused while a listed node has no decision or was marked not accurate without a correction. write_src.py stops before any call while this stop is open."""
import csv, html, json, subprocess, sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import re, call_logger as cl, que_scope as QS, node_review as NR, caption_match as CM

FIELD = NR.FIELD
HEAD = ['paper', 'type', 'id', 'text', 'quote', 'page', 'links', 'checks', 'JP: content accurate? (yes / partly / no)', 'JP: corrected text', 'JP: note']
OK = ('accurate', 'partly corrected', 'corrected')


def _kept(M, ck, nodes):
    _, e = QS.entry_for_run(M.m['run_id'], ck)
    if not e: return set(nodes)   # no tiers recorded (all-nodes mode): every node
    return QS.scope(nodes, {q: v['tier'] for q, v in e['questions'].items()})[0]


def _title(nodes, i):
    n = nodes.get(i) or {}; return n.get('title') or n.get('statement') or n.get('limitation') or i


def _images(pdir, n):
    t, sid = n['type'], n.get('source_id') or ''
    pat = {'EVD': f'{sid}_s*.png', 'CLM': f'{sid}_c.png', 'CVT': f'{sid}_c.png', 'QUE': f'{sid}_q.png'}[t]
    return sorted((pdir / 'quote_crops').glob(pat)) if sid else []


def rows(M):
    out = []; flagged = {}
    for ck, p in M.m['papers'].items():
        f = M.dir / ck / 'drafts.json'
        if p.get('failed') or not f.exists(): continue
        d = json.loads(f.read_text(encoding='utf-8')); nodes = {i: v['node'] for i, v in d['finals'].items()}; kept = _kept(M, ck, nodes)
        if ck not in flagged: flagged[ck] = CM.needs_person(M.dir / ck) if (M.dir / ck / 'caption_verify.json').exists() else CM.flagged_labels(M.dir / ck)   # once Sonnet has looked at the flagged crops, only the ones it did not pass are shown
        for nid, v in sorted(d['finals'].items(), key=lambda kv: ('QUE CLM EVD CVT'.split().index(kv[1]['node']['type']), kv[0])):
            if nid not in kept: continue
            n = v['node']; links = []
            lr = n.get('link_reasons') or {}; ld = n.get('link_doubts') or {}; rs_ = lambda x: (f' (why: {lr[x]})' if lr.get(x) else '') + (f' [DOUBT: {ld[x]}]' if ld.get(x) else '')   # the one-line reason of each link (draft-nodes-v6)
            # Link model (JP, 2026-12-05): a CLM supports or refutes a QUE; an EVD supports or refutes a CLM. Nothing else is shown.
            st_ = lambda c, t: ((nodes[c].get('link_stance') or {}).get(t) or {}).get('stance', 'supports or refutes')
            if n['type'] == 'CLM':
                if n.get('answers_QUE'): links.append('; '.join(f'{st_(nid, q)} {q}: {_title(nodes, q)}{rs_(q)}' for q in n['answers_QUE']))
                if n.get('supports'): links.append('evidence: ' + ', '.join(f'{e} ({st_(nid, e)}){rs_(e)}' for e in n['supports']))
            if n['type'] == 'EVD':
                cl_ = [c for c, x in nodes.items() if x['type'] == 'CLM' and nid in (x.get('supports') or [])]
                links.append(', '.join(f'{st_(c, nid)} {c}' for c in cl_) if cl_ else 'no claim (not linked)')
            cited = {f"{'Table' if w.lower().startswith('t') else 'Figure'} {num}" for w, num in re.findall(r'\b(Tables?|Figures?|Fig\.)\s+(\d+)', ' '.join(str(n.get(k, '')) for k in ('statement', 'quote', 'limitation', 'title')))}
            flag = sorted(cited & flagged.get(ck, set()))
            if flag: links.append('CAPTION CHECK: ' + ', '.join(flag) + ' flagged (the 3 embedding models did not match the crop to its caption and Sonnet 5.5 did not confirm it, or did not look yet; look at the source crop)')
            out.append({'paper': ck, 'type': n['type'], 'id': nid, 'text': n.get(FIELD[n['type']], ''), 'quote': n.get('quote') or n.get('original_wording') or '', 'page': n.get('page') or '', 'links': ' | '.join(links), 'checks': NR.checks_of(v),
                        'images': _images(M.dir / ck, n), 'dec': n.get('jp_content') or {}})
    return out


def write(M):
    CM.run_for_run(M)   # JP, 2026-11-30: the 3-model caption check runs before the page is made, so the flags are shown next to the nodes that cite those tables and figures
    rs = rows(M); tsv = M.dir / 'content_verification.tsv'
    with open(tsv, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, delimiter='\t'); w.writerow(HEAD)
        for r in rs: w.writerow([r['paper'], r['type'], r['id'], r['text'], r['quote'], r['page'], r['links'], r['checks'], r['dec'].get('decision', ''), r['dec'].get('correction', ''), r['dec'].get('note', '')])
    h = ['<!doctype html><meta charset=utf-8><title>Content verification ' + html.escape(M.m['run_id']) + '</title><style>body{font:14px system-ui;max-width:1100px;margin:20px auto;padding:0 12px}.n{border:1px solid #ccc;border-radius:8px;padding:10px 12px;margin:10px 0}.n h3{margin:0 0 6px;font-size:15px}.q{color:#444;border-left:3px solid #bbb;padding-left:8px;margin:6px 0}.m{color:#666;font-size:12.5px}img{max-width:100%;border:1px solid #ddd;margin:6px 6px 0 0}</style>',
         f'<h1>Content verification: {html.escape(M.m["run_id"])}</h1><p>{len(rs)} node(s) that connect to a primary question. Check each statement, number, quote and page against the source crop. Record decisions with <code>python3 content_verify.py review {html.escape(M.m["run_id"])}</code> or in the TSV.</p>']
    for r in rs:
        imgs = ''.join(f'<img src="{html.escape(str(i.relative_to(M.dir)))}" alt="source crop" height="170">' for i in r['images'])
        h.append(f'<div class="n"><h3>{r["type"]} {html.escape(r["id"])} <span class="m">({html.escape(r["paper"][:40])}, page {html.escape(str(r["page"]))})</span></h3><div>{html.escape(r["text"])}</div><div class="q">{html.escape(r["quote"])}</div><div class="m">{html.escape(r["links"])}<br>checks: {html.escape(r["checks"])}'
                 + (f'<br>decision so far: {html.escape(r["dec"].get("decision", ""))}' if r['dec'] else '') + f'</div>{imgs}</div>')
    (M.dir / 'content_verification.html').write_text('\n'.join(h), encoding='utf-8')
    print(f'{len(rs)} node(s) to verify: {tsv} and {M.dir / "content_verification.html"}')
    return len(rs)


def _save(M, ck, mutate):
    f = M.dir / ck / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8')); bk = M.dir / ck / 'drafts.before-content-verification.json'
    if not bk.exists(): bk.write_text(f.read_text(encoding='utf-8'), encoding='utf-8')
    mutate(d['finals']); f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')


def _decide(M, ck, nid, decision, correction, note, by):
    def m(fin):
        v = fin[nid]; n = v['node']; fld = FIELD[n['type']]
        n['jp_content'] = {'decision': decision, 'correction': correction, 'note': note, 'by': by, 'date': datetime.now().strftime('%Y-%m-%d')}
        if correction: n[fld] = correction; v['status'] = 'content corrected by JP'
        elif decision == 'accurate': v['status'] = 'content verified by JP'
        else: v['status'] = 'needs rewrite'
    _save(M, ck, m)


def verdict(dec, corr):
    d = (dec or '').strip().lower()
    if d.startswith(('y', 'a')): return 'accurate'
    if d.startswith('p'): return 'partly corrected' if corr else 'partly, no correction'
    if d.startswith('n'): return 'corrected' if corr else 'not accurate'
    return ''


def all_verified(M):
    """(True when every listed node has an accepted decision, the ids still open or sent back)."""
    open_ = [f"{r['paper'][:12]} {r['id']}" for r in rows(M) if (r['dec'].get('decision') not in OK)]
    return not open_, open_


def apply(M, tsv):
    n = 0
    for r in csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t'):
        corr = (r['JP: corrected text'] or '').strip(); v = verdict(r['JP: content accurate? (yes / partly / no)'], corr)
        if v: _decide(M, r['paper'], r['id'], v, corr, r['JP: note'], 'TSV'); n += 1
    ok, left = all_verified(M); print(f'{n} decision(s) applied; ' + ('every listed node is verified' if ok else f'{len(left)} still open or sent back: ' + ', '.join(left[:8]))); return ok


def review(M, by=None, ask=input, opener=lambda ps: subprocess.run(['open', *map(str, ps)])):
    try:
        by = by or ask('Your name (recorded with each decision): ').strip() or 'a human expert'
        for r in rows(M):
            if r['dec'].get('decision') in OK: continue
            while True:
                print(f"\n{r['paper'][:30]}  {r['type']} {r['id']}  (page {r['page']})\n  {r['text']}\n  quote: {r['quote'][:400]}\n  links: {r['links'] or '-'}\n  checks: {r['checks']}\n  source crops: {len(r['images'])}")
                a = ask('  Enter = accurate, p = partly, n = not accurate, o = open the crops, s = skip, q = save and stop: ').strip().lower()
                if a == 'o': opener(r['images']); continue
                if a == 's': break
                if a == 'q': print('saved; the run stays at the review stop'); return False
                if a in ('', 'y'): _decide(M, r['paper'], r['id'], 'accurate', '', '', by); break
                if a in ('p', 'n'):
                    corr = ask('  Corrected text (empty = send the node back for a rewrite): ').strip(); note = ask('  Note (optional): ').strip()
                    _decide(M, r['paper'], r['id'], verdict(a, corr), corr, note, by); break
    except EOFError:
        print('\nno terminal input: review the nodes later with: python3 content_verify.py review ' + M.m['run_id']); return False
    return all_verified(M)[0]


def status(M):
    tot = {}
    for r in rows(M): k = r['dec'].get('decision', 'not yet'); tot[k] = tot.get(k, 0) + 1
    print(tot)


if __name__ == '__main__':
    import lives_run as LR
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(0)
    M = LR.Manifest(a[1]); cl.load_env()
    if a[0] == 'write': write(M)
    elif a[0] == 'review':
        if review(M, a[a.index('--by') + 1] if '--by' in a else None): print(f'every node is verified; resume the run with: python3 lives_run.py --resume {M.m["run_id"]} --approve content_verification')
    elif a[0] == 'apply': apply(M, a[2])
    elif a[0] == 'status': status(M)
    else: print(__doc__)
