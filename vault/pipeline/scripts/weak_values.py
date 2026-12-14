#!/usr/bin/env python3
"""Weak values go to the Human Expert (JP, 2026-12-11): one confidence value for every extracted item of a run, a rule for which items are weak, and a review tab that lists only the weak ones, weakest first.

  python3 weak_values.py RUN                     writes RUN/weak_values.csv (weak and not-scored items only) and prints the counts
  python3 weak_values.py --summary               counts for every run under pipeline/runs/ that has verification.json (no files written)
  python3 weak_values.py RUN --sheet-id ID       also adds the tab 'Weak values - RUN' to that Google Sheet (refuses if the tab exists; never overwrites or deletes a tab)
  --cutoff X (default 0.5)                       confidence below X is weak

Sources, all already in the run folder (no model is called): RUN/verification.json (stage 9: one score per model, majority, mean, agreement count),
RUN/numbers_check.json (stage 9 numbers_on_pages: statement numbers not found in the text of the cited pages, looked up on screenshots by Liquid),
RUN/<paper>/picost.json (the extracted items: findings, questions, claims, caveats, with quotes and PDF pages), RUN/<paper>/drafts.json (EVD, QUE, CLM, CVT node ids),
RUN/<paper>/quality_signals.json (PDF page of each quality rating's quote).

Confidence (0 to 1; higher is better, 1 means every verifier says the value is supported by the paper):
  confidence = half of the mean score + half of the pass share.
  - mean score: the 'mean' that stage 9 already stores, the average of every score the verifiers gave the item: the judge (GPT-6.2 Sol or Gemini 4 Neon, stored under 'sonnet'; 1 supported, 0.5 unsure, 0 not supported; asked when the decision models disagree, and on every quote through the quote_check stage),
    Perplexity, Liquid and Baseten bison-1 (each a probability that the item is supported), and Liquid's screenshot digit comparison on quotes where it votes.
  - pass share: of the verifiers that cast a vote, the share that voted 'supported' (a judge score of 0.5 casts no vote; a decision model votes 'supported' at 0.5 or more, the judge at 0.75 or more, as in stage 9).
  For a statement whose numbers were checked by numbers_on_pages, the item 'statement numbers' gets confidence = share of the statement's numbers that were found (in the cited pages' text or on the screenshot).
Weak (sent to JP), any one of:
  1 confidence below the cut-off (0.5: the verifiers on balance lean towards 'not supported');
  2 no majority (as many verifiers voted 'supported' as 'not supported');
  3 the judge was asked and answered 0 (not supported), even if the decision models passed it;
  4 a number in a statement was found neither in the cited pages' text nor on the screenshot (numbers_on_pages result 'not found: JP check', 'no screenshot' or 'unclear').
Not scored: an item with no score at all, or an extracted finding, question, claim or caveat with no verification item. It is listed as 'not scored' (first in the tab); no model is called for it.
The cut-off 0.5 was picked from the data of the twelve runs with verification.json (2026-11-26 to 2026-12-06): it is the point where the verifiers' average leans to 'not supported'; --summary prints the counts at 0.3 and 0.4 too, so JP can pick a smaller workload."""
import argparse, collections, csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl

CUTOFF = 0.5
HEADER = ['Paper', 'Node type', 'Node id', 'Item', 'Check', 'Value', 'Quote', 'PDF page', 'Screenshot', 'Judge model', 'Judge score', 'Perplexity score', 'Liquid score', 'bison-1 score', 'Liquid screenshot score',
          'Confidence', 'Why weak', 'Judge reason', 'Verification id', 'Human Expert: correct? (yes/no)', 'Human Expert: note']
