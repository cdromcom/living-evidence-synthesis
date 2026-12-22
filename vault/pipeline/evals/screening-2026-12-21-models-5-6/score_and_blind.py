#!/usr/bin/env python3
"""Scores and blinded review sheet for the 5.6 screening test (Claude Opus 5.5 for JP, 2026-12-21).
1. Scores against JP's 447 labels (screening-2026-12-17/key.json, corrected 2026-12-19); sent to JP = relevance 1 to 3.
   First pass: Haiku 5.5 and Sonnet 5.5 (2026-12-17 answers) and Sonnet 5.6, on all 447 and on the locked test split (split.json).
   Second opinion on the 204 records Haiku 5.5 sent to JP: Opus 5.5 (2026-12-19) and Opus 5.6; a 0 sets the record aside as "likely no".
2. Blinded review workbook (blinded_review_5_6.xlsx; key in blinded_key_5_6.json, kept off the sheet): records where the answers disagree on
   sent or not sent. Answers appear as A, B (and C) in an order shuffled per record (seed 13). Model names and JP's labels are not in the sheet.
  python3 score_and_blind.py            scores.json, blinded_review_5_6.xlsx, blinded_key_5_6.json
  python3 score_and_blind.py unblind    after JP fills the sheet (downloaded as .xlsx to this folder): answers judged right, by model"""
import json, math, random, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; E = HERE.parent / 'screening-2026-12-17'; S2 = HERE.parent / 'screening-2026-12-19-second'
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
key = json.loads((E / 'key.json').read_text()); ids = [f'k{n:03d}' for n in range(len(key))]; K = dict(zip(ids, key)); split = json.loads((E / 'split.json').read_text())
A = {'Claude Haiku 5.5': json.loads((E / 'answers_haiku.json').read_text()), 'Claude Sonnet 5.5': json.loads((E / 'answers_sonnet.json').read_text()),
     'Claude Sonnet 5.6': json.loads((HERE / 'answers_sonnet56.json').read_text())}
O = {'Claude Opus 5.5': json.loads((S2 / 'answers_opus.json').read_text()), 'Claude Opus 5.6': json.loads((HERE / 'answers_opus56.json').read_text())}
H = A['Claude Haiku 5.5']; sent_by_haiku = [i for i in ids if H[i]['relevance'] >= 1]
rel = lambda D, i: (D.get(i) or {}).get('relevance')


def wilson(a, n, z=1.96):
    if not n: return None
    p = a / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(c - h, 3), round(c + h, 3)]


def table(pred, pool):
    tp = fp = fn = tn = 0; missing = 0
    for i in pool:
        p = pred(i)
        if p is None: missing += 1; continue
        r = K[i]['relevant']; tp += p and r; fp += p and not r; fn += (not p) and r; tn += (not p) and not r
    n = tp + fp + fn + tn
    return {'rated': n, 'no_answer': missing, 'TP': tp, 'FN': fn, 'FP': fp, 'TN': tn, 'sent_to_JP': tp + fp,
            'recall': round(tp / (tp + fn), 3) if tp + fn else None, 'recall_95ci': wilson(tp, tp + fn),
            'precision': round(tp / (tp + fp), 3) if tp + fp else None, 'precision_95ci': wilson(tp, tp + fp),
            'specificity': round(tn / (tn + fp), 3) if tn + fp else None, 'F1': round(2 * tp / (2 * tp + fp + fn), 3) if tp else None,
            'accuracy': round((tp + tn) / n, 3) if n else None}


