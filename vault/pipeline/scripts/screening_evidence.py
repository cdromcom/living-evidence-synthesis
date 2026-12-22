#!/usr/bin/env python3
"""Evidence record of the weekly screening (JP, 2026-12-15): one row per screened record in the tab 'Screening evidence (PIRD-OT)' with the Decision (Perplexity Decider 1.3), Haiku 5.5's six PIRD-OT answers and reason, and the rating of GLiDE (Fastino) for comparison (GLiDE replaced Liquid and SubQ, JP, 2026-12-15).
  python3 screening_evidence.py [YYYY-MM-DD]     default today; needs haiku_parallel/<date>.csv (run haiku_parallel.py first); a second run adds only records that are not in the tab
Haiku explains its OWN rating. Perplexity returns only a score, so the tab says whether Haiku agrees with the Decision. Nothing here changes a Decision."""
import csv, json, os, sys, threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
os.environ['LIVES_NO_PROBE'] = '1'
import screen_core as S, decision_models as dm, daily_candidates as DC, sheets_push as P
CITES = '--citations' in sys.argv   # citation-chasing rows of the day only: Perplexity and GLiDE, no Haiku (JP, 2026-12-15)
TAB = 'Screening evidence (PIRD-OT)'; CTAB = 'Weekly model comparison'; GLIDE_CUTOFF = 0.03   # JP, 2026-12-15: 60 of JP's 60 relevant papers kept at 0.03
B = Path.home() / '.cache/lives-bench/screening'; W = B / 'haiku_parallel'
dm.load_env()
A = 'Haiku 5.5: '
COLS = [('Date screened', 110, 'The day of the weekly run that screened the record.'), ('Source tab', 150, 'The "Candidates by source" tab that holds the same record.'), ('Title', 320, 'Title from the source.'),
 ('Decision', 100, 'include, maybe, exclude or ERROR. Perplexity Decider 1.3 decides: relevance 2 or 3 include, 1 maybe, 0 exclude; a 0 becomes maybe when its probability of relevance 1 to 3 is 0.3 or more. Value on the day of the run.'),
 (A + 'agrees with the Decision?', 140, 'agrees: Haiku gives the same decision. one level apart: include and maybe, or maybe and exclude. opposite: one says include, the other exclude. When Haiku does not agree, its reason explains its own rating, not the Decision.'),
 (A + 'reason', 340, 'Haiku\'s one-sentence reason for its OWN rating. Perplexity gives no reasons.'),
 ('P: Population', 260, 'PIRD-OT, written by Haiku from the title and abstract: the research outputs the AI was run on. "Not reported" when the abstract does not say.'), ('I: Index test', 240, 'PIRD-OT, written by Haiku: the AI system under test.'),
 ('R: Reference test', 240, 'PIRD-OT, written by Haiku: what the AI output is compared with.'), ('D: Diagnosis of interest', 240, 'PIRD-OT, written by Haiku: the quality, validity or correctness judgement the AI makes.'),
 ('O: Outcome', 260, 'PIRD-OT, written by Haiku: the outcomes the abstract reports. "none" when it reports none.'), ('T: Timeframe', 180, 'PIRD-OT, written by Haiku: study period and model versions.'),
 (A + 'relevance (0-3)', 110, 'Haiku\'s rating: 3 likely eligible, 2 possible, 1 unlikely, 0 not eligible. Blank: Haiku gave no rating, for example because the source has no abstract.'),
 (A + 'rating fits its own answers?', 140, '"check" when Haiku rated the paper 2 or 3 but also answered that no AI evaluates research outputs, so its rating and its answers contradict each other. "yes" otherwise.'),
 ('Perplexity relevance (0-3)', 110, 'Perplexity Decider 1.3 rating; it sets the Decision.'), ('Perplexity probability of relevance 1 to 3', 130, '0 to 1. 0.3 or more turns a 0 into maybe.'),
 ('GLiDE relevance (0-3)', 120, 'Comparison only, same question as Perplexity; it does not change the Decision. ERROR when it gave no answer.'), ('GLiDE probability of relevance 1 to 3', 130, '0 to 1, from GLiDE. Comparison only.'),
 ('GLiDE decision (0.03 cutoff)', 120, 'Comparison only. include: GLiDE relevance 2 or 3. maybe: relevance 1, or a probability of relevance 1 to 3 of 0.03 or more. exclude: the rest.'),
 ('Kept by', 180, 'Which of the three models keep the paper (include or maybe): Perplexity (0.3 cutoff), Haiku 5.5, GLiDE (0.03 cutoff). "none" when all three exclude it.'),
 ('URL', 220, 'Link to the record.'), ('DOI', 200, 'DOI from the source.'), ('Source id', 170, 'Identifier of the record in its source; it finds the same row in the source tab.'),
 ('Screening prompt', 190, 'File name of the approved prompt and the first 8 characters of its SHA-256 fingerprint. Haiku gets the full prompt; the decision models get its eligibility rules and relevance scale.')]