NOTES = {
    'Paper': 'Run folder name of the paper (first author, year, start of the title). Filled by weak_values.py.',
    'Node type': 'Discourse-graph node type the item belongs to: EVD (finding), QUE (question), CLM (claim), CVT (caveat) or quality rating.',
    'Node id': 'Node id as the drafts name it (E-F7, Q-Q1, C-C1a, V-V2). "(not in final drafts)" means the finding or claim has no final node, for example because it was merged or dropped. For a quality rating: the signal and the rater.',
    'Item': 'The extracted value that was checked: a PIRD-OT slot of a finding (Population, Index test, Reference, Data, Outcome, Timeframe), a quote, the reframed question, the claim or caveat, a quality rating, or the numbers of a statement.',
    'Check': 'The question the verifiers answered about the item (from verification.json), or "numbers on the cited pages" for the numbers check.',
    'Value': 'The extracted value itself: slot text, the model\'s quote, the reframed question, the claim or caveat text, "signal = rating", or the statement.',
    'Quote': 'What the value was checked against: the quotes behind the finding, the printed text read from the screenshot, the original question wording, the passage behind a claim or caveat, the quality rating\'s quote, or the numbers that were not found.',
    'PDF page': 'PDF page number(s) of the quote (PDF page, not the printed page number). Blank when the extraction gave none.',
    'Screenshot': 'Local path of the screenshot (crop of the quote on the page) in the run folder; not uploaded to Drive. Blank when there is none.',
    'Judge model': 'The model asked to judge when the decision models disagreed (GPT-6.2 Sol for Neon\'s output, Gemini 4 Neon for Sol\'s). The judge is named even when it was not asked.',
    'Judge score': '1 supported, 0.5 unsure, 0 not supported. Blank when the judge was not asked (all decision models agreed).',
    'Perplexity score': 'Perplexity Decider 1.3: probability (0 to 1) that the item is supported. 0.5 or more counts as a vote for supported.',
    'Liquid score': 'Liquid decision model (text): probability (0 to 1) that the item is supported. 0.5 or more counts as a vote for supported. For a statement-numbers row: the lowest screenshot score of the numbers that were not found.',
    'bison-1 score': 'Baseten bison-1: probability (0 to 1) that the item is supported. 0.5 or more counts as a vote for supported. Blank in runs without bison-1.',
    'Liquid screenshot score': 'Liquid reading the screenshot: probability that the digits of the quote match the page. It votes only for quotes with digits; for other items it is shown in brackets and does not vote. Blank without a screenshot.',
    'Confidence': '0 to 1, higher is better. Half the mean of all verifier scores plus half the share of verifiers that voted supported. For a statement-numbers row: the share of the statement\'s numbers that were found. Blank when not scored.',
    'Why weak': 'Which weak rule the item met: confidence below the cut-off, no majority, judge said not supported, numbers not found, or not scored.',
    'Judge reason': 'The judge\'s one-line reason, when it was asked. Blank otherwise.',
    'Verification id': 'Item id in RUN/verification.json (v0000 and up), or "numbers" for the numbers check, or blank for an item that was not scored.',
    'Human Expert: correct? (yes/no)': 'Human Expert input. yes = the value is correct as extracted; no = it is wrong or not supported by the paper. Blank until reviewed.',
    'Human Expert: note': 'Human Expert input: the correction or why the value is wrong. Free text.',
}
NUM_OK = 'seen on screenshot'
TYPE = {'PIRDOT': 'EVD', 'PICOST': 'EVD', 'QUOTE': 'EVD', 'QUE': 'QUE', 'CLM': 'CLM', 'CVT': 'CVT', 'QUALITY': 'quality rating'}
PREFIX = {'F': 'E', 'Q': 'Q', 'C': 'C', 'V': 'V'}


def jload(p):
    return json.loads(Path(p).read_text(encoding='utf-8')) if Path(p).exists() else None


def num(v):
    """Older runs stored some numbers as strings."""
    if v is None or v == '': return None
    try: return float(v)
    except (TypeError, ValueError): return None


def confidence(x):
    """Half the mean verifier score plus half the share of votes for 'supported'; None when no verifier scored the item."""
    mean = num(x.get('mean')); votes = [v for v in (x.get('votes') or {}).values() if v]
    if mean is None or not votes: return None
    return round(0.5 * mean + 0.5 * sum(v == 'pass' for v in votes) / len(votes), 3)


def node_ids(d, ck):
    """Source id (F7, Q1, C1, V2) to the final node ids in drafts.json (C1 can be split into C-C1a and C-C1b)."""
    out = collections.defaultdict(list)
    for nid, f in ((jload(d / ck / 'drafts.json') or {}).get('finals') or {}).items():
        sid = (f.get('node') or {}).get('source_id')
        if sid: out[sid].append(nid)
    return out


def node_of(base, ids):
    if base in ids: return ', '.join(ids[base])
    return f'{PREFIX.get(base[:1], "")}-{base} (not in final drafts)' if base[:1] in PREFIX else base


def pages(xs): return ', '.join(str(p) for p in sorted({int(p) for p in xs if str(p).isdigit()}))


def split_ap(text):
    """'A (model): ... P (printed): ...' into the model's quote and the printed text."""
    m = re.match(r'A \(model\):\s*(.*?)\s*P \(printed\):\s*(.*)$', text or '', re.S)
    return (m.group(1), m.group(2)) if m else (text or '', '')


