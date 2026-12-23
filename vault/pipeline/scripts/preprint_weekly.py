#!/usr/bin/env python3
"""Weekly step for the preprint servers (JP approved 2026-12-04: "I want all preprint-server fetches added to the weekly job"; "wire in the psyarxiv ingest weekly").

  python3 preprint_weekly.py run [--dry] [--only ROUTE[,ROUTE]] [--since YYYY-MM-DD] [--full]
        Routes: psyarxiv, osf (the other 21 OSF providers), crossref (8 DOI prefixes), biorxiv, medrxiv, hal, zenodo, openreview, ore (Open Research Europe, added 2026-12-19; first run from 2023-01-01). For each route: fetch only the records new since the last run minus 28 days (first run: since the end of the one-time backfill,
        2026-12-02, minus 14 days; the window is by the date the record appeared on the server, so late-published preprints are caught), drop records already in the backfill files in ~/.cache/lives-bench/screening/<route>/ (by id),
        match the rest with the SAME 11 Boolean version 4 queries as the backfill (route_match.match: title + abstract (+ OSF tags), whole words, endings s/es/ing/ed/er/ers, from 2023-01-01), and queue the hits with
        daily_candidates.ingest(defer=True) (source = the route name, tab "Candidates by source: preprint servers"; the venue column names the server, for example PsyArXiv). `daily_candidates.py screen-pending` then screens them with screen_core
        (Sonnet 5.5 decides, Perplexity only when a run is estimated above USD 10; shared PIRD-OT prompt config/screen_prompt_pirdot_2026-12-04.txt). One failing route never stops the others (it is logged and its last-run date is not advanced).
        python3 preprint_weekly.py backfill-zenodo [--dry] [--yes]
        One-time (JP 2026-12-05): screens the 8,017 matches of the one-time Zenodo download (~/.cache/lives-bench/screening/routes/hits_zenodo.json) through the existing path (ingest with defer, then screen-pending: Perplexity decides, Sonnet 5.5 consulted in batch
        mode). Prints the estimate (records, Sonnet and Perplexity cost) and does nothing more without --yes. A second run refuses (state key zenodo_backfill); a stopped screen is resumed with `daily_candidates.py screen-pending --max 10000`.
  python3 preprint_weekly.py zenodo-table
        Builds the rows of that backfill as a tab table (39 columns of config/candidates-by-source-heads.json, tab "Candidates by source: Zenodo"; sorted by Sonnet relevance, then Perplexity relevance; duplicates last) into daily/zenodo_tab.xlsx and .csv, and takes the backfill rows files off the waiting_for_tab list (the weekly package must not send them again).
  --dry: fetch, match and count only (no ingest, no state change, no log row). --since: start the window on this date (no overlap), for smoke tests.
  --full: the quarterly re-run (daily_candidates_run.sh passes it on the first Tuesday of January, April, July and October): every route over 2023-01-01 to today, routes side by side, with a 4-hour budget per route; before queuing each route prints how many unseen records it found (not in the backfill files, earlier weekly runs or the seen list). Only unseen records are queued, so only they are screened. The date of the last full re-run goes to the state key last_full.
  Window dates (JP 2026-12-05): the UNION of two dates per route (OSF date_published or date_created; Crossref posted or created; bioRxiv/medRxiv posting date; HAL submittedDate or producedDate; Zenodo created or publication_date), overlap 28 days.
  Zenodo (JP 2026-12-05): only the subtypes article, preprint, dissertation (thesis) and conferencepaper are kept; versions of a record are grouped by concept id (zenodo_group): a new version of a concept already seen is not a new row.
State: ~/.cache/lives-bench/screening/preprint_weekly_state.json (last run per route). Log: one line per route in the daily log.txt ('<route> boolean v4: N in result, S seen, M new ...', written by ingest) plus a 'fetch' line with the fetched count, the matches and the backfill skips; a row per route goes to the search log (state boolean.log).
Politeness (same as the fetchers): OSF 0.25 s between pages, Crossref 0.5 s, bioRxiv/medRxiv 0.3 s, HAL 0.4 s, Zenodo 1.1 s (at most about 4 requests a second); retries come from the fetchers' own get()."""
import contextlib, io, json, os, re, sys, time
from datetime import date, datetime, timedelta
from pathlib import Path
import urllib.parse
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import daily_candidates as DC, osf_preprints_fetch as OF, preprint_fetchers as PF, route_match as RM, openalex_seed_test as OA
ROOT = PF.ROOT; STATE = Path(os.environ.get('LIVES_PREPRINT_STATE') or ROOT / 'preprint_weekly_state.json'); BACKFILL_END = '2026-12-02'; BUDGET = 1500; FULL_BUDGET = 4 * 3600; OVERLAP = 28   # seconds per route (weekly run, full re-run); days of overlap
ZENODO_KEEP = {'article', 'preprint', 'dissertation', 'thesis', 'conferencepaper', 'workingpaper', ''}   # Zenodo resource subtypes the review can use (JP 2026-12-05; working papers and records with no subtype added 2026-12-05); the API calls a thesis 'dissertation'
ROUTES = ['psyarxiv', 'osf', 'crossref', 'biorxiv', 'medrxiv', 'hal', 'zenodo', 'openreview', 'ore']
FIRST_SINCE = {'ore': '2023-01-01'}   # routes added without a one-time backfill: their first weekly run covers 2023-01-01 to today (Open Research Europe, JP 2026-12-19)
LABEL = {'psyarxiv': 'PsyArXiv', 'osf': 'OSF Preprints and other OSF servers', 'crossref': 'Crossref preprint prefixes', 'biorxiv': 'bioRxiv', 'medrxiv': 'medRxiv', 'hal': 'HAL', 'zenodo': 'Zenodo', 'openreview': 'OpenReview', 'ore': 'Open Research Europe', 'semanticscholar': 'Semantic Scholar', 'dblp': 'DBLP', 'ieee': 'IEEE Xplore', 'ssrn': 'SSRN'}
NEW = ['semanticscholar', 'dblp', 'ieee', 'ssrn']   # added 2026-12-05, each behind a flag in config/boolean_searches.json key weekly_new_sources (all false until JP approves the first run); never part of --full unless named
QID = {'dblp': 'boolean v4 (title only)'}   # DBLP returns no abstracts: the Source and search text says so
REQ = {}; DEAD = {}


