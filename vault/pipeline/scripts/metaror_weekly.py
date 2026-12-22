#!/usr/bin/env python3
"""Weekly MetaROR step of the candidate update (JP, 2026-12-03): finds evaluated works on metaror.org that are not yet in the MetaROR tab, screens them like the other sources, and prepares their rows for the tab.

NOW (JP, 2026-12-21): screen_core.screen has Sonnet 5.6 decide, Perplexity Decider 1.3 rate beside it, and Opus 5.6 give a second opinion on includes and maybes (Haiku 5.5 and Opus 5.5 from 2026-12-19 to 2026-12-21); text below that names another decider is older.
  python3 metaror_weekly.py run [--dry]   lists the works through the public WordPress interface (robots.txt allows it), reads the page of each NEW work only (1 second apart), screens it with screen_core.screen (the shared prompt config/screen_prompt_pirdot_2026-12-04.txt; JP, 2026-12-04 evening: the Decision comes from Sonnet 5.5 (batch API) with the PIRD-OT prompt: relevance 2 or 3 include, 1 maybe, 0 exclude, ERROR when Sonnet has no answer after one retry batch; Perplexity Decider 1.3 decides only when the Sonnet estimate for the run is above USD 10; rows from before the evening of 2026-12-04 keep their Perplexity-decided Decision; the Sonnet batch job id is saved at submit time in <state folder>/metaror/work_<stamp>/jobs.json; the six PIRD-OT slots are saved in pird.jsonl there, and this tab has no PIRD-OT columns), and writes metaror_rows_<stamp>.json. --dry only counts.
  python3 metaror_weekly.py rows          prints JSON for the Sheets append: the tab title, the values (columns A to AR: A to AO as in the header, then the empty Decision before duplicate, Merged from tab, and the Perplexity Decider 1.3 relevance in AR; JP columns W and X blank), the source ids and the log rows
  python3 metaror_weekly.py confirm       the rows are in the tab; they count as sent
  python3 metaror_weekly.py waiting       list of rows files not yet in the tab ([] when none)

New = a MetaROR wp_id (source id 'MetaROR:<wp_id>') that is not in state['metaror']['ids']. A new version of a work with the same title is a new record; column AO says 'yes' for it. The DOI and title keys of every new record are added to the
seen list of daily_candidates.py, so Elicit, Undermind and the database searches drop the same paper later; a new record whose DOI or title is already on that list is kept and counted in the Search log note.
Retired per JP 2026-12-04: the three-embedding vote and Haiku are no longer steps here (Sonnet 5.5 decides again since the evening of 2026-12-04; older rows keep their Perplexity-decided Decision); the vote and Haiku columns stay in the tab header and are written blank, so the tab keeps its shape. The Perplexity column is the last column of the tab, so no existing column letter changes.
Same shape as the other candidate tabs: columns A to AG as in route_tab.py (Haiku columns I to L after Margin, Sonnet columns Y to AG), then the 8 MetaROR columns AH to AO, Decision before duplicate and Merged from tab (AP, AQ), then the Perplexity column (AR). JP's validation columns W and X are written blank and only for new rows (the Sheets step appends; it never edits existing rows).
Idempotent: a second run on the same day finds no new work. A run that stopped in the middle (pending.json) is resumed with the same batch jobs. State: LIVES_CANDIDATE_DIR (default ~/.cache/lives-bench/screening/daily)."""
import json, os, re, sys, time
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
import metaror_scrape as MS
import screen_core as SCR
CR = DC.CR
TAB = 'Candidates by source: MetaROR'   # the tab of 2026-12-03 was renamed when the tabs were merged by source (2026-12-04)
SRC = 'MetaROR: evaluated works listing, scraped {}'   # this line was inside the comment above until 2026-12-04, so run() would have stopped with a NameError after the screen; fixed with the Perplexity change
HK = ['Haiku 5.5 relevance (0-3)', 'Haiku: names an AI system?', 'Haiku: AI evaluates research outputs?', 'Haiku: human or benchmark comparison?']
SK = SCR.SK
XH = ['MetaROR DOI', 'MetaROR page', 'MetaROR published', 'Preprint first published', 'Preprint link', 'Peer reviews on MetaROR', 'Author response on MetaROR?', 'Another version with the same title on MetaROR?']
HEAD = DC.HEAD_OLD[:8] + HK + DC.HEAD_OLD[8:] + SK + XH   # the 20 columns of the embedding era with Haiku and Sonnet columns; the Perplexity column PPX follows the tail in the tab and is the last element of every row of a rows file
TAIL = ['Decision before duplicate', 'Merged from tab']   # the two far-right columns of every merged tab; the tab header is HEAD + TAIL (config/candidates-by-source-heads.json)
PPX = SCR.PPX; XTRA = ['Haiku: reason'] + SCR.NEW_COLS; ROWHEAD = HEAD + [PPX] + XTRA   # XTRA (JP, 2026-12-19): Haiku's reason and the Opus 5.5 second opinion (2026-12-19 to 21), then the Sonnet 5.6 and Opus 5.6 columns (since 2026-12-21), after the Perplexity column
assert DC.HEADS[TAB] == HEAD + TAIL + [PPX] + XTRA
W = DC.DIR / 'metaror'; PEND = W / 'pending.json'
ntitle = lambda t: re.sub(r'\W+', ' ', t.lower()).strip()
clean = lambda a: re.sub(r'\s+', ' ', re.sub(r'(?<=[^\W\d_])[\d,*†‡]+(?=\W|$)', '', a)).replace(' ,', ',').strip()


