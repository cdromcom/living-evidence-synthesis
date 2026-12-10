#!/usr/bin/env python3
"""Living PRISMA 2020 flow diagram from the Search log tab (JP, 2026-12-09).

  python3 prisma_flow.py [--since YYYY-MM-DD] [--dry]     (--since: first run date of the latest update; default the day before the last run date)

1. Reads the Search log tab of the screening workbook.
2. Turns its rows into PRISMA 2020 box counts, twice: cumulative (all runs to date) and the latest update (rows of the last run date).
3. Writes the tab "PRISMA 2020 flow" (box counts, then every Search log row with Used = yes/no and the reason).
4. Draws the diagrams with the open-source R package PRISMA2020 (Haddaway et al., 2022; MIT licence; scripts/prisma_flow.R)
   into runs/prisma/<date>/ as PNG, SVG and interactive HTML.

How the Search log columns map to the PRISMA 2020 boxes:
  Records identified            = Duplicates removed + New records (per source). The column Records fetched is not used, because for the
                                  preprint-server downloads of 2026-12-03 it counts every record read, not the records that matched the search.
  Duplicate records removed     = Duplicates removed
  Marked ineligible by automation tools = Exclude (AI screening decision)
  Records without a decision yet = New records minus Include, Maybe and Exclude, when the decision columns are blank
  Records screened (by JP)      = Include + Maybe (AI screening sends these to JP)
  Everything after that         = "pending" until JP's title/abstract and full-text decisions are logged
  Studies in the previous version = the 36 SRC pages of the LIVES pilot (PREVIOUS_STUDIES below)
Rows that are skipped: runs that fetched nothing, the Zenodo search of 2026-12-03 (searched, not screened; superseded by the 2026-12-04 row) and the SSRN smoke test (nothing written).
Nothing in the Search log is changed. With --dry nothing is written to the sheet.
"""
import csv, datetime, os, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheets_push as SP

TAB = 'PRISMA 2020 flow'
PREVIOUS_STUDIES = 36          # SRC pages in LIVES on 2026-12-09
OUT = Path(__file__).resolve().parent.parent / 'runs' / 'prisma'
GROUPS = [('Citation chasing', 'Citation searching'), ('PubMed', 'PubMed'), ('Europe PMC', 'Europe PMC'), ('OpenAlex', 'OpenAlex'), ('ACL Anthology', 'ACL Anthology'),
          ('arXiv', 'arXiv'), ('OpenReview', 'OpenReview'), ('Zenodo', 'Zenodo'), ('SSRN', 'SSRN'), ('NBER', 'NBER'),
          ('Elicit', 'Elicit and Undermind'), ('Undermind', 'Elicit and Undermind'), ('Zotero', 'Zotero folder SysRev-LLMApp'),
          ('MetaROR', 'MetaROR')]   # anything else is a preprint server


def num(x):
    try: return int(str(x).replace(',', '').strip())
    except ValueError: return None


def group(src):
    for k, g in GROUPS:
        if src.startswith(k): return g
    return 'Preprint servers (OSF / Crossref prefixes / HAL / bioRxiv / medRxiv)'


def rows_used(log):
    h = log[0]; ix = {c: h.index(c) for c in h}; out = []
    for r in log[1:]:
        r = r + [''] * (len(h) - len(r)); g = lambda c: r[ix[c]]
        src, fetched = g('Source'), num(g('Records fetched this run'))
        why = ('fetched nothing' if not fetched else
               'searched, not screened; superseded by the next Zenodo row' if 'not screened' in src else
               'smoke test; nothing written' if 'smoke test' in src else '')
        out.append({'date': g('Run date'), 'source': src, 'group': group(src), 'fetched': fetched or 0, 'dups': num(g('Duplicates removed')) or 0,
                    'new': num(g('New records')) or 0, 'inc': num(g('Include')), 'may': num(g('Maybe')), 'exc': num(g('Exclude')), 'used': not why, 'why': why})
    return out