def _tick(route, sleep):
    REQ[route] = REQ.get(route, 0) + 1; time.sleep(sleep)
    if time.time() > DEAD.get(route, 1e18): raise RuntimeError('time budget used up; the route continues next week')


# ------------------------------------------------------------------ fetchers: each returns the records of one route since a date, in the shape of the backfill files
def f_osf(route, since, end):
    provs = [x['id'] for x in OF.get(OF.BASE + 'preprint_providers/?page%5Bsize%5D=50')['data']]; _tick(route, 0.25)
    provs = ['psyarxiv'] if route == 'psyarxiv' else [p for p in provs if p != 'psyarxiv']; out = []
    got = set()   # union of the two dates: a record counts when date_published OR date_created is in the window (the backfill used date_created, the first weekly version date_published)
    for p, fld in [(p, f) for p in provs for f in ('date_published', 'date_created')]:
        url = OF.BASE + f'preprints/?filter%5Bprovider%5D={p}&filter%5B{fld}%5D%5Bgte%5D={since}&page%5Bsize%5D=100'
        while url:
            d = OF.get(url); _tick(route, 0.25)
            for x in d['data']:
                if x['id'] in got: continue
                got.add(x['id']); a = x['attributes']; out.append({'id': x['id'], 'provider': p, 'title': ' '.join((a.get('title') or '').split()), 'abstract': ' '.join((a.get('description') or '').split()), 'doi': a.get('doi') or '', 'date_created': (a.get('date_created') or '')[:10], 'date_published': (a.get('date_published') or '')[:10], 'tags': a.get('tags') or [], 'url': x.get('links', {}).get('html', '')})
            url = d['links'].get('next') or ''
    return out


def f_crossref(route, since, end):
    out = []; got = set()   # union of posted date and created date (the day the DOI was registered): a record counts when either is in the window
    for pre, fld in [(pre, f) for pre in PF.PREFIX for f in ('from-posted-date', 'from-created-date')]:
        cur = '*'
        while True:
            d = PF.get('https://api.crossref.org/works?' + urllib.parse.urlencode({'filter': f'prefix:{pre},{fld}:{since}', 'rows': 1000, 'cursor': cur, 'select': 'DOI,title,abstract,author,posted,created,URL'}))['message']; _tick(route, 0.5)
            for i in d['items']:
                if i['DOI'].lower() in got: continue
                got.add(i['DOI'].lower()); dp = ((i.get('posted') or {}).get('date-parts') or [[None]])[0] if (i.get('posted') or {}).get('date-parts') else ((i.get('created') or {}).get('date-parts') or [[None]])[0]; dt = '-'.join(f'{x:02d}' if k else str(x) for k, x in enumerate(dp) if x) if dp and dp[0] else ''
                au = ', '.join(' '.join(filter(None, [a.get('given'), a.get('family')])) for a in i.get('author', [])[:30])
                out.append({'created': '-'.join(f'{x:02d}' for x in ((i.get('created') or {}).get('date-parts') or [[None]])[0] if x) if (i.get('created') or {}).get('date-parts') else '', 'id': 'doi:' + i['DOI'].lower(), 'provider': PF.PREFIX[pre], 'title': PF.strip((i.get('title') or [''])[0]), 'abstract': PF.strip(i.get('abstract')), 'doi': i['DOI'].lower(), 'date': dt, 'authors': au, 'url': i.get('URL', '')})
            cur = d.get('next-cursor') or ''
            if not cur or len(d['items']) < 1000: break
    return out