def agreement(dec, h):
    L = ['exclude', 'maybe', 'include']
    return '' if dec not in L or h not in L else ['agrees', 'one level apart', 'opposite'][abs(L.index(dec) - L.index(h))]


def rate(day, recs):   # GLiDE (Fastino), saved as it comes so a stopped run resumes; store False: Fastino keeps neither the request nor the answer
    import requests, time
    f = W / f"{day}{'_citations' if CITES else ''}_glide.jsonl"; done = {z['id']: z for z in map(json.loads, f.open())} if f.exists() else {}; lk = threading.Lock(); key = os.environ['GLIDE_API_KEY']
    q = {'relevance': dm.choice(S.perplexity_prompt() + S.SUFFIX, S.OPTIONS)}
    def one(a):
        i, r = a; z = {'id': i, 'rel': None, 'p': None, 'tin': 0, 'err': ''}
        for k in range(4):
            try:
                x = requests.post('https://api.fastino.ai/v1/systemone', headers={'X-API-Key': key}, json={'model': 'fastino/GLiDE', 'store': False, 'state': f"Title: {r['Title'].strip()}\nAbstract: {r['Abstract'].strip()}", 'questions': q}, timeout=120)
                if x.status_code == 200: j = x.json(); c = j['answers']['relevance']; z.update(rel=int(c['choice']), p=sum(float(c['probabilities'].get(n, 0)) for n in '123'), tin=j['usage']['input_tokens'], err=''); break
                z['err'] = f'HTTP {x.status_code}: {x.text[:150]}'
                if x.status_code not in (429, 500, 502, 503, 504, 529): break
            except requests.RequestException as e: z['err'] = str(e)[:150]
            time.sleep(2 ** k * 2)
        with lk: done[i] = z; f.open('a').write(json.dumps(z) + '\n')
    with ThreadPoolExecutor(6) as ex: list(ex.map(one, [(i, r) for i, r in recs.items() if done.get(i, {}).get('rel') is None]))
    bad = [done[i] for i in recs if done[i]['rel'] is None]; print(f"GLiDE: {len(recs) - len(bad)} of {len(recs)} rated, cost ${sum(done[i]['tin'] for i in recs) / 1e6 * 0.04:.3f}" + (f"; first error {bad[0]['err']}" if bad else ''), flush=True)
    return done


def rows_of(day):
    recs = {}; src = {}
    for f in sorted(DC.DIR.glob(f"rows_{day.replace('-', '')}_*.json")):
        d = json.loads(f.read_text())
        if (d['summary']['source'] == 'citations') != CITES: continue
        for r in d['rows']: z = {n: str(v if v is not None else '') for n, v in zip(d['head'], r)}; i = z['Source id'] or z['Title']; recs.setdefault(i, z); src.setdefault(i, d['summary']['source'])
    hf = W / f"{day}{'_citations' if CITES else ''}.csv"; hk = {r['source_id']: r for r in csv.DictReader(open(hf, encoding='utf-8'))} if hf.exists() else {}; ppx = {}
    for f in DC.DIR.glob('screen_work/*/pird.jsonl'):
        for l in f.open():
            z = json.loads(l)
            if z.get('perplexity_p') is not None: ppx[z['title']] = z
    old = B / f'decider_compare_{day}/rerun.json'   # 2026-12-15 only: the probabilities of that day are in the rerun file
    if old.exists(): byid = {z['source_id']: z for z in json.loads(old.read_text())}; ppx.update({r['Title'].strip(): byid[i] for i, r in recs.items() if i in byid})
    dmr = rate(day, recs); pr = f'{S.PROMPT_FILE.name} ({S.prompt_sha8()})'; out = []
    for i, r in recs.items():
        h = hk.get(i) or {}; p = ppx.get(r['Title'].strip()) or {}; rel = h.get('haiku_relevance', ''); gl = dmr[i]; gd = 'ERROR' if gl['rel'] is None else 'include' if gl['rel'] >= 2 else 'maybe' if gl['rel'] == 1 or gl['p'] >= GLIDE_CUTOFF else 'exclude'
        fit = '' if rel == '' else 'check' if int(rel) >= 2 and h['research_objects'] == 'no' else 'yes'
        out.append([day, DC.SOURCE_TAB[src[i]], r['Title'], r['Decision'], agreement(r['Decision'], h.get('haiku_decision')), h.get('haiku_reason') or ('Not run.' if not hk else 'No rating: the source has no abstract.' if not r['Abstract'].strip() else 'No rating.'), *[h.get(k, '') for k in S.SLOTS],
                    int(rel) if rel != '' else '', fit, p.get('perplexity_relevance', ''), round(p['perplexity_p'], 2) if p.get('perplexity_p') is not None else '', 'ERROR' if gl['rel'] is None else gl['rel'], '' if gl['p'] is None else round(gl['p'], 2), gd, ', '.join(n for n, x in (('Perplexity', r['Decision']), ('Haiku', h.get('haiku_decision')), ('GLiDE', gd)) if x in ('include', 'maybe')) or 'none', r['URL'] or (f"https://doi.org/{r['DOI']}" if r['DOI'] else ''), r['DOI'], i, pr])
    order = {'include': 0, 'maybe': 1, 'ERROR': 2, 'exclude': 3}; out.sort(key=lambda r: (order.get(r[3], 4), -(r[15] or 0))); return out


