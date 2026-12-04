#!/usr/bin/env python3
"""Weekly MetaROR step of the candidate update (JP, 2026-12-03): finds evaluated works on metaror.org that are not yet in the MetaROR tab, screens them like the other sources, and prepares their rows for the tab.

  python3 metaror_weekly.py run [--dry]   lists the works through the public WordPress interface (robots.txt allows it), reads the page of each NEW work only (1 second apart), rates it with Claude Sonnet 5.5 alone (final prompt, batch mode, job id saved at submit time in <state folder>/metaror/work_<stamp>/jobs.json; Decision = include when relevance is 2 or 3, exclude otherwise, maybe when Sonnet gave no answer), and writes metaror_rows_<stamp>.json. --dry only counts.
  python3 metaror_weekly.py rows          prints JSON for the Sheets append: the tab title, the values (columns A to AQ: A to AO as in the header, then the empty Decision before duplicate and Merged from tab; JP columns W and X blank), the source ids and the log rows
  python3 metaror_weekly.py confirm       the rows are in the tab; they count as sent
  python3 metaror_weekly.py waiting       list of rows files not yet in the tab ([] when none)

New = a MetaROR wp_id (source id 'MetaROR:<wp_id>') that is not in state['metaror']['ids']. A new version of a work with the same title is a new record; column AO says 'yes' for it. The DOI and title keys of every new record are added to the
seen list of daily_candidates.py, so Elicit, Undermind and the database searches drop the same paper later; a new record whose DOI or title is already on that list is kept and counted in the Search log note.
Retired per JP 2026-12-04: the three-embedding vote and Haiku are no longer steps here; their columns stay in the tab header and are written blank, so the tab keeps its shape.
Same shape as the other candidate tabs: columns A to AG as in route_tab.py (Haiku columns E to H after Margin, Sonnet columns Y to AG), then the 8 MetaROR columns AH to AO. JP's validation columns W and X are written blank and only for new rows (the Sheets step appends; it never edits existing rows).
Idempotent: a second run on the same day finds no new work. A run that stopped in the middle (pending.json) is resumed with the same batch jobs. State: LIVES_CANDIDATE_DIR (default ~/.cache/lives-bench/screening/daily)."""
import json, os, re, sys, time
from datetime import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC
import metaror_scrape as MS
CR = DC.CR
TAB = 'Candidates by source: MetaROR'   # the tab of 2026-12-03 was renamed when the tabs were merged by source (2026-12-04); SRC = 'MetaROR: evaluated works listing, scraped {}'
HK = ['Haiku 5.5 relevance (0-3)', 'Haiku: names an AI system?', 'Haiku: AI evaluates research outputs?', 'Haiku: human or benchmark comparison?']
SK = ['Sonnet 5.5 relevance (0-3)', 'Sonnet: names an AI system?', 'Sonnet: AI evaluates research outputs?', 'Sonnet: human or benchmark comparison?', 'Sonnet: study type', 'Sonnet: research output evaluated', 'Sonnet: quantitative agreement reported?', 'Sonnet relevance compared with Haiku', 'Sonnet: reason']
XH = ['MetaROR DOI', 'MetaROR page', 'MetaROR published', 'Preprint first published', 'Preprint link', 'Peer reviews on MetaROR', 'Author response on MetaROR?', 'Another version with the same title on MetaROR?']
HEAD = DC.HEAD[:8] + HK + DC.HEAD[8:] + SK + XH
TAIL = ['Decision before duplicate', 'Merged from tab']   # the two far-right columns of every merged tab; the tab header is HEAD + TAIL (config/candidates-by-source-heads.json)
assert DC.HEADS[TAB] == HEAD + TAIL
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


def llm_answers(papers, wd):
    """Claude Sonnet 5.5 alone (final prompt), batch mode (JP, 2026-12-04; Haiku retired). The job id is written to jobs.json the moment the batch is submitted, so a stopped run waits for the same job. Returns the Sonnet answers by source id."""
    os.environ['LIVES_LLM_OUT'] = str(wd)
    import llm_batch as L, llm_sonnet_arxiv as S
    SYS = json.load(open(Path.home() / '.cache/lives-bench/screening/llm_elicit_labels/sonnet_no_proposals_ethics_course.json'))['system_prompt']
    S_ = {p['source_id']: (p['title'].strip(), (p.get('abstract') or '').strip()) for p in papers}; jf = wd / 'jobs.json'; jobs = json.loads(jf.read_text()) if jf.exists() else {}
    if 'sonnet' not in jobs: jobs['sonnet'] = L.submit_batch([L.Req(i, S.MODEL, f'Title: {t}\nAbstract: {a}', system=SYS, effort=S.EFFORT, max_tokens=700) for i, (t, a) in S_.items()]); jf.write_text(json.dumps(jobs), encoding='utf-8'); print('sonnet batch', jobs['sonnet']['id'], len(S_), time.strftime('%H:%M:%S'), flush=True)
    job = jobs['sonnet']
    while L.poll_batch(job) == 'running': time.sleep(30)
    res = L.fetch_batch(job); out = {i: S.parse(r.text) for i, r in res.items() if r.ok and S.parse(r.text)}; print('sonnet answers', len(out), 'of', len(S_), flush=True)
    return out


