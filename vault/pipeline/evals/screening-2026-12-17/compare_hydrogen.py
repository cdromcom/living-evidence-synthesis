#!/usr/bin/env python3
"""Screening eval, step 7 (Claude Opus 5.5 for JP, 2026-12-18): Gemini 4 Hydrogen against Haiku 5.5 and Sonnet 5.5 on the 447 papers JP labeled.

1. Scores (scores_hydrogen.json): for each decider, against JP's labels in key.json: recall, precision, papers sent to JP (relevance 1 to 3), relevant
   papers missed (with titles); for all 447, the locked test split (split.json), records with an abstract and title-only records. Gemini Decision 2
   (answers_gemini.jsonl, already paid for on 2026-12-18) is scored too. Pairwise agreement on the send / exclude decision, with Cohen's kappa.
2. Blinded review (blinded_review.xlsx, key in blinded_key.json): every record where the three models disagree on send / exclude. The three answers
   appear as A, B and C in an order shuffled per record (seed 13), with relevance and the model's reason; model names and JP's earlier label are left
   out, so the reviewer judges the answers without knowing which model wrote them. unblind() in this file joins the sheet back to the key.
  python3 compare_hydrogen.py            scores and blinded sheet
  python3 compare_hydrogen.py unblind    after review: who was judged right, by model"""
import json, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
key = json.loads((HERE / 'key.json').read_text()); ids = [f'k{n:03d}' for n in range(len(key))]; K = dict(zip(ids, key)); split = json.loads((HERE / 'split.json').read_text())
A = {m: json.loads((HERE / f'answers_{m}.json').read_text()) for m in ('haiku', 'sonnet', 'hydrogen')}
A['gemini_decision_2'] = {j['id']: {'relevance': j['rel']} for j in map(json.loads, open(HERE / 'answers_gemini.jsonl')) if j.get('rel') is not None}
NAMES = {'haiku': 'Claude Haiku 5.5', 'sonnet': 'Claude Sonnet 5.5', 'hydrogen': 'Gemini 4 Hydrogen', 'gemini_decision_2': 'Gemini Decision 2'}
rel = lambda m, i: (A[m].get(i) or {}).get('relevance')
sent = lambda m, i: rel(m, i) is not None and rel(m, i) >= 1


def scores():
    rows = []
    pools = {'all': ids, 'test split': split['test'], 'with abstract': [i for i in ids if len(K[i]['abstract']) > 200], 'title only': [i for i in ids if len(K[i]['abstract']) <= 200]}
    for m in A:
        for name, pool in pools.items():
            got = [i for i in pool if rel(m, i) is not None]; y = [i for i in got if K[i]['relevant']]; s = [i for i in got if sent(m, i)]; tp = sum(K[i]['relevant'] for i in s)
            rows.append({'decider': NAMES[m], 'set': name, 'rated': len(got), 'of': len(pool), 'relevant': len(y), 'recall': round(tp / len(y), 3) if y else None,
                         'precision': round(tp / len(s), 3) if s else None, 'sent_to_JP': len(s), 'missed': [K[i]['title'][:80] for i in y if not sent(m, i)]})
    pairs = []
    ms = ['haiku', 'sonnet', 'hydrogen']
    for a_ in range(3):
        for b_ in range(a_ + 1, 3):
            x, y = ms[a_], ms[b_]; both = [i for i in ids if rel(x, i) is not None and rel(y, i) is not None]; n = len(both)
            agree = sum(sent(x, i) == sent(y, i) for i in both); px = sum(sent(x, i) for i in both) / n; py = sum(sent(y, i) for i in both) / n
            pe = px * py + (1 - px) * (1 - py); kappa = (agree / n - pe) / (1 - pe) if pe < 1 else None
            pairs.append({'pair': f'{NAMES[x]} vs {NAMES[y]}', 'records': n, 'same_decision': agree, 'kappa': round(kappa, 3) if kappa is not None else None})
    (HERE / 'scores_hydrogen.json').write_text(json.dumps({'scores': rows, 'agreement': pairs}, indent=1, ensure_ascii=False))
    return rows, pairs