def f_biorxiv(route, since, end):
    out = []; c = 0
    while True:
        d = PF.get(f'https://api.biorxiv.org/details/{route}/{since}/{end}/{c}'); col = d.get('collection') or []; _tick(route, 0.3)
        if not col: break
        for x in col: out.append({'id': 'doi:' + x['doi'].lower(), 'provider': route, 'version': x.get('version'), 'title': ' '.join((x.get('title') or '').split()), 'abstract': ' '.join((x.get('abstract') or '').split()), 'doi': x['doi'].lower(), 'date': x.get('date', ''), 'authors': x.get('authors', ''), 'url': f"https://doi.org/{x['doi']}"})
        c += len(col)
        if c >= int(d['messages'][0].get('total', 0)): break
    return out


def f_hal(route, since, end):
    Q = json.loads((HERE / 'v4_queries.json').read_text(encoding='utf-8')); seen = set(); out = []
    for k, (s, _c) in Q.items():
        qs = PF.qstring(OA.blocks(s)); cur = '*'
        while True:   # union of submittedDate_tdate (the day the document was deposited) and producedDate_s (the date the backfill used)
            d = PF.get('https://api.archives-ouvertes.fr/search/?' + urllib.parse.urlencode({'q': qs, 'fq': [f'submittedDate_tdate:[{since}T00:00:00Z TO *] OR producedDate_s:[{since}T00:00:00Z TO *]', f'producedDate_s:[{PF.START}T00:00:00Z TO *]'], 'fl': 'halId_s,submittedDate_tdate,title_s,abstract_s,doiId_s,producedDate_s,authFullName_s,uri_s,docType_s', 'rows': 1000, 'sort': 'docid asc', 'cursorMark': cur, 'wt': 'json'}, doseq=True)); docs = d['response']['docs']; _tick(route, 0.4)
            for x in docs:
                if x['halId_s'] in seen: continue
                seen.add(x['halId_s']); out.append({'submitted': (x.get('submittedDate_tdate') or '')[:10], 'id': 'hal:' + x['halId_s'], 'provider': 'HAL', 'subtype': x.get('docType_s', ''), 'title': ' '.join((x.get('title_s') or [''])[0].split()), 'abstract': ' '.join((x.get('abstract_s') or [''])[0].split()), 'doi': (x.get('doiId_s') or '').lower(), 'date': x.get('producedDate_s', ''), 'authors': ', '.join((x.get('authFullName_s') or [])[:30]), 'url': x.get('uri_s', '')})
            nxt = d.get('nextCursorMark')
            if not docs or nxt == cur: break
            cur = nxt
    return out


def f_zenodo(route, since, end):
    Q = json.loads((HERE / 'v4_queries.json').read_text(encoding='utf-8')); seen = set(); out = []
    def run(qs, tries=6):
        page = 1
        while True:   # union of created (the day the record was uploaded) and publication_date (the date the backfill used)
            d = PF.get('https://zenodo.org/api/records?' + urllib.parse.urlencode({'q': f'{qs} AND (created:[{since} TO {end}] OR metadata.publication_date:[{since} TO {end}])', 'type': 'publication', 'size': 25, 'page': page, 'sort': 'mostrecent'}), tries=tries); hits = d['hits']['hits']; _tick(route, 1.1)
            for h in hits:
                if h['id'] in seen: continue
                seen.add(h['id']); m = h['metadata']
                if (m.get('resource_type') or {}).get('subtype', '') not in ZENODO_KEEP: continue   # peer reviews, reports, patents, datasets, posters, ... are dropped
                out.append({'id': f"zenodo:{h['id']}", 'concept': str(h.get('conceptrecid') or ''), 'created': (h.get('created') or '')[:10], 'provider': 'Zenodo', 'subtype': (m.get('resource_type') or {}).get('subtype', ''), 'title': PF.strip(m.get('title')), 'abstract': PF.strip(m.get('description')), 'doi': (h.get('doi') or '').lower(), 'date': m.get('publication_date', ''), 'authors': ', '.join(c['name'] for c in m.get('creators', [])[:30]), 'url': h['links'].get('self_html', '')})
            if len(hits) < 25 or page * 25 >= 10000: break
            page += 1
    for k, (s, _c) in Q.items():
        G = OA.blocks(s)
        try: run(PF.qstring(G), 2)
        except Exception:   # the server answered HTTP 500 for the long query 8 on 2026-12-02: the second block is run one term at a time, as in preprint_fetchers.zenodo
            for t in G[1]: run(PF.qstring([G[0], [t], *G[2:]]))
    return out


def new_enabled():
    """Routes of NEW whose flag is true in config/boolean_searches.json (weekly_new_sources). All are false by default."""
    return [r for r, v in json.loads((HERE.parent / 'config/boolean_searches.json').read_text(encoding='utf-8')).get('weekly_new_sources', {}).items() if v is True and r in NEW]


