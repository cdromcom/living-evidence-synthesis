#!/usr/bin/env python3
"""One-time backfill of Open Research Europe (ORE), all records of all years (JP 2026-12-19: "ingest all 1,678 records, place them in a special tab ..., screen with Perplexity and Haiku 5.5 (same prompt, PIRD-OT), make decisions, leave columns for JP labels, color-code by decision").

  python3 ore_backfill.py fetch    every ORE journal article in Crossref (ISSN 2732-5121, 2021 on), versions grouped as in preprint_weekly.f_ore (latest version kept);
                                   written to ~/.cache/lives-bench/screening/ore/ore_all.jsonl. That folder is the route's backfill folder, so the weekly ore route skips these ids.
  python3 ore_backfill.py screen   screen_core.screen on every record: Haiku 5.5 decides (batch API, approved prompt sha8 5c92a023, PIRD-OT slots), Perplexity Decider 1.3 rates every record
                                   beside it and decides when Haiku gives no answer. Results to ore/screen_results.json. Resumable: the Haiku batch job id is saved in ore/screen_work/jobs.json.
  python3 ore_backfill.py tab      builds the tab TAB in the screening sheet (service account, as sheets_push.py): one row per article, sorted include, maybe, exclude, then by Haiku relevance;
                                   rows colored by Decision (the sheet's colors), JP columns pale yellow with a yes/no dropdown, a note on every header; then marks every record as seen in the
                                   candidate state (daily_candidates), so later searches list them as duplicates. Refuses if the tab exists.
  python3 ore_backfill.py needjp   (JP 2026-12-19) on the existing tab: adds the column 'Needs JP check' before the JP columns, writes high-need-JP on the excludes worth a human look
                                   (Perplexity probability of relevance 1-3 at or above NEED_P, or a Boolean v4 match), moves those rows to the top (highest probability first; whole rows move,
                                   so labels, links and dropdowns stay with them) and colors them light purple (the JP columns keep their yellow). Refuses if the column exists.
"""
import json, re, sys, time
from datetime import date
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import preprint_weekly as PW, preprint_fetchers as PF, route_match as RM, screen_core as SCR, daily_candidates as DC, citekey_resolver as CR

D = PF.ROOT / 'ore'; ALL = D / 'ore_all.jsonl'; RES = D / 'screen_results.json'; WD = D / 'screen_work'
TAB = 'Candidates by source: Open Research Europe (all years)'
SOURCE = 'Crossref API: Open Research Europe (ISSN 2732-5121), all articles 2021 on; Haiku 5.5 decides, Perplexity Decider 1.3 beside it'
HK = ['Haiku: names an AI system?', 'Haiku: AI evaluates research outputs?', 'Haiku: human or benchmark comparison?', 'Haiku: study type', 'Haiku: research output evaluated', 'Haiku: quantitative agreement reported?', 'Haiku: reason']
HEAD = ['Date added', 'Source and search', 'Decision', 'Decided by', 'Title', 'Year', 'Latest version', 'Haiku 5.5 relevance (0-3)', 'Perplexity Decider 1.3 relevance (0-3)', 'Matches Boolean v4 queries',
        'Already in candidate list (first seen)', 'DOI', 'URL', 'Authors', 'Abstract', 'Source id', 'JP: relevant? (yes/no)', 'JP: note'] + HK + SCR.PIRD_HEAD + ['Decision (PIRD-based)', 'PIRD decision basis']