def mstate(st):
    """The MetaROR part of the daily state. First use: the 82 works of the tab of 2026-12-03 (daily/mr_metaror.json) count as seen and their DOI and title keys join the seen list."""
    m = st.get('metaror')
    if m is not None: return m
    f = DC.DIR / 'mr_metaror.json'
    if not f.exists(): sys.exit(f'{f} is missing: it lists the works already in the MetaROR tab, so nothing can be told apart as new')
    d = json.loads(f.read_text(encoding='utf-8')); day = d['rows'][0][0]; m = {'ids': {}, 'titles': {}, 'waiting': [], 'log': [], 'log_sent': 0}
    for r in d['rows']:
        wid = r[17].split(':', 1)[1]; m['ids'][wid] = r[0]; m['titles'][wid] = ntitle(r[5])
        for k in DC.keys_of({'doi': r[12], 'title': r[5]}): st['seen'].setdefault(k, r[0])
    st['metaror'] = m; return m


def to_paper(r, same_title):
    year = (re.search(r'\d{4}', r['preprint_date'] or r['metaror_date']) or [''])[0]; sid = f"MetaROR:{r['wp_id']}"
    p = {'title': r['title'], 'abstract': r['abstract'], 'year': year, 'doi': r['preprint_doi'] or r['metaror_doi'], 'venue': 'MetaROR (evaluated work)', 'authors': clean(r['authors']), 'source_id': sid, 'urls': r['url']}
    ex = [r['metaror_doi'], r['url'], r['metaror_date'], r['preprint_date'], r['preprint_url'], r['peer_reviews'], 'yes' if r['has_author_response'] else 'no', 'yes' if same_title else 'no']
    return p, ex


def screen_answers(papers, wd, L=None):
    """screen_core.screen (JP, 2026-12-04 evening): Sonnet 5.5 (batch mode, jobs.json saved at submit time in wd) decides; Perplexity only when the run is too costly for Sonnet. Returns the result dicts in the order of papers."""
    return SCR.screen(papers, wd, L=L)


def screened_rows(papers, res, now):
    """Rows in the shape of daily_candidates.HEAD_OLD (20 columns, the embedding vote blank): the Decision comes from the decider of screen_core.screen (res). Returns (rows, counts)."""
    rows = []; cnt = {'include': 0, 'maybe': 0, 'exclude': 0, 'ERROR': 0}
    for p, z in zip(papers, res):
        d = z['decision']; cnt[d] += 1; doi = CR.norm_doi(p.get('doi') or ''); au = p.get('authors') or ''
        rows.append([now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), '', d, '', p['title'].strip(), str(p.get('year') or ''), ''] + [''] * len(DC.MODELS) + ['', doi, p.get('venue') or '', p.get('urls') or '', au, p.get('abstract') or '', p['source_id'], '', ''])
    return rows, cnt


def full_row(r, z, ex):
    """One rows-file row: the 20 base columns with the four Haiku columns after Margin, the nine Sonnet columns, the extra source columns, and the Perplexity relevance as the LAST element (the tab puts it after Merged from tab)."""
    return r[:8] + SCR.haiku_columns(z)[:len(HK)] + r[8:] + SCR.sonnet_columns(z['sonnet']) + ex + [SCR.ppx_cell(z)] + SCR.haiku_columns(z)[len(HK):] + [''] * len(SCR.FK_55) + SCR.first_columns(z) + SCR.second_columns(z)   # Haiku columns filled since 2026-12-19 (Haiku decides since 2026-12-17); Haiku reason and the second opinion after the Perplexity value