def boxes(rows):
    rows = [r for r in rows if r['used']]; cit = [r for r in rows if r['group'] == 'Citation searching']   # citation chasing (citation_chase.py) is the 'other methods' path of PRISMA 2020 (JP, 2026-12-10)
    rows = [r for r in rows if r['group'] != 'Citation searching']; per = {}; ncit = sum(r['dups'] + r['new'] for r in cit); oth = 'pending' if cit else 0
    for r in rows: per[r['group']] = per.get(r['group'], 0) + r['dups'] + r['new']
    inc = sum(r['inc'] or 0 for r in rows); may = sum(r['may'] or 0 for r in rows); exc = sum(r['exc'] or 0 for r in rows)
    nodec = sum(r['new'] - (r['inc'] or 0) - (r['may'] or 0) - (r['exc'] or 0) for r in rows if r['exc'] is None)
    return {'previous_studies': PREVIOUS_STUDIES, 'previous_reports': PREVIOUS_STUDIES,
            'database_results': sum(per.values()), 'database_specific_results': '; '.join(f'{k}, {v}' for k, v in sorted(per.items(), key=lambda x: -x[1])),
            'register_results': '', 'website_results': 0, 'organisation_results': 0, 'citations_results': ncit,
            'duplicates': sum(r['dups'] for r in rows), 'excluded_automatic': exc, 'excluded_other': nodec,
            'records_screened': inc + may, 'records_excluded': 'pending', 'dbr_sought_reports': 'pending', 'dbr_notretrieved_reports': 'pending',
            'other_sought_reports': oth, 'other_notretrieved_reports': oth, 'dbr_assessed': 'pending', 'dbr_excluded': 'Reasons, pending',
            'other_assessed': oth, 'other_excluded': f'Reasons, {oth}', 'new_studies': 0, 'new_reports': 0,
            'total_studies': PREVIOUS_STUDIES, 'total_reports': PREVIOUS_STUDIES}


LABELS = {'excluded_automatic': 'Records marked as ineligible by the AI screen (Exclude)',
          'excluded_other': 'Records without an AI decision yet',
          'records_screened': 'Records screened by JP (AI Include or Maybe)',
          'previous_studies': 'Studies included in the previous version (LIVES pilot SRC pages)',
          'citations_results': 'Citation searching (OpenAlex, backward and forward from JP includes)'}


def main():
    dry = '--dry' in sys.argv; SP.load_env(); sh = SP.Sheet(SP.session())
    rows = rows_used(sh.get("'Search log'!A1:M"))
    last = max(r['date'] for r in rows if r['used'])
    since = sys.argv[sys.argv.index('--since') + 1] if '--since' in sys.argv else (datetime.date.fromisoformat(last) - datetime.timedelta(days=1)).isoformat()
    cum, upd = boxes(rows), boxes([r for r in rows if r['date'] >= since])
    today = datetime.date.today().isoformat(); od = OUT / today; od.mkdir(parents=True, exist_ok=True)
    for name, b in (('cumulative', cum), ('latest-update', upd)):
        with open(od / f'prisma-{name}.csv', 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['data', 'n', 'label']); [w.writerow([k, v, LABELS.get(k, '')]) for k, v in b.items()]
        subprocess.run(['Rscript', str(Path(__file__).with_name('prisma_flow.R')), str(od / f'prisma-{name}.csv'), str(od / f'prisma-{name}'),
                        f'Piloting (Stage II), {"all runs to " + last if name == "cumulative" else "update of " + since + " to " + last}'], check=True,
                       env={**os.environ, 'PATH': '/opt/homebrew/bin:' + os.environ.get('PATH', '')})   # pandoc for the HTML widget; the launchd job's PATH lacks Homebrew
    vals = [[f'PRISMA 2020 flow: Piloting (Stage II). Written by scripts/prisma_flow.py on {today} from the Search log tab; diagrams in runs/prisma/{today}/ (PNG, SVG, HTML).'], [],
            ['PRISMA 2020 field', 'Box', f'Cumulative to {last}', f'Update of {since} to {last}']]
    for k in cum: vals.append([k, LABELS.get(k, k.replace('_', ' ')), str(cum[k]), str(upd[k])])
    vals += [[], ['Search log rows', '', '', '', '', '', '', '', '', '', ''],
             ['Run date', 'Source', 'PRISMA group', 'Fetched', 'Duplicates', 'New', 'Include', 'Maybe', 'Exclude', 'Used', 'Reason not used']]
    for r in rows: vals.append([r['date'], r['source'], r['group'], r['fetched'], r['dups'], r['new'], r['inc'] if r['inc'] is not None else '', r['may'] if r['may'] is not None else '',
                                r['exc'] if r['exc'] is not None else '', 'yes' if r['used'] else 'no', r['why']])
    print(f'diagrams: {od}')
    if dry: print('\n'.join(' | '.join(map(str, v)) for v in vals[:40])); return
    if TAB not in sh.ids: sh.batch([{'addSheet': {'properties': {'title': TAB}}}]); sh = SP.Sheet(sh.S)
    sh.S.post(f"{SP.API}/values/'{TAB}'!A1:Z1000:clear").raise_for_status()
    sh.S.put(f"{SP.API}/values/'{TAB}'!A1", params={'valueInputOption': 'RAW'}, json={'values': vals}).raise_for_status()
    print('tab:', sh.url(TAB))


if __name__ == '__main__': main()
