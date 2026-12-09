#!/usr/bin/env python3
"""Workbook (.xlsx, opens in Google Sheets) of the generated Quality Signals tables, one tab per paper (JP, 2026-11-28). Uses src_sections.signals_table and the house style (sheet_style.py).
  python3 signals_table_to_gsheet.py [--out FILE]   papers = the four pilot papers in provenance-quality-signals.json"""
import argparse, json, re, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent))
import src_sections as X, sheet_style as SS
PROV_STORE = Path(__file__).resolve().parent.parent / 'provenance' / 'provenance-quality-signals.json'

PAPERS = [('woelfleBenchmarkingHumanAICollaboration2024', 'Woelfle 2024'), ('sarolAssessingCitationIntegrity2024', 'Sarol 2024'), ('bougieGenerativeAdversarialReviews2024a', 'Bougie 2024'), ('tyserAIDrivenReviewSystems2024', 'Tyser 2024')]
HEAD = ['Group', 'Signal', 'Value', 'Where the answer comes from', 'Evidence', 'JP agrees with the value (yes/no)', 'JP note']


def clean(s): return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', re.sub(r'`', '', re.sub(r'\*', '', s))).strip()   # control characters from the PDF text layer cannot go in a worksheet


def table_rows(md, n):
    out = []
    for line in md.splitlines():
        if line.startswith('| ') and '---' not in line:
            c = [clean(x) for x in line.strip().strip('|').split(' | ')]
            if len(c) == n and c[0] not in ('Group', 'Domain', '#', 'No.'): out.append(c)
    return out


def tables_for(ck):
    paper = X.load_paper(ck); qa, k1 = X.quality_table(paper, {}); tr, k2 = X.tripod_table(paper, {}, len(k1) + 1); sg, k3 = X.signals_table(paper, {}, k1, k2, len(k1) + len(k2) + 1)
    return {'appraisal': table_rows(qa, 3), 'tripod': table_rows(tr, 4), 'signals': table_rows(sg, 5), 'keys': dict(k1 + k2 + k3)}


KINDS = [('appraisal', 'Quality appraisal', ['Domain and question', 'Rating', 'Evidence']), ('tripod', 'TRIPOD-LLM', ['Item number', 'Item', 'Rating', 'Evidence']), ('signals', 'Quality signals', ['Group', 'Signal', 'Value', 'Where the answer comes from', 'Evidence'])]


EXTRA = ['Neon rating', 'Opus rating', 'Raters agree', 'Sol score', 'Perplexity score', 'Liquid score', 'Baseten score', 'Screenshot Neon', 'Screenshot Opus']   # JP, 2026-12-05: the checker scores belong in the sheet, every time (qs_gsheet_for_run)


def sid_of(row, keys):
    m = re.findall(r'\[(S-\d+)\]', ' '.join(row)); return keys.get(m[-1]) if m else None


def extra_cells(sig, ck, linkmap):
    """The nine extra columns for one signal: each rater's rating, whether they agree, the four checker scores (blank when that checker did not score it), and links to the two screenshots."""
    if not sig: return [''] * len(EXTRA)
    rt = {r.get('rater', ''): r for r in sig.get('ratings', [])}; vs = sig.get('verifier_scores') or {}
    def rating(name): r = next((v for k, v in rt.items() if name in k), None); return (r.get('rating') or '') if r else ''
    def shot(name):
        r = next((v for k, v in rt.items() if name in k), None); f = r.get('screenshot') if r else None
        if not f: return ''
        url = (linkmap or {}).get(f'{ck}/quality-signals/{Path(f).name}')
        return f'=HYPERLINK("{url}","open")' if url else Path(f).name
    sc = lambda k: round(vs[k], 2) if isinstance(vs.get(k), (int, float)) else ''
    return [rating('Neon'), rating('Opus'), 'yes' if sig.get('agreement') == 'agree' else 'no (majority rules)' if sig.get('agreement') else '', sc('judge'), sc('perplexity'), sc('liquid'), sc('baseten'), shot('Neon'), shot('Opus')]


def run_setup(a):
    """JP, 2026-12-05: build the workbook for a whole run automatically. Papers = the citekeys of the run in config/que_tiers.json; the file name follows the Drive naming rule."""
    global PAPERS
    T = json.load(open(PROV_STORE.parent.parent / 'config' / 'que_tiers.json')); cks = [k for k, v in T.items() if v.get('run') == a.run]
    import qs_export as QXG; bad = QXG.missing_script_checks(cks)   # JP, 2026-12-07: no sheet without the script-based rows
    if bad: sys.exit('Not building the workbook: script-based quality signals are missing. ' + '; '.join(f'{k} lacks {", ".join(v)}' for k, v in bad.items()) + f'. Run: python3 qs_export.py {a.run} --checks-only')
    PAPERS = [(k, re.match(r'[a-z]+', k).group(0).capitalize()) for k in cks]
    date = a.run[:10]; d = PROV_STORE.parent.parent / 'runs' / a.run / 'qs_gsheet'; d.mkdir(parents=True, exist_ok=True)
    name = f"LIVES - Appraisals - {date} - {'Pilot' if a.pilot else 'Main'} Batch {a.batch:02d}" + (f" - {a.label}" if a.label else '') + " - Quality appraisal, TRIPOD-LLM, Quality signals and Pangram"   # JP, 2026-12-06: one pattern for Drive names: <Pilot|Main> Batch NN, the date, keywords (run, task, first authors); the batch number is the batch set's, shared by all its runs
    return str(d / (name + '.xlsx')), cks


def plan_screenshots(a):
    """Symlink every quality-signal screenshot of the run's papers as <links>/<citekey>/quality-signals/<file> and plan the Drive upload with drive_upload_plan.py (run id RUN-qs)."""
    import drive_upload_plan as DP, argparse as ap_, os
    links = DP.cl.RUNS / '_links' / (a.run + '-qs')
    for ck in a.run_cks:
        dst = links / ck / 'quality-signals'; dst.mkdir(parents=True, exist_ok=True)
        for f in (PROV_STORE.parent / 'quality-signal-screenshots' / ck).glob('*.jpg'):
            t = dst / f.name
            if not t.exists(): os.symlink(f.resolve(), t)
    DP.plan(ap_.Namespace(run=a.run + '-qs', shards=4, links=str(links)))


def pangram_tab(wb, P):
    """Tab 'Pangram results' (right after ABOUT; JP, 2026-12-05): one row per paper with the Pangram AI-writing result, so the numbers can be read without opening each paper's tab."""
    ws = wb.create_sheet('Pangram results'); head = ['Paper', 'Result', 'AI-written share', 'AI-assisted share', 'Human share', 'Windows classified', 'Windows marked AI', 'Share of text classified', 'Checked (UTC)', 'First windows marked AI', 'Note']
    ws.append(head)
    for ck, tab in PAPERS:
        it = next((x for x in P[ck]['provenance'] if x['id'] == 'ai-writing'), None)
        if not it: ws.append([tab, 'Not run', None, None, None, None, None, None, '', '', 'Pangram runs only for papers whose PDF is open data; no result was stored for this paper.']); continue
        z = it.get('data') or {}; cov = z.get('coverage') or {}
        ws.append([tab, clean(it.get('result') or ''), z.get('fraction_ai'), z.get('fraction_ai_assisted') if (z.get('fraction_ai_assisted') or 0) > 1e-6 else 0, z.get('fraction_human'), cov.get('windows'), z.get('num_ai_segments'), cov.get('share_of_text_in_windows'),
                   (it.get('checked_utc') or '')[:16].replace('T', ' '), clean(' | '.join((w.get('text') or '')[:160].replace('\n', ' ') for w in (z.get('flagged_windows') or [])[:3])), clean(it.get('detail') or '')])
    SS.polish(ws); ws.freeze_panes = 'B2'
    for r in range(2, ws.max_row + 1):   # JP, 2026-12-06: every share cell gets the percent format, empty ones too, so a result written into the sheet later (by a script or an agent) shows as a percent
        for c in (3, 4, 5, 8): ws.cell(r, c).number_format = '0%'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--papers', nargs='*', help='citekey=Label pairs; default the four pilot papers'); ap.add_argument('--about', help='replaces the text of the What this is row'); ap.add_argument('--batch-about', action='store_true', help='ABOUT text for a LIVES-DP batch (not the pilot wording)'); ap.add_argument('--run', help='a LIVES-DP run id: papers come from that run, the workbook goes to runs/RUN/qs_gsheet/ and the screenshot upload is planned'); ap.add_argument('--batch', type=int, default=1); ap.add_argument('--pilot', action='store_true', help='name the workbook Pilot Batch instead of Main Batch'); ap.add_argument('--label', default=''); ap.add_argument('--link-map', help='linkmap.json of the screenshot upload (drive_upload_plan.py merge)'); ap.add_argument('--out', default=str(X.VAULT / 'pipeline/misc/evd-validation/quality-signals-table-test/LIVES - Quality appraisal, TRIPOD-LLM and Quality signals tables - 2026-11-28 - four pilot papers.xlsx')); a = ap.parse_args()
    global PAPERS
    if a.run: a.batch_about = True; a.out, a.run_cks = run_setup(a)
    if a.papers: PAPERS = [tuple(x.split('=', 1)) for x in a.papers]   # --papers citekey=Label ... (JP, 2026-12-05: any batch, not only the four pilot papers)
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    about = [('Key', 'What it says'), ('What this is', 'The three tables that an SRC page carries, generated for the four pilot papers on 2026-11-28 (12 tabs: Quality appraisal, TRIPOD-LLM and Quality signals for each paper). Nothing here is in the vault or the LIVES app yet.'),
             ('Quality appraisal and TRIPOD-LLM', 'Rated by the models in the 27 Nov run (one Neon rater with a Sol fallback), not the new two-rater setting. Quotes and printed page numbers are in the Evidence column; S-keys such as [S-07] match across the three tabs of one paper.'),
             ('Quality signals', 'Quality appraisal (11 rows) and TRIPOD-LLM (8 rows) values are copied unchanged. Prompt Engineering is a rule on TRIPOD 9a and 6c: Level 1 none, Level 2 some, Level 3 extensive. Seven rows were rated by the models. Live-link, FAIR and statistics rows come from scripts.'),
             ('Caution', 'Sample Size Justification still shows the old power-analysis value. Nothing here has been checked by a person.'),
             ('Live links', 'Links were opened on 2026-11-28 (code, dataset, registration or protocol). A paper with no such link in its main text shows "No link in the paper".'),
             ('Your columns', 'The two yellow columns (JP agrees, JP note) are yours; the script never overwrites them.'),
             ('Source', 'pipeline/scripts/signals_table_to_gsheet.py; table code src_sections.py (quality_table, tripod_table, signals_table)')]
    if a.batch_about:
        about = [('Key', 'What it says'), ('What this is', a.about or 'The three tables that an SRC page carries (Quality appraisal, TRIPOD-LLM, Quality signals) for one LIVES-DP batch. Nothing here is in the vault or the LIVES app yet.'),
                 ('Quality appraisal, TRIPOD-LLM and rated signal rows', 'Each row was rated by two models (Gemini 4 Neon and Claude Opus 5.5) with a quote and its PDF page. Differences were decided by a third model. The rating columns show what each rater said and whether they agree. S-keys such as [S-07] match across the tabs of one paper.'),
                 ('Checker scores (Sol, Perplexity, Liquid, Baseten)', 'Four other models each scored how well the quote supports the rating, from 0 (does not support) to 1 (clearly supports). A score under 0.5 is shaded red: that checker doubts the quote. A blank means that checker did not score the row (script rows have no quote). These scores are clues for you, not verdicts.'),
                 ('Screenshots', 'The two screenshot columns link to the page crop each rater quoted, in the Drive folder "Screenshots - Quality signals" next to this sheet. A file name instead of a link means the screenshot was not uploaded yet.'),
                 ('Scripted rows', 'Live-link, FAIR, howfairis, statistics and Pangram rows come from scripts, not models. Pangram (pangram-4) runs only for open-data papers; a flag is a clue for a person, not proof.'),
                 ('Your columns', 'The two yellow columns (JP agrees, JP note) are yours; the script never overwrites them.'),
                 ('Source', 'pipeline/scripts/signals_table_to_gsheet.py --run (built automatically after the quality signals export); table code src_sections.py')]
    elif a.about: about = [(k, a.about if k == 'What this is' else v) for k, v in about]
    for r in about: ab.append(r)
    SS.polish_about(ab, key_width=30, text_width=88)
    linkmap = json.load(open(a.link_map)) if a.link_map else None
    P = json.load(open(PROV_STORE))['papers']
    pangram_tab(wb, P)
    for ck, tab in PAPERS:
        tb = tables_for(ck); sigs = P[ck]['signals']
        for kind, name, head in KINDS:
            ws = wb.create_sheet(f'{name} {tab}'); ws.append(head + EXTRA + ['JP agrees (yes/no)', 'JP note'])
            for r in tb[kind]: ws.append(r + extra_cells(sigs.get(sid_of(r, tb['keys'])), ck, linkmap) + ['', ''])
            n0 = len(head) + 1; SS.polish(ws, jp_from=n0 + len(EXTRA), image_cols=()); ws.freeze_panes = 'B2'
            for r in range(2, ws.max_row + 1):   # a checker score under 0.5 means that checker doubts the quote supports the rating
                for c in range(n0 + 3, n0 + 7):
                    v = ws.cell(r, c).value
                    if isinstance(v, (int, float)) and v < 0.5: ws.cell(r, c).fill = PatternFill('solid', fgColor='F8D7DA')
            col = get_column_letter(n0 + len(EXTRA)); dv = DataValidation(type='list', formula1='"yes,no"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{col}2:{col}{ws.max_row}')
    wb.save(a.out); print('saved', a.out)
    if a.run and not a.link_map: plan_screenshots(a)
    print([(ws.title, ws.max_row - 1) for ws in wb])


if __name__ == '__main__': main()