def run(dry=False):
    st = DC.load_state(); m = mstate(st); now = datetime.now(); day = now.strftime('%Y-%m-%d')
    if PEND.exists(): pend = json.loads(PEND.read_text(encoding='utf-8')); print('resuming the unfinished run', pend['stamp'], flush=True)
    else:
        arts = MS.list_articles(); new = [a for a in arts if str(a['id']) not in m['ids']]; listed = len(arts)
        print(json.dumps({'listed': listed, 'already_in_tab': listed - len(new), 'new': [{'wp_id': a['id'], 'title': a['title']['rendered']} for a in new]}, ensure_ascii=False), flush=True)
        if dry: return
        if not new:
            with DC.locked():
                st = DC.load_state(); m = mstate(st)
                if not any(r[0] == day for r in m['log']): m['log'].append(search_row(day, listed, 0, 0, {}, ''))   # the Search log shows the check
                DC.save_state(st)
            return
        recs = MS.read_articles(new); stamp = now.strftime('%Y%m%d_%H%M%S'); PEND.parent.mkdir(parents=True, exist_ok=True)
        pend = {'stamp': stamp, 'listed': listed, 'recs': recs}; PEND.write_text(json.dumps(pend, ensure_ascii=False), encoding='utf-8')
    recs = pend['recs']; stamp = pend['stamp']; titles = list(m['titles'].values()); papers = []; exs = []; seen_elsewhere = 0; S = st['seen']
    for r in recs:
        t = ntitle(r['title']); p, ex = to_paper(r, t in titles or [ntitle(x['title']) for x in recs].count(t) > 1); papers.append(p); exs.append(ex)
        if any(k in S for k in DC.keys_of(p) + DC.keys_of({'doi': r['metaror_doi'], 'title': ''})): seen_elsewhere += 1
    wd = W / f'work_{stamp}'; wd.mkdir(parents=True, exist_ok=True); res = screen_answers(papers, wd)
    rows, cnt = screened_rows(papers, res, now); sa = [z for z in res if z['sonnet'] or z.get('haiku') or z.get('first')]   # Sonnet 5.6 decides since 2026-12-21 (Haiku 5.5 from 2026-12-17)
    for x in rows: x[2] = SRC.format(day); x[14] = next(p['urls'] for p in papers if p['source_id'] == x[17])
    full = [full_row(x, z, ex) for x, z, ex in zip(rows, res, exs)]; assert all(len(f) == len(ROWHEAD) for f in full)
    out = W / f'metaror_rows_{stamp}.json'; summ = {'source': 'metaror', 'listed': pend['listed'], 'new': len(full), **cnt, 'seen_elsewhere': seen_elsewhere, 'sonnet_answers': len(sa), 'decision_answers': len(res) - cnt['ERROR'], 'decider': res[0]['decider'] if res else ''}
    out.write_text(json.dumps({'stamp': stamp, 'summary': summ, 'head': ROWHEAD, 'rows': full}, ensure_ascii=False), encoding='utf-8')
    with DC.locked():
        st = DC.load_state(); m = mstate(st)
        for r, p in zip(recs, papers):
            m['ids'][str(r['wp_id'])] = day; m['titles'][str(r['wp_id'])] = ntitle(r['title'])
            for k in DC.keys_of(p) + DC.keys_of({'doi': r['metaror_doi'], 'title': ''}): st['seen'].setdefault(k, day)
        m['waiting'].append(out.name); m['log'] = [r for r in m['log'] if r[0] != day] + [search_row(day, pend['listed'], len(full), pend['listed'] - len(full), cnt, f'{seen_elsewhere} of the new works already on the seen list by DOI or title (kept); Decision answers {len(res) - cnt["ERROR"]} of {len(full)}; Sonnet answers {len(sa)} of {len(full)}')]
        DC.save_state(st)
    PEND.unlink(); (DC.DIR / 'log.txt').open('a', encoding='utf-8').write(f"{now.isoformat(timespec='seconds')} metaror: {pend['listed']} listed, {len(full)} new (include {cnt['include']}, maybe {cnt['maybe']}, exclude {cnt['exclude']}, ERROR {cnt['ERROR']}); {out.name}\n")
    print(json.dumps({'rows_file': str(out), 'new': len(full), **cnt}))


def search_row(day, listed, new, in_tab, cnt, note):
    return [day, 'MetaROR', 'Evaluated works listing of metaror.org (public WordPress interface; robots.txt allows it)', 'all evaluated works (no date limit)', '', listed, '', in_tab if new else listed, new, cnt.get('include', 0), cnt.get('maybe', 0), cnt.get('exclude', 0), note]


def rows_out():
    st = DC.load_state(); m = mstate(st); vals = []; ids = []
    for fn in m['waiting']:
        d = json.loads((W / fn).read_text(encoding='utf-8')); assert d['head'] in (ROWHEAD, HEAD + [PPX]); n0 = len(HEAD); vals += [r[:n0] + ['', f"weekly update {d['stamp'][:4]}-{d['stamp'][4:6]}-{d['stamp'][6:8]}", r[n0]] + (r[n0 + 1:] or [''] * len(XTRA)) for r in d['rows']]; ids += [r[HEAD.index('Source id')] for r in d['rows']]   # rows files before 2026-12-19 end at the Perplexity value: the Haiku reason and second-opinion columns stay blank
    print(json.dumps({'tab': TAB, 'append_range': f"'{TAB}'!A1", 'decision_col': 'D', 'jp_col': 'W', 'source_id_col': 'V', 'count': len(vals), 'source_ids': ids, 'values': vals}, ensure_ascii=False))


def confirm():
    with DC.locked():
        st = DC.load_state(); m = mstate(st); n = len(m['waiting']); m['waiting'] = []; DC.save_state(st)
    print(f'{n} MetaROR rows file(s) confirmed')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('run', 'rows', 'confirm', 'waiting'): print(__doc__)
    elif a[0] == 'run':
        if '--dry' not in a: W.mkdir(parents=True, exist_ok=True)
        run('--dry' in a)
    elif a[0] == 'rows': rows_out()
    elif a[0] == 'confirm': confirm()
    else: st = DC.load_state(); print(json.dumps([str(W / f) for f in (st.get('metaror') or {}).get('waiting', [])]))
