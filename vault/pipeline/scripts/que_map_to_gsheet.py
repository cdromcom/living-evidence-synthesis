#!/usr/bin/env python3
"""One workbook that shows how the questions (QUE, with their proposed tier) relate to the evidence (EVD), claims (CLM) and caveats (CVT) of the pilot papers (JP, 2026-11-29). Cells that are orphans (a node that links to nothing, or a question that nothing links to)
are orange for JP's review; links a script made through parent evidence are blue (check them afterwards); a proposed new question is orange too and is not in the vault until JP agrees. JP's columns are yellow (house style).
  python3 que_map_to_gsheet.py OUT.xlsx"""
import json, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl, config as C, sheet_style as SS

PAPERS = [('2026-11-27_batch02', 'Woelfle-et-al-2024-Benchmarking-Human-AI-collabo', 'woelfleBenchmarkingHumanAICollaboration2024', 'Woelfle 2024'), ('2026-11-27_batch02', 'Sarol-et-al-2024-Assessing-citation-integrity', 'sarolAssessingCitationIntegrity2024', 'Sarol 2024'),
          ('2026-11-27_batch02', 'Bougie-et-al-2024-Generative-Adversarial-Reviews', 'bougieGenerativeAdversarialReviews2024a', 'Bougie 2024'), ('2026-11-27_batch04', 'Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua', 'tyserAIDrivenReviewSystems2024', 'Tyser 2024')]
# proposed tiers (Spec - QUE tiers.md, 2026-11-29): (paper, id) -> (tier, answers_RQ or supports_QUE, reason)
TIER = {('Woelfle', 'Q-Q1'): ('primary', 'P, I, O', 'accuracy of LLMs on appraisal against human consensus'), ('Woelfle', 'Q-Q2'): ('primary', 'P, I, O', 'speed and effort of reaching consensus'), ('Woelfle', 'Q-Q3'): ('primary', 'P, I, O', 'accuracy on one appraisal task'),
        ('Woelfle', 'Q-Q4'): ('primary', 'P, I, O', 'accuracy on one appraisal task'), ('Woelfle', 'Q-Q5'): ('primary', 'P, I, O', 'accuracy on one appraisal task'), ('Woelfle', 'Q-Q6'): ('secondary', 'supports Q-Q1, Q-Q3, Q-Q4, Q-Q5', 'explains the accuracy answers'),
        ('Woelfle', 'Q-Q7'): ('primary', 'P, I, O', 'accuracy of several models combined'), ('Woelfle', 'Q-Q8'): ('primary', 'P, I, O', 'speed and effort of human plus LLM'),
        ('Sarol', 'Q-Q1'): ('primary', 'P, I, O', 'accuracy of NLP models on citation checking'), ('Sarol', 'Q-Q2'): ('primary', 'P, I, O', 'accuracy of NLP models on citation checking'), ('Sarol', 'Q-Q3'): ('primary', 'P, I, O', 'accuracy of NLP models on citation checking'),
        ('Bougie', 'Q-Q2'): ('secondary', 'supports Q-Q3', 'a factor that explains review quality'), ('Bougie', 'Q-Q3'): ('primary', 'P, I, O', 'quality of AI review against human review'), ('Bougie', 'Q-Q4'): ('primary', 'P, I, O', 'accuracy of predicting acceptance'),
        ('Bougie', 'Q-Q6'): ('secondary', 'supports Q-Q3', 'the human baseline the AI is compared with'), ('Tyser', 'Q-Q1'): ('primary', 'P, I, O', 'quality of AI review against human review'), ('Tyser', 'Q-Q2'): ('secondary', 'supports Q-Q1', 'evaluates the judge of review quality'),
        ('Tyser', 'Q-Q3'): ('secondary', 'supports Q-Q1', 'evaluates the judge of review quality'), ('Tyser', 'Q-Q4'): ('primary', 'P, I, O', 'accuracy of finding errors'), ('Tyser', 'Q-Q5'): ('primary', 'P, I, O', 'agreement of review scores'),
        ('Tyser', 'Q-Q6'): ('primary', 'P, I, O', 'broad accuracy of AI review'), ('Tyser', 'Q-Q7'): ('secondary', 'supports Q-Q1', 'acceptance by users')}