def rows_for_run(run, cutoff=CUTOFF):
    """Every extracted item of the run with its confidence and weak reasons. Returns (rows, counts); each row is a dict with HEADER keys plus 'weak' (list of reasons) and 'conf'."""
    d = cl.RUNS / run; V = jload(d / 'verification.json') or []; NC = jload(d / 'numbers_check.json') or {}
    papers = sorted({x['paper'] for x in V} | {p.name for p in d.iterdir() if (p / 'picost.json').exists()})
    PC = {ck: jload(d / ck / 'picost.json') or {} for ck in papers}; IDS = {ck: node_ids(d, ck) for ck in papers}
    QSP = {}
    for ck in papers:
        for r in (jload(d / ck / 'quality_signals.json') or {}).get('raw', []): QSP[(ck, r.get('signal'), r.get('rater'))] = r.get('pdf_page', '')
    def find(ck, kind, i): return next((f for f in PC[ck].get(kind, []) if f.get('id') == i), {})
    rows = []
    for x in V:
        ck, t, nid = x['paper'], x['ntype'], x['nid']; sc = x.get('scores') or {}; judge = num(sc.get('sonnet')); called = x.get('sonnet_called', judge is not None)
        base = re.split(r'[: ]', nid, maxsplit=1)[0]; is_q = nid.endswith(' quote') or t == 'QUOTE'; quote = pg = shot = ''
        if t == 'QUALITY':
            sig, rest = (x['text'].split(' = ', 1) + [''])[:2]; rating, quote = (rest.split('): ', 1) + [''])[:2]; rating = rating.split(' (')[0]
            rater = (re.search(r'\((\w+)\)$', nid) or [None, ''])[1]; node = nid; value = f'{sig} = {rating}'; item = 'quality rating'; pg = str(QSP.get((ck, sig, rater), ''))
        else:
            node = node_of(base, IDS[ck]); kind = {'F': 'findings', 'Q': 'questions', 'C': 'claims', 'V': 'caveats'}.get(base[:1]); src = find(ck, kind, base) if kind else {}
            if is_q:
                value, quote = split_ap(x['text']); item = nid.replace(base, '', 1).strip() or 'quote'
                if t == 'QUOTE':
                    k = int((re.search(r'quote (\d+)', nid) or [0, 1])[1]) - 1; sp = (src.get('spans') or [{}]); sp = sp[k] if k < len(sp) else {}; pg = pages([sp.get('pdf_page', '')])
                else: pg = pages([src.get('pdf_page', '') or (src.get('span') or {}).get('pdf_page', '')])
            elif t in ('PIRDOT', 'PICOST'):
                value = x['text']; item = nid.split(': ', 1)[-1] + ' slot'; quote = ' | '.join(s.get('text', '') for s in src.get('spans') or []); pg = pages([s.get('pdf_page', '') for s in src.get('spans') or []])
            elif t == 'QUE':
                o, _, r = x['text'].partition('Reframed:'); value = r.strip() or x['text']; quote = o.replace('Original:', '').strip() or src.get('original_wording', ''); item = 'reframed question'; pg = pages([src.get('pdf_page', '')])
            else:
                value = x['text']; quote = (src.get('span') or {}).get('text', ''); item = {'CLM': 'claim', 'CVT': 'caveat'}.get(t, t); pg = pages([src.get('pdf_page', '') or (src.get('span') or {}).get('pdf_page', '')])
        shot = x.get('crop') or ''
        shot = shot if shot and Path(shot).exists() else ''
        im = num(sc.get('liquid_image')); imu = num(x.get('liquid_image_untested'))
        c = confidence(x); why = []
        if c is None: why.append('not scored: no verifier gave a score')
        else:
            if c < cutoff: why.append(f'confidence {c:.2f} is below {cutoff:g}')
            if x.get('majority') == 'split': why.append('no majority: as many verifiers said supported as not supported')
            if called and judge == 0: why.append('the judge said not supported')
        rows.append({'Paper': ck, 'Node type': TYPE.get(t, t), 'Node id': node, 'Item': item, 'Check': x.get('what', ''), 'Value': value, 'Quote': quote, 'PDF page': pg, 'Screenshot': shot,
                     'Judge model': x.get('judge', ''), 'Judge score': '' if judge is None else judge, 'Perplexity score': r3(sc.get('perplexity')), 'Liquid score': r3(sc.get('liquid')),
                     'bison-1 score': r3(sc.get('baseten') if 'baseten' in sc else x.get('shadow_bison')), 'Liquid screenshot score': r3(im) if im is not None else (f'({imu:.3f})' if imu is not None else ''),
                     'Confidence': '' if c is None else c, 'Why weak': '; '.join(why), 'Judge reason': (x.get('reasons') or {}).get('sonnet', '') if called else '', 'Verification id': x.get('id', ''),
                     'Human Expert: correct? (yes/no)': '', 'Human Expert: note': '', 'weak': why, 'conf': c})
    for f in NC.get('flagged', []):   # numbers_on_pages: statement numbers not on the cited pages' text
        res = f.get('result') or []; bad = [tok for tok, r in zip(f.get('tokens') or [], res) if r != NUM_OK]
        if not bad: continue
        ck = f['paper']; n_all = len(f.get('numbers') or []) or len(res); c = round(1 - len(bad) / n_all, 3) if n_all else 0.0
        found = [num(s) for tok, s, r in zip(f.get('tokens') or [], f.get('found') or [], res) if r != NUM_OK and num(s) is not None]
        src = find(ck, 'findings', f['id']) if ck in PC else {}
        why = [f'{len(bad)} of {n_all} numbers found neither in the cited pages\' text nor on the screenshot ({", ".join(sorted(set(res) - {NUM_OK}))})']
        if c < cutoff: why.append(f'confidence {c:.2f} is below {cutoff:g}')
        rows.append({'Paper': ck, 'Node type': 'EVD', 'Node id': node_of(f['id'], IDS.get(ck, {})), 'Item': 'statement numbers', 'Check': 'numbers on the cited pages',
                     'Value': src.get('statement') or f.get('statement', ''), 'Quote': 'not found: ' + ', '.join(bad), 'PDF page': pages(f.get('pages') or []),
                     'Screenshot': next((i for i in f.get('images') or [] if Path(i).exists()), ''), 'Judge model': '', 'Judge score': '', 'Perplexity score': '', 'Liquid score': r3(min(found)) if found else '',
                     'bison-1 score': '', 'Liquid screenshot score': '', 'Confidence': c, 'Why weak': '; '.join(why), 'Judge reason': '', 'Verification id': 'numbers',
                     'Human Expert: correct? (yes/no)': '', 'Human Expert: note': '', 'weak': why, 'conf': c})
    have = {(x['paper'], re.split(r'[: ]', x['nid'], maxsplit=1)[0]) for x in V}   # extracted items that stage 9 never scored
    for ck in papers:
        for kind, t in (('findings', 'EVD'), ('questions', 'QUE'), ('claims', 'CLM'), ('caveats', 'CVT')):
            for f in PC[ck].get(kind, []):
                if (ck, f.get('id')) in have: continue
                rows.append({**{h: '' for h in HEADER}, 'Paper': ck, 'Node type': t, 'Node id': node_of(f.get('id', ''), IDS[ck]), 'Item': {'EVD': 'finding'}.get(t, kind[:-1]),
                             'Value': f.get('statement') or f.get('reframed') or f.get('text', ''), 'PDF page': pages([f.get('pdf_page', '')] + [s.get('pdf_page', '') for s in f.get('spans') or []]),
                             'Why weak': 'not scored: no verification item for it', 'weak': ['not scored'], 'conf': None})
    cnt = collections.Counter()
    for r in rows:
        cnt['items'] += 1
        if r['conf'] is None: cnt['not scored'] += 1
        elif r['weak']: cnt['weak'] += 1
        for w in r['weak']: cnt[w.split(':')[0] if w.startswith(('not scored', 'no majority')) else re.sub(r'[\d.]+', 'N', w) if 'confidence' in w else 'numbers not found' if 'numbers found' in w else w] += 1
    return rows, cnt


