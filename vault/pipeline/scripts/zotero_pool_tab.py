#!/usr/bin/env python3
"""Ranked candidate tab and Duplicates tab for the Zotero folder SysRev-LLMApp (the pool of papers JP collected), in the style of the first Elicit tab (JP, 2026-12-02).

  python3 zotero_pool_tab.py "Candidates Zotero SysRev-LLMApp pool 2026-12-02" [--out FILE]

Reads ~/.cache/lives-bench/screening/SysRev-LLMApp-pool-lib1.json and -lib3.json (exports of the folder from Zotero libraries 1 and 3), then
  1. merges the copies of the same item (same DOI, else same title) and logs each extra copy in the Duplicates tab;
  2. drops the 27 seed papers, the papers of the Elicit export of 2026-11-24, and every paper already seen by the candidate pipeline (same DOI, same title or a 92% title match: any earlier Elicit, Undermind, database or Europe PMC record), each logged with its reason;
  3. screens the rest with two embedding models (EmbeddingGemma 2, harrier-oss-v1-0.6b) against the seed papers and ranks them by margin over thresholds.
Nothing is deleted from Zotero or from the state of the pipeline; the records are NOT added to the pipeline's list of seen records."""
import collections, difflib, hashlib, json, os, re, sys
from pathlib import Path
from datetime import date
from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.worksheet.datavalidation import DataValidation
os.environ.setdefault('LIVES_SCREEN_MODELS', 'EmbeddingGemma 2,harrier-oss-v1-0.6b')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC, screen_papers as SP, sheet_style as SS

D = Path.home() / '.cache/lives-bench/screening'
norm = lambda t: re.sub(r'[^a-z0-9]', '', (t or '').lower())
toks = lambda t: re.findall(r'[a-z0-9]+', (t or '').lower())