def f_ssrn(route, since, end):
    """SSRN through Crossref (prefix 10.2139). The created date is used: the posted date of SSRN records is year-only from 2026 and bunched before that, so it cannot give a weekly window. Abstracts are present for 2026 records."""
    out = []; cur = '*'
    while True:
        d = PF.get('https://api.crossref.org/works?' + urllib.parse.urlencode({'filter': f'prefix:10.2139,from-created-date:{since}', 'rows': 1000, 'cursor': cur, 'select': 'DOI,title,abstract,author,created,URL'}))['message']; _tick(route, 1.0)
        for i in d['items']:
            au = ', '.join(' '.join(filter(None, [a.get('given'), a.get('family')])) for a in i.get('author', [])[:30])
            out.append({'id': 'doi:' + i['DOI'].lower(), 'provider': 'SSRN', 'title': PF.strip((i.get('title') or [''])[0]), 'abstract': PF.strip(i.get('abstract')), 'doi': i['DOI'].lower(), 'date': ((i.get('created') or {}).get('date-time') or '')[:10], 'authors': au, 'url': i.get('URL', '')})
        cur = d.get('next-cursor') or ''
        if not cur or len(d['items']) < 1000: break
    return out


def _s2_query(s):
    q = lambda t: f'"{t}"' if ' ' in t or '-' in t else t
    return ' + '.join('(' + ' | '.join(q(t) for t in g) + ')' for g in OA.blocks(s))


def f_semanticscholar(route, since, end):
    """Semantic Scholar Graph API bulk search (key SEMANTIC_SCHOLAR_API_KEY in the .env, header x-api-key, 1 request per second; here 1.5 s). Query: groups joined by +, terms joined by |, phrases in quotes. The window is the publication date (the API has no date of entry)."""
    import fetch_pdfs as FP; FP.load_env(); key = os.environ.get('SEMANTIC_SCHOLAR_API_KEY')
    if not key: raise RuntimeError('SEMANTIC_SCHOLAR_API_KEY is missing from the .env file')
    Q = json.loads((HERE / 'v4_queries.json').read_text(encoding='utf-8')); out = {}
    for k, (s, _c) in Q.items():
        tok = None
        while True:
            p = {'query': _s2_query(s), 'publicationDateOrYear': f'{since}:{end}', 'fields': 'title,abstract,externalIds,venue,year,publicationDate'}
            if tok: p['token'] = tok
            d = PF.get('https://api.semanticscholar.org/graph/v1/paper/search/bulk?' + urllib.parse.urlencode(p), headers={'x-api-key': key}, tries=8); _tick(route, 1.5)   # HTTP 429 came in bursts on 2026-12-05 and cleared after 1 to 3 minutes: 8 tries wait up to 168 s
            for x in d['data']:
                ei = x.get('externalIds') or {}; doi = (ei.get('DOI') or '').lower() or (f"10.48550/arxiv.{ei['ArXiv'].lower()}" if ei.get('ArXiv') else '')
                out.setdefault(x['paperId'], {'id': 's2:' + x['paperId'], 'provider': 'Semantic Scholar', 'title': ' '.join((x.get('title') or '').split()), 'abstract': ' '.join((x.get('abstract') or '').split()), 'doi': doi, 'date': x.get('publicationDate') or (f"{x['year']}-01-01" if x.get('year') else ''), 'authors': '', 'url': f"https://www.semanticscholar.org/paper/{x['paperId']}"})
            tok = d.get('token')
            if not tok: break
    return list(out.values())


def f_ieee(route, since, end):
    """IEEE Xplore official API (UNTESTED: no key in the .env on 2026-12-05). Key name IEEE_XPLORE_API_KEY. The API filters by year only, so the records are filtered here by insert_date. Abstract is returned by the API."""
    import fetch_pdfs as FP; FP.load_env(); key = os.environ.get('IEEE_XPLORE_API_KEY')
    if not key: raise RuntimeError('IEEE_XPLORE_API_KEY is missing from the .env file')
    Q = json.loads((HERE / 'v4_queries.json').read_text(encoding='utf-8')); out = {}; q = lambda t: f'"{t}"' if ' ' in t or '-' in t else t
    for k, (s, _c) in Q.items():
        qs = ' AND '.join('(' + ' OR '.join(q(t) for t in g) + ')' for g in OA.blocks(s)); n = 1
        while True:
            d = PF.get('https://ieeexploreapi.ieee.org/api/v1/search/articles?' + urllib.parse.urlencode({'apikey': key, 'querytext': qs, 'start_year': since[:4], 'end_year': end[:4], 'max_records': 200, 'start_record': n, 'sort_field': 'insert_date', 'sort_order': 'desc'})); _tick(route, 0.5)
            arts = d.get('articles') or []
            for x in arts:
                ins = str(x.get('insert_date') or ''); dt = f'{ins[:4]}-{ins[4:6]}-{ins[6:8]}' if len(ins) >= 8 else ''
                if dt < since: continue
                out.setdefault(x['article_number'], {'id': 'ieee:' + str(x['article_number']), 'provider': 'IEEE Xplore', 'title': ' '.join((x.get('title') or '').split()), 'abstract': ' '.join((x.get('abstract') or '').split()), 'doi': (x.get('doi') or '').lower(), 'date': dt, 'authors': ', '.join(a.get('full_name', '') for a in (x.get('authors') or {}).get('authors', [])[:30]), 'url': x.get('html_url', '')})
            if len(arts) < 200 or (arts and str(arts[-1].get('insert_date') or '')[:8] < since.replace('-', '')): break
            n += 200
    return list(out.values())