def sonnet_rows(papers, sa, now):
    """Rows in the shape of daily_candidates.HEAD without the embedding vote (retired 2026-12-04): Decision from Sonnet's relevance, vote and similarity columns blank. Returns (rows, counts)."""
    rows = []; cnt = {'include': 0, 'maybe': 0, 'exclude': 0}
    for p in papers:
        z = sa.get(p['source_id']); d = 'maybe' if not z else ('include' if z['relevance'] >= 2 else 'exclude'); cnt[d] += 1; doi = CR.norm_doi(p.get('doi') or ''); au = p.get('authors') or ''
        rows.append([now.strftime('%Y-%m-%d'), now.strftime('%H:%M'), '', d, '', p['title'].strip(), str(p.get('year') or ''), ''] + [''] * len(DC.MODELS) + ['', doi, p.get('venue') or '', p.get('urls') or '', au, p.get('abstract') or '', p['source_id'], '', ''])
    return rows, cnt


def full_row(r, a, z, ex):
    a = a or {'relevance': '', 'ai': '', 'research_objects': '', 'benchmark': ''}
    if z and a['relevance'] != '': dl = z['relevance'] - a['relevance']; sx = [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['study_type'], z['output_evaluated'], z['quantitative_agreement'], 'same' if dl == 0 else (f'Sonnet higher ({dl:+d})' if dl > 0 else f'Sonnet lower ({dl:+d})'), z['reason']]
    elif z: sx = [z['relevance'], z['ai'], z['research_objects'], z['benchmark'], z['study_type'], z['output_evaluated'], z['quantitative_agreement'], '', z['reason']]
    else: sx = [''] * len(SK)
    return r[:8] + [a['relevance'], a['ai'], a['research_objects'], a['benchmark']] + r[8:] + sx + ex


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
    wd = W / f'work_{stamp}'; wd.mkdir(parents=True, exist_ok=True); sa = llm_answers(papers, wd); ha = {}   # Haiku retired: its columns stay blank
    rows, cnt = sonnet_rows(papers, sa, now)
    for x in rows: x[2] = SRC.format(day); x[14] = next(p['urls'] for p in papers if p['source_id'] == x[17])
    full = [full_row(x, ha.get(x[17]), sa.get(x[17]), ex) for x, ex in zip(rows, exs)]; assert all(len(f) == len(HEAD) for f in full)
    out = W / f'metaror_rows_{stamp}.json'; summ = {'source': 'metaror', 'listed': pend['listed'], 'new': len(full), **cnt, 'seen_elsewhere': seen_elsewhere, 'sonnet_answers': len(sa)}
    out.write_text(json.dumps({'stamp': stamp, 'summary': summ, 'head': HEAD, 'rows': full}, ensure_ascii=False), encoding='utf-8')
    with DC.locked():
        st = DC.load_state(); m = mstate(st)
        for r, p in zip(recs, papers):
            m['ids'][str(r['wp_id'])] = day; m['titles'][str(r['wp_id'])] = ntitle(r['title'])
            for k in DC.keys_of(p) + DC.keys_of({'doi': r['metaror_doi'], 'title': ''}): st['seen'].setdefault(k, day)
        m['waiting'].append(out.name); m['log'] = [r for r in m['log'] if r[0] != day] + [search_row(day, pend['listed'], len(full), pend['listed'] - len(full), cnt, f'{seen_elsewhere} of the new works already on the seen list by DOI or title (kept); Sonnet answers {len(sa)} of {len(full)}')]
        DC.save_state(st)
    PEND.unlink(); (DC.DIR / 'log.txt').open('a', encoding='utf-8').write(f"{now.isoformat(timespec='seconds')} metaror: {pend['listed']} listed, {len(full)} new (include {cnt['include']}, maybe {cnt['maybe']}, exclude {cnt['exclude']}); {out.name}\n")
    print(json.dumps({'rows_file': str(out), 'new': len(full), **cnt}))


def search_row(day, listed, new, in_tab, cnt, note):
    return [day, 'MetaROR', 'Evaluated works listing of metaror.org (public WordPress interface; robots.txt allows it)', 'all evaluated works (no date limit)', '', listed, '', in_tab if new else listed, new, cnt.get('include', 0), cnt.get('maybe', 0), cnt.get('exclude', 0), note]


def rows_out():
    st = DC.load_state(); m = mstate(st); vals = []; ids = []
    for fn in m['waiting']:
        d = json.loads((W / fn).read_text(encoding='utf-8')); assert d['head'] == HEAD; vals += [r + ['', f"weekly update {d['stamp'][:4]}-{d['stamp'][4:6]}-{d['stamp'][6:8]}"] for r in d['rows']]; ids += [r[HEAD.index('Source id')] for r in d['rows']]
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
