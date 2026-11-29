#!/usr/bin/env python3
"""Evidence (EVD) and claims (CLM) that answer no question (JP, 2026-11-29): link them up if and only if that is sensible and accurate, and send the rest to a human.
  python3 link_orphans.py RUN [--apply] [--xlsx OUT.xlsx]
Rule applied by the script (--apply): a secondary EVD (it names the primary EVDs it supports) answers the questions that ALL of its parent EVDs answer. Every parent answers them, so the link is accurate; the shared set is written to answers_QUE and the
node is marked 'questions linked through its parent evidence'. Nothing else is linked by a script: a tertiary EVD, a secondary EVD whose parents share no question, and a CLM with no question go to the review sheet (columns: the paper's questions, a proposal when
one exists, JP's dropdown decision and question ids). In a run this happens at the stop 'node_review' (node_review.write_tsv lists the same nodes); a human decides, then  python3 link_orphans.py RUN --decisions FILE.tsv  is not needed:
JP's ids are typed into the sheet and read back by node_review.apply (column 'JP revision') for orphans.  Backups: drafts.before-orphan-links.json."""
import json, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl

OPTIONS = ['Link to the question ids I typed', 'Leave unlinked (no sensible question)', 'Discuss']


def orphans(run, apply=False):
    rows = []; changed = 0
    for pdir in sorted((cl.RUNS / run).glob('*/drafts.json')):
        d = json.loads(pdir.read_text(encoding='utf-8')); fin = d['finals']; paper = pdir.parent.name
        qs = {i: v['node']['title'] for i, v in fin.items() if v['node']['type'] == 'QUE'}
        for i, v in fin.items():
            n = v['node']
            if n['type'] not in ('EVD', 'CLM') or n.get('answers_QUE'): continue
            parents = [p for p in (n.get('supports_EVD') or []) if p in fin]
            shared = None
            for p in parents:
                s = set(fin[p]['node'].get('answers_QUE') or []); shared = s if shared is None else shared & s
            if n['type'] == 'EVD' and n.get('tier') == 'secondary' and shared:
                if apply:
                    n['answers_QUE'] = sorted(shared); v['status'] = 'questions linked through its parent evidence'; n['answers_QUE_via'] = 'all parent EVDs ' + ', '.join(parents); changed += 1
                continue
            reason = 'tertiary: context only' if n.get('tier') == 'tertiary' else ('secondary, but its parent EVDs share no question' if parents else 'no parent EVD and no question')
            rows.append({'paper': paper, 'id': i, 'type': n['type'], 'tier': n.get('tier', ''), 'statement': n['statement'], 'why': reason, 'paper_questions': [f'{k}: {t}' for k, t in qs.items()]})
        if apply and changed:
            b = pdir.parent / 'drafts.before-orphan-links.json'
            if not b.exists(): shutil.copy2(pdir, b)
            pdir.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
    return rows, changed


def xlsx(rows, out, title):
    from openpyxl import Workbook
    from openpyxl.worksheet.datavalidation import DataValidation
    import sheet_style as SS
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    for r in [('Orphan evidence', title), ('What this is', 'Evidence (EVD) and claims (CLM) that answer no question yet. A script already linked the secondary evidence whose parent evidence shares a question. These are the rest.'),
              ('What to do', 'In the yellow column JP decision pick: link to the question ids you type (write them in JP question ids, for example Q-Q3), leave unlinked (no sensible question), or discuss. Link only when the question is a sensible and accurate home for the node.'),
              ('Afterwards', 'Tell Claude; the ids are written to the drafts and the pages are rebuilt.')]: ab.append(r)
    ws = wb.create_sheet('Orphans'); ws.append(['Paper', 'Node', 'Type', 'Tier', 'Statement', 'Why it has no question', 'Questions of this paper', "Claude's proposal", 'JP decision', 'JP question ids', 'JP note'])
    for r in rows: ws.append([r['paper'][:40], r['id'], r['type'], r['tier'], r['statement'], r['why'], '\n'.join(r['paper_questions']), r.get('proposal', ''), '', '', ''])
    dv = DataValidation(type='list', formula1='"' + ','.join(OPTIONS) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'I2:I{max(ws.max_row, 2)}')
    SS.polish(ws, jp_from=9); SS.polish_about(ab); ws.freeze_panes = 'C2'
    for col, w in (('E', 60), ('F', 30), ('G', 60), ('H', 44)): ws.column_dimensions[col].width = w
    wb.save(out)


if __name__ == '__main__':
    run = sys.argv[1]; rows, ch = orphans(run, '--apply' in sys.argv)
    print(f'{ch} secondary EVD linked through their parents; {len(rows)} node(s) left for a human')
    if '--xlsx' in sys.argv: xlsx(rows, sys.argv[sys.argv.index('--xlsx') + 1], f'Run {run}'); print('wrote', sys.argv[sys.argv.index('--xlsx') + 1])
