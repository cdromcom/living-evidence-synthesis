#!/usr/bin/env python3
"""Citation chasing every other week (JP, 2026-12-10; every other Friday since JP 2026-12-17, counted from 2026-12-11; protocol v5 section 5b, "Citation chasing (every other week)").

  python3 citation_chase.py run [--dry] [--max-forward N]   chase the JP include records, queue the new records for screening
  python3 citation_chase.py bench [--n 15]                  compare OpenAlex with Semantic Scholar on a sample of seeds (no queuing)
  python3 citation_chase.py status                          rounds so far

Seeds: every record JP marked include ("yes" in a "JP: relevant?" column of any tab of the screening workbook; the same rule as zotero_push.py),
so records found by citation chasing and then included by JP become seeds in the next round.
Backward: the works each seed cites (OpenAlex referenced_works), once per seed. Forward: the works that cite each seed (OpenAlex filter cites:),
for every seed every round (every other week), so new citing papers are caught. Both directions keep works published 2023 or later (the protocol's time criterion);
at most --max-forward citing works per seed per round (default 2000; a seed that hits the cap is named in the log).
New records go through daily_candidates.ingest (deduplication against every record already seen from any source, then the Haiku 5.5 screen (screen_core.py DECIDER, JP 2026-12-17)
by "daily_candidates.py screen-pending") and land in the tab "Candidates by source: Citation chasing". One Search log row per round.
Provenance (which seed and which direction led to each record) is appended to <state folder>/citation_chase_provenance.jsonl.
Stopping rule: a round that has no new seed only re-checks forward citations; the chase stops growing when JP includes no new record
from a round. Keys come from ~/.config/lives-ai-raters/.env (OPENALEX_API_KEY optional, SEMANTIC_SCHOLAR_API_KEY for bench) and are never printed.
"""
import contextlib, io, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC, sheets_push as SP, zotero_push as ZP

STATE = DC.DIR / 'citation_chase.json'; PROV = DC.DIR / 'citation_chase_provenance.jsonl'
LABEL = 'Citation chasing (OpenAlex and Semantic Scholar)'   # both indexes are named in the Search log and the PRISMA diagram (JP, 2026-12-15; TARCiS item 10)
SOURCE = 'citations'
SEL = 'id,doi,title,publication_year,abstract_inverted_index,authorships,primary_location,language'
EN = set('the of and for with to an on by from is are using how can what at or as its it between via not through based towards toward into in'.split())
OTHER = set('entre de la el los las del y en un una para por con que es le les des du et dans une sur pour au aux da dos das em na nos uma der das und von im zur mit ein eine di il della dello delle per nella cosa noi puoi yang untuk dalam pada dan berbahasa manusia penulis sa ng ang ve bir het een och att'.split())


def non_english(title, lang=None):
    """True for a title that is not in English (JP, 2026-12-15: these are filtered out). lang is OpenAlex's language code; it is never enough alone, because OpenAlex also gives other languages to papers with an English title."""
    L = [c for c in title if c.isalpha()]; w = re.findall(r'[^\W\d_]+', title.lower()); en = sum(x in EN for x in w); ot = sum(x in OTHER for x in w); foreign = lang not in (None, '', 'en')
    if sum(ord(c) > 0x24f for c in L) > 0.1 * len(L): return True   # Arabic, Cyrillic, Greek, Vietnamese and other scripts
    if en == 0 and sum(any(ord(c) > 0x7f for c in x) for x in w) >= 2: return True   # two or more words with accented letters and no English function word
    return (foreign and en == 0) or (ot > en and (en == 0 or foreign or ot >= en + 2))


def http(url, headers=None, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'LIVES-review-search/1.0 (research use)', **(headers or {})}), timeout=120) as r: return json.loads(r.read())
        except Exception as e:
            if k == tries - 1: raise
            time.sleep(5 * (k + 1))


def oa(params):
    key = os.environ.get('OPENALEX_API_KEY')
    if key: params = {**params, 'api_key': key}
    return http('https://api.openalex.org/works?' + urllib.parse.urlencode(params))


def ab(ii):
    if not ii: return ''
    pos = {p: k for k, v in ii.items() for p in v}; return ' '.join(pos[i] for i in sorted(pos))


def rec(w):
    pl = (w.get('primary_location') or {}).get('source') or {}; doi = (w.get('doi') or '').replace('https://doi.org/', '')
    return {'title': (w.get('title') or '').strip(), 'abstract': ab(w.get('abstract_inverted_index')), 'doi': doi,
            'authors': ', '.join(((a.get('author') or {}).get('display_name') or '') for a in (w.get('authorships') or [])[:12]),
            'year': str(w.get('publication_year') or ''), 'venue': pl.get('display_name') or '', 'urls': f'https://doi.org/{doi}' if doi else w.get('id', ''),
            'elicitId': w.get('id', '').rsplit('/', 1)[-1], 'language': w.get('language')}