NOTES = {
    'Date added': 'Day the row was written to this tab (YYYY-MM-DD).',
    'Source and search': 'Where the record came from and how it was screened. Same text on every row of this tab.',
    'Decision': 'Screening decision from title and abstract: include (relevance 2 or 3), maybe (1), exclude (0). Haiku 5.5 decides; Perplexity decides only when Haiku gave no answer. Row color follows it: green include, grey maybe, red exclude.',
    'Decided by': 'haiku = Haiku 5.5 gave the decision; perplexity (fallback) = Haiku gave no answer, so Perplexity Decider 1.3 decided.',
    'Title': 'Article title from Crossref (latest version).',
    'Year': 'Year the latest version was registered in Crossref.',
    'Latest version': 'Version number of the latest version found (ORE publishes revised versions under new DOIs). 2 or more means the article was revised.',
    'Haiku 5.5 relevance (0-3)': '0 clearly not eligible, 1 unlikely, 2 possible, 3 likely eligible. Blank when Haiku gave no answer.',
    'Perplexity Decider 1.3 relevance (0-3)': 'Perplexity rating on the same 0-3 scale, run on every record beside Haiku. ERROR when it gave no answer. It changes the Decision only when Haiku gave no answer.',
    'Matches Boolean v4 queries': 'Ids of the 11 Boolean version 4 queries the title and abstract match (the weekly route keeps only these). Blank = no match, so the weekly search would not have found it.',
    'Already in candidate list (first seen)': 'Date this article (any version DOI, or the same title) was first added to another candidate tab. Blank = new to the review.',
    'DOI': 'DOI of the latest version.', 'URL': 'Link to the latest version.', 'Authors': 'Up to 30 authors from Crossref.', 'Abstract': 'Abstract from Crossref, markup removed.',
    'Source id': 'Article id without the version (doi:10.12688/openreseurope.NNNNN, or the 10.68336 DOI for articles first published after the 2026 move).',
    'JP: relevant? (yes/no)': 'JP label: yes or no (dropdown). Blank until JP labels.', 'JP: note': 'Free text for JP.',
    'Haiku: names an AI system?': 'Haiku answer: does the abstract name an AI system?', 'Haiku: AI evaluates research outputs?': 'Haiku answer: does the AI evaluate research outputs (papers, preprints, proposals, studies)?',
    'Haiku: human or benchmark comparison?': 'Haiku answer: is the AI compared with humans or a benchmark?', 'Haiku: study type': 'Haiku answer: kind of study.',
    'Haiku: research output evaluated': 'Haiku answer: which research output the AI evaluates.', 'Haiku: quantitative agreement reported?': 'Haiku answer: does the abstract report a number for agreement or accuracy?',
    'Haiku: reason': 'Haiku one-line reason for its relevance rating.',
    'PIRD-OT: Population': 'PIRD-OT slot P from Haiku: the research outputs evaluated.', 'PIRD-OT: Index test': 'PIRD-OT slot I from Haiku: the AI system.', 'PIRD-OT: Reference test': 'PIRD-OT slot R from Haiku: the human or benchmark reference.',
    'PIRD-OT: Diagnosis of interest': 'PIRD-OT slot D from Haiku: what is judged.', 'PIRD-OT: Outcome': 'PIRD-OT slot O from Haiku: the measures reported.', 'PIRD-OT: Timeframe': 'PIRD-OT slot T from Haiku: time period.',
    'Decision (PIRD-based)': 'Decision computed by rule from the Haiku answers and the PIRD-OT slots (pird_decision.py), shown for comparison; the Decision column is the one used.',
    'PIRD decision basis': 'Why the PIRD-based rule gave that decision.'}


def fetch():
    PW.DEAD['ore'] = 1e18; recs = PW.f_ore('ore', '2021-01-01', date.today().isoformat()); best = {}; dois = {}
    recs = [r for r in recs if r['doi'] != '10.12688/openreseurope']   # the journal's own DOI (title 'Open Research Europe'), not an article
    for r in recs:
        dois.setdefault(r['id'], []).append(r['doi'])
        if r['id'] not in best or int(r['version']) > int(best[r['id']]['version']): best[r['id']] = r
    D.mkdir(parents=True, exist_ok=True)
    with open(ALL, 'w', encoding='utf-8') as f:
        for k, r in best.items(): f.write(json.dumps({'id': k, **{x: y for x, y in r.items() if x != 'id'}, 'all_dois': sorted(dois[k])}, ensure_ascii=False) + '\n')
    print(json.dumps({'crossref_records': len(recs), 'articles': len(best), 'no_abstract': sum(1 for r in best.values() if not r['abstract']), 'file': str(ALL)}))


def load(): return [json.loads(l) for l in open(ALL, encoding='utf-8')]