def main(a):
    title = a[0]; out = Path(a[a.index('--out') + 1]) if '--out' in a else D / 'daily/ranked_zotero_pool.xlsx'; today = date.today().isoformat(); dups = []
    pool = []
    for lib in (1, 3):
        for z in json.load(open(D / f'SysRev-LLMApp-pool-lib{lib}.json')): z['_lib'] = lib; pool.append(z)
    by = {}
    for z in pool: by.setdefault(('doi:' + z['doi'].lower()) if z.get('doi') else ('t:' + norm(z['title'])[:80]), []).append(z)
    merged = []
    for k, v in by.items():
        best = dict(max(v, key=lambda x: len(x.get('abstract') or ''))); best['_libs'] = sorted({x['_lib'] for x in v}); best['_added'] = min((x.get('added') or '') for x in v)
        merged.append(best)
        for x in v:
            if x is not max(v, key=lambda x: len(x.get('abstract') or '')) and len(v) > 1 and x['_lib'] == best.get('_lib') or False: pass
        for x in sorted(v, key=lambda x: -len(x.get('abstract') or ''))[1:]:
            dups.append([today, 'Zotero SysRev-LLMApp', x['title'].strip(), x.get('doi') or '', f'Same item as another record of the folder (same DOI or title; copy in Zotero library {x["_lib"]}); the copy with the longest abstract is kept', '', (best['title'] or '')[:100]])
    sd = DC.seeds(); seedt = [toks(s['title']) for s in sd]
    def seed_of(t):
        a_ = toks(t)[:8]; A = set(toks(t))
        for s in seedt:
            if len(A & set(s)) >= 5 and len(A & set(s)) / min(len(A), len(set(s))) >= 0.8: return ' '.join(s)   # same title with a different subtitle or a shortened file name
            if len(s) >= 2 and len(a_) >= 2 and ((s[:2] == a_[:2] and difflib.SequenceMatcher(None, ' '.join(s[:8]), ' '.join(a_)).ratio() >= 0.75) or (len(s) >= 4 and ' '.join(s[:4]) in ' '.join(toks(t)))): return ' '.join(s)
        return None
    elic = {}
    for f in ('SysRev-Elicit-2026-11-24-lib1.json', 'SysRev-Elicit-2026-11-24-lib3.json'):
        for z in json.load(open(D / f)):
            if z.get('doi'): elic[z['doi'].lower()] = z['title']
    st = DC.load_state(); seen = st['seen']; keep = []
    for z in merged:
        s = seed_of(z['title'])
        if s: dups.append([today, 'Zotero SysRev-LLMApp', z['title'].strip(), z.get('doi') or '', 'Seed paper (one of the 27 reference papers)', '', s[:100]]); continue
        if z.get('doi') and z['doi'].lower() in elic: dups.append([today, 'Zotero SysRev-LLMApp', z['title'].strip(), z['doi'], 'Same DOI as a paper of the first Elicit export (tab Candidates Elicit 2026-11-24 (ranked))', '2026-11-24', elic[z['doi'].lower()][:100]]); continue
        ks = DC.keys_of({'title': z['title'], 'doi': z.get('doi') or '', 'source_id': ''}); hit = next((k for k in ks if k in seen), None)
        if hit: dups.append([today, 'Zotero SysRev-LLMApp', z['title'].strip(), z.get('doi') or '', 'Already seen by the candidate pipeline (same DOI or title as an earlier Elicit, Undermind, database or Europe PMC record)', seen.get(hit, ''), hit[6:100] if hit.startswith('title:') else hit[4:]]); continue
        keep.append(z)
    texts = [SP.text_of(z['title'], z.get('abstract') or '') for z in keep]; res, th, _ = SP.score(texts, [SP.seed_text(s) for s in sd]); names = [m[0] for m in SP.active_models()]
    hdr = ['Rank', 'Decision', f'Votes (of {len(names)} models run)', 'Title', 'Year', 'Margin over thresholds']
    for n in names: hdr += [f'{n} similarity', f'{n} votes similar']
    hdr += ['Nearest seed (majority model)', 'DOI', 'URL', 'Venue', 'Item type', 'Abstract', 'Zotero key', 'Added to Zotero', 'Zotero library', 'JP: relevant? (yes/no)', 'JP: note']
    wb = Workbook(); ws = wb.active; ws.title = title; ws.append(hdr)
    for rank, i in enumerate(sorted(range(len(keep)), key=lambda i: -res[i]['score']), 1):
        z, x = keep[i], res[i]; nn = collections.Counter(x['nearest'].values()).most_common(1)[0][0]
        row = [rank, x['decision'], x['votes'], z['title'].strip(), z.get('year') or '', round(x['score'], 3)]
        for n in names: row += [round(x['sims'][n], 3), 'yes' if x['sims'][n] >= th[n] else 'no']
        doi = z.get('doi') or ''
        ws.append(row + [sd[nn]['title'][:100], doi, (f'https://doi.org/{doi}' if doi else (z.get('url') or '')), z.get('publication') or '', z.get('type') or '', (z.get('abstract') or '')[:32000], z.get('key') or '', (z['_added'] or '')[:10], ', '.join(map(str, z['_libs'])), '', ''])
    SS.polish(ws, jp_from=len(hdr) - 1)
    extra = {'Decision': f'include = every model run voted similar; maybe = some but not all voted similar; exclude = none did ({len(names)} models run: {", ".join(names)}). Nothing is removed.', hdr[2]: 'How many of the models that ran voted similar.',
             'Venue': 'Journal, conference or preprint server from the Zotero record (blank when Zotero has none).', 'Item type': 'Zotero item type (journalArticle, preprint, conferencePaper, webpage, ...).', 'Abstract': 'Abstract from the Zotero record; blank when it has none (the vote then used the title alone).',
             'Zotero key': 'Item key in Zotero (library 1 or 3, see the next columns); use it to open the item.', 'Added to Zotero': 'Earliest date the item was added to the folder SysRev-LLMApp in any library.', 'Zotero library': 'Zotero library number(s) that hold the item (1 and 3 are the two exported libraries).'}
    for k, h in enumerate(hdr, 1):
        txt = SP.NOTES.get(h) or extra.get(h) or (f'Similarity of the record to its nearest seed paper under {h.rsplit(" similarity", 1)[0]} (cosine, 0 to 1).' if h.endswith(' similarity') else (f'yes when this model\'s similarity reached its own threshold ({h.rsplit(" votes", 1)[0]}: {th[h.rsplit(" votes", 1)[0]]:.3f}).' if h.endswith(' votes similar') else ''))
        if txt: ws.cell(1, k).comment = Comment(txt, 'screening')
    for k, w in enumerate([6, 10, 8, 70, 7, 10] + [12, 10] * len(names) + [50, 24, 30, 28, 14, 70, 12, 12, 9, 14, 30], 1): ws.column_dimensions[ws.cell(1, k).column_letter].width = w
    ws.freeze_panes = 'A2'; last = ws.cell(1, len(hdr)).column_letter; ws.auto_filter.ref = f'A1:{last}{len(keep) + 1}'
    jc = ws.cell(1, len(hdr) - 1).column_letter; dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{jc}2:{jc}{len(keep) + 501}')
    dtitle = title.replace('Candidates', 'Duplicates', 1); wd = wb.create_sheet(dtitle); dh = ['Date', 'Source and search', 'Title', 'DOI', 'Why it is a duplicate', 'First seen', 'Matched record (title start or DOI)']; wd.append(dh)
    for r in dups: wd.append(r)
    SS.polish(wd)
    dn = ['The day this log was made.', 'Where the record came from.', 'Title of the dropped record.', 'DOI of the dropped record (blank when none).', 'The rule that matched: another copy in the Zotero folder, a seed paper, the first Elicit export, or a record already seen by the pipeline.', 'The day the kept record was first seen (blank for seeds and Zotero copies).', 'Title start or DOI of the kept record.']
    for k, h in enumerate(dh, 1): wd.cell(1, k).comment = Comment(dn[k - 1], 'screening')
    for k, w in enumerate([11, 24, 70, 26, 60, 11, 50], 1): wd.column_dimensions[wd.cell(1, k).column_letter].width = w
    wd.freeze_panes = 'A2'; wb.save(out)
    why = collections.Counter(r[4].split(' (')[0][:40] for r in dups)
    print(json.dumps({'xlsx': str(out), 'sha256': hashlib.sha256(out.read_bytes()).hexdigest(), 'tab_title': title, 'dup_tab_title': dtitle, 'pool_records': len(pool), 'distinct': len(merged), 'kept': len(keep), 'duplicates_logged': len(dups), 'why': dict(why), 'counts': dict(collections.Counter(x['decision'] for x in res))}))


if __name__ == '__main__':
    main(sys.argv[1:])