def backward(ids):
    out = []
    for k in range(0, len(ids), 50):
        out += oa({'filter': 'openalex_id:' + '|'.join(ids[k:k + 50]) + ',publication_year:>2022', 'per-page': 50, 'select': SEL})['results']
    return out


def forward(wid, cap):
    out, cur = [], '*'
    while cur and len(out) < cap:
        d = oa({'filter': f'cites:{wid},publication_year:>2022', 'per-page': 200, 'cursor': cur, 'select': SEL})
        out += d['results']; cur = d['meta'].get('next_cursor') if d['results'] else None
    return out[:cap], len(out) >= cap


def s2_list(doi, path, key):
    """Semantic Scholar references (backward) or citations (forward) of a DOI, published 2023 or later, as records (added after the 2026-12-10 benchmark: Semantic Scholar found 37 backward and 6 forward works OpenAlex missed, of 15 seeds)."""
    k = 'citedPaper' if path == 'references' else 'citingPaper'; out, off = [], 0
    while off is not None and off < 9000:
        try: r = http(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{urllib.parse.quote(doi)}/{path}?fields=title,abstract,externalIds,year,venue,authors&limit=1000&offset={off}', {'x-api-key': key} if key else None, tries=2)
        except Exception: break   # a DOI Semantic Scholar does not know returns 404: give up on it after one retry
        out += [x[k] for x in r.get('data') or [] if x.get(k)]; off = r.get('next'); time.sleep(1.1)
    recs = []
    for p in out:
        if (p.get('year') or 0) < 2023 or not p.get('title'): continue
        doi2 = (p.get('externalIds') or {}).get('DOI') or ''
        recs.append({'title': p['title'].strip(), 'abstract': p.get('abstract') or '', 'doi': doi2, 'authors': ', '.join(a.get('name') or '' for a in (p.get('authors') or [])[:12]),
                     'year': str(p.get('year') or ''), 'venue': p.get('venue') or '', 'urls': f'https://doi.org/{doi2}' if doi2 else f'https://www.semanticscholar.org/paper/{p.get("paperId", "")}', 'elicitId': 'S2:' + (p.get('paperId') or '')})
    return recs


def fill_abstracts(recs, key):
    """Missing abstracts, looked up by DOI: Semantic Scholar batch (500 DOIs a request), then Europe PMC one DOI at a time (JP, 2026-12-10). Returns how many were filled."""
    need = [r for r in recs if not r['abstract'] and r['doi']]; got = 0
    for k in range(0, len(need), 500):
        part = need[k:k + 500]
        try:
            req = urllib.request.Request('https://api.semanticscholar.org/graph/v1/paper/batch?fields=abstract', data=json.dumps({'ids': ['DOI:' + r['doi'] for r in part]}).encode(),
                                         headers={'Content-Type': 'application/json', 'User-Agent': 'LIVES-review-search/1.0 (research use)', **({'x-api-key': key} if key else {})})
            with urllib.request.urlopen(req, timeout=120) as f: res = json.loads(f.read())
        except Exception: res = [None] * len(part)
        for r, x in zip(part, res):
            if x and x.get('abstract'): r['abstract'] = x['abstract']; got += 1
        time.sleep(1.1)
    for r in [r for r in need if not r['abstract']]:
        try: d = http('https://www.ebi.ac.uk/europepmc/webservices/rest/search?' + urllib.parse.urlencode({'query': f'DOI:"{r["doi"]}"', 'resultType': 'core', 'format': 'json', 'pageSize': 1}), tries=2)
        except Exception: continue
        a = ((d.get('resultList') or {}).get('result') or [{}])[0].get('abstractText') or ''
        if a: r['abstract'] = re.sub(r'<[^>]+>', ' ', a).strip(); got += 1
        time.sleep(0.2)
    return got


def seed_key(r): return r['doi'] or 'title:' + ZP.norm(r['title'])


def load(): return json.loads(STATE.read_text()) if STATE.exists() else {'seeds': {}, 'rounds': []}


def run(dry, cap):
    SP.load_env(); ZP.SP.load_env(); st = load(); today = date.today().isoformat()
    seeds = ZP.jp_includes(SP.Sheet(SP.session())); new_seeds = [r for r in seeds if seed_key(r) not in st['seeds']]
    for r in new_seeds:   # resolve each new seed to its OpenAlex work once
        w = ZP.openalex(r); time.sleep(0.1)
        st['seeds'][seed_key(r)] = {'title': r['title'], 'doi': r['doi'], 'openalex': (w or {}).get('id', '').rsplit('/', 1)[-1], 'refs': (w or {}).get('referenced_works') or [], 'added': today, 'backward_done': False}
    seed_ids = {v['openalex'] for v in st['seeds'].values() if v['openalex']}; cand, prov, capped = {}, [], []
    def add(w, direction, s):
        i = w['id'].rsplit('/', 1)[-1]
        if i in seed_ids: return
        cand.setdefault(i, rec(w)); prov.append({'date': today, 'record': i, 'doi': cand[i]['doi'], 'title': cand[i]['title'][:200], 'direction': direction, 'seed': s['doi'] or s['title'][:200], 'seed_openalex': s['openalex']})
    s2key = os.environ.get('SEMANTIC_SCHOLAR_API_KEY', ''); seen_d = {}; seen_t = {}
    def add_s2(r, direction, s):   # Semantic Scholar record, kept only when OpenAlex did not already give it (same DOI or same normalized title)
        d, t = norm_doi(r['doi']), ZP.norm(r['title'])
        if not seen_d: [(seen_d.__setitem__(norm_doi(c['doi']), i), seen_t.__setitem__(ZP.norm(c['title']), i)) for i, c in cand.items()]
        i = seen_d.get(d) if d else None
        i = i or seen_t.get(t)
        if i is None:
            if d in seed_dois or t in seed_titles: return
            i = r['elicitId']; cand[i] = r; seen_t[t] = i
            if d: seen_d[d] = i
        prov.append({'date': today, 'record': i, 'doi': r['doi'], 'title': r['title'][:200], 'direction': direction + ' (Semantic Scholar)', 'seed': s['doi'] or s['title'][:200], 'seed_openalex': s['openalex']})
    seed_dois = {norm_doi(v['doi']) for v in st['seeds'].values()} - {''}; seed_titles = {ZP.norm(v['title']) for v in st['seeds'].values()}
    nb = 0
    for s in st['seeds'].values():
        if not s['openalex']: continue
        if not s['backward_done']:
            for w in backward([u.rsplit('/', 1)[-1] for u in s['refs']]): add(w, 'backward', s)
            nb += 1
        ws, hit = forward(s['openalex'], cap)
        for w in ws: add(w, 'forward', s)
        if hit: capped.append(s['title'][:60])
    for s in st['seeds'].values():   # second index, after all OpenAlex records are in
        if not s['doi']: continue
        if not s.get('s2_backward_done'):
            for r in s2_list(s['doi'], 'references', s2key): add_s2(r, 'backward', s)
        for r in s2_list(s['doi'], 'citations', s2key): add_s2(r, 'forward', s)
    unresolved = sum(1 for v in st['seeds'].values() if not v['openalex'])
    recs = [r for r in cand.values() if not non_english(r['title'], r.get('language'))]; foreign = len(cand) - len(recs); kept = {r['elicitId'] for r in recs}; [p.update(left_out='title is not in English') for p in prov if p['record'] not in kept]; seen = DC.load_state()['seen']
    unseen = [r for r in recs if not any(k in seen for k in DC.keys_of(r))]   # the same DOI-or-title check ingest makes against every record seen from any source
    noabs0 = sum(1 for r in unseen if not r['abstract']); filled = fill_abstracts(unseen, s2key); noabs = sum(1 for r in unseen if not r['abstract'])
    print(f'not seen in any source before: {len(unseen)} (the records that need screening); without abstract {noabs0}, filled {filled} (Semantic Scholar, Europe PMC), still without {noabs}', flush=True)
    print(f'seeds {len(st["seeds"])} ({len(new_seeds)} new, {unresolved} not found in OpenAlex); backward chased for {nb}; candidate works {len(recs)} (2023 or later, seeds left out); still without abstract {noabs}' + (f'; forward cap {cap} hit for {len(capped)} seeds, for example "{capped[0]}"' if capped else ''), flush=True)
    if dry: STATE.write_text(json.dumps(st, indent=1)); return   # keeps only the seed lookups (nothing queued, no round counted)
    agg = {'already_seen': 0, 'new': 0}; rnd = len(st['rounds']) + 1
    for k in range(0, len(recs), 3000):
        tmp = DC.DIR / f'citations_{k}.json'; tmp.write_text(json.dumps({'papers': recs[k:k + 3000]}), encoding='utf-8'); buf = io.StringIO()
        with contextlib.redirect_stdout(buf): DC.ingest(str(tmp), f'citation chasing round {rnd}', SOURCE, defer=True)
        o = json.loads([l for l in buf.getvalue().splitlines() if l.startswith('{')][-1]); agg['already_seen'] += o.get('already_seen', 0); agg['new'] += o.get('new', 0); tmp.unlink()
    with open(PROV, 'a', encoding='utf-8') as f: f.writelines(json.dumps(p, ensure_ascii=False) + '\n' for p in prov)
    for s in st['seeds'].values():
        if s['openalex']: s['backward_done'] = True
        if s['doi']: s['s2_backward_done'] = True
    note = f'round {rnd}: {len(new_seeds)} new seeds; abstracts filled {filled}, still missing {noabs} (screened on title); {foreign} works left out because the title is not in English' + ('' if new_seeds else ' (no new seed: forward re-check only)') + (f'; {unresolved} seeds not in OpenAlex' if unresolved else '') + (f'; forward cap {cap} hit for {len(capped)} seeds' if capped else '')
    st['rounds'].append({'date': today, 'round': rnd, 'seeds': len(st['seeds']), 'new_seeds': len(new_seeds), 'candidates': len(recs), **agg}); STATE.write_text(json.dumps(st, indent=1))
    row = [today, LABEL, f'Backward and forward from {len(st["seeds"])} JP include records', 'works published 2023 or later', len(recs), len(recs), noabs, agg['already_seen'], agg['new'], 0, 0, 0, note]
    with DC.locked():   # one Search log row per round, written with the Boolean rows by daily_candidates.py package
        s2 = DC.load_state(); B = s2.setdefault('boolean', {'last_run': {}, 'log': []}); B.setdefault('log', []).append(row); DC.save_state(s2)
    print(f'{LABEL}: candidates {len(recs)}, duplicates {agg["already_seen"]}, new {agg["new"]} queued for screening; {note}')


def norm_doi(d): return (d or '').lower().replace('https://doi.org/', '').strip()


def bench(n):
    """Recall check against an independent citation index. citationchaser (Haddaway et al., 2022) needs a Lens.org key we do not have, so the
    comparison is with Semantic Scholar's graph API. Both sides are restricted to works published 2023 or later and matched by DOI or normalized title."""
    SP.load_env(); key = os.environ.get('SEMANTIC_SCHOLAR_API_KEY', ''); st = load()
    seeds = [s for s in st['seeds'].values() if s['openalex'] and s['doi']][:n]
    if not seeds: raise SystemExit('no resolved seeds with a DOI yet: run "citation_chase.py run --dry" first')
    tot = {d: [0, 0, 0] for d in ('backward', 'forward')}   # both, OpenAlex only, Semantic Scholar only
    ids = lambda ws: ({norm_doi(w.get('doi')) for w in ws} - {''}, {ZP.norm(w.get('title')) for w in ws} - {''})
    for s in seeds:
        oa_b = backward([u.rsplit('/', 1)[-1] for u in s['refs']]); oa_f, _ = forward(s['openalex'], 5000)
        for d, oaw in (('backward', oa_b), ('forward', oa_f)):
            path = 'references' if d == 'backward' else 'citations'; k = 'citedPaper' if d == 'backward' else 'citingPaper'; s2, off = [], 0
            while off is not None and off < 9000:
                try: r = http(f'https://api.semanticscholar.org/graph/v1/paper/DOI:{urllib.parse.quote(s["doi"])}/{path}?fields=externalIds,title,year&limit=1000&offset={off}', {'x-api-key': key} if key else None)
                except Exception: break
                s2 += [x[k] for x in r.get('data') or [] if x.get(k)]; off = r.get('next'); time.sleep(1.1)
            s2 = [{'doi': (p.get('externalIds') or {}).get('DOI'), 'title': p.get('title')} for p in s2 if (p.get('year') or 0) >= 2023]
            (od, ot), (sd, sT) = ids(oaw), ids(s2)
            both = sum(1 for w in s2 if norm_doi(w['doi']) in od or ZP.norm(w['title']) in ot)
            tot[d][0] += both; tot[d][1] += len(oaw) - both; tot[d][2] += len(s2) - both
        print(f'{s["title"][:60]}: done', flush=True)
    for d, (b, o, s_) in tot.items():
        u = b + o + s_
        print(f'{d}: in both {b}, OpenAlex only {o}, Semantic Scholar only {s_}; OpenAlex finds {(b + o) / u:.0%} of the union, Semantic Scholar {(b + s_) / u:.0%}' if u else f'{d}: nothing found')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('run', 'bench', 'status'): print(__doc__); sys.exit(1)
    if a[0] == 'run': run('--dry' in a, int(a[a.index('--max-forward') + 1]) if '--max-forward' in a else 2000)
    elif a[0] == 'bench': bench(int(a[a.index('--n') + 1]) if '--n' in a else 15)
    else: print(json.dumps(load().get('rounds', []), indent=1))