NEW = {'paper': 'Woelfle 2024', 'id': 'Q-Q9 (proposed)', 'title': 'How much do LLMs cost, and how long do they take, when appraising research reports?', 'tier': 'primary', 'rq': 'I, O (cost and speed)',
       'reason': 'The overarching RQ asks about speed and cost; no current question does. Woelfle E-F16 (cost and run time) has no question.', 'evd': ['E-F16']}
ORANGE = PatternFill('solid', fgColor='F8CBAD'); BLUE = PatternFill('solid', fgColor='BDD7EE')


def load():
    out = []
    for run, paper, ck, short in PAPERS:
        d = json.loads((cl.RUNS / run / paper / 'drafts.json').read_text(encoding='utf-8'))['finals']
        notes = json.loads((C.VAULT / 'sysrev' / 'dgraph' / 'source' / 'src-audits' / f'{ck}.audit.json').read_text(encoding='utf-8'))['page_parts']['node_notes']
        out.append((short, paper.split('-')[0], {k: v for k, v in d.items()}, notes))
    return out


def label(nid, nodes, notes):
    n = nodes[nid]['node']; h = (notes.get(nid) or {}).get('headline')
    return f"{nid}: {h or n.get('statement') or n.get('limitation') or n.get('title')}"


def build(out):
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    for r in [('Questions, evidence, claims and caveats', 'How the questions of four pilot papers (Woelfle, Sarol, Bougie, Tyser) relate to their evidence (EVD), claims (CLM) and caveats (CVT), with a proposed tier for each question (primary, secondary, tertiary; see Spec - QUE tiers).'),
              ('Colors', 'Orange: an orphan for JP to review (a node that links to nothing, a question that nothing links to, or the proposed new question). Blue: a link a script made through parent evidence; check that it is sensible. Yellow columns: yours.'),
              ('Tab QUE tiers', 'One row per question with its proposed tier and reason, how many claims, evidence items and caveats link to it, and your decision (dropdown).'),
              ('Tab Map', 'One row per question and evidence item: question (with tier), the claims that the evidence supports, the evidence (with its tier) and the caveats that apply to it. Orphans are rows with an empty orange cell.'),
              ('Proposed new question', 'Woelfle Q-Q9 (cost and speed) is proposed by Claude. It is not in the vault until you agree.')]: ab.append(r)
    wq = wb.create_sheet('QUE tiers'); wq.append(['Paper', 'QUE', 'Question', 'Proposed tier', 'Fills (PICOST) or supports', 'Reason', 'Claims', 'Evidence', 'Caveats', 'Flags', 'JP decision', 'JP note'])
    wm = wb.create_sheet('Map'); wm.append(['Paper', 'Question tier', 'Question', 'Claims (supported by this evidence)', 'Evidence tier', 'Evidence', 'Caveats on this evidence', 'How the question link was made', 'Flags', 'JP note'])
    qfills, mfills = [], []
    for short, tag, nodes, notes in load():
        qs = {k: v['node'] for k, v in nodes.items() if v['node']['type'] == 'QUE'}; clm = {k: v['node'] for k, v in nodes.items() if v['node']['type'] == 'CLM'}; evd = {k: v['node'] for k, v in nodes.items() if v['node']['type'] == 'EVD'}; cvt = {k: v['node'] for k, v in nodes.items() if v['node']['type'] == 'CVT'}
        for qid, q in qs.items():
            tier, fills, reason = TIER.get((tag, qid), ('', '', ''))
            ev = [e for e, n in evd.items() if qid in (n.get('answers_QUE') or [])]; cl_ = [c for c, n in clm.items() if qid in (n.get('answers_QUE') or [])]; cv = sorted({c for c, n in cvt.items() if any(e in (n.get('applies_to') or []) for e in ev)})
            flags = [x for x in ('no evidence', ) if not ev] + [x for x in ('no claim',) if not cl_] + (['no tier proposed'] if not tier else [])
            wq.append([short, qid, q['title'], tier, fills, reason, len(cl_), len(ev), len(cv), '; '.join(flags), '', '']); qfills.append((wq.max_row, bool(flags)))
        if tag == 'Woelfle':
            wq.append([NEW['paper'], NEW['id'], NEW['title'], NEW['tier'], NEW['rq'], NEW['reason'], 0, 1, 0, 'proposed by Claude, not in the vault', '', '']); qfills.append((wq.max_row, 'new'))
        for e, n in evd.items():
            qids = n.get('answers_QUE') or []; via = n.get('answers_QUE_via') or ''; cls = [c for c, m in clm.items() if e in (m.get('supports') or [])]; cvs = [c for c, m in cvt.items() if e in (m.get('applies_to') or [])]
            targets = qids or [None]
            for qid in targets:
                tier = TIER.get((tag, qid), ('', '', ''))[0] if qid else ''
                flags = []
                if not qid: flags.append('evidence answers no question')
                if not cls: flags.append('no claim')
                how = '' if not qid else ('through its parent evidence (script; check)' if via else 'from the paper')
                if not qid and tag == 'Woelfle' and e == 'E-F16': how = 'proposed: new question Q-Q9'
                wm.append([short, tier, f'{qid}: {qs[qid]["title"]}' if qid else '', '\n'.join(label(c, nodes, notes) for c in cls), n.get('tier', ''), label(e, nodes, notes), '\n'.join(label(c, nodes, notes) for c in cvs), how, '; '.join(flags), ''])
                mfills.append((wm.max_row, qid is None, bool(via and qid), not cls, not cvs and False))
        for c, m in clm.items():
            if not (m.get('supports') or []) or not (m.get('answers_QUE') or []):
                wm.append([short, '', '', label(c, nodes, notes), '', '', '', '', 'claim with no ' + ('evidence' if not (m.get('supports') or []) else 'question'), '']); mfills.append((wm.max_row, True, False, False, False))
        for c, m in cvt.items():
            if not (m.get('applies_to') or []):
                wm.append([short, '', '', '', '', '', label(c, nodes, notes), '', 'caveat applies to no evidence', '']); mfills.append((wm.max_row, False, False, False, True))
    dv = DataValidation(type='list', formula1='"Agree with the tier,Make it primary,Make it secondary,Make it tertiary,Drop this question,Discuss"', allow_blank=True); wq.add_data_validation(dv); dv.add(f'K2:K{wq.max_row}')
    SS.polish(wq, jp_from=11); SS.polish(wm, jp_from=10); SS.polish_about(ab); wq.freeze_panes = 'C2'; wm.freeze_panes = 'D2'
    for ws, cols in ((wq, (('C', 56), ('F', 40), ('J', 30))), (wm, (('C', 50), ('D', 56), ('F', 56), ('G', 50), ('H', 28), ('I', 28)))):
        for col, w in cols: ws.column_dimensions[col].width = w
    for r, f in qfills:
        if f == 'new':
            for c in range(1, 11): wq.cell(r, c).fill = ORANGE
        elif f: wq.cell(r, 10).fill = ORANGE
    for r, no_q, via, no_c, no_v in mfills:
        if no_q: wm.cell(r, 3).fill = ORANGE; wm.cell(r, 9).fill = ORANGE
        if via: wm.cell(r, 3).fill = BLUE; wm.cell(r, 8).fill = BLUE
        if no_c and not no_q: wm.cell(r, 4).fill = ORANGE
        if no_v: wm.cell(r, 7).fill = ORANGE
    wb.save(out)


if __name__ == '__main__': build(sys.argv[1]); print('wrote', sys.argv[1])