def r3(v):
    v = num(v); return '' if v is None else round(v, 3)


def weak_sorted(rows):
    """Weak and not-scored rows only: not scored first, then lowest confidence first."""
    return sorted((r for r in rows if r['weak']), key=lambda r: (r['conf'] is not None, r['conf'] if r['conf'] is not None else 0, r['Paper'], r['Verification id']))


def tab_title(run): return f'Weak values - {run}'


def write_csv(run, rows):
    out = cl.RUNS / run / 'weak_values.csv'
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh); w.writerow(HEADER); w.writerows([[r.get(h, '') for h in HEADER] for r in rows])
    return out


def push_tab(run, sheet_id, rows):
    """Add the tab 'Weak values - RUN' to an existing Google Sheet through the Sheets API (service account, as sheets_push.py). Refuses if a tab with that title exists; touches no other tab.
    Header notes on every column, the two Human Expert columns pale yellow with a yes/no dropdown, the LIVES look from sheet_style.sheets_requests. Returns the tab URL with gid."""
    import sheets_push as SP, sheet_style as SS
    SP.load_env(); S = SP.session(); api = 'https://sheets.googleapis.com/v4/spreadsheets/' + sheet_id; title = tab_title(run)
    have = {p['properties']['title'] for p in S.get(api, params={'fields': 'sheets.properties(title)'}).json()['sheets']}
    if title in have: raise SystemExit(f'tab "{title}" already exists; nothing written (this script never overwrites a tab)')
    r = S.post(api + ':batchUpdate', json={'requests': [{'addSheet': {'properties': {'title': title, 'gridProperties': {'rowCount': len(rows) + 2, 'columnCount': len(HEADER), 'frozenRowCount': 1}}}}]}); r.raise_for_status()
    gid = r.json()['replies'][0]['addSheet']['properties']['sheetId']; vals = [HEADER] + [[r_.get(h, '') for h in HEADER] for r_ in rows]
    S.put(f"{api}/values/'{title}'!A1", params={'valueInputOption': 'RAW'}, json={'values': vals}).raise_for_status()
    jp = {HEADER.index('Human Expert: correct? (yes/no)'), HEADER.index('Human Expert: note')}
    layout = []
    for i, h in enumerate(HEADER):
        col = [r_.get(h, '') for r_ in rows[:3000]]; k = SS.kind_of(col); k = 'brief' if i in jp else k; layout.append((k, SS.width_for(k, h, col), i in jp))
    reqs = SS.sheets_requests(gid, len(rows) + 1, layout)
    reqs.append({'updateCells': {'rows': [{'values': [{'note': NOTES[h]} for h in HEADER]}], 'fields': 'note', 'start': {'sheetId': gid, 'rowIndex': 0, 'columnIndex': 0}}})
    ci = HEADER.index('Human Expert: correct? (yes/no)')
    reqs.append({'setDataValidation': {'range': {'sheetId': gid, 'startRowIndex': 1, 'endRowIndex': len(rows) + 1, 'startColumnIndex': ci, 'endColumnIndex': ci + 1},
                                       'rule': {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': 'yes'}, {'userEnteredValue': 'no'}]}, 'showCustomUi': True, 'strict': True}}})
    S.post(api + ':batchUpdate', json={'requests': reqs}).raise_for_status()
    return f'https://docs.google.com/spreadsheets/d/{sheet_id}/edit?gid={gid}'


def recorded_sheet_id(run):
    """The review sheet id recorded for the run, if any: RUN/review_sheet.json {"sheet_id": ...}. As of 2026-12-11 run_to_gsheet.py writes review.xlsx only and records no sheet id, so this is usually None."""
    j = jload(cl.RUNS / run / 'review_sheet.json') or {}
    return j.get('sheet_id')


def summary(cutoff):
    print(f'run | items | weak | not scored | confidence below {cutoff:g} | no majority | judge said no | numbers | weak at cut-off 0.4 | weak at 0.3 | weak by node type')
    for f in sorted(cl.RUNS.glob('2026-*/verification.json')):
        run = f.parent.name; rows, c = rows_for_run(run, cutoff)
        alt = {k: sum(1 for r in rows if r['conf'] is not None and (r['conf'] < k or any(w.startswith(('no majority', 'the judge')) or 'numbers found' in w for w in r['weak']))) for k in (0.4, 0.3)}
        bt = collections.Counter(r['Node type'] for r in rows if r['weak'] and r['conf'] is not None)
        print(f"{run} | {c['items']} | {c['weak']} ({100 * c['weak'] / max(1, c['items']):.0f}%) | {c['not scored']} | {c['confidence N is below N']} | {c['no majority']} | {c['the judge said not supported']} | {c['numbers not found']} | {alt[0.4]} | {alt[0.3]} | {dict(bt)}")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('run', nargs='?'); ap.add_argument('--summary', action='store_true'); ap.add_argument('--cutoff', type=float, default=CUTOFF)
    ap.add_argument('--sheet-id', help='Google Sheet id to add the tab to; default: the id recorded in RUN/review_sheet.json, else none (CSV only)')
    a = ap.parse_args()
    if a.summary: return summary(a.cutoff)
    rows, c = rows_for_run(a.run, a.cutoff); weak = weak_sorted(rows); out = write_csv(a.run, weak)
    print(f"{a.run}: {c['items']} items, {c['weak']} weak, {c['not scored']} not scored; {len(weak)} rows written to {out}")
    sid = a.sheet_id or recorded_sheet_id(a.run)
    if sid: print('tab written:', push_tab(a.run, sid, weak))
    else: print('no review sheet id recorded for this run (run_to_gsheet.py writes review.xlsx only); no Google Sheet tab written')


if __name__ == '__main__': main()
