#!/usr/bin/env python3
"""Adds the PIRD-based decision to every 'Candidates by source: ...' tab of the screening sheet (JP, 2026-12-09).

  python3 pird_to_sheet.py [--dry] [tab name ...]

New columns at the end of every tab: the six PIRD-OT slots, 'Decision (PIRD-based)' and 'PIRD decision basis' (names as in screen_core.PIRD_HEAD, so later weekly rows fill them by name).
The decision comes from pird_decision.decide() applied to the Sonnet keys of the row: the keys already on the tab, or the keys from the retroactive extraction (pird_retro.py result_NN.json) for the rows that had none.
Rows whose Decision is 'duplicate' get 'duplicate'. Rows with no extraction get 'ERROR' and the reason. The blank Sonnet columns of the rows that were extracted are filled (Europe PMC and Zotero get the Sonnet columns first).
Also: header notes, formats copied from neighbouring columns, colours for the new Decision column, the tab filter widened to the new columns. Nothing in an existing non-blank cell is changed.
"""
import glob, json, re, sys, time
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheets_push as P, screen_core as SC, pird_decision as PD

WD = Path.home() / '.cache/lives-bench/screening/pird_retro'; SCR = Path.home() / '.cache/lives-bench/screening'
NEW = SC.PIRD_HEAD + ['Decision (PIRD-based)', 'PIRD decision basis']
SK = SC.SK
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()
NOTES = {
    'PIRD-OT: Population': 'P of PIRD-OT: the research outputs the AI was run on (for example "1,200 manuscripts from economics journals"), with size, field and year when the title and abstract say; "Not reported" when they do not. Extracted by Sonnet 5.5. Blank = not extracted for this row.',
    'PIRD-OT: Index test': 'I of PIRD-OT: the AI system under test, with model names and versions as the abstract gives them; "Not reported" when it does not say. Extracted by Sonnet 5.5. Blank = not extracted for this row.',
    'PIRD-OT: Reference test': 'R of PIRD-OT: what the AI output is compared with (human experts, reviewer scores, editorial decisions, inserted errors, another model); "Not reported" when the abstract does not say. Extracted by Sonnet 5.5. Blank = not extracted for this row.',
    'PIRD-OT: Diagnosis of interest': 'D of PIRD-OT: the quality, validity or correctness judgement the AI makes about the research outputs (for example "errors in math proofs", "risk of bias"). When the AI instead finds, screens, extracts from or summarises papers, that task is written here. Extracted by Sonnet 5.5.',
    'PIRD-OT: Outcome': 'O of PIRD-OT: the outcomes the abstract reports (accuracy, consistency or agreement, time or cost) with measure and value when given; "none" when no outcome is reported. Extracted by Sonnet 5.5.',
    'PIRD-OT: Timeframe': 'T of PIRD-OT: the study period and the dates or versions of the models; "Not reported" when the abstract does not say. Extracted by Sonnet 5.5.',
    'Decision (PIRD-based)': 'include, maybe, exclude, duplicate or ERROR, set by the written rule in pipeline/scripts/pird_decision.py from the PIRD-OT extraction (JP, 2026-12-09). include: an AI system is the index test, it judges the quality, validity or correctness of research outputs, the object it evaluates is a scholarly research report and nothing else, and the paper reports a benchmarking experiment (a reference standard and a quantitative outcome). maybe: it fits, but the benchmark or the object is unclear from the abstract, or the object is a part of a report (its citations or claims). exclude: any other case. duplicate: same record as an earlier row. ERROR: no extraction for this row. The older Decision column is not changed.',
    'PIRD decision basis': 'One plain sentence that says which criterion decided the Decision (PIRD-based) and the values behind it: AI system, judges quality of research outputs, object evaluated and whether it is a research report, benchmark against a reference, quantitative agreement.',
}
SK_NOTES = {
    'Sonnet 5.5 relevance (0-3)': 'Relevance 0 to 3 that Sonnet 5.5 gave from the title and abstract with the PIRD-OT prompt: 3 likely eligible, 2 possible, 1 unlikely, 0 clearly not eligible.',
    'Sonnet: names an AI system?': 'yes, no or unclear: does the paper study or use an AI system, language model or agent?',
    'Sonnet: AI evaluates research outputs?': 'yes, no or unclear: does the AI judge the quality of research outputs or scholarly documents (not literature screening, data extraction or general text)?',
    'Sonnet: human or benchmark comparison?': 'yes, no or unclear: does the paper compare with human experts or another reference standard, or report a benchmark?',
    'Sonnet: study type': 'evaluation experiment, tool or method, benchmark dataset, survey or review, opinion or position, other.',
    'Sonnet: research output evaluated': 'The kind of research output the AI evaluates (manuscript, abstract, peer review, citation, code, none and so on).',
    'Sonnet: quantitative agreement reported?': 'yes, no or unclear: does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard?',
    'Sonnet relevance compared with Haiku': 'Retired; always blank.',
    'Sonnet: reason': 'One sentence from Sonnet 5.5 that names the slots behind its relevance.',
}