def rgb(x): return {'rgbColor': {k: int(x[i:i + 2], 16) / 255 for k, i in (('red', 0), ('green', 2), ('blue', 4))}}


def write(rows):
    ss = P.session(); sh = P.Sheet(ss); n = len(COLS); last = P.col(n - 1)
    def bu(q): r = ss.post(P.API + ':batchUpdate', json={'requests': q}); assert r.ok, r.text[:500]; return r.json()
    if TAB not in sh.ids:
        sid = bu([{'addSheet': {'properties': {'title': TAB, 'index': 1, 'gridProperties': {'rowCount': 2, 'columnCount': n, 'frozenRowCount': 1, 'frozenColumnCount': 3, 'hideGridlines': True}}}}])['replies'][0]['addSheet']['properties']['sheetId']; sh.ids[TAB] = sid
        ss.put(P.API + '/values/' + P.quote(f"'{TAB}'!A1:{last}1", safe=''), params={'valueInputOption': 'RAW'}, json={'values': [[c[0] for c in COLS]]}).raise_for_status(); q = []
        for k, (name, w, note) in enumerate(COLS):
            rg = {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': k, 'endColumnIndex': k + 1}
            q += [{'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': k, 'endIndex': k + 1}, 'properties': {'pixelSize': w}, 'fields': 'pixelSize'}}, {'updateCells': {'range': rg, 'rows': [{'values': [{'note': note}]}], 'fields': 'note'}},
                  {'repeatCell': {'range': rg, 'cell': {'userEnteredFormat': {'textFormat': {'fontFamily': 'Spectral', 'fontSize': 11, 'bold': True, 'foregroundColorStyle': rgb('222222')}, 'backgroundColorStyle': rgb('F1F1F1'), 'wrapStrategy': 'WRAP', 'verticalAlignment': 'MIDDLE', 'horizontalAlignment': 'CENTER' if w <= 150 else 'LEFT'}}, 'fields': 'userEnteredFormat'}}]
        q.append({'updateBorders': {'range': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': 0, 'endColumnIndex': n}, 'bottom': {'style': 'SOLID_MEDIUM', 'colorStyle': rgb('222222')}}}); bu(q)
    sid = sh.ids[TAB]; idc = P.col([c[0] for c in COLS].index('Source id')); ix = [c[0] for c in COLS].index('Source id'); key = lambda r: (r[0], r[ix]); have = {(x[0], x[ix]): (k, x) for k, x in enumerate(sh.get(f"'{TAB}'!A2:{last}60000"), 2) if len(x) > ix}; new = [r for r in rows if key(r) not in have]
    ch = [(have[key(r)][0], r) for r in rows if key(r) in have and have[key(r)][1][5].startswith(('Not run', 'No rating')) and r[5] != have[key(r)][1][5]]   # Haiku ran after the row was written: fill the row in place
    if ch: ss.post(P.API + '/values:batchUpdate', json={'valueInputOption': 'RAW', 'data': [{'range': f"'{TAB}'!A{k}:{last}{k}", 'values': [r]} for k, r in ch]}).raise_for_status(); print(len(ch), 'rows filled in with the Haiku answers')
    if new:
        m = len(new); body = {'sheetId': sid, 'startRowIndex': 1, 'endRowIndex': m + 1}
        bu([{'insertDimension': {'range': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': 1, 'endIndex': m + 1}, 'inheritFromBefore': False}}])
        ss.put(P.API + '/values/' + P.quote(f"'{TAB}'!A2:{last}{m + 1}", safe=''), params={'valueInputOption': 'RAW'}, json={'values': new}).raise_for_status()
        q = [{'repeatCell': {'range': {**body, 'startColumnIndex': k, 'endColumnIndex': k + 1}, 'cell': {'userEnteredFormat': {'textFormat': {'fontFamily': 'Google Sans', 'fontSize': 11, 'bold': False, 'foregroundColorStyle': rgb('0B5CAD' if c[0] == 'URL' else '222222')}, 'wrapStrategy': 'WRAP', 'verticalAlignment': 'TOP', 'horizontalAlignment': 'CENTER' if c[1] <= 150 else 'LEFT', 'numberFormat': {'type': 'NUMBER', 'pattern': '0.00'} if 'probability' in c[0] else {'type': 'TEXT' if k in (0, ix) else 'NUMBER', 'pattern': '@' if k in (0, ix) else '0'}}}, 'fields': 'userEnteredFormat'}} for k, c in enumerate(COLS)]
        q += [{'repeatCell': {'range': {'sheetId': sid, 'startRowIndex': r, 'endRowIndex': r + 1, 'startColumnIndex': 0, 'endColumnIndex': n}, 'cell': {'userEnteredFormat': {'backgroundColorStyle': rgb('F4F4F4')}}, 'fields': 'userEnteredFormat.backgroundColorStyle'}} for r in range(2, m + 1, 2)]
        q.append({'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'ROWS', 'startIndex': 1, 'endIndex': m + 1}, 'properties': {'pixelSize': 86}, 'fields': 'pixelSize'}}); bu(q)
    after = Counter((x[0], x[ix]) for x in sh.get(f"'{TAB}'!A2:{last}60000") if len(x) > ix); bad = [key(r) for r in rows if after[key(r)] != 1]
    print(f'{TAB}: {len(new)} rows added, {len(rows) - len(new)} already there, {len(bad)} not found exactly once {bad[:2] if bad else ""}'); print('EVIDENCE:', sh.url(TAB))


CCOLS = [('Date screened', 120, 'The day of the weekly run.'), ('Papers screened', 110, 'New records screened that day.'), ('Perplexity: include / maybe', 140, 'Perplexity Decider 1.3 with the 0.3 cutoff. It sets the Decision.'), ('Haiku 5.5: include / maybe', 140, 'Comparison only.'), ('GLiDE: include / maybe', 140, 'GLiDE with the 0.03 cutoff. Comparison only.'),
 ('Kept by all three', 110, 'Papers all three models keep (include or maybe).'), ('Perplexity and Haiku only', 120, 'Kept by these two, excluded by GLiDE.'), ('Perplexity and GLiDE only', 120, 'Kept by these two, excluded by Haiku.'), ('Haiku and GLiDE only', 120, 'Kept by these two, excluded by Perplexity, so the Decision is exclude. Worth a look for missed papers.'),
 ('Perplexity only', 110, 'Kept by Perplexity alone.'), ('Haiku only', 110, 'Kept by Haiku alone; the Decision is exclude.'), ('GLiDE only', 110, 'Kept by GLiDE alone; the Decision is exclude.'), ('Excluded by all three', 120, 'Papers no model keeps.'), ('No rating from a model', 120, 'Papers at least one model could not rate. They are also counted in the other columns, by the models that did rate them.')]


def compare(day, rows):   # one row per week in CTAB (a rerun of the same day replaces its row) and one sentence for the weekly email
    n = [c[0] for c in COLS]; D, HK, G, K = n.index('Decision'), n.index(A + 'relevance (0-3)'), n.index('GLiDE decision (0.03 cutoff)'), n.index('Kept by'); k = Counter(r[K] for r in rows)
    hd = [S.decision_of(r[HK]) if r[HK] != '' else 'ERROR' for r in rows]; im = lambda v: f"{v.count('include')} / {v.count('maybe')}"; p, g = [r[D] for r in rows], [r[G] for r in rows]
    if CITES: day = f'{day} (citation chasing)'
    vals = [day, len(rows), im(p), 'not run' if all(x == 'ERROR' for x in hd) else im(hd), im(g), *[k[x] for x in ('Perplexity, Haiku, GLiDE', 'Perplexity, Haiku', 'Perplexity, GLiDE', 'Haiku, GLiDE', 'Perplexity', 'Haiku', 'GLiDE', 'none')], sum('ERROR' in x for x in zip(p, hd, g))]
    kept = lambda v: sum(x in ('include', 'maybe') for x in v)
    if not CITES: (W / f'{day}_comparison.txt').write_text(f"Papers kept (include or maybe): Perplexity {kept(p)}, Haiku 5.5 {kept(hd)}, GLiDE {kept(g)}. All three kept {vals[5]}. Haiku and GLiDE both kept {vals[8]} that Perplexity excluded.")
    ss = P.session(); sh = P.Sheet(ss); m = len(CCOLS); last = P.col(m - 1)
    def bu(q): r = ss.post(P.API + ':batchUpdate', json={'requests': q}); assert r.ok, r.text[:500]; return r.json()
    put = lambda rg, v: ss.put(P.API + '/values/' + P.quote(f"'{CTAB}'!{rg}", safe=''), params={'valueInputOption': 'RAW'}, json={'values': v}).raise_for_status()
    f = lambda font, b, fill: {'textFormat': {'fontFamily': font, 'fontSize': 11, 'bold': b, 'foregroundColorStyle': rgb('222222')}, 'backgroundColorStyle': rgb(fill), 'wrapStrategy': 'WRAP', 'horizontalAlignment': 'CENTER', 'verticalAlignment': 'MIDDLE'}
    if CTAB not in sh.ids:
        sid = sh.ids[CTAB] = bu([{'addSheet': {'properties': {'title': CTAB, 'index': 3, 'gridProperties': {'rowCount': 200, 'columnCount': m, 'frozenRowCount': 1, 'frozenColumnCount': 1, 'hideGridlines': True}}}}])['replies'][0]['addSheet']['properties']['sheetId']; put(f'A1:{last}1', [[c[0] for c in CCOLS]])
        rg = lambda a, b, c=0, d=m: {'sheetId': sid, 'startRowIndex': a, 'endRowIndex': b, 'startColumnIndex': c, 'endColumnIndex': d}
        q = [{'repeatCell': {'range': rg(0, 1), 'cell': {'userEnteredFormat': f('Spectral', True, 'F1F1F1')}, 'fields': 'userEnteredFormat'}}, {'repeatCell': {'range': rg(1, 200), 'cell': {'userEnteredFormat': f('Google Sans', False, 'FFFFFF')}, 'fields': 'userEnteredFormat'}}, {'updateBorders': {'range': rg(0, 1), 'bottom': {'style': 'SOLID_MEDIUM', 'colorStyle': rgb('222222')}}}]
        q += [{'repeatCell': {'range': rg(r, r + 1), 'cell': {'userEnteredFormat': {'backgroundColorStyle': rgb('F4F4F4')}}, 'fields': 'userEnteredFormat.backgroundColorStyle'}} for r in range(2, 200, 2)]
        for i, (_, w, note) in enumerate(CCOLS): q += [{'updateDimensionProperties': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': i, 'endIndex': i + 1}, 'properties': {'pixelSize': w}, 'fields': 'pixelSize'}}, {'updateCells': {'range': rg(0, 1, i, i + 1), 'rows': [{'values': [{'note': note}]}], 'fields': 'note'}}]
        bu(q)
    days = [x[0] if x else '' for x in sh.get(f"'{CTAB}'!A1:A200")]; at = days.index(day) + 1 if day in days else len(days) + 1; put(f'A{at}:{last}{at}', [vals]); print('COMPARISON:', dict(zip([c[0] for c in CCOLS], vals)), sh.url(CTAB))


if __name__ == '__main__':
    day = next((a for a in sys.argv[1:] if a[:2] == '20'), date.today().isoformat())
    if not CITES and not (W / f'{day}.csv').exists(): sys.exit(f'no Haiku answers for {day}; nothing written')
    R = rows_of(day); print('Haiku and the Decision:', dict(Counter(r[4] or 'no rating' for r in R)), '| rating contradicts its own answers:', sum(r[13] == 'check' for r in R)); write(R); compare(day, R)