def f_dblp(route, since, end):
    """DBLP publication search (UNTESTED: dblp.org, dblp.uni-trier.de and dblp.dagstuhl.de answered a bot challenge, HTTP 202 with the Anubis page, to this script on 2026-12-05; the route fails with a clear message while that lasts). DBLP has no abstracts and no date: titles only, year only. One request per second term of each query; the title-only match happens afterwards."""
    Q = json.loads((HERE / 'v4_queries.json').read_text(encoding='utf-8')); out = {}
    for k, (s, _c) in Q.items():
        G = OA.blocks(s)
        for t in G[1]:
            first = 0
            while True:
                raw = PF.get('https://dblp.org/search/publ/api?' + urllib.parse.urlencode({'q': f"{t} year:{end[:4]}:", 'format': 'json', 'h': 1000, 'f': first}), tries=2); _tick(route, 1.0)
                hits = ((raw.get('result') or {}).get('hits') or {}).get('hit') or []
                for h in hits:
                    i = h['info']; ee = i.get('doi') or ''; out.setdefault(h['@id'], {'id': 'dblp:' + h['@id'], 'provider': 'DBLP', 'title': ' '.join((i.get('title') or '').split()).rstrip('.'), 'abstract': '', 'doi': ee.lower(), 'date': f"{i.get('year', '')}-01-01" if i.get('year') else '', 'authors': '', 'url': i.get('ee') or i.get('url', ''), 'subtype': i.get('venue') if isinstance(i.get('venue'), str) else ''})
                if len(hits) < 1000: break
                first += 1000
    return list(out.values())


OR_SKIP = {'accuracy', 'agreement', 'benchmark', 'flaws', 'hypothesis', 'kappa', 'F1 score', 'ground truth', 'human evaluation', 'human expert', 'human-AI', 'quality score', 'confounder', 'IRB', 'OpenReview', 'referee'}   # terms too common for a result list that stops at 5,000 records


def or_phrases():
    """Topic phrases of the 11 v4 queries (every group after the AI group), without the generic ones in OR_SKIP. OpenReview search honors ONE quoted phrase per request (checked 2026-12-08: a quoted phrase returns notes that contain it, two phrases or AND return nothing) and the local matcher then applies the full queries."""
    Q = json.loads((HERE / 'v4_queries.json').read_text(encoding='utf-8')); out = []
    for k, (s, _c) in Q.items():
        for g in OA.blocks(s)[1:]:
            for t in g:
                if t not in OR_SKIP and t not in out: out.append(t)
    return out


def f_openreview(route, since, end):
    """OpenReview public notes (original submissions and papers: ICLR, NeurIPS incl. Datasets and Benchmarks, ICML, COLM, TMLR, ACL ARR, workshops), API v2 search (no login; the list endpoints answer 403 without one). Per topic phrase up to 5 pages of 1,000 notes (the search stops giving results after about 5,000 and sometimes answers an empty page, so an empty page is asked again up to 3 times). The search cannot be limited or sorted by date (sort is accepted but ignored), so the window is applied here: date = latest of publication, open and creation date. 1 request per 1.2 s."""
    out = {}
    for ph in or_phrases():
        for page in range(5):
            notes = []
            for att in range(4):
                d = PF.get('https://api2.openreview.net/notes/search?' + urllib.parse.urlencode({'term': f'"{ph}"', 'type': 'terms', 'content': 'all', 'source': 'forum', 'limit': 1000, 'offset': page * 1000}), tries=4); _tick(route, 1.2); notes = d.get('notes') or []
                if notes: break
                time.sleep(3)
            for n in notes:
                f_ = lambda ms: datetime.fromtimestamp(ms / 1000).strftime('%Y-%m-%d') if ms else ''
                dt = max(f_(n.get('pdate')), f_(n.get('odate')), f_(n.get('cdate')))
                if dt < since or n['forum'] in out: continue
                c = n.get('content') or {}; v = lambda k: (c.get(k) or {}).get('value') or ''; au = v('authors') if isinstance(v('authors'), list) else []
                out[n['forum']] = {'id': 'openreview:' + n['forum'], 'provider': 'OpenReview', 'subtype': v('venue'), 'title': PF.strip(v('title')), 'abstract': PF.strip(v('abstract')), 'doi': '', 'date': dt, 'authors': ', '.join((a.get('name') or a.get('fullname') or '') if isinstance(a, dict) else str(a) for a in au[:30]), 'url': 'https://openreview.net/forum?id=' + n['forum']}
            if len(notes) < 1000: break
    return list(out.values())


