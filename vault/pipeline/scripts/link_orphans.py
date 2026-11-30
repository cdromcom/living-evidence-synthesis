#!/usr/bin/env python3
"""Evidence (EVD) and claims (CLM) that answer no question (JP, 2026-11-29): link them up if and only if that is sensible and accurate, with a human before and after the link-up.
  python3 link_orphans.py RUN --xlsx OUT.xlsx        BEFORE: write the proposals to a review sheet (no draft is changed)
  python3 link_orphans.py RUN --decisions FILE.tsv   APPLY: read JP's decisions (tab-separated; columns paper, node, decision, ids; the sheet exported as TSV) and link; writes <paper>/orphan_links_applied.tsv
  python3 link_orphans.py RUN --confirm FILE.tsv     AFTER: JP reads orphan_links_applied.tsv, writes 'undo' in its last column for links he rejects; those links are removed again
A proposal exists only for a secondary EVD (it names the primary EVD(s) it supports): the questions that ALL of its parent EVDs answer, which is accurate because every parent answers them. Tertiary EVD, a secondary EVD whose parents share no question and a CLM
with no question get no proposal; Claude may add a suggestion in the sheet, a human decides. In a run the BEFORE step is part of the stop 'node_review' (node_review.write_tsv); the run is not approved until the decisions are applied and confirmed.
Backups: drafts.before-orphan-links.json."""
import csv, json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl

OPTIONS = ['Accept the proposal', 'Link to the question ids I typed', 'Leave unlinked (no sensible question)', 'Discuss']


def proposals(run, only=None):
    rows = []
    for f in sorted((cl.RUNS / run).glob('*/drafts.json')):
        paper = f.parent.name
        if only and not any(paper.startswith(o) for o in only): continue
        fin = json.loads(f.read_text(encoding='utf-8'))['finals']; qs = {i: v['node']['title'] for i, v in fin.items() if v['node']['type'] == 'QUE'}
        for i, v in fin.items():
            n = v['node']
            if n['type'] not in ('EVD', 'CLM') or n.get('answers_QUE'): continue
            parents = [p for p in (n.get('supports_EVD') or []) if p in fin]; shared = None
            for p in parents:
                s = set(fin[p]['node'].get('answers_QUE') or []); shared = s if shared is None else shared & s
            prop = sorted(shared) if (n['type'] == 'EVD' and n.get('tier') == 'secondary' and shared) else []
            why = ('secondary: its parent EVDs (' + ', '.join(parents) + ') all answer ' + ', '.join(prop)) if prop else ('tertiary: context only' if n.get('tier') == 'tertiary' else ('secondary, but its parent EVDs share no question' if parents else 'no parent EVD and no question'))
            rows.append({'paper': paper, 'id': i, 'type': n['type'], 'tier': n.get('tier', ''), 'statement': n['statement'], 'why': why, 'proposed_ids': prop, 'paper_questions': [f'{k}: {t}' for k, t in qs.items()], 'proposal': n.get('_suggestion', '')})
    return rows


def xlsx(rows, out, title):
    from openpyxl import Workbook
    from openpyxl.worksheet.datavalidation import DataValidation
    import sheet_style as SS
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    for r in [('Orphan evidence', title), ('What this is', 'Evidence (EVD) and claims (CLM) that answer no question yet. The column Proposed question ids is what a script would link (only secondary evidence whose parent evidence all answer the same question). Nothing is linked until you decide.'),
              ('What to do', 'In the yellow column JP decision pick: accept the proposal, link to the question ids you type (JP question ids, for example Q-Q3), leave unlinked, or discuss. Link only when the question is a sensible and accurate home for the node.'),
              ('Afterwards', 'Claude applies your decisions, then sends you a list of every link made (orphan_links_applied.tsv) so you can mark any link as undo.')]: ab.append(r)
    ws = wb.create_sheet('Orphans'); ws.append(['Paper', 'Node', 'Type', 'Tier', 'Statement', 'Why it has no question', 'Proposed question ids', 'Questions of this paper', "Claude's suggestion", 'JP decision', 'JP question ids', 'JP note'])
    for r in rows: ws.append([r['paper'][:40], r['id'], r['type'], r['tier'], r['statement'], r['why'], ', '.join(r['proposed_ids']), '\n'.join(r['paper_questions']), r.get('proposal', ''), '', '', ''])
    dv = DataValidation(type='list', formula1='"' + ','.join(OPTIONS) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'J2:J{max(ws.max_row, 2)}')
    SS.polish(ws, jp_from=10); SS.polish_about(ab); ws.freeze_panes = 'C2'
    for col, w in (('E', 60), ('F', 36), ('H', 60), ('I', 44)): ws.column_dimensions[col].width = w
    wb.save(out)


def apply_decisions(run, tsv):
    by = {}
    for r in csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t'): by[(r['paper'], r['node'])] = r
    done = []
    for f in sorted((cl.RUNS / run).glob('*/drafts.json')):
        d = json.loads(f.read_text(encoding='utf-8')); fin = d['finals']; paper = f.parent.name; ch = False
        prop = {r['id']: r for r in proposals(run) if r['paper'] == paper}
        for (p, node), r in by.items():
            if not paper.startswith(p) and p != paper or node not in fin: continue
            dec = (r.get('decision') or '').lower(); ids = [x.strip() for x in (r.get('ids') or '').replace(';', ',').split(',') if x.strip()]
            if dec.startswith('accept') and node in prop: ids = prop[node]['proposed_ids']
            elif not dec.startswith(('accept', 'link')): continue
            ids = [x for x in ids if x in fin and fin[x]['node']['type'] == 'QUE']
            if not ids: continue
            if not (f.parent / 'drafts.before-orphan-links.json').exists(): shutil.copy2(f, f.parent / 'drafts.before-orphan-links.json')
            fin[node]['node']['answers_QUE'] = ids; fin[node]['status'] = 'questions linked after JP decision'; ch = True; done.append([paper, node, ', '.join(ids), r.get('decision', ''), ''])
        if ch: f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
    out = cl.RUNS / run / 'orphan_links_applied.tsv'
    with open(out, 'w', newline='', encoding='utf-8') as fh: w = csv.writer(fh, delimiter='\t'); w.writerow(['paper', 'node', 'questions linked', 'decision', 'undo']); w.writerows(done)
    print(f'{len(done)} link(s) applied; JP checks {out} and writes undo in the last column of any he rejects')


def confirm(run, tsv):
    n = 0
    for r in csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t'):
        if (r.get('undo') or '').strip().lower() not in ('undo', 'yes', 'x'): continue
        f = cl.RUNS / run / r['paper'] / 'drafts.json'; d = json.loads(f.read_text(encoding='utf-8')); d['finals'][r['node']]['node']['answers_QUE'] = []; d['finals'][r['node']]['status'] = 'link undone by JP'; f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8'); n += 1
    print(f'{n} link(s) undone')


if __name__ == '__main__':
    a = sys.argv; run = a[1]
    if '--decisions' in a: apply_decisions(run, a[a.index('--decisions') + 1])
    elif '--confirm' in a: confirm(run, a[a.index('--confirm') + 1])
    else:
        rows = proposals(run); print(f'{len(rows)} node(s) answer no question; {sum(bool(r["proposed_ids"]) for r in rows)} have a proposal')
        if '--xlsx' in a: xlsx(rows, a[a.index('--xlsx') + 1], f'Run {run}'); print('wrote', a[a.index('--xlsx') + 1])
