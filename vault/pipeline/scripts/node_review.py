#!/usr/bin/env python3
"""Human review of the drafted node names (JP, 2026-11-28). The review stop `node_review` of lives_run.py stops the run after the draft stage (the decision models and judges have already looked at the nodes and
restyled what they found) and before quality signals, verification, SRC pages and node pages. This module writes what the human reads and applies what the human decides.
  write_tsv(M)        <run>/node_name_review.tsv: one row per QUE, CLM, EVD and CVT with the first draft, the name after restyling, the automatic checks, and empty JP columns
                      (decision: approve / disapprove, revision: JP's wording). The same rows go to the Drafts tab of the review workbook for JP to fill in.
  apply(run, tsv)     python3 node_review.py apply RUN FILE.tsv: approve keeps the name; a revision replaces it (written to drafts.json with edited_by JP); disapprove without a revision marks the node
                      'needs rewrite' and the run stays stopped. When every node is approved or revised the run can go on: lives_run.py --resume RUN --approve node_review.
Standards the human checks against: Skill-templates.md (EVD, QUE, CLM and CVT statement styles).
  python3 node_review.py write RUN | python3 node_review.py apply RUN FILE.tsv | python3 node_review.py status RUN"""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl

FIELD = {'EVD': 'statement', 'CLM': 'statement', 'QUE': 'title', 'CVT': 'limitation'}
HEAD = ['paper', 'type', 'id', 'name after restyling', 'first draft (if different)', 'checks', 'JP decision (approve / disapprove)', 'JP revision (wording)', 'JP note']


def first_drafts(d):
    out = {}
    for a in (d.get('authors') or {}).values():
        for nid, n in (a.get('nodes') or {}).items(): out.setdefault(nid, n)
    for nid, n in ((d.get('single') or {}).get('nodes') or {}).items(): out.setdefault(nid, n)
    return out


def checks_of(v):
    c = []; wr = v.get('writing_rules') or {}
    if wr and not wr.get('pass'): c.append('writing rules: ' + ', '.join(k for k in ('length_ok', 'parentheses_ok', 'caps_ok', 'has_quote', 'links_to_question', 'link_reasons_ok', 'no_emdash', 'no_statistics', 'single_focus', 'question_ok') if wr.get(k) is False) + ('; numbers not on card ' + ', '.join(wr['numbers_not_on_card']) if wr.get('numbers_not_on_card') else ''))
    dc = v.get('detail_check') or {}
    if dc.get('overall') and dc['overall'] != 'pass': c.append('detail check: ' + dc['overall'] + (' (' + dc['fix'] + ')' if dc.get('fix') else ''))
    dm = v.get('dm') or {}
    if dm.get('score') is not None and dm['score'] < 0.6: c.append(f"decision-model score {dm['score']:.2f}")
    return '; '.join(c) or 'ok'


def write_tsv(M):
    rows = []
    for ck, p in M.m['papers'].items():
        f = M.dir / ck / 'drafts.json'
        if p.get('failed') or not f.exists(): continue
        d = json.loads(f.read_text(encoding='utf-8')); fd = first_drafts(d)
        for nid, v in sorted(d['finals'].items(), key=lambda kv: ('QUE CLM EVD CVT'.split().index(kv[1]['node']['type']), kv[0])):
            n = v['node']; fld = FIELD[n['type']]; first = (fd.get(nid) or {}).get(fld, '')
            rows.append([ck, n['type'], nid, n.get(fld, ''), first if first and first != n.get(fld) else '', checks_of(v), (n.get('jp_review') or {}).get('decision', ''), (n.get('jp_review') or {}).get('revision', ''), ''])
    out = M.dir / 'node_name_review.tsv'
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, delimiter='\t'); w.writerow(HEAD); w.writerows(rows)
    print(f'{len(rows)} node names written to {out}')
    import link_orphans as LO   # BEFORE the link-up (JP, 2026-11-29): evidence and claims with no question go to a sheet with proposals; nothing is linked until JP decides
    left = LO.proposals(M.dir.name)
    if left: LO.xlsx(left, M.dir / 'orphans_review.xlsx', f'Run {M.dir.name}')
    print(f'orphans: {len(left)} node(s) answer no question, {sum(bool(r["proposed_ids"]) for r in left)} with a proposal' + (f' ({M.dir / "orphans_review.xlsx"}); apply JP\'s decisions with link_orphans.py, then JP confirms the list it writes' if left else ''))
    return out


def apply(run, tsv):
    rd = cl.RUNS / run; n_ok = n_rev = n_bad = 0
    by = {}
    for r in csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t'): by.setdefault(r['paper'], []).append(r)
    for paper, rows in by.items():
        f = rd / paper / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8'))
        if not (rd / paper / 'drafts.before-human-review.json').exists(): (rd / paper / 'drafts.before-human-review.json').write_text(f.read_text(encoding='utf-8'), encoding='utf-8')
        for r in rows:
            v = d['finals'].get(r['id'])
            if not v: continue
            dec = (r['JP decision (approve / disapprove)'] or '').strip().lower(); rev = (r['JP revision (wording)'] or '').strip(); n = v['node']; fld = FIELD[n['type']]
            if rev: n[fld] = rev; n['jp_review'] = {'decision': 'revised', 'revision': rev, 'note': r.get('JP note', '')}; v['status'] = 'edited by JP'; n_rev += 1
            elif dec.startswith('approve'): n['jp_review'] = {'decision': 'approved', 'note': r.get('JP note', '')}; v['status'] = 'approved by JP'; n_ok += 1
            elif dec.startswith('disapprove'): n['jp_review'] = {'decision': 'disapproved', 'note': r.get('JP note', '')}; v['status'] = 'needs rewrite'; n_bad += 1
        f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f'approved {n_ok}, revised {n_rev}, disapproved without a revision {n_bad}' + ('; the run stays stopped until those are rewritten' if n_bad else '; the run can go on'))


def status(run):
    rd = cl.RUNS / run; tot = {}
    for f in rd.glob('*/drafts.json'):
        for v in json.loads(f.read_text(encoding='utf-8'))['finals'].values(): s = (v['node'].get('jp_review') or {}).get('decision', 'not reviewed'); tot[s] = tot.get(s, 0) + 1
    print(tot)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'write':
        import lives_run as LR; write_tsv(LR.Manifest(sys.argv[2]))
    elif cmd == 'apply': apply(sys.argv[2], sys.argv[3])
    elif cmd == 'status': status(sys.argv[2])
    else: print(__doc__)