def f_ore(route, since, end):
    """Open Research Europe (the European Commission's open publishing platform, run on F1000; articles are posted before peer review) through Crossref, ISSN 2732-5121 (JP 2026-12-19). Each version has its own DOI (10.12688/openreseurope.NNNNN.V):
    the id is the article without the version, and the matcher keeps the latest version, so a new version of an article already queued is not a new row. Window: the created date (the day the version's DOI was registered). 2,184 of 2,185 records since 2023 have abstracts (checked 2026-12-19)."""
    out = []; cur = '*'
    while True:
        d = PF.get('https://api.crossref.org/works?' + urllib.parse.urlencode({'filter': f'issn:2732-5121,from-created-date:{since}', 'rows': 1000, 'cursor': cur, 'select': 'DOI,title,abstract,author,created,URL,relation'}))['message']; _tick(route, 0.5)
        for i in d['items']:
            doi = i['DOI'].lower(); base, _, v = doi.rpartition('.')
            if not v.isdigit():   # DOIs since 2026-11 (prefix 10.68336) have no version suffix; Crossref names the earlier version in relation is-version-of (8 of 49 on 2026-12-19, for example 10.68336/kpp73h16 is a version of 10.12688/openreseurope.18986.1), and the record takes that article's id so it is not a new row
                prev = next((x['id'].lower() for x in (i.get('relation') or {}).get('is-version-of', []) if x.get('id-type') == 'doi'), '')
                pb, _, pv = prev.rpartition('.')
                base, v = (pb, str(int(pv) + 1)) if prev.startswith('10.12688/') and pv.isdigit() else ((prev, '2') if prev else (doi, '1'))
            au = ', '.join(' '.join(filter(None, [a.get('given'), a.get('family')])) for a in i.get('author', [])[:30])   # titles: HTML tags removed (three 10.68336 titles carried <b> tags on 2026-12-19)
            out.append({'id': 'doi:' + base, 'provider': 'Open Research Europe', 'version': v, 'title': ' '.join(re.sub(r'<[^>]+>', '', PF.strip((i.get('title') or [''])[0])).split()), 'abstract': PF.strip(i.get('abstract')), 'doi': doi, 'date': ((i.get('created') or {}).get('date-time') or '')[:10], 'authors': au, 'url': 'https://doi.org/' + doi})
        cur = d.get('next-cursor') or ''
        if not cur or len(d['items']) < 1000: break
    return out


FETCH = {'psyarxiv': f_osf, 'osf': f_osf, 'crossref': f_crossref, 'biorxiv': f_biorxiv, 'medrxiv': f_biorxiv, 'hal': f_hal, 'zenodo': f_zenodo, 'semanticscholar': f_semanticscholar, 'dblp': f_dblp, 'ieee': f_ieee, 'ssrn': f_ssrn, 'openreview': f_openreview, 'ore': f_ore}


# ------------------------------------------------------------------ backfill ids, matching, ingest
def backfill_ids(route):
    """Ids of every record of the one-time download (first key of each line is the id; OSF ids lose their _vN suffix)."""
    d = {'psyarxiv': 'osf', 'osf': 'osf'}.get(route, route); ids = set()
    for f in (ROOT / d).glob('*.jsonl'):
        if d == 'osf' and (f.stem == 'psyarxiv') != (route == 'psyarxiv'): continue
        for line in open(f, encoding='utf-8'):
            i = line[8:line.index('"', 8)]; ids.add('osf:' + i.rsplit('_v', 1)[0] if d == 'osf' else i)
    return ids


def window(route, st, since, full=False):
    if full: return PF.START   # quarterly full re-run: 2023-01-01 to today
    if since: return since
    if not st['last_run'].get(route) and route in FIRST_SINCE: return FIRST_SINCE[route]
    last = st['last_run'].get(route) or BACKFILL_END
    return (datetime.strptime(last, '%Y-%m-%d') - timedelta(days=OVERLAP)).strftime('%Y-%m-%d')


def zenodo_group(items, st, mutate):
    """Versions of one Zenodo record share a concept id (conceptrecid). A concept already seen (the 8,017 backfill hits, in zenodo/concepts.json, or an earlier weekly run, in the state) is not a new row: the new version id is only noted in the state.
    Of the new concepts the latest version is kept and the other version ids are noted. items: (key, paper, concept, id number); returns the kept (key, paper) pairs."""
    cf = ROOT / 'zenodo' / 'concepts.json'; known = {v['concept'] for v in json.loads(cf.read_text()).values()} if cf.exists() else set(); zc = st.setdefault('zenodo_concepts', {}); best = {}
    for k, p, c, n in items:
        c = c or k
        if c in known or c in zc:
            if mutate and k not in zc.get(c, []): zc.setdefault(c, []).append(k)
        elif c not in best or n > best[c][3]: best[c] = (k, p, c, n)
    if mutate:
        for k, p, c, n in items:
            if (c or k) in best: zc.setdefault(c or k, [])
            if (c or k) in best and k not in zc[c or k]: zc[c or k].append(k)
    return [(k, p) for k, p, _c, _n in best.values()]