def screen():
    rs = load(); papers = [{'title': r['title'] or '(no title)', 'abstract': r['abstract'], 'source_id': r['id']} for r in rs]
    t0 = time.strftime('%H:%M:%S'); print(f'screening {len(papers)} records, started {t0}', flush=True)
    SCR.SECOND_OPINION = False   # JP 2026-12-19: this one-time tab has no Opus 5.5 columns, so do not pay for answers it never shows (the weekly ORE rows go to the preprint servers tab, which has them)
    out = SCR.screen(papers, WD, decider='haiku');   # one-time backfill of 2026-12-19 with Haiku 5.5 columns; keeps the Haiku rule
    RES.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    c = {}
    for r in out: c[(r['decider'], r['decision'])] = c.get((r['decider'], r['decision']), 0) + 1
    print(json.dumps({'started': t0, 'ended': time.strftime('%H:%M:%S'), 'counts': {f'{a} {b}': n for (a, b), n in sorted(c.items())}}))


def rows():
    import pird_decision as PD
    rs = load(); res = {r['source_id']: r for r in json.loads(RES.read_text(encoding='utf-8'))}; CQ = RM.queries(); seen = DC.load_state()['seen']; today = date.today().isoformat(); out = []
    for r in rs:
        z = res[r['id']]; h = z.get('haiku') or {}; s = z.get('pird') or {}
        m = RM.match('ore', {**r, 'date': '2023-01-01'}, CQ)   # query match only (the date filter of the weekly route is not applied here)
        ks = [k for d in r['all_dois'] for k in ('doi:' + CR.norm_doi(d),)] + [k for k in DC.keys_of(r) if k.startswith('title:')]; first = min((seen[k] for k in ks if k in seen), default='')
        out.append([today, SOURCE, z['decision'], z['decider'], r['title'], r['date'][:4], int(r['version']), h.get('relevance', ''), SCR.ppx_cell(z), ', '.join(m[1]['queries']) if m else '',
                    first, r['doi'], r['url'], r['authors'], r['abstract'], r['id'], '', ''] + [h.get(k, '') if h else '' for k in ('ai', 'research_objects', 'benchmark', 'study_type', 'output_evaluated', 'quantitative_agreement', 'reason')]
                   + SCR.pird_columns(z) + PD.decide_row(z))
    o = {'include': 0, 'maybe': 1, 'exclude': 2}
    out.sort(key=lambda x: (o.get(x[2], 3), -(x[7] if isinstance(x[7], int) else -1), x[4].lower()))
    for x in out: assert len(x) == len(HEAD)
    return out


def rgb(h): return {'red': int(h[:2], 16) / 255, 'green': int(h[2:4], 16) / 255, 'blue': int(h[4:], 16) / 255}