def blinded():
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    ms = ['haiku', 'sonnet', 'hydrogen']; rng = random.Random(13)
    dis = [i for i in ids if all(rel(m, i) is not None for m in ms) and len({sent(m, i) for m in ms}) > 1]
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Blinded review'
    head = ['Record', 'Title', 'Abstract', 'Answer A: relevance', 'Answer A: reason', 'Answer B: relevance', 'Answer B: reason', 'Answer C: relevance', 'Answer C: reason',
            'Your decision (include / maybe / exclude)', 'Answers you agree with (A, B, C)', 'Note']
    ws.append(head); keymap = {}
    for i in dis:
        order = ms[:]; rng.shuffle(order); keymap[i] = dict(zip('ABC', order))
        row = [i, K[i]['title'], K[i]['abstract'] or '(no abstract)']
        for m in order: row += [rel(m, i), (A[m][i].get('reason') or '')]
        ws.append(row + ['', '', ''])
    widths = [8, 40, 70, 10, 45, 10, 45, 10, 45, 18, 18, 30]
    for c, w in zip('ABCDEFGHIJKL', widths): ws.column_dimensions[c].width = w
    for cell in ws[1]: cell.font = Font(bold=True); cell.fill = PatternFill('solid', fgColor='EDE7F6'); cell.alignment = Alignment(wrap_text=True, vertical='top')
    for r in ws.iter_rows(min_row=2):
        for cell in r: cell.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'B2'
    about = wb.create_sheet('About')
    for line in ['Each row is a paper where three screening models disagreed on whether to send it to you (relevance 1 to 3) or exclude it (relevance 0).',
                 'A, B and C are the three models in an order shuffled for every row. Model names and your earlier label are hidden until you finish.',
                 'Relevance: 3 and 2 = include, 1 = maybe, 0 = exclude. Fill in your decision and which answers you agree with.',
                 'Prompt: config/screen_prompt_pirdot_2026-12-04.txt (sha8 5c92a023), the same for all three models. Made by compare_hydrogen.py, 2026-12-18.']:
        about.append([line])
    about.column_dimensions['A'].width = 140
    wb.save(HERE / 'blinded_review.xlsx'); (HERE / 'blinded_key.json').write_text(json.dumps({i: {k: NAMES[v] for k, v in d.items()} | {'jp_label_relevant': K[i]['relevant']} for i, d in keymap.items()}, indent=1))
    return dis


def unblind():
    import openpyxl, collections
    kk = json.loads((HERE / 'blinded_key.json').read_text()); ws = openpyxl.load_workbook(HERE / 'blinded_review.xlsx')['Blinded review']; c = collections.Counter(); n = 0
    for r in ws.iter_rows(min_row=2, values_only=True):
        rid, agree = r[0], str(r[10] or '').upper()
        if not agree.strip(): continue
        n += 1
        for letter in 'ABC':
            if letter in agree: c[kk[rid][letter]] += 1
    print(f'{n} rows reviewed; answers judged right, by model:'); [print(f'  {m}: {v}') for m, v in c.most_common()]


if __name__ == '__main__':
    if sys.argv[1:] == ['unblind']: unblind(); sys.exit()
    rows, pairs = scores()
    for r in rows:
        if r['set'] in ('all', 'test split'): print(f"{r['decider']:18} {r['set']:10} rated {r['rated']:3}/{r['of']:3}  recall {r['recall']}  precision {r['precision']}  sent to JP {r['sent_to_JP']:3}  missed {len(r['missed'])}")
    for p in pairs: print(f"{p['pair']:42} same decision {p['same_decision']}/{p['records']}  kappa {p['kappa']}")
    print(f'blinded review rows (the three disagree): {len(blinded())}')