def one(route, st, since, dry, CQ, full=False):
    """Fetch, match, skip the backfill, ingest. Returns the log row and the counts."""
    t0 = time.time(); end = date.today().isoformat(); a = window(route, st, since, full); DEAD[route] = t0 + (FULL_BUDGET if full else BUDGET); REQ[route] = 0
    recs = FETCH[route](route, a, end)
    mrt = 'osf' if route in ('psyarxiv', 'osf') else route; hits = {}; meta = {}
    for r in recs:
        m = RM.match(mrt, r, CQ)
        if not m: continue
        key, p = m
        if key not in hits or (r.get('version') and int(r['version']) > int(hits[key][1].get('version', 0))) or (mrt == 'osf' and p['date'] > hits[key][1]['date']): p['version'] = r.get('version') or 0; hits[key] = (key, p); meta[key] = (r.get('concept') or '', int(key.split(':')[-1]) if key.startswith('zenodo:') else 0)
    bf = backfill_ids(route) | set(st.get('ids', {}).get(route, [])); cand = [(k, p) for k, p in hits.values() if k not in bf]
    pre = len(cand)
    if route == 'zenodo': cand = zenodo_group([(k, p, meta[k][0], meta[k][1]) for k, p in cand], st, not dry)
    new = [p for k, p in cand]; skipped = len(hits) - len(new)
    for p in new: p.pop('version', None); p.pop('date', None)
    c = {'concept_versions_dropped': pre - len(cand), 'fetched': len(recs), 'matched': len(hits), 'in_backfill': skipped, 'to_ingest': len(new), 'since': a, 'seconds': round(time.time() - t0, 1), 'requests': REQ[route]}; c['rps'] = round(c['requests'] / max(c['seconds'], 0.1), 2)
    S = DC.load_state()['seen']; c['seen_in_state_exact'] = sum(1 for p in new if any(k in S for k in DC.keys_of(p))); c['unseen'] = len(new) - c['seen_in_state_exact']
    if full: print(f"{route} full re-run since {a}: {c['unseen']} unseen records of {len(hits)} matched ({len(new)} not in the backfill files or earlier runs, {c['seen_in_state_exact']} of them already seen by DOI or title), counted before queuing", flush=True)
    if dry: return c
    tmp = DC.DIR / f'preprint_weekly_{route}.json'; tmp.write_text(json.dumps({'papers': new}, ensure_ascii=False), encoding='utf-8')
    o = DC.ingest(str(tmp), QID.get(route, 'boolean v4'), route, defer=True)
    st.setdefault('ids', {}).setdefault(route, []).extend(k for k, p in cand)
    tmp.unlink(); c.update({'in_result': o['in_result'], 'seen': o['already_seen'], 'new': o['new']})
    with open(DC.DIR / 'log.txt', 'a', encoding='utf-8') as f: f.write(f"{datetime.now().isoformat(timespec='seconds')} {route} boolean v4 fetch: {c['fetched']} records fetched since {a}, {c['matched']} matched the 11 queries, {skipped} already in the backfill files, {c['to_ingest']} passed to ingest{(', full re-run: ' + str(c['unseen']) + ' unseen before queuing') if full else ''} [{c['seconds']}s, {c['requests']} requests, {c['rps']} per second]\n")
    return c


def run(only=None, dry=False, since=None, full=False):
    """full=True: the quarterly re-run over 2023-01-01 to today (JP 2026-12-05): the routes run side by side (the two OSF routes one after the other), each route prints how many unseen records it found before queuing; the dedupe keeps cost flat."""
    from concurrent.futures import ThreadPoolExecutor
    st = json.loads(STATE.read_text()) if STATE.exists() else {'last_run': {}}; CQ = RM.queries(); rows = []; res = {}; end = date.today().isoformat(); routes = only or (ROUTES if full else ROUTES + new_enabled())
    off = [r for r in routes if r in NEW and r not in new_enabled()]
    if off and not dry: raise SystemExit(f'routes {off} are OFF (config/boolean_searches.json, weekly_new_sources): only --dry is allowed until JP approves the first run')
    def job(route):
        try: c = one(route, st, since, dry, CQ, full); err = ''
        except Exception as e:
            c, err = {}, f'failed: {str(e)[:120]}'
            if not dry:
                with open(DC.DIR / 'log.txt', 'a', encoding='utf-8') as f: f.write(f"{datetime.now().isoformat(timespec='seconds')} {route} boolean v4: {err}\n")
        print(route, json.dumps(c or err), flush=True); return route, c, err
    groups = [[r for r in routes if r in ('psyarxiv', 'osf')]] + [[r] for r in routes if r not in ('psyarxiv', 'osf')]; groups = [g for g in groups if g]
    if full:
        with ThreadPoolExecutor(len(groups)) as ex: out = [x for g in ex.map(lambda g: [job(r) for r in g], groups) for x in g]
    else: out = [job(r) for r in routes]
    for route, c, err in out:
        res[route] = c or err
        if err and not dry: rows.append([end, LABEL[route], 'Boolean v4 (local matching of new records)', '', '', 0, '', 0, 0, 0, 0, 0, err])   # JP, 2026-12-22: a failed route is in the Search log and the email too, and rerun_failed.py runs it again
        if dry or err: continue
        st['last_run'][route] = end
        rows.append([end, LABEL[route], 'Boolean v4 (local matching of new records)' + (' (full re-run 2023-01-01 to today)' if full else ''), f"new since {c['since']}", c['fetched'], c['matched'], '', c['in_backfill'] + c['seen'], c['new'], 0, 0, 0, ''])
    if not dry:
        if full and not only: st['last_full'] = end
        STATE.write_text(json.dumps(st, indent=1))
        with DC.locked():
            s2 = DC.load_state(); B = s2.setdefault('boolean', {'last_run': {}, 'log': []}); B['log'] = B.get('log', []) + rows; DC.save_state(s2)
    return res