def colname(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def load_results():
    req = {i['source_id']: i['norm'] for i in json.load(open(WD / 'requests.json'))}; res = {}
    for f in sorted(glob.glob(str(WD / 'result_*.json'))):
        for sid, r in json.load(open(f)).items():
            if r.get('keys'): res[req[sid]] = r
    return res


def load_local_pird():
    m = {}
    for f in glob.glob(str(SCR / 'daily/screen_work/*/pird.jsonl')) + glob.glob(str(WD / 'work_*/pird.jsonl')):
        for l in open(f):
            if l.strip():
                d = json.loads(l)
                if d.get('decider') == 'sonnet' and any(d.get(k) for k in SC.SLOTS): m[d['id']] = [d.get(k, '') for k in SC.SLOTS]
    return m


def main():
    dry = '--dry' in sys.argv; want = [a for a in sys.argv[1:] if not a.startswith('--')]
    P.load_env(); S = P.session(); sh = P.Sheet(S); results = load_results(); local = load_local_pird()
    meta = S.get(P.API, params={'fields': 'sheets(properties(title,sheetId,gridProperties(rowCount,columnCount)),basicFilter,conditionalFormats)'}).json()['sheets']
    report = []
    for m in meta:
        t = m['properties']['title']; sid = m['properties']['sheetId']
        if not t.startswith('Candidates by source: ') or (want and t not in want): continue
        q = lambda rng: P.API + '/values/' + quote(f"'{t}'!{rng}", safe='')
        ncol0 = m['properties']['gridProperties']['columnCount']
        vals = S.get(q(f'A1:{colname(ncol0)}60000'), params={'valueRenderOption': 'FORMATTED_VALUE'}).json()['values']
        h = list(vals[0]); ix = {x: i for i, x in enumerate(h)}; body = vals[1:]
        while body and not (body[-1][ix['Title']] if ix['Title'] < len(body[-1]) else ''): body.pop()
        n = len(body); get = lambda r, i: (r[i] if i < len(r) else '')
        # columns to add
        add = []
        if 'Sonnet: study type' not in ix: add += SK
        add += [x for x in NEW if x not in ix]
        for x in add: ix[x] = len(h); h.append(x)
        sk_idx = [ix[x] for x in SK]
        contiguous = sk_idx == list(range(sk_idx[0], sk_idx[0] + len(SK)))
        out_new = {x: [''] * n for x in NEW}; fill = []; stats = {}
        for ri, r in enumerate(body):
            title = get(r, ix['Title']); dup = get(r, ix['Decision']) == 'duplicate' if 'Decision' in ix else False
            key = norm(title) + '|' + norm(get(r, ix['Abstract']))[:200] if 'Abstract' in ix else norm(title) + '|'
            have = 'Sonnet: study type' in ix and ix['Sonnet: study type'] < len(r) and get(r, ix['Sonnet: study type']) != ''
            z = None; slots = None
            if have: z = {k: get(r, ix[c]) for k, c in (('ai', 'Sonnet: names an AI system?'), ('ro', 'Sonnet: AI evaluates research outputs?'), ('bm', 'Sonnet: human or benchmark comparison?'), ('st', 'Sonnet: study type'), ('obj', 'Sonnet: research output evaluated'), ('qa', 'Sonnet: quantitative agreement reported?'))}
            elif key in results:
                k = results[key]['keys']; z = {'ai': k['ai'], 'ro': k['research_objects'], 'bm': k['benchmark'], 'st': k['study_type'], 'obj': k['output_evaluated'], 'qa': k['quantitative_agreement']}
                slots = [results[key]['slots'].get(c, '') for c in SC.SLOTS] if results[key].get('slots') else None
                fill.append((ri, [k['relevance'], k['ai'], k['research_objects'], k['benchmark'], k['study_type'], k['output_evaluated'], k['quantitative_agreement'], '', k['reason']]))
            sidv = get(r, ix['Source id']) if 'Source id' in ix else ''
            if slots is None and sidv in local: slots = local[sidv]
            if slots:
                for c, v in zip(SC.PIRD_HEAD, slots): out_new[c][ri] = v
            if dup: d, why = 'duplicate', 'Duplicate of an earlier record (see the column Why it is a duplicate).'
            elif z is None: d, why = 'ERROR', 'No PIRD extraction for this row (no title, or Sonnet gave no answer).'
            else: d, why = PD.decide(z['ai'], z['ro'], z['bm'], z['qa'], z['obj'], z['st'], slots[2] if slots else '', slots[4] if slots else '')
            out_new['Decision (PIRD-based)'][ri] = d; out_new['PIRD decision basis'][ri] = why; stats[d] = stats.get(d, 0) + 1
        old = {}
        for r in body: old[get(r, ix['Decision'])] = old.get(get(r, ix['Decision']), 0) + 1
        line = f'{t}: {n} rows, new columns {len(add)}, Sonnet cells filled for {len(fill)} rows, PIRD-based decisions {stats}, older Decision {old}'
        print(line, flush=True); report.append(line)
        (WD / f'plan_{re.sub(chr(32), "_", t[22:])[:30]}.json').write_text(json.dumps({'tab': t, 'rows': n, 'stats': stats, 'old': old, 'decisions': out_new['Decision (PIRD-based)']}, ensure_ascii=False))
        if dry: continue
        if not contiguous and fill: raise SystemExit(f'{t}: Sonnet columns are not contiguous; stopped')
        # grid size
        need = len(h)
        if need > ncol0: sh.batch([{'appendDimension': {'sheetId': sid, 'dimension': 'COLUMNS', 'length': need - ncol0}}])
        # headers and the new columns (RAW)
        data = [{'range': f"'{t}'!A1:{colname(len(h))}1", 'values': [h]}]
        for c in NEW: data.append({'range': f"'{t}'!{colname(ix[c] + 1)}2:{colname(ix[c] + 1)}{n + 1}", 'values': [[v] for v in out_new[c]]})
        for i in range(0, len(data), 6): S.post(P.API + '/values:batchUpdate', json={'valueInputOption': 'RAW', 'data': data[i:i + 6]}).raise_for_status()
        # Sonnet cells of the extracted rows (USER_ENTERED so relevance stays a number)
        c0 = colname(sk_idx[0] + 1); c1 = colname(sk_idx[-1] + 1)
        for i in range(0, len(fill), 400):
            S.post(P.API + '/values:batchUpdate', json={'valueInputOption': 'USER_ENTERED', 'data': [{'range': f"'{t}'!{c0}{ri + 2}:{c1}{ri + 2}", 'values': [row]} for ri, row in fill[i:i + 400]]}).raise_for_status()
        # formats, notes, colours, widths, filter
        reqs = []; hdr_src = ix['Sonnet: reason']; dec_src = ix['Decision']
        for c in add:
            j = ix[c]; dst = lambda r0, r1: {'sheetId': sid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': j, 'endColumnIndex': j + 1}
            src = lambda r0, r1, k: {'sheetId': sid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': k, 'endColumnIndex': k + 1}
            reqs.append({'copyPaste': {'source': src(0, 1, ix.get('Perplexity Decider 1.3 relevance (0-3)', hdr_src)), 'destination': dst(0, 1), 'pasteType': 'PASTE_FORMAT'}})
            k = dec_src if c == 'Decision (PIRD-based)' else hdr_src if c in ('PIRD decision basis', 'Sonnet: reason') or c.startswith('PIRD-OT') else ix.get('Sonnet: study type', hdr_src) if c in SK else hdr_src
            reqs.append({'copyPaste': {'source': src(1, n + 1, k), 'destination': dst(1, n + 1), 'pasteType': 'PASTE_FORMAT'}})
            width = 110 if c in ('Decision (PIRD-based)',) or c in SK[:-1] else 360 if c in ('PIRD decision basis', 'Sonnet: reason') else 240
            reqs.append({'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': j, 'endIndex': j + 1}, 'properties': {'pixelSize': width}, 'fields': 'pixelSize'}})
            reqs.append({'updateCells': {'range': src(0, 1, j), 'rows': [{'values': [{'note': NOTES.get(c) or SK_NOTES.get(c, '')}]}], 'fields': 'note'}})
        j = ix['Decision (PIRD-based)']; rng = {'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': n + 1, 'startColumnIndex': j, 'endColumnIndex': j + 1}
        if 'Decision (PIRD-based)' in add:
            rules = [('include', (.847, .918, .827), None), ('maybe', (.933, .933, .933), None), ('exclude', (.953, .8, .8), None), ('duplicate', (.263, .263, .263), (1, 1, 1)), ('ERROR', (1, .753, 0), None)]
            for k, (name, bg, fg) in enumerate(rules):
                fmt = {'backgroundColor': {'red': bg[0], 'green': bg[1], 'blue': bg[2]}}
                if fg: fmt['textFormat'] = {'foregroundColor': {'red': fg[0], 'green': fg[1], 'blue': fg[2]}}
                reqs.append({'addConditionalFormatRule': {'index': k, 'rule': {'ranges': [rng], 'booleanRule': {'condition': {'type': 'TEXT_EQ', 'values': [{'userEnteredValue': name}]}, 'format': fmt}}}})
        bf = m.get('basicFilter')
        if bf: bf['range']['endColumnIndex'] = len(h); bf['range']['endRowIndex'] = max(bf['range'].get('endRowIndex', 0), n + 1); reqs.append({'setBasicFilter': {'filter': bf}})
        sh.batch([r for r in reqs if r])
        print('   written', flush=True)
    (WD / ('report_dry.txt' if dry else 'report.txt')).write_text('\n'.join(report))



if __name__ == '__main__': main()