def tab():
    import sheets_push as S
    S.load_env(); s = S.session(); R = rows(); n = len(R) + 1; nc = len(HEAD)
    meta = s.get(S.API, params={'fields': 'sheets(properties(title,sheetId))'}).json()['sheets']
    if any(x['properties']['title'] == TAB for x in meta): sys.exit(f'the tab {TAB!r} already exists; nothing written')
    r = s.post(S.API + ':batchUpdate', json={'requests': [{'addSheet': {'properties': {'title': TAB, 'gridProperties': {'rowCount': n, 'columnCount': nc, 'frozenRowCount': 1, 'frozenColumnCount': 0, 'hideGridlines': True}}}}]}).json()
    sid = r['replies'][0]['addSheet']['properties']['sheetId']
    v = s.put(S.API + '/values/' + S.quote(f"'{TAB}'!A1"), params={'valueInputOption': 'RAW'}, json={'values': [HEAD] + R}); assert v.ok, v.text[:300]
    ix = {h: i for i, h in enumerate(HEAD)}; jp = [ix['JP: relevant? (yes/no)'], ix['JP: note']]; DEC = ix['Decision']
    rng = lambda r0, r1, c0, c1: {'sheetId': sid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': c0, 'endColumnIndex': c1}
    short = lambda c: max((len(str(x[c])) for x in R), default=0) <= 22
    W = {'Title': 380, 'Abstract': 460, 'Authors': 260, 'Source and search': 300, 'Haiku: reason': 360, 'PIRD decision basis': 320, 'URL': 260, 'DOI': 250, 'Source id': 250, 'JP: note': 200}
    req = [{'repeatCell': {'range': rng(0, n, 0, nc), 'cell': {'userEnteredFormat': {'textFormat': {'fontFamily': 'Google Sans', 'fontSize': 11, 'foregroundColor': rgb('222222')}, 'verticalAlignment': 'TOP', 'wrapStrategy': 'WRAP'}}, 'fields': 'userEnteredFormat(textFormat,verticalAlignment,wrapStrategy)'}},
           {'repeatCell': {'range': rng(0, 1, 0, nc), 'cell': {'userEnteredFormat': {'textFormat': {'fontFamily': 'Spectral', 'fontSize': 11, 'bold': True, 'foregroundColor': rgb('222222')}, 'borders': {'bottom': {'style': 'SOLID_MEDIUM', 'color': rgb('222222')}}}}, 'fields': 'userEnteredFormat(textFormat,borders)'}},
           {'setDataValidation': {'range': rng(1, n, jp[0], jp[0] + 1), 'rule': {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': 'yes'}, {'userEnteredValue': 'no'}]}, 'showCustomUi': True, 'strict': False}}},
           {'setBasicFilter': {'filter': {'range': rng(0, n, 0, nc)}}},
           {'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': 1, 'endIndex': n}, 'properties': {'pixelSize': 4 * 20}, 'fields': 'pixelSize'}}]
    for c, h in enumerate(HEAD):   # alignment: center short values, left the long ones; width by data; header note on every column
        al = 'CENTER' if short(c) else 'LEFT'; w = W.get(h) or max(90, min(460, 8 * max(len(h) // 2, max((len(str(x[c])) for x in R), default=0))))
        req += [{'repeatCell': {'range': rng(0, n, c, c + 1), 'cell': {'userEnteredFormat': {'horizontalAlignment': al}}, 'fields': 'userEnteredFormat.horizontalAlignment'}},
                {'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': c, 'endIndex': c + 1}, 'properties': {'pixelSize': w}, 'fields': 'pixelSize'}},
                {'updateCells': {'range': rng(0, 1, c, c + 1), 'rows': [{'values': [{'note': NOTES[h]}]}], 'fields': 'note'}}]
    for c in jp: req.append({'repeatCell': {'range': rng(1, n, c, c + 1), 'cell': {'userEnteredFormat': {'backgroundColor': rgb('FFF6D6')}}, 'fields': 'userEnteredFormat.backgroundColor'}})
    col = S.col(DEC); other = [rng(1, n, 0, jp[0]), rng(1, n, jp[-1] + 1, nc)]   # decision colors as on the other candidate tabs; the JP columns keep their yellow
    for i, (val, hx) in enumerate([('include', 'D8EAD2'), ('maybe', 'EEEEEE'), ('exclude', 'F3CCCC')]):
        req.append({'addConditionalFormatRule': {'index': i, 'rule': {'ranges': other, 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=${col}2="{val}"'}]}, 'format': {'backgroundColor': rgb(hx)}}}}})
    for h in ('URL',):
        req.append({'repeatCell': {'range': rng(1, n, ix[h], ix[h] + 1), 'cell': {'userEnteredFormat': {'textFormat': {'foregroundColor': rgb('0B5CAD'), 'underline': False}}}, 'fields': 'userEnteredFormat.textFormat(foregroundColor,underline)'}})
    b = s.post(S.API + ':batchUpdate', json={'requests': req}); assert b.ok, b.text[:500]
    chk = s.get(S.API + '/values/' + S.quote(f"'{TAB}'!{S.col(ix['Source id'])}2:{S.col(ix['Source id'])}{n}")).json().get('values', [])
    ids = [x[0] for x in chk if x]; assert len(ids) == len(R) == len(set(ids)), (len(ids), len(R))
    with DC.locked():   # every article counts as seen from today, so later searches list it as a duplicate
        st = DC.load_state(); day = date.today().isoformat(); added = 0
        for r in load():
            for k in ['doi:' + CR.norm_doi(d) for d in r['all_dois']] + [k for k in DC.keys_of(r) if k.startswith('title:')]:
                if k not in st['seen']: st['seen'][k] = day; added += 1
        DC.save_state(st)
    c = {}
    for x in R: c[x[2]] = c.get(x[2], 0) + 1
    print(json.dumps({'tab': TAB, 'rows': len(R), 'decisions': c, 'seen_keys_added': added, 'url': f'https://docs.google.com/spreadsheets/d/{S.SHEET}/edit#gid={sid}'}))


NEED_P = 0.05; NEED = 'Needs JP check'; NEED_VAL = 'high-need-JP'; NEED_NOTE = ('high-need-JP = an exclude worth a human look: Perplexity Decider 1.3 gave a probability of relevance 1 to 3 of at least '
    f'{NEED_P}, or the title and abstract match a Boolean v4 query. These rows are light purple and at the top of the tab (highest probability first). Blank = no extra check needed. Added 2026-12-19.')


def needjp():
    import sheets_push as S
    S.load_env(); s = S.session()
    sid = next(x['properties']['sheetId'] for x in s.get(S.API, params={'fields': 'sheets(properties(title,sheetId))'}).json()['sheets'] if x['properties']['title'] == TAB)
    vals = s.get(S.API + '/values/' + S.quote(f"'{TAB}'!A1:AZ")).json()['values']; head = vals[0]; ix = {h: i for i, h in enumerate(head)}
    if NEED in ix: sys.exit(f'the column {NEED!r} already exists; nothing written')
    P = {r['source_id']: r['perplexity_p'] or 0 for r in json.loads(RES.read_text())}
    rows = [v + [''] * (len(head) - len(v)) for v in vals[1:]]; n = len(rows) + 1
    pick = [k for k, v in enumerate(rows) if v[ix['Decision']] == 'exclude' and (v[ix['Matches Boolean v4 queries']].strip() or P[v[ix['Source id']]] >= NEED_P)]
    pick.sort(key=lambda k: -P[rows[k][ix['Source id']]])
    c = ix['JP: relevant? (yes/no)']; nc = len(head) + 1
    rng = lambda r0, r1, c0, c1: {'sheetId': sid, 'startRowIndex': r0, 'endRowIndex': r1, 'startColumnIndex': c0, 'endColumnIndex': c1}
    req = [{'insertDimension': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': c, 'endIndex': c + 1}, 'inheritFromBefore': True}},
           {'updateCells': {'range': rng(0, n, c, c + 1), 'rows': [{'values': [{'userEnteredValue': {'stringValue': NEED}, 'note': NEED_NOTE}]}] + [{'values': [{'userEnteredValue': {'stringValue': NEED_VAL if k in pick else ''}}]} for k in range(len(rows))], 'fields': 'userEnteredValue,note'}},
           {'repeatCell': {'range': rng(0, n, c, c + 1), 'cell': {'userEnteredFormat': {'horizontalAlignment': 'CENTER'}}, 'fields': 'userEnteredFormat.horizontalAlignment'}},
           {'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': c, 'endIndex': c + 1}, 'properties': {'pixelSize': 140}, 'fields': 'pixelSize'}}]
    order = list(range(len(rows)))   # row k sits at sheet index order.index(k) + 1; move each picked row to the top in turn
    for t, k in enumerate(pick):
        at = order.index(k) + 1
        if at != t + 1: req.append({'moveDimension': {'source': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': at, 'endIndex': at + 1}, 'destinationIndex': t + 1}})
        order.remove(k); order.insert(t, k)
    col = S.col(c)
    req.append({'addConditionalFormatRule': {'index': 0, 'rule': {'ranges': [rng(1, n, 0, c + 1), rng(1, n, c + 3, nc)], 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': f'=${col}2="{NEED_VAL}"'}]}, 'format': {'backgroundColor': rgb('D9D2E9')}}}}})
    b = s.post(S.API + ':batchUpdate', json={'requests': req}); assert b.ok, b.text[:500]
    top = s.get(S.API + '/values/' + S.quote(f"'{TAB}'!A1:{S.col(c + 2)}{len(pick) + 3}")).json()['values']
    ok = all(r[c] == NEED_VAL and r[ix['Decision']] == 'exclude' for r in top[1:len(pick) + 1]) and (len(top[len(pick) + 1]) <= c or top[len(pick) + 1][c] != NEED_VAL)
    print(json.dumps({'marked': len(pick), 'column': col, 'top_rows_check': ok, 'first': [r[ix['Title']][:60] for r in top[1:4]], 'url': f'https://docs.google.com/spreadsheets/d/{S.SHEET}/edit#gid={sid}'}))


if __name__ == '__main__': {'fetch': fetch, 'screen': screen, 'tab': tab, 'needjp': needjp}.get((sys.argv[1:] or [''])[0], lambda: print(__doc__))()