BF_QUERY = 'boolean v4 backfill'


def backfill_zenodo(yes=False, dry=False):
    import screen_core as SCR
    hits = json.loads((ROOT / 'routes/hits_zenodo.json').read_text(encoding='utf-8')); st = json.loads(STATE.read_text()) if STATE.exists() else {'last_run': {}}
    ptok = len(SCR.prompt_text()) / 4; tok = sum(ptok + (len(p['title']) + len(p.get('abstract') or '')) / 4 for p in hits); sonnet = len(hits) * SCR.COST_PER_PAPER
    est = {'records': len(hits), 'sonnet_batch_usd_estimate': round(sonnet, 2), 'perplexity_usd_estimate': round(tok / 1e6 * 0.02, 2), 'prompt_sha8': SCR.prompt_sha8(), 'already_ingested': st.get('zenodo_backfill')}
    print(json.dumps(est))
    if dry or not yes: print('Nothing sent. Add --yes to ingest and screen.'); return
    assert not st.get('zenodo_backfill'), 'the Zenodo backfill was already ingested; resume the screen with daily_candidates.py screen-pending --max 10000'
    for p in hits: p.pop('date', None)
    tmp = DC.DIR / 'preprint_weekly_zenodo_backfill.json'; tmp.write_text(json.dumps({'papers': hits}, ensure_ascii=False), encoding='utf-8'); buf = io.StringIO()
    with contextlib.redirect_stdout(buf): DC.ingest(str(tmp), BF_QUERY, 'zenodo', defer=True)
    tmp.unlink(); o = json.loads([l for l in buf.getvalue().splitlines() if l.startswith('{')][-1]); st['zenodo_backfill'] = {'date': date.today().isoformat(), 'in_result': o['in_result'], 'duplicates': o['already_seen'], 'queued': o['new']}
    STATE.write_text(json.dumps(st, indent=1)); print(json.dumps(st['zenodo_backfill']), flush=True)
    DC.screen_pending(len(hits) + 100)


def zenodo_table():
    import csv, screen_rules as SR
    from openpyxl import Workbook
    TAB = DC.TAB_PREFIX + 'Zenodo'; rows = []; dups = []; stamps = []
    for f in sorted(DC.DIR.glob('rows_*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if d['summary'].get('source') == 'zenodo' and d['summary'].get('query') == BF_QUERY: rows += d['rows']; dups += d.get('dups', []); stamps.append(d['stamp'])
    rel = lambda r, i: r[i] if isinstance(r[i], int) else -1
    rows.sort(key=lambda r: (-rel(r, DC.PPX_I + 1), -rel(r, DC.PPX_I), r[5]))
    hit = set(SR.seed_matches([r[5] for r in rows], SR.seed_titles(DC.seeds()))); label = f'Weekly update (one-time Zenodo backfill) {date.today().isoformat()}'
    out = DC.tab_rows(TAB, rows, dups, label, hit); H = DC.HEADS[TAB]; wb = Workbook(); ws = wb.active; ws.title = 't1'; ws.append(H)
    for o in out: ws.append(o)
    wb.save(DC.DIR / 'zenodo_tab.xlsx')
    with open(DC.DIR / 'zenodo_tab.csv', 'w', newline='', encoding='utf-8') as fo: w = csv.writer(fo); w.writerow(H); w.writerows(out)
    with DC.locked():
        s2 = DC.load_state(); s2['waiting_for_tab'] = [x for x in s2['waiting_for_tab'] if x not in stamps]; DC.save_state(s2)
    print(json.dumps({'rows': len(rows), 'duplicates': len(dups), 'columns': len(H), 'stamps_removed_from_waiting': stamps, 'seed_matches': len(hit)}))


def main(a):
    if a and a[0] == 'backfill-zenodo': return backfill_zenodo('--yes' in a, '--dry' in a)
    if a and a[0] == 'zenodo-table': return zenodo_table()
    if not a or a[0] != 'run': print(__doc__); return
    opt = lambda k: (a[a.index(k) + 1] if k in a else None); only = opt('--only'); only = only.split(',') if only else None
    assert not only or all(r in ROUTES + NEW for r in only), f'routes: {ROUTES + NEW}'
    run(only, '--dry' in a, opt('--since'), '--full' in a)


if __name__ == '__main__': main(sys.argv[1:])