def scores():
    out = {'first_pass': {}, 'second_opinion': {}}
    for m, D in A.items():
        f = lambda i, D=D: None if rel(D, i) is None else rel(D, i) >= 1
        out['first_pass'][m] = {'all 447': table(f, ids), 'locked test split': table(f, split['test']),
                                'relevant_missed': [K[i]['title'][:100] for i in ids if K[i]['relevant'] and rel(D, i) is not None and rel(D, i) < 1]}
    out['second_opinion']['None (Haiku 5.5 alone)'] = {'all 447': table(lambda i: H[i]['relevance'] >= 1, ids), 'locked test split': table(lambda i: H[i]['relevance'] >= 1, split['test'])}
    for m, D in O.items():   # kept for JP = Haiku sent it and the second model did not rate it 0 (no answer counts as kept)
        f = lambda i, D=D: H[i]['relevance'] >= 1 and rel(D, i) != 0
        out['second_opinion'][m] = {'all 447': table(f, ids), 'locked test split': table(f, split['test']), 'rated': sum(i in D for i in sent_by_haiku), 'of': len(sent_by_haiku),
                                    'set_aside_as_likely_no': sum(rel(D, i) == 0 for i in sent_by_haiku),
                                    'relevant_set_aside': [K[i]['title'][:100] for i in sent_by_haiku if K[i]['relevant'] and rel(D, i) == 0]}
    for f in ('sonnet_usage.json',):
        if (HERE / f).exists(): out['usage'] = json.loads((HERE / f).read_text())
    (HERE / 'scores.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
    return out


NOTES = {'Record': 'Record number in the evaluation set (k000 to k446). Used only to join your answers back to the key after you finish.',
         'Title': 'Title of the record, as screened.', 'Abstract': 'Abstract of the record, as screened; "(no abstract)" if the record has none.',
         'Your decision (include / maybe / exclude)': 'You fill this in: your own screening decision for this record, made from the title and abstract.',
         'Answers you agree with': 'You fill this in: the letters of the answers you agree with (for example "A" or "A, C"); leave blank if none.',
         'Note': 'You fill this in, optional: anything about the record or the answers.'}
for L in 'ABC':
    NOTES[f'Answer {L}: relevance'] = f'Relevance that model answer {L} gave: 3 or 2 = include, 1 = maybe, 0 = exclude. Which model wrote answer {L} is hidden and changes from row to row.'
    NOTES[f'Answer {L}: reason'] = f'The reason model answer {L} gave for its rating, word for word.'


def blinded():
    import openpyxl, sheet_style as SS
    rng = random.Random(13); wb = openpyxl.Workbook(); keymap = {}
    about = wb.active; about.title = 'ABOUT'
    tabs = [('First pass', list(A), [i for i in ids if all(rel(A[m], i) is not None for m in A) and len({rel(A[m], i) >= 1 for m in A}) > 1]),
            ('Second opinion', list(O), [i for i in sent_by_haiku if all(rel(O[m], i) is not None for m in O) and len({rel(O[m], i) >= 1 for m in O}) > 1])]
    for name, models, rows in tabs:
        ws = wb.create_sheet(name); letters = 'ABC'[:len(models)]
        head = ['Record', 'Title', 'Abstract'] + [f'Answer {L}: {k}' for L in letters for k in ('relevance', 'reason')] + ['Your decision (include / maybe / exclude)', 'Answers you agree with', 'Note']
        ws.append(head)
        for i in rows:
            order = models[:]; rng.shuffle(order); keymap.setdefault(name, {})[i] = dict(zip(letters, order))
            row = [i, K[i]['title'], K[i]['abstract'] or '(no abstract)']
            for m in order: D = (A if name == 'First pass' else O)[m]; row += [rel(D, i), D[i].get('reason') or '']
            ws.append(row + ['', '', ''])
        ws.freeze_panes = 'C2'; SS.polish(ws, jp_from=len(head) - 2, notes=NOTES, max_lines=8)
        ws.column_dimensions['C'].width = 75
    n1, n2 = len(tabs[0][2]), len(tabs[1][2])
    for k, v in [('What this is', 'A blinded check of screening answers from Claude models, made on 2026-12-21 for the test of the models released that day. Your earlier labels and the model names are not in this workbook.'),
                 ('First pass tab', f'{n1} records where three first-pass screening answers disagree on whether to send the record to you (relevance 1 to 3) or exclude it (0). Each row shows answers A, B and C.'),
                 ('Second opinion tab', f'{n2} records, among those the main screening model sent to you, where two second-opinion answers disagree: one rates the record 0 (likely no) and the other 1 to 3. Each row shows answers A and B.'),
                 ('Blinding', 'The letters are shuffled for every row (seed 13), so A is not the same model from row to row. The key is kept on JP\'s computer (blinded_key_5_6.json) and is joined back only after you finish.'),
                 ('Relevance scale', '3 and 2 = include, 1 = maybe, 0 = exclude. All answers used the same approved screening prompt (version 4, sha8 5c92a023).'),
                 ('What to fill in', 'In the yellow columns: your own decision for the record, the letters of the answers you agree with, and an optional note.'),
                 ('Made by', 'evals/screening-2026-12-21-models-5-6/score_and_blind.py (Claude Opus 5.5 in Claude Code, 2026-12-21).')]:
        about.append([k, v])
    SS.polish_about(about)
    wb.save(HERE / 'blinded_review_5_6.xlsx')
    (HERE / 'blinded_key_5_6.json').write_text(json.dumps({t: {i: d | {'jp_label_relevant': K[i]['relevant']} for i, d in m.items()} for t, m in keymap.items()}, indent=1))
    return n1, n2


def unblind(path):
    import openpyxl, collections
    kk = json.loads((HERE / 'blinded_key_5_6.json').read_text()); wb = openpyxl.load_workbook(path)
    for t in kk:
        ws = wb[t]; h = [c.value for c in ws[1]]; ci = h.index('Answers you agree with'); c = collections.Counter(); n = 0
        for r in ws.iter_rows(min_row=2, values_only=True):
            agree = str(r[ci] or '').upper()
            if not agree.strip(): continue
            n += 1
            for L in 'ABC':
                if L in agree and L in kk[t][r[0]]: c[kk[t][r[0]][L]] += 1
        print(f'{t}: {n} rows reviewed; answers judged right, by model:', dict(c.most_common()))


if __name__ == '__main__':
    if sys.argv[1:2] == ['unblind']: unblind(sys.argv[2]); sys.exit()
    s = scores()
    for part in ('first_pass', 'second_opinion'):
        for m, d in s[part].items():
            for st in ('all 447', 'locked test split'):
                t = d[st]; print(f"{part:15} {m:24} {st:18} rated {t['rated']:3}  TP {t['TP']:2} FN {t['FN']} FP {t['FP']:3} TN {t['TN']:3}  recall {t['recall']} {t['recall_95ci']}  precision {t['precision']} {t['precision_95ci']}  spec {t['specificity']}  F1 {t['F1']}  sent {t['sent_to_JP']}")
            for k in ('relevant_missed', 'relevant_set_aside', 'set_aside_as_likely_no', 'rated'):
                if k in d: print('   ', k, d[k])
    print('usage', json.dumps(s.get('usage', {})))
    print('blinded rows (first pass, second opinion):', blinded())
