#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt). This is a one-off script of an earlier cycle (embedding or Haiku based); the live sources (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Ranked candidate tab for one search source, in the layout and style of the first Elicit tab, Candidates Elicit 2026-11-24 (ranked) (JP, 2026-12-01).

  python3 candidate_tab_ranked.py epmc "Candidates Europe PMC incl. preprints 2026-12-01" --since 20261201_223000 [--out FILE]

Reads the screened rows files (daily/rows_*.json, summary.source = the source, summary.screened > 0, stamp >= --since), scores the same records again with the three models to get the similarity numbers
(the rows files keep only the votes), ranks them by margin over thresholds, and writes one .xlsx with one tab. Columns: Rank, Decision, Votes (of 3), Title, Year, Margin over thresholds, for each model
its similarity and votes similar, Nearest seed (majority model), DOI, URL, Venue, Abstract, Source id, JP: relevant? (yes/no), JP: note. Style: sheet_style.polish (Spectral 11 bold headers, Google Sans 11 data,
gridlines off, one dark rule under the header, yellow JP columns), a hover note on every header, dropdowns, seed marking and the year check from screen_rules.finish_tab. Nothing is dropped."""
import collections, hashlib, json, os, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.comments import Comment
os.environ.setdefault('LIVES_SCREEN_MODELS', 'EmbeddingGemma 2,harrier-oss-v1-0.6b')   # two models, as for the DB 2023+ tabs (JP, 2026-12-01: the third model doubles the time and adds 3 of 28 seeds at include level; either of two gives 28 of 28)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC, screen_papers as SP, sheet_style as SS, screen_rules as SR

OUTDIR = Path.home() / '.cache/lives-bench/screening/daily'


def load(src, since):
    recs = []
    for f in sorted(DC.DIR.glob('rows_*.json')):
        if f.stem[5:] < since: continue
        d = json.loads(f.read_text(encoding='utf-8'))
        if d['summary'].get('source') != src or not d['summary'].get('screened'): continue
        H = d['head']
        for r in d['rows']: recs.append(dict(zip(H, r)))
    return recs


def load_dups(src, since):
    out = []
    for f in sorted(DC.DIR.glob('rows_*.json')):
        if f.stem[5:] < since: continue
        d = json.loads(f.read_text(encoding='utf-8'))
        if d['summary'].get('source') == src: out += d.get('dups', [])
    return out


def main(a):
    src, title = a[0], a[1]; since = a[a.index('--since') + 1] if '--since' in a else '00000000_000000'; out = Path(a[a.index('--out') + 1]) if '--out' in a else OUTDIR / f'ranked_{src}.xlsx'
    recs = load(src, since); sd = DC.seeds()
    texts = [SP.text_of(r['Title'], r['Abstract'] or '') for r in recs]; res, th, _ = SP.score(texts, [SP.seed_text(s) for s in sd]); names = [m[0] for m in SP.active_models()]
    VOTES = f'Votes (of {len(names)} models run)'; hdr = ['Rank', 'Decision', VOTES, 'Title', 'Year', 'Margin over thresholds']
    for n in names: hdr += [f'{n} similarity', f'{n} votes similar']
    hdr += ['Nearest seed (majority model)', 'DOI', 'URL', 'Venue', 'Abstract', 'Source id', 'JP: relevant? (yes/no)', 'JP: note']
    wb = Workbook(); ws = wb.active; ws.title = title; ws.append(hdr)
    for rank, i in enumerate(sorted(range(len(recs)), key=lambda i: -res[i]['score']), 1):
        r, x = recs[i], res[i]; nn = collections.Counter(x['nearest'].values()).most_common(1)[0][0]
        row = [rank, x['decision'], x['votes'], r['Title'], r['Year'], round(x['score'], 3)]
        for n in names: row += [round(x['sims'][n], 3) if n in x['sims'] else '', ('yes' if x['sims'][n] >= th[n] else 'no') if n in x['sims'] else 'not run']
        ws.append(row + [sd[nn]['title'][:100], r['DOI'], r['URL'], r['Venue'], (r['Abstract'] or '')[:32000], r['Source id'], '', ''])
    SS.polish(ws, jp_from=len(hdr) - 1)
    extra = {'Decision': f'include = every model run voted similar; maybe = some but not all voted similar; exclude = none did ({len(names)} models run: {", ".join(names)}). Nothing is removed: every record stays in the tab.', VOTES: 'How many of the models that ran voted similar for this record.', 'Venue': 'Journal, conference or preprint server named by the source.', 'Abstract': 'Abstract text from the source. Blank when the source had none; the embedding vote then used the title alone.',
             'Source id': 'Identifier of the record in its source (for example PPR... or PMC... in Europe PMC); used to match rows when the tab is sorted or filtered.'}
    for k, h in enumerate(hdr, 1):
        txt = SP.NOTES.get(h) or extra.get(h) or (f'Similarity of the record to its nearest seed paper under {h.rsplit(" similarity", 1)[0]} (cosine, 0 to 1).' if h.endswith(' similarity') else (f'yes when this model\'s similarity reached its own threshold ({h.rsplit(" votes", 1)[0]}: {th[h.rsplit(" votes", 1)[0]]:.3f}); not run when the model did not score the record.' if h.endswith(' votes similar') else ''))
        if txt: ws.cell(1, k).comment = Comment(txt, 'screening')
    widths = [6, 10, 8, 70, 7, 10] + [12, 10] * len(names) + [50, 24, 30, 28, 70, 16, 14, 30]
    for k, w in enumerate(widths, 1): ws.column_dimensions[ws.cell(1, k).column_letter].width = w
    ws.freeze_panes = 'A2'; ws.auto_filter.ref = f'A1:{ws.cell(1, len(hdr)).column_letter}{max(len(recs) + 1, 2)}'
    fin = SR.finish_tab(ws, SR.seed_titles(sd))   # seed rows, dropdowns, amber fill (JP, 2026-12-02)
    dups = load_dups(src, since); dtitle = title.replace('Candidates', 'Duplicates', 1) if title.startswith('Candidates') else 'Duplicates ' + title
    wd = wb.create_sheet(dtitle); dh = ['Date', 'Source and search', 'Title', 'DOI', 'Why it is a duplicate', 'First seen', 'Matched record (title start or DOI)']; wd.append(dh)
    for r in dups: wd.append(r)
    SS.polish(wd)
    dn = ['The day the record was returned by the search.', 'Where this copy came from and which search.', 'Title of the returned record.', 'DOI of the returned record (blank when none).',
          'Same DOI, same title, or a title that matches an earlier title by at least 92% (a preprint and its published version, a retitled copy, or the same record returned by an earlier run). The first copy is kept; nothing else is deleted.', 'The day the kept record was first seen.', 'Title start or DOI of the kept record.']
    for k, h in enumerate(dh, 1): wd.cell(1, k).comment = Comment(dn[k - 1], 'screening')
    for k, w in enumerate([11, 24, 70, 26, 40, 11, 50], 1): wd.column_dimensions[wd.cell(1, k).column_letter].width = w
    wd.freeze_panes = 'A2'
    wb.save(out); print(json.dumps({'dup_tab_title': dtitle, 'duplicates': len(dups), 'xlsx': str(out), 'sha256': hashlib.sha256(out.read_bytes()).hexdigest(), 'tab_title': title, 'rows': len(recs), 'counts': dict(collections.Counter(x['decision'] for x in res)), 'headers': hdr, 'seed_rows': fin['seed_rows'], 'before_2023': fin['before_2023']}))


if __name__ == '__main__':
    main(sys.argv[1:])
