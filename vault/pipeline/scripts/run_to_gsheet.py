#!/usr/bin/env python3
"""Build the step-by-step review workbook for one runner batch (JP, 2026-11-25): a human follows each paper from extraction to checks and adds ground-truth labels.
  python3 run_to_gsheet.py RUN_ID [--out FILE]          writes pipeline/runs/<run>/review.xlsx (local; upload it to Google Sheets with the Drive connector)
  --max-bytes N (default 6500000)  rebuild with smaller pictures (80%, 60%, 45%, 35% width; JPEG quality 62, 50, 40), then leave out finding crops, until the file fits the Drive connector's 7 MB limit
  --link-images DIR                writes the pictures to files in DIR and puts an 'open screenshot' link (a Drive placeholder URL) in each cell; upload DIR to Drive and replace the placeholder (IMAGE() would need public URLs)
Summary tabs (Papers, TRIPOD-LLM summary, Quality signals run summary and votes, Verification summary, Metrics, Time per stage and others) use Google Sheets formulas that point at the data tabs; a header hover note says which cells are values and why.
Tabs: ABOUT (how to read it), Papers, Findings (one row per extracted finding, with every check and JP's label columns), Checks (one row per quoted span), Rechecks
(Neon vs Sol vs Opus for the flagged findings), Checks (decision models, Sol vision, Opus), Drafts and debate, Quality signals (raw and vote), Calls and cost; see Review-sheets-spec.md."""
import argparse, hashlib, json, re, shutil, sys, tempfile
from PIL import Image as PILImage
from openpyxl.drawing.image import Image as XlImage
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.comments import Comment
import column_notes as CN, about_steps as AS
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
sys.path.insert(0, str(Path(__file__).resolve().parent)); import call_logger as cl, sheet_style as SS, config as C
HDR = Font(bold=True, color='FFFFFF'); FILL = PatternFill('solid', fgColor='2F5D3A'); JP = PatternFill('solid', fgColor='FFF2CC'); WRAP = Alignment(wrap_text=True, vertical='top')
def nums(f): return '; '.join(f"{n.get('label', '')}: {n.get('value', '')}{n.get('unit', '')} (p. {n.get('printed_page', '')}, {n.get('table_or_figure', '')} {n.get('row', '')} {n.get('column', '')})".strip() for n in f.get('numbers', []))
# Picture settings for the build in progress (build_workbook sets them): scale = share of the nominal width, quality = JPEG quality, drop = picture kinds left out
# ('finding' = crops and pages of whole findings, 'qsraw' = the boxed quote pictures in the raw-ratings tab, which repeat the QS tabs), link_dir = write files instead of embedding.
IMG = {'scale': 0.8, 'quality': 62, 'drop': set(), 'link_dir': None, 'link_map': {}, 'dropped': 0, 'linked': 0}
SIZE_STEPS = [(0.8, 62), (0.6, 50), (0.45, 40), (0.35, 40)]   # (width scale, JPEG quality), tried in this order until the file fits
DRIVE_PLACEHOLDER = 'https://drive.google.com/PASTE-THE-DRIVE-FOLDER-LINK-HERE'
def put_image(ws, d, row, col, path, width, thumbs, kind='quote'):
    """Place a (downsized) JPEG in a cell of the sheet and grow the row to fit it. Google Sheets keeps these as pictures sitting in the cell.
    kind 'finding' or 'qsraw' pictures can be left out to fit the upload limit; with IMG['link_dir'] the picture goes to a file and the cell gets an 'open screenshot' link."""
    if not path or not Path(path).exists(): return 0
    if kind in IMG['drop']: ws.cell(row, col).value = 'screenshot left out (upload size limit)'; IMG['dropped'] += 1; return 0
    thumbs.mkdir(exist_ok=True); link = IMG['link_dir']
    if link:   # linked mode (JP, 2026-11-27): the original file, full size, in <paper>/<folder>/<file> under the link folder; the cell links to its Drive URL (from --link-map) or to a placeholder
        pp = Path(path); rel = f'{pp.parent.parent.name}/{pp.parent.name}/{pp.name}'; dst = Path(link) / rel; dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists(): shutil.copy2(pp, dst)
        ws.cell(row, col).value = f'=HYPERLINK("{IMG["link_map"].get(rel, DRIVE_PLACEHOLDER + "/" + rel)}","open screenshot")'; IMG['linked'] += 1; return 0
    name = Path(path).parent.parent.name[:12] + '_' + Path(path).stem + '_' + hashlib.md5(str(path).encode()).hexdigest()[:6] + '.jpg'
    out = thumbs / name
    im = PILImage.open(path).convert('RGB'); width = min(int(width * IMG['scale']), int(520 * im.width / im.height))   # never taller than the tallest row Sheets allows (about 400 pt), or it spills into the next row
    im = im.resize((width, max(1, int(im.height * width / im.width))), PILImage.LANCZOS); im.save(out, quality=IMG['quality'], optimize=True)
    x = XlImage(str(out)); x.anchor = f'{get_column_letter(col)}{row}'; ws.add_image(x)
    ws.column_dimensions[get_column_letter(col)].width = width / 7 + 1
    h = im.height * 0.75 + 4
    if (ws.row_dimensions[row].height or 0) < h: ws.row_dimensions[row].height = min(h, 400)
    return h


def first(globs):
    for g_ in globs:
        for p_ in sorted(g_[0].glob(g_[1])): return p_
    return None


_CTRL = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f]')


def about_models_and_tools(M):
    """Rows for the ABOUT tab: every model by job, with developer, country, how it runs and price, the decision and embedding models, and every Python package and tool (JP, 2026-11-26: name them, do not be vague)."""
    import importlib.metadata as md, platform, re as _re
    import decision_models as _dm
    MO = C.MODELS; R_ = C.ROLES
    def desc(mid):
        m = MO.get(mid, {}); price = f"${m.get('price_in')} in / ${m.get('price_out')} out per million tokens" if m.get('price_in') is not None else 'price not listed'
        return f"{m.get('display', mid)} (id {mid}; {m.get('developer', '?')}, {m.get('country', '?')}; {'hosted API' if m.get('runs') == 'api' else 'runs locally'}; {price})"
    def role(x): return desc(x['model']) + (f", effort {x['effort']}" if x.get('effort') else '') if isinstance(x, dict) else desc(x)
    rows = [('MODELS AND TOOLS', 'Every model and package this pipeline uses. Prices are list prices recorded in pipeline/config/models.json with their source and date.'),
            ('Extraction (picost stage)', role(R_['extract'])), ('Second reading of flagged findings (recheck)', role(R_['recheck'])), ('Adjudication when readers disagree', role(R_['adjudicate'])),
            ('Screenshot check of every finding (checks stage)', role(R_['vision_check'])), ('Dispute between decision models and screenshot check', role(R_['vision_dispute'])), *([('Tie-break between drafts', role(R_['tiebreak']))] if R_.get('tiebreak') else []),
            ('Quote reading', role(R_['quote_check']) + ' (reads a screenshot of every quote against its text; the quote_check stage)'), ('EVD rework when a decision-model score is below 0.60', role(R_['evd_rework']) + (f", effort {R_['evd_rework_effort']}" if R_.get('evd_rework_effort') and not isinstance(R_['evd_rework'], dict) else '')),
            ('EVD, QUE, CLM, CVT drafting authors', '; '.join(role(a) for a in R_['authors'])), *([('Critique', '; '.join(role(a) for a in R_['critics']) + ' (critiques the first drafts and revises)')] if R_.get('critics') else []), *([('Drafting voters', '; '.join(role(a) for a in R_['voters']))] if R_.get('voters') else []),
            ('Node-detail check', '; '.join(role(a) for a in (R_.get('node_check') or R_['authors'])) + ' (checks the details of each EVD, CLM and CVT; a model that did not write the node when there is a choice)'),
            ('Quality-signal raters', '; '.join(role(a) for a in R_['raters'])),
            *([('Quality-signal fallback rater', role(R_['qs_fallback']) + ' (rates again the rows on which the first rater reported low confidence; if it is also low, the row is marked needs_human for you)')] if R_.get('qs_fallback') else []),
            *([('Quality-signal adjudicator', role(R_['qs_adjudicator']) + ' (used only with exactly two raters)')] if len(R_['raters']) == 2 else []),
            ('Verification judge', role(R_.get('verify_judge') or R_['quote_check']) + ' (judges an item unless all three decision models agree; it judges the items that Neon produced: PIRD-OT slots, quotes, QUE, CLM, CVT, and quality ratings that Neon made)'),
            *([('Verification judge, second', role(R_['verify_judge_alt']) + ' (judges the quality ratings that the first judge made, so that no model judges its own work)')] if R_.get('verify_judge_alt') else []),
            ('Decision model 1', desc(_dm.MODELS['perplexity']) + '. Text only. Scores every verification item and every EVD check.'),
            ('Decision model 2', desc(_dm.MODELS['liquid']) + '. Reads text and images (up to 8 per request). Scores every verification item and EVD check; looks for the digits of each quote and for missing statement numbers on screenshots. Replaced d1-ultra on 2026-11-26; d1.3-ultra replaces d1.2-ultra when the API accepts that id (HTTP 404 on 2026-11-27).'),
            ('Decision model 3', desc(_dm.MODELS['baseten']) + '. Text only (it cannot read screenshots, so it abstains on items scored from a screenshot). Votes on every text item since 2026-11-27 evening; before that it was a shadow scorer.'),
            ('Embedding models (local)', '; '.join(e['name'] for e in C.EMBEDDING) + '. EmbeddingGemma 2 clusters research questions for the Question groups tab; the others are used in screening.'),
            ('Grouping', role(R_['grouping']) + ' (groups and nests the questions, claims, evidence and caveats; EmbeddingGemma 2 finds the candidates first)' if R_.get('grouping') else 'not set'),
            ('Classifier of sampled revisions', role(R_['classifier']) + ' (sorts the sampled revisions to note into kinds; optional, run only on request)' if R_.get('classifier') else 'not set')]
    pk = []
    for fn in ('requirements.txt', 'requirements-screening.txt'):
        f = C.VAULT / 'pipeline' / fn
        if f.exists():
            for line in f.read_text(encoding='utf-8').splitlines():
                mm = _re.match(r'^([A-Za-z0-9_.\-]+)\s*(?:==|>=)\s*([\w.]+)', line.strip())
                if mm:
                    try: inst = md.version(mm.group(1))
                    except Exception: inst = 'not installed here'
                    pk.append(f"{mm.group(1)} {mm.group(2)} (installed: {inst})")
    rows.append(('Python packages', f"Python {platform.python_version()}; " + '; '.join(dict.fromkeys(pk))))
    rows.append(('Table parsers (exploratory, tables only)', 'Marker (marker-pdf) and MinerU are being tested for reading table cells only, on the 27 seed papers, against PyMuPDF find_tables (results: pipeline/misc/evd-validation/table-parsers/RESULTS.md). They are installed in a separate virtual environment, run without any LLM mode, and are not part of the pipeline. PyMuPDF stays the tool for quote text, word boxes and page crops.'))
    rows.append(('LIVES style menu (Apps Script)', 'A menu called "LIVES style" is added to a sheet only after the script is pasted into that sheet (Extensions > Apps Script > paste pipeline/apps-script/LivesStyle.gs > Save > reload the sheet > allow once). A script belongs to one spreadsheet, so every newly uploaded review sheet needs it pasted again.'))
    rows.append(('Other tools', 'PyMuPDF (reads PDF text, locates quotes, draws highlights, crops screenshots); Pillow (images); openpyxl (builds this workbook); requests (decision-model APIs); Google Drive and Google Sheets connectors (upload); Apps Script macros (pipeline/apps-script/LivesStyle.gs); git and the GitHub CLI (cdromcom/living-evidence-synthesis); Obsidian with the discourse-graph plugin (the vault); the LIVES web app on Vercel; citekey_resolver.py (finds each paper\'s vault citekey, DOI and arXiv id through the vault, arXiv, DataCite, OpenAlex and Crossref, and makes a new key with the vault convention for a paper the vault does not have); the provenance checks (OpenAlex with an API key, Crossref, OpenCitations, DOAJ, PubPeer, link checks) and Pangram (AI-writing check, once per paper).'))
    return rows


NUMBERS_JP_T = 'Numbers for JP (EVD)'
NUMBERS_JP_HDR = ['Paper', 'EVD finding', 'Number', 'Check', 'Table or figure', 'PDF page', 'Row', 'Column', 'Neon read', 'Neon match', 'Why not confirmed',
                  'EVD statement (first 200 characters)', 'Crop images', 'Crop (image)', 'JP: number correct?', 'JP: note']
NUMBERS_JP_CHOICES = ['yes, correct where named', 'yes, but in another place', 'no, wrong value', 'no, not in the paper', 'cannot tell']
CONFIRMED = ('confirmed by Neon', 'seen on screenshot')


def numbers_for_jp_rows(d, NC):
    """Rows of the Numbers for JP (EVD) tab (JP, 2026-12-12), from numbers_check.json: every image_checked number whose result is not confirmed (Neon, or
    Liquid when that reader ran), then every statement number the Liquid screenshot check did not see (result other than 'seen on screenshot'; numbers that
    stage 2 sent to the statement check because they are not table cells are among these). Each row ends with the path of the first image, for the picture column."""
    st = {}
    def statement(ck, fid):
        if ck not in st:
            f_ = d / ck / 'picost.json'; st[ck] = {f['id']: f.get('statement', '') for f in json.load(open(f_)).get('findings', [])} if f_.exists() else {}
        return str(st[ck].get(fid, ''))[:200]
    rows = []
    for x in NC.get('image_checked', []):
        if x.get('result') in CONFIRMED: continue
        imgs = x.get('images') or []
        rows.append(([x['paper'], x['finding'], str(x.get('value', '')), f"table or figure image ({'Neon' if 'neon' in str(x.get('reader', '')) else 'Liquid'})", x.get('table_or_figure') or '', x.get('pdf_page') or '',
                      x.get('row') or '', x.get('column') or '', x.get('transcribed') or '', str(x.get('match', '')), x.get('why') or x.get('result') or '', statement(x['paper'], x['finding']),
                      ', '.join(Path(i).name for i in imgs), '', '', ''], imgs[0] if imgs else None))
    for x in NC.get('flagged', []):
        rer = {t for y in x.get('statement_check_numbers') or [] for t in y.get('tokens', [])}
        for t_, r_ in zip(x['tokens'], x['result']):
            if r_ == 'seen on screenshot': continue
            imgs = x.get('images') or []
            rows.append(([x['paper'], x['id'], t_, 'statement number on screenshots (Liquid)' + (' (not a table cell: sent from the image check)' if t_ in rer else ''), '', ', '.join(map(str, x.get('pages', []))),
                          '', '', '', '', r_, statement(x['paper'], x['id']), ', '.join(Path(i).name for i in imgs), '', '', ''], imgs[0] if imgs else None))
    return rows


def numbers_for_jp_tab(wb, d, NC, tab, thumbs):
    """Builds the Numbers for JP (EVD) tab with the column notes of config/column_notes.json (by_sheet 'Numbers for JP*'), the house style (sheet_style.polish
    through tab), a picture or an 'open screenshot' link (--link-images / --link-map) in Crop (image), and JP's two input columns: a dropdown and a note."""
    rows = numbers_for_jp_rows(d, NC)
    if not rows: return None
    H = NUMBERS_JP_HDR; ic = H.index('Crop (image)') + 1; jp = H.index('JP: number correct?') + 1
    ws = tab(NUMBERS_JP_T, H, [r for r, _ in rows], [30, 8, 10, 24, 16, 8, 24, 24, 20, 10, 40, 60, 30, 40, 22, 30], jp_from=jp, img=(ic,))
    for c_ in range(1, len(H) + 1):   # this tab's own notes (config/column_notes.json) win over the general ones
        t_ = SS.note_for(NUMBERS_JP_T, H[c_ - 1])
        if t_: cm = Comment(t_, 'LIVES pipeline'); cm.width = 340; cm.height = 40 + 18 * (len(t_) // 48 + 1); ws.cell(1, c_).comment = cm
    for i, (_, img) in enumerate(rows, 2): put_image(ws, d, i, ic, img, 420, thumbs, 'finding')
    if 'Lists' not in wb.sheetnames:
        ls = wb.create_sheet('Lists'); ls.append(['JP: number correct? (choices)']); ls.cell(1, 1).comment = Comment('The choices of the JP: number correct? dropdown in the Numbers for JP (EVD) tab.', 'LIVES pipeline')
        for ch in NUMBERS_JP_CHOICES: ls.append([ch])
        ls.column_dimensions['A'].width = 34
    dv = DataValidation(type='list', formula1=f"=Lists!$A$2:$A${len(NUMBERS_JP_CHOICES) + 1}", allow_blank=True); ws.add_data_validation(dv)
    dv.add(f'{get_column_letter(jp)}2:{get_column_letter(jp)}{ws.max_row}'); ws.auto_filter.ref = ws.dimensions
    return ws


def _build(a, out, thumbs, scale, quality, drop, link_dir):
    """One build of the workbook with the given picture settings (see build_workbook). Reads the run folder, writes nothing into it."""
    IMG.update(scale=scale, quality=quality, drop=set(drop), link_dir=link_dir, dropped=0, linked=0)
    d = cl.RUNS / a.run; M = json.load(open(d / 'manifest.json')); wb = Workbook(); wb.remove(wb.active); TB = {}   # TB: per tab, its header list and last row, so that summary formulas can point at the data tabs
    def lowq(d):
        a = [x for k, x in (d or {}).items() if not str(k).startswith('_') and isinstance(x, (int, float))]
        return round(min(a), 3) if a else ''
    def tab(title, header, rows, widths, jp_from=None, img=(), notes=None, fmts=None):
        """notes: {header: extra hover text} (how a formula column is computed, or why a column is values and not formulas). fmts: {header: number format} for columns that hold formulas."""
        ws = wb.create_sheet(title); ws.append(header)
        for ci_, h_ in enumerate(header, 1):   # hover note on every column header, written for readers outside the project (column_notes.py)
            n_ = CN.note_for(title, h_)
            if notes and h_ in notes: n_ = (n_ + '\n\n' if n_ else '') + notes[h_]
            if n_: c_ = Comment(n_, 'LIVES pipeline'); c_.width = 340; c_.height = 40 + 18 * (len(n_) // 48 + 1); ws.cell(1, ci_).comment = c_
        for r in rows: ws.append([_CTRL.sub('', x) if isinstance(x, str) and not x.startswith('=') else x for x in r])   # control characters in a quote would make openpyxl refuse the cell
        SS.polish(ws, jp_from=jp_from, image_cols=img); ws.freeze_panes = 'C2'; TB[ws.title] = {'hdr': list(header), 'n': ws.max_row}
        for h_, f_ in (fmts or {}).items():
            for r_ in range(2, ws.max_row + 1): ws.cell(r_, header.index(h_) + 1).number_format = f_
        return ws
    def sq(t): return "'" + t.replace("'", "''") + "'"
    def rg(t, h):
        """Absolute range of the data cells of column h in tab t, for a formula (the sheet name is quoted)."""
        info = TB[t]; L = get_column_letter(info['hdr'].index(h) + 1); return f"{sq(t)}!${L}$2:${L}${max(info['n'], 2)}"
    def crit(k):
        """COUNTIF criterion for an exact text match (wildcard characters in the text are escaped)."""
        return '"=' + str(k).replace('~', '~~').replace('*', '~*').replace('?', '~?').replace('"', '""') + '"'
    def cnt(t, h, k):   # number of rows of tab t whose column h equals k (blank when k is None or empty)
        return f'COUNTBLANK({rg(t, h)})' if k in (None, '') else f'COUNTIF({rg(t, h)},{crit(k)})'
    def has(t): return t in TB
    ab = wb.create_sheet('ABOUT'); ab.column_dimensions['A'].width = 26; ab.column_dimensions['B'].width = 80
    pq = C.PIPE.get('project_question', ''); about_imgs = []   # ABOUT: A = step id, B = bold goal phrase then explanation, C = a real example from this run (text, or a picture on the row below the text)
    RR = C.ROLES; cascade = len(RR['raters']) == 1 and RR.get('qs_fallback') and not C.PIPE.get('quality_signals', {}).get('max_accuracy')
    def rt(lead, rest):
        """Cell text whose first phrase (the task or goal) is bold. openpyxl writes it as rich text runs; Google Sheets keeps bold runs when it imports an xlsx."""
        f_ = dict(rFont=SS.FONT_BODY, sz=SS.SIZE, color=SS.INK)
        return CellRichText(TextBlock(InlineFont(b=True, **f_), lead), TextBlock(InlineFont(**f_), ' ' + _CTRL.sub('', rest))) if rest else CellRichText(TextBlock(InlineFont(b=True, **f_), lead))
    def arow(k, lead, rest, ex_text='', img=None):
        ab.append([k, rt(lead, rest), _CTRL.sub('', ex_text) if ex_text else None])
        if img and Path(img[0]).exists():   # the picture goes on the next row so that it does not cover the example text
            ab.append(['', rt('Picture for ' + k + ':', 'the highlighted image behind the example above.'), None]); about_imgs.append((ab.max_row, img))
    img_txt = (" Screenshots are not embedded: each cell has an 'open screenshot' link to the full-size original in the Drive folder SysRev LLMApp (LIVES) / 05 - Screenshots by run / <run> / <paper> / <kind>." + ("" if IMG['link_map'] else f" The links still point at the placeholder {DRIVE_PLACEHOLDER}; replace it after uploading.") if link_dir else
               f" Screenshots are shown at {round(scale * 100)}% of their nominal size (JPEG quality {quality}) to fit the 7 MB upload limit." + ((' Left out to fit the limit: ' + ' and '.join({'finding': 'the pictures of whole findings (Findings tab, Decision-model checks tab)', 'qsraw': 'the boxed quote pictures in the raw-ratings tab (the QS tabs show the same quotes)'}[k_] for k_ in ('finding', 'qsraw') if k_ in drop) + '.') if drop else ''))
    arow('Run', 'This workbook follows one runner batch.', f"{M['run_id']}: {M['mode']} mode, spent ${M['spent_usd']:.2f} of a ${M['cap_usd']} cap, status {M['status']}." + img_txt + (' ' + M['about_note'] if M.get('about_note') else ''), 'Column C shows a real example from this run for each step in column B (one paper and one finding per example, named in the cell).')
    arow('Project question', 'The question every finding is read against.', pq or M.get('question') or 'not given')
    for k_, lead_, rest_, t_, im_ in AS.steps(d, M): arow(k_, lead_, rest_, t_, im_)
    arow('How to review', 'Review the Findings tab first.', 'Start with the Findings tab. Sort by Flags and Tier. Yellow columns are yours: say whether the tier, statement and numbers are right, add findings that were missed, and note why.')
    arow('Flags', 'Read the flags column as reasons for a second look.', 'low_confidence: Neon says it is unsure. multi_page: the evidence is on more than one page. span_not_found and span_on_other_page: the quote is not where it should be. number_not_in_pdf_text: fewer than half of its numbers are in the PDF text. number_not_in_numbers_list: a number in the statement has no entry in the Numbers list. numbers_list_entry_without_location: a listed number has no table, figure or page. no_text_layer: scanned PDF.')
    arow('Costs', 'See what the run cost.', 'See Metrics and Calls and cost. Batch mode is about half price; the cap is a hard limit per batch.')
    for k, t in about_models_and_tools(M): arow(k, (t.split('. ')[0] + '.') if k == 'MODELS AND TOOLS' else f"{k}:", t.split('. ', 1)[1] if k == 'MODELS AND TOOLS' and '. ' in t else ('' if k == 'MODELS AND TOOLS' else t))
    prow = []; frow = []; crow = []; rrow = []; fkeys = []; ckeys = []
    drafts_cache = {}
    RAW_T = 'Quality signals (raw ratings)'; RAW_HDR = ['Paper', 'Signal', 'Rater', 'Counted in the vote', 'Rating', 'Confidence reported', 'Quote', 'Locator', 'Quote found in PDF', 'Quote highlighted and boxed in the PDF (image)']
    VOTES_T = 'Quality signals (votes)'; VOTES_HDR = ['Paper', 'Signal', 'Neon rating', 'Opus rating', 'Sol rating', 'Majority', 'Agreement', 'Quotes not found', 'Second look (yes/no)', 'JP: correct rating', 'JP: notes']
    def evd_new(ck, fid):
        cand(ck, fid); fin = ((drafts_cache.get(ck) or {}).get('finals') or {}).get('E-' + fid)
        return fin['node'].get('statement', '') if fin else ''
    def cand(ck, fid):
        """Candidate EVD wording from each model that drafted it, plus the chosen EVD (JP wants to compare who writes EVDs at the right level)."""
        if ck not in drafts_cache:
            df = d / ck / 'drafts.json'; drafts_cache[ck] = json.load(open(df)) if df.exists() else {}
        dd = drafts_cache[ck]; nid = 'E-' + fid; fin = (dd.get('finals') or {}).get(nid)
        def st(a_): x = ((dd.get('authors') or {}).get(a_, {}).get('r0', {}) or {}).get(nid, {}); return x.get('statement') or ''
        return [st('sonnet'), st('sol'), st('neon'), (fin['node'].get('statement', '') + f"  [{fin.get('author', '')}; {fin.get('how', '')}]") if fin else '', fin.get('status', '') if fin else '']
    for ck, p in M['papers'].items():
        pj = d / ck / 'picost.json'
        if not pj.exists(): prow.append([ck, Path(p['pdf']).name, p['preflight']['pages'], p.get('failed') or 'no extraction', '', '', '', '', '', '']); continue
        ps = json.load(open(pj)); fs = ps.get('findings', []); tiers = {t: sum(1 for f in fs if f.get('tier') == t) for t in ('primary', 'secondary', 'tertiary')}
        adj = {x['id']: x for x in (p.get('adjudication') or {}).get('adjudications', [])}; rc = {f['id']: f for f in (p.get('recheck') or {}).get('findings', [])}
        prow.append([ck, Path(p['pdf']).name, p['preflight']['pages'], 'ok', tiers['primary'], tiers['secondary'], tiers['tertiary'], len(p.get('flagged', [])), len(p.get('disagreements', [])), round(sum(v.get('cost_usd', 0) for v in p['stages'].values() if isinstance(v, dict)), 3)])
        for f in fs:
            fkeys.append((ck, f)); v = adj.get(f['id']); frow.append([ck, f['id'], f.get('tier', ''), f.get('tier_reason', ''), '; '.join(f.get('supports', [])), f.get('statement', ''), evd_new(ck, f['id']), f.get('P', ''), f.get('I', ''), f.get('R', ''), f.get('D', ''), __import__('pirdot').metrics_text(f), f.get('T', ''), nums(f),
                                               f.get('confidence', ''), ', '.join(f.get('flags', [])), 'yes' if f['id'] in p.get('flagged', []) else 'no', ('different' if f['id'] in p.get('disagreements', []) else 'agrees') if f['id'] in rc else '', v['verdict'] if v else '', '', '; '.join(f.get('answers_QUE', [])), *cand(ck, f['id']), '', '', '', '', ''])
            for k, sp in enumerate(f.get('spans', []), 1): ckeys.append((ck, f['id'], k)); crow.append([ck, f['id'], k, sp.get('text', '')[:300], sp.get('pdf_page', ''), 'yes' if sp.get('found') else 'NO', ', '.join(map(str, sp.get('pages_found', []))), len(sp.get('bbox', [])), '', ''])
            if f['id'] in rc: rrow.append([ck, f['id'], '; '.join(str(n.get('value')) for n in f.get('numbers', [])), '; '.join(str(n.get('value')) for n in rc[f['id']].get('numbers', [])), ('different' if f['id'] in p.get('disagreements', []) else 'agrees'), (adj.get(f['id']) or {}).get('verdict', ''), (adj.get(f['id']) or {}).get('reason', ''), '', ''])
    frow = [r[:20] + ['', ''] + r[20:] for r in frow]; crow = [r[:8] + [''] + r[8:] for r in crow]
    evd_hdr = 'EVD draft (chosen; new rules: 1-2 parentheses, no brackets, no all caps, F1 only)' if str(M.get('evd_rules_prompt', '')) in ('draft-nodes-v4', 'draft-nodes-v5') else 'EVD draft (chosen; drafted under the older rules, not redrafted)'
    ws = tab('Findings (EVD candidates)', ['Paper', 'Id', 'Tier', 'Why this tier', 'Supports', 'Statement (Neon)', evd_hdr, 'Population', 'Index test', 'Reference test', 'Diagnosis of interest', 'Outcome (metrics)', 'Timeframe', 'Numbers with locators', 'Confidence', 'Flags', 'Sent to recheck', 'Sol vs Neon', f'{CN.AD} verdict', 'Merged screenshot (image; shown when the evidence crosses a page break)', 'Evidence crop (image)', 'Highlighted page (image)', 'Answers question(s)', 'Candidate EVD: Sonnet 5.5', 'Candidate EVD: Sol 6.2', 'Candidate EVD: Neon (Gemini 4)', 'Chosen EVD [author; how chosen]', 'Chosen EVD status',
                      'JP: tier right? (yes/no)', 'JP: correct tier', 'JP: statement and numbers right? (yes/no)', 'JP: missed finding (describe)', 'JP: notes'], frow, [30, 6, 10, 30, 10, 60, 60, 22, 22, 22, 22, 18, 14, 50, 10, 24, 9, 10, 10, 50, 60, 50, 14, 40, 40, 40, 50, 14, 12, 12, 14, 30, 30], jp_from=29, img=(20, 21, 22))
    for i, (ck_, f_) in enumerate(fkeys, 2):
        pd = d / ck_; hl = sorted((pd / 'highlights').glob(f"{f_['id']}_s*_p*.png")); mg = (pd / 'highlights' / f_['merged_screenshot']) if f_.get('merged_screenshot') else None
        put_image(ws, d, i, 21, pd / 'crops' / f"{f_['id']}.png", 420, thumbs, 'finding'); put_image(ws, d, i, 20, mg if (mg and mg.exists()) else None, 340, thumbs, 'finding'); put_image(ws, d, i, 22, hl[0] if hl else None, 340, thumbs, 'finding')
    dv = DataValidation(type='list', formula1='"yes,no,unsure"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'AC2:AC{ws.max_row + 1}'); dv.add(f'AE2:AE{ws.max_row + 1}')
    dv2 = DataValidation(type='list', formula1='"primary,secondary,tertiary,not an EVD"', allow_blank=True); ws.add_data_validation(dv2); dv2.add(f'AD2:AD{ws.max_row + 1}'); ws.auto_filter.ref = ws.dimensions
    wsc = tab('Quote checks (EVD spans)', ['Paper', 'Finding', 'Span', 'Quoted span (verbatim)', 'Page cited', 'Found in PDF text', 'Pages where found', 'Word boxes', 'Highlighted page (image)', 'JP: quote correct? (yes/no)', 'JP: notes'], crow, [30, 8, 6, 60, 9, 10, 14, 9, 40, 14, 30], jp_from=10, img=(9,))
    for i, (ck_, fid_, k_) in enumerate(ckeys, 2):
        h_ = sorted((d / ck_ / 'highlights').glob(f'{fid_}_s{k_}_p*.png')); put_image(wsc, d, i, 9, h_[0] if h_ else None, 300, thumbs)
    tab('Rechecks (EVD findings)', ['Paper', 'Finding', 'Neon numbers', 'Sol numbers', 'Compare', f'{CN.AD} verdict (A = Neon, B = Sol)', f'{CN.AD} reason', 'JP: who is right? (Neon, Sol, neither)', 'JP: notes'], rrow, [30, 8, 40, 40, 10, 14, 60, 16, 30], jp_from=8)
    ck_rows = []; ck_crops = []; dr_rows = []; qr_rows = []; qa_rows = []; qr_crops = []
    for ck, p in M['papers'].items():
        if (d / ck / 'checks.json').exists():
            for v in json.load(open(d / ck / 'checks.json')):
                m = v['summary']['means']; ck_crops.append(v.get('crop')); ck_rows.append([ck, v['id'], v.get('tier', ''), v.get('statement', '')[:300], m.get('relevancy', ''), m.get('fidelity', ''), (m.get('numbers_in_source', m.get('quote_grounding', ''))), (m.get('table_cell_matches', m.get('table_figure_grounding', ''))), v['summary']['score'], v['summary']['spread'], '; '.join(v.get('why_vision', [])),
                                                         (v.get('sol') or {}).get('overall', ''), (v.get('sol') or {}).get('reason', ''), (v.get('opus') or {}).get('overall', ''), (v.get('opus') or {}).get('reason', ''), v.get('final', ''), '', '', '', lowq(v.get('dm_liquid_d1_ultra')), lowq(v.get('dm_liquid_d12') if 'dm_liquid_d12' in v else (v.get('dm') or {}).get('liquid')), lowq((v.get('dm') or {}).get('perplexity')), lowq((v.get('dm') or {}).get('baseten'))])
        if (d / ck / 'drafts.json').exists():
            dd = json.load(open(d / ck / 'drafts.json'))
            import que_scope as QS   # JP, 2026-11-30: which nodes connect to a primary question (shown on LIVES) and which are left out
            _ck, _e = QS.entry_for_run(M['run_id'], ck); _nodes = {k_: v_['node'] for k_, v_ in dd.get('finals', {}).items()}
            _ex = QS.explain(_nodes, ({q_: v_['tier'] for q_, v_ in _e['questions'].items()} if _e else None), confirmed=bool(_e and _e.get('confirmed_by')))
            def txt_of(x): return x.get('statement') or x.get('title') or x.get('limitation') or ''
            for nid, f in dd.get('finals', {}).items():
                n = f['node']; alts = [txt_of(dd['authors'].get(a_, {}).get('r0', {}).get(nid, {})) for a_ in ('sonnet', 'sol', 'neon')]
                cc = f.get('detail_check') or f.get('claim_check') or {}; lt = f.get('writing_rules') or f['lint']
                dr_rows.append([ck, nid, n.get('type', ''), n.get('tier', ''), _ex[nid][0], _ex[nid][1], (n.get('jp_content') or {}).get('decision', 'not yet'), f['author'], f['how'], txt_of(n), lt.get('chars', ''), 'yes' if lt.get('pass') else 'no', ', '.join(lt.get('numbers_not_on_card', [])), cc.get('overall', ''), cc.get('fix', ''), cc.get('checker', '') + (' (own draft)' if cc.get('own_draft') else ''), (f.get('dm') or {}).get('score', ''), f.get('status', ''), alts[0], alts[1], alts[2], '', '', '', ''])
        if (d / ck / 'quality_signals.json').exists():
            q = json.load(open(d / ck / 'quality_signals.json'))
            for x in q['raw']: qr_rows.append([ck, x['signal'], x['rater'], 'yes' if x['counted'] else 'benchmark only', x['rating'], x.get('confidence', ''), x['quote'][:400], x['locator'], '' if x['quote_found'] is None else (('yes, taken from the PDF' + (' (' + x['quote_source'].split('(')[1] if '(' in x.get('quote_source', '') else '') if str(x.get('quote_source', '')).startswith('anchors') else 'yes') if x['quote_found'] else 'NO: anchors not found' if str(x.get('quote_source', '')).startswith('anchors') else 'NO'), ''])
            qr_crops += [x.get('crop') for x in q['raw']]
            for x in q['aggregate']: qa_rows.append([ck, x['signal'], *[next((r_['rating'] for r_ in q['raw'] if r_['signal'] == x['signal'] and r_['rater'] == rk_), '') for rk_ in ('neon', 'opus', 'sol')], x['majority'], x['agreement'], '', 'yes' if x.get('adjudicated') else 'no', '', ''])   # one column per rater (was one cell 'neon: high, opus: low')
    if ck_rows:
        ws2 = tab('Decision-model checks (EVD)', ['Paper', 'Finding', 'Tier', 'Statement', 'Relevancy', 'Fidelity', 'Numbers found in source', 'Table cell matches', 'Score (lowest mean)', 'Spread between models', 'Why Sol looked', 'Sol vision', 'Sol reason', f'{CN.VD} (disputes only)', f'{CN.VD} reason', 'Result', 'Crop Sol looked at (image)', 'JP: is the finding right? (yes/no)', 'JP: notes', 'Liquid d1-ultra OLD: lowest question score', 'Liquid d1.2-ultra: lowest question score', 'Perplexity Decider 1.3: lowest question score', 'Baseten bison-1: lowest question score'], ck_rows, [30, 7, 10, 60, 9, 9, 9, 10, 9, 9, 30, 10, 40, 10, 40, 10, 60, 14, 30, 14, 14, 14, 14], jp_from=18, img=(17,))
        for i, cp in enumerate(ck_crops, 2): put_image(ws2, d, i, 17, cp, 440, thumbs, 'finding')
    if dr_rows: tab('Drafts (EVD, QUE, CLM, CVT)', ['Paper', 'Node', 'Type', 'Tier', 'Question tier', 'On LIVES', 'Content check (JP)', 'Winner by', 'How decided', 'Winning text', 'Chars', 'Writing rules pass', 'Numbers not on the card', 'Node-detail check', 'Fix suggested', 'Checked by', 'Decision-model score', 'Status', 'First draft: Sonnet', 'First draft: Sol', 'First draft: Neon', 'JP: best text or your own', 'JP: fidelity (yes/partly/no)', 'JP: style (good/ok/poor)', 'JP: notes'], dr_rows, [30, 8, 6, 10, 16, 28, 16, 9, 18, 70, 7, 7, 14, 10, 30, 9, 10, 18, 50, 50, 50, 40, 14, 14, 30], jp_from=22)
    try:   # JP, 2026-11-30: the links between nodes, flagged ones first, for a human expert to review
        import link_review as LRV, types as _ty2
        _lrr = LRV.rows(_ty2.SimpleNamespace(m=M, dir=d))
        if _lrr: tab('Links (review)', LRV.HEAD, [[r['run'], r['paper'], r['from'], r['from type'], r['from text'], r['link'], r['to'], r['to text'], r['reason'], r['doubt'], r['dec'].get('decision', ''), '', r['dec'].get('reason', ''), r['dec'].get('note', '')] for r in _lrr], [16, 30, 8, 8, 60, 16, 8, 60, 60, 50, 16, 14, 40, 30], jp_from=11)
    except Exception as e_: print('Links (review) tab skipped:', type(e_).__name__, str(e_)[:80])
    # ---- EVDs whose decision-model score is below the threshold: what the models saw and what they scored, for JP to suggest changes
    import re as _re
    lowrows = []
    for ck, p in M['papers'].items():
        if not ((d / ck / 'drafts.json').exists() and (d / ck / 'picost.json').exists()): continue
        dd = json.load(open(d / ck / 'drafts.json')); src = {x['id']: x for x in json.load(open(d / ck / 'picost.json')).get('findings', [])}
        for nid, f in dd.get('finals', {}).items():
            dmv = f.get('dm')
            if not dmv or dmv['score'] >= C.PIPE['checks']['dm_low']: continue
            n = f['node']; fnd = src.get(n.get('source_id'), {}); spans = ' | '.join(x.get('text', '') for x in fnd.get('spans', [])); st_ = n.get('statement', '')
            missing = sorted({t for t in _re.findall(r'\d+(?:\.\d+)?', st_) if len(t.replace('.', '')) >= 2 and t not in spans})
            m = dmv['means']; low_q = min(m, key=m.get) if m else ''
            lowrows.append([ck, nid, n.get('tier', ''), st_, m.get('fidelity', ''), (m.get('numbers_in_source', m.get('quote_grounding', ''))), dmv['score'], low_q, (f.get('detail_check') or f.get('claim_check') or {}).get('overall', 'not checked'), ', '.join(missing), len(spans), spans, nums(fnd), '', ''])
    if lowrows: tab('Low decision-model scores (EVD)', ['Paper', 'Node', 'Tier', 'Drafted EVD statement', 'Fidelity', 'Numbers found in source', 'Score (lowest)', 'Lowest question', 'Node-detail check', 'Numbers in the statement that are not in the source span', 'Source span length (characters)', 'Source span(s) the models saw', 'Numbers with locators the models saw', 'JP: suggested change', 'JP: notes'], lowrows, [30, 8, 10, 70, 9, 9, 9, 14, 12, 24, 10, 70, 50, 30, 30], jp_from=14)
    # ---- EVDs reworked by the separate frontier model (evd_rework role) after a low decision-model score
    rwrows = []
    for ck, p in M['papers'].items():
        if not (d / ck / 'drafts.json').exists(): continue
        dd = json.load(open(d / ck / 'drafts.json'))
        for nid, f in dd.get('finals', {}).items():
            rw = f.get('rework')
            if not rw: continue
            nf = [x['number'] for x in rw.get('numbers', []) if x.get('found_in') == 'nowhere']
            rwrows.append([ck, nid, rw['original'], rw['dm_before']['score'], '; '.join(f"{x['number']} ({x['found_in']})" for x in rw.get('numbers', [])), ', '.join(nf), '; '.join(rw.get('fidelity_problems', [])), rw['verdict'], rw.get('proposal', ''), '; '.join(f"{c.get('old', '')} -> {c.get('new', '')}: {c.get('reason', '')}" for c in rw.get('changes', [])) + ('' if rw.get('changes_reproduce_rewrite', True) else '  [the changes do not reproduce the proposal, so it was not applied]'), (rw.get('dm_after') or {}).get('score', ''), ('yes' if rw.get('writing_rules_after', {}).get('pass') else 'no') if rw.get('writing_rules_after') else '', 'yes' if rw.get('accepted') else 'no', rw.get('note', ''), f['status'], '', ''])
    if rwrows: tab(CN.RWT, ['Paper', 'Node', 'Original EVD statement', 'Decision-model score before', f'Where {CN.RWS} found each number', 'Numbers found nowhere', 'Fidelity problems', 'Verdict', 'Proposed correction', 'Exact changes (old -> new: reason)', 'Decision-model score after', 'Writing rules pass', 'Rewrite accepted', 'Note for the reviewer', 'Final status', 'JP: right call? (yes/no)', 'JP: notes'], rwrows, [30, 8, 60, 10, 50, 14, 50, 14, 60, 50, 10, 10, 10, 50, 26, 14, 30], jp_from=16)
    # ---- nodes that break the writing rules, with the rule named
    wrrows = []
    for ck, p in M['papers'].items():
        if not (d / ck / 'drafts.json').exists(): continue
        dd = json.load(open(d / ck / 'drafts.json'))
        for nid, f in dd.get('finals', {}).items():
            w = f.get('writing_rules') or f.get('lint') or {}
            if w.get('pass', True): continue
            n = f['node']; why = []
            if w.get('length_ok') is False: why.append(f"longer than 247 characters ({w.get('chars')})")
            if w.get('numbers_not_on_card'): why.append('numbers not on the card: ' + ', '.join(w['numbers_not_on_card']))
            if w.get('parentheses_ok') is False: why.append('more than one set of parentheses (or brackets)')
            if w.get('no_emdash') is False: why.append('contains an em dash')
            if w.get('question_ok') is False: why.append('question does not end with a question mark')
            if w.get('has_quote') is False: why.append('no quote')
            wrrows.append([ck, nid, n.get('type', ''), n.get('tier', ''), n.get('statement') or n.get('title') or n.get('limitation') or '', '; '.join(why), w.get('chars', ''), ', '.join(w.get('numbers_not_on_card', [])), '', ''])
    if wrrows: tab('Writing-rules fails (all nodes)', ['Paper', 'Node', 'Type', 'Tier', 'Text as drafted', 'Which rule failed', 'Characters', 'Numbers not on the card', 'JP: suggested change', 'JP: notes'], wrrows, [30, 8, 6, 10, 80, 40, 10, 20, 30, 30], jp_from=9)
    # ---- verification of every extracted item by the judge model (roles.verify_judge) and the two decision models, with majority vote, mean and JP's open columns
    vf = d / 'verification.json'
    if vf.exists():
        import lives_verify as VV, decision_models as _dm
        V = VV.queue_order(json.load(open(vf))); hdr = ['Paper', 'Node type', 'Node id', 'What was checked', 'Item (as extracted)', 'Screenshot (image)', f'{CN.JD} score', f'{CN.JD} reason', 'Perplexity Decider 1.3 (probability)', 'Liquid d1.2-ultra, text (probability)', 'Majority vote', 'Mean score', 'Models agreeing with the majority',
               f'{CN.JS} pass (1 or 0)', 'Perplexity pass (1 or 0)', 'Liquid d1.2-ultra text pass (1 or 0)', 'Majority pass (1 or 0)', 'Mean pass (1 or 0)', 'JP: is the extraction correct? (yes/no/unsure)', 'JP: notes', 'Truth used for scoring (formula)',
               'Liquid d1.2-ultra reading the screenshot (probability)', 'Liquid screenshot score counts as a vote? (digit comparisons on quotes only)', 'Liquid d1-ultra OLD, text (probability)', 'Liquid d1-ultra OLD pass (1 or 0)', 'Liquid d1.2-ultra screenshot pass (1 or 0)', 'Passage or quote it was checked against', 'Labeling queue (tonight)', 'Share of item words not found in the passage (CLM, CVT, QUE; 0 = every word is in the passage)', f'Before the rerun (cited pages only, or the stricter question): {CN.JD} score', 'Before the rerun: Perplexity (probability)', 'Before the rerun: Liquid d1.2-ultra text (probability)', 'Baseten bison-1, text (probability)', 'Flag for human examination (reason)', 'Judge model (the one that did not produce the item)', 'Baseten bison-1 pass (1 or 0)', 'Baseten bison-1 reading the screenshot']
        hdr = [h_.replace('Liquid d1.2-ultra', CN.LQ) for h_ in hdr]; rows_ = []; crops_ = []
        for x in V:
            sc = x['scores']; so = sc.get('sonnet'); pe = sc.get('perplexity'); li = sc.get('liquid'); old = x.get('liquid_d1_ultra'); im = sc.get('liquid_image'); imu = x.get('liquid_image_untested'); imv = im if im is not None else imu; bi = sc.get('baseten') if 'baseten' in sc else x.get('shadow_bison')   # bison-1 votes since 2026-11-27 evening (scores['baseten']); older runs kept it as a shadow score
            rows_.append([x['paper'], x['ntype'] + (' quote' if x['nid'].endswith(' quote') else ''), x['nid'], x['what'], x['text'], '', so if so is not None else '', x['reasons'].get('sonnet', ''), pe if pe is not None else '', li if li is not None else '', x['majority'], x['mean'] if x['mean'] is not None else '', x['agree'],
                          ('' if so is None or so == 0.5 else int(so >= 0.75)), ('' if pe is None else int(pe >= 0.5)), ('' if li is None else int(li >= 0.5)), {'pass': 1, 'fail': 0}.get(x['majority'], ''), ('' if x['mean'] is None else int(x['mean'] >= 0.5)), '', '', '',
                          imv if imv is not None else '', ('yes' if im is not None else (f'no: quotes without digits are read by {CN.QCD}' if imu is not None and (x['ntype'] == 'QUOTE' or x['nid'].endswith(' quote')) else ('no, untested' if imu is not None else ''))), old if old is not None else '', ('' if old is None else int(old >= 0.5)), ('' if imv is None else int(imv >= 0.5)), x.get('passage', ''), x.get('queue', ''), x.get('novel_share', ''), *[(x.get('scores_before_rerun') or {}).get(k, '') if (x.get('scores_before_rerun') or {}).get(k) is not None else '' for k in ('sonnet', 'perplexity', 'liquid')], bi if bi is not None else '', x.get('flag', ''), C.display(x['judge']) if x.get('judge') else '', ('' if bi is None else int(bi >= 0.5)), (_dm.NOT_USED_TEXT_ONLY if imv is not None else '')])
            crops_.append(x.get('crop') if not (x['ntype'] == 'PIRDOT' and not x['nid'].endswith('Population')) else None)   # the six slot rows of a finding share one screenshot: shown on the first row only
        for i, r_ in enumerate(rows_, 2): r_[20] = f'=IF(S{i}="yes",1,IF(S{i}="no",0,""))'
        wv = tab('Verification (all nodes)', hdr, rows_, [30, 10, 16, 30, 60, 50, 10, 40, 12, 12, 10, 9, 10, 9, 9, 9, 9, 9, 16, 30, 12, 16, 16, 14, 12, 12, 60, 22, 18, 14, 14, 14, 14, 40, 16, 12, 22], jp_from=19, img=(6,))
        for i, cp in enumerate(crops_, 2): put_image(wv, d, i, 6, cp, 360, thumbs)
        n = len(rows_) + 1; sn = "'Verification (all nodes)'!"
        def rng(c): return f"{sn}{c}2:{c}{n}"
        summ = []
        for label, pc, sc_c in ((f'{CN.JD} (foundation model)', 'N', 'G'), ('Perplexity Decider 1.3 (decision model)', 'O', 'I'), (f'{CN.LQ}, text (decision model)', 'P', 'J'), ('Liquid d1-ultra OLD, text (decision model, replaced)', 'Y', 'X'), (f'{CN.LQ}, reading screenshots (digit and other screenshot checks)', 'Z', 'V'), ('Baseten bison-1, text (decision model)', 'AJ', 'AG'), ('Majority vote of the voting models', 'Q', None), ('Mean score of the voting models (pass at 0.5 or more)', 'R', 'L')):
            P, T = rng(pc), rng('U')
            summ.append([label, f'=COUNT({P})', f'=IFERROR(AVERAGE({P}),"")', (f'=IFERROR(AVERAGE({rng(sc_c)}),"")' if sc_c else ''), f'=IFERROR(SUMPRODUCT(ISNUMBER({P})*ISNUMBER({rng("Q")})*({P}={rng("Q")}))/SUMPRODUCT(ISNUMBER({P})*ISNUMBER({rng("Q")})),"")',
                         f'=COUNT({T})', f'=IFERROR(SUMPRODUCT(ISNUMBER({T})*ISNUMBER({P})*({P}={T}))/SUMPRODUCT(ISNUMBER({T})*ISNUMBER({P})),"")', f'=IFERROR(COUNTIFS({P},1,{T},1)/COUNTIFS({P},1,{T},">=0"),"")', f'=IFERROR(COUNTIFS({P},1,{T},1)/COUNTIFS({T},1,{P},">=0"),"")', f'=IFERROR(COUNTIFS({P},0,{T},0)/COUNTIFS({T},0,{P},">=0"),"")'])
        tab('Verification summary', ['Verifier', 'Items scored (not abstained)', 'Share judged correct', 'Mean score', 'Agreement with the majority vote', 'Items with JP ground truth', 'Accuracy vs JP', 'Precision vs JP (of items it passed, how many JP calls correct)', 'Recall vs JP (of items JP calls correct, how many it passed)', 'Specificity vs JP (of items JP calls wrong, how many it failed)'], summ, [52, 14, 12, 10, 16, 14, 12, 22, 22, 22],
            fmts={'Share judged correct': '0.0%', 'Mean score': '0.00', 'Agreement with the majority vote': '0.0%', 'Accuracy vs JP': '0.0%', 'Precision vs JP (of items it passed, how many JP calls correct)': '0.0%', 'Recall vs JP (of items JP calls correct, how many it passed)': '0.0%', 'Specificity vs JP (of items JP calls wrong, how many it failed)': '0.0%'},
            notes={'Items scored (not abstained)': 'Formula: counts the numbers in this verifier\'s pass column of the Verification (all nodes) tab.', 'Share judged correct': 'Formula: average of the 1 or 0 pass cells of this verifier.', 'Mean score': 'Formula: average of this verifier\'s probability or score column.', 'Agreement with the majority vote': 'Formula: of the items where both this verifier and the majority vote have a pass cell, the share where the two are equal.', 'Items with JP ground truth': 'Formula: counts the items where you answered yes or no (column Truth used for scoring).', 'Accuracy vs JP': 'Formula: of the items this verifier scored and you labeled, the share where its pass cell equals your label. Empty until you label items.'})
        types = sorted({x['ntype'] + (' quote' if x['nid'].endswith(' quote') else '') for x in V}); tt = []
        for t_ in types: tt.append([t_, f'=COUNTIF({rng("B")},"{t_}")', f'=IFERROR(COUNTIFS({rng("B")},"{t_}",{rng("Q")},1)/COUNTIFS({rng("B")},"{t_}",{rng("Q")},">=0"),"")', f'=COUNTIFS({rng("B")},"{t_}",{rng("K")},"split")', f'=COUNTIFS({rng("B")},"{t_}",{rng("U")},">=0")'])
        tab('Verification by node type', ['Node type', 'Items', 'Share the majority judged correct', 'Split votes', 'Items with JP ground truth'], tt, [20, 10, 18, 12, 18], fmts={'Share the majority judged correct': '0.0%'}, notes={'Items': 'Formula: counts the rows of the Verification (all nodes) tab with this node type.', 'Share the majority judged correct': 'Formula: of the items of this type with a majority pass cell, the share that is 1.', 'Split votes': 'Formula: counts the rows of this type whose Majority vote is split.', 'Items with JP ground truth': 'Formula: counts the rows of this type where you answered yes or no.'})
    # ---- quality signals: one tab per paper (code-only checks and model ratings side by side) and a run summary with cost, time and agreement
    import qs_export as QE, signal_registry as SRG
    if qr_rows: TB[RAW_T] = {'hdr': RAW_HDR, 'n': len(qr_rows) + 1}   # the raw-ratings tab is written later; the run summary already points at it
    if QE.STORE.exists():
        store = json.load(open(QE.STORE)); qs_sum = []; calls = []; tri_sum = []
        cf_ = d / 'calls.jsonl'
        if cf_.exists():
            for l_ in open(cf_):
                try: calls.append(json.loads(l_))
                except Exception: pass
        for ck, p in M['papers'].items():
            pj_ = d / ck / 'picost.json'
            if p.get('failed') or not pj_.exists() or not (d / ck / 'quality_signals.json').exists(): continue
            meta = json.load(open(pj_)).get('paper', {}); key = SRG.resolve_citekey(ck, meta.get('title', ''), meta.get('year', ''), meta.get('doi', ''), meta.get('authors', '')) or ck; E_ = store['papers'].get(key)
            if not E_: continue
            LQ = C.display(__import__('decision_models').MODELS['liquid'])   # one column per verifier, a number in each (JP, 2026-11-27); the headers name the models in use
            hdr = ['Kind', 'Signal or check', 'Result', 'Agreement or status', 'Summary', 'Neon rating', 'Neon quote', 'Neon locator', 'Neon screenshot (image)', 'Opus rating', 'Opus quote', 'Opus locator', 'Opus screenshot (image)', 'Sol rating (fallback or third rater)',
                   'Quote check: Perplexity Decider 1.3 (score 0 to 1)', f'Quote check: {LQ} (score 0 to 1)', 'Quote check: Baseten bison-1 (score 0 to 1)', 'Quote check: judge score (0 to 1)', 'Quote check: judge model',
                   'Live-site tag (Aug 2026)', 'Matches live-site tag?', 'Code-only checks that apply', 'Source (web address)', 'Checked on (date)', 'JP: right? (yes/no/unsure)', 'JP: notes']
            H = {h_: i_ for i_, h_ in enumerate(hdr)}; NC_ = len(hdr)
            def mk(**kw):
                r_ = [''] * NC_
                for k_, v_ in kw.items(): r_[H[k_.replace('_', ' ')] if k_.replace('_', ' ') in H else H[k_]] = v_
                return r_
            rows_ = []; shots_ = []; rows_t = []; shots_t = []
            def rater(sig, nm):
                return next((r for r in sig.get('ratings', []) if r['rater'] == nm), None)
            def vscores(sig):
                """Numbers for the five verifier columns: Perplexity, Liquid, bison-1, judge score, judge model name. Runs exported before 2026-11-27 evening have only the list of checks: split it by model name."""
                v_ = sig.get('verifier_scores')
                if v_: return v_
                out = {'judge': None, 'judge_model': '', 'perplexity': None, 'liquid': None, 'baseten': None}
                for c_ in sig.get('checks', []):
                    nm_ = c_['verifier']; k_ = 'perplexity' if nm_.startswith('Perplexity') else 'liquid' if nm_.startswith('Liquid') else 'baseten' if nm_.startswith('Baseten') else 'judge'
                    out[k_] = c_['score']
                    if k_ == 'judge': out['judge_model'] = nm_
                return out
            def qcell(r_): return (r_['quote'], r_['locator']) if r_ else ('', '')
            for it in E_.get('provenance', []):
                if it['id'].startswith('link-') and it['status'] != 'flag': continue   # the 'links' row sums up the others; only links with a problem get their own row
                rows_.append(mk(Kind='Code-only check', **{'Signal or check': it['label'], 'Result': it['result'], 'Agreement or status': it['status'], 'Summary': it.get('detail', ''), 'Code-only checks that apply': it['tool'], 'Source (web address)': it.get('url', ''), 'Checked on (date)': str(it.get('checked_utc', ''))[:10]})); shots_.append((None, None))
            for sid, sig in E_.get('signals', {}).items():
                n_ = rater(sig, 'Gemini 4 Neon'); o_ = rater(sig, 'Claude Opus 5.5'); s_ = rater(sig, 'GPT-6.2 Sol'); vs_ = vscores(sig) if sig.get('checks') or sig.get('verifier_scores') else {}
                tools_ = ', '.join(next((i['label'] for i in E_.get('provenance', []) if i['id'] == t_), t_) for t_ in sig.get('tool_checks', []))
                nq, nl = qcell(n_); oq, ol = qcell(o_)
                row_ = mk(Kind='Signal', **{'Signal or check': sig['label'], 'Result': sig['final'], 'Agreement or status': sig['agreement'], 'Summary': sig['summary'], 'Neon rating': n_['rating'] if n_ else '', 'Neon quote': nq, 'Neon locator': nl, 'Opus rating': o_['rating'] if o_ else '', 'Opus quote': oq, 'Opus locator': ol, 'Sol rating (fallback or third rater)': s_['rating'] if s_ else '',
                                            'Quote check: Perplexity Decider 1.3 (score 0 to 1)': vs_.get('perplexity') if vs_.get('perplexity') is not None else '', f'Quote check: {LQ} (score 0 to 1)': vs_.get('liquid') if vs_.get('liquid') is not None else '', 'Quote check: Baseten bison-1 (score 0 to 1)': vs_.get('baseten') if vs_.get('baseten') is not None else '',
                                            'Quote check: judge score (0 to 1)': vs_.get('judge') if vs_.get('judge') is not None else '', 'Quote check: judge model': vs_.get('judge_model') or '', 'Live-site tag (Aug 2026)': sig.get('vault_value') or '', 'Matches live-site tag?': {True: 'yes', False: 'no', None: ''}[sig.get('matches_vault')], 'Code-only checks that apply': tools_})
                (rows_t if sid.startswith('tripod-') else rows_).append(row_)
                (shots_t if sid.startswith('tripod-') else shots_).append(((QE.SHOTS / n_['screenshot']) if n_ and n_.get('screenshot') else None, (QE.SHOTS / o_['screenshot']) if o_ and o_.get('screenshot') else None))
            QW = [14, 26, 24, 14, 50, 12, 50, 24, 40, 12, 50, 24, 40, 14, 12, 12, 12, 12, 18, 16, 12, 30, 40, 12, 16, 30]; NS, OS = H['Neon screenshot (image)'] + 1, H['Opus screenshot (image)'] + 1; JPC = H['JP: right? (yes/no/unsure)'] + 1
            wq_ = tab(f"QS {ck.split('-')[0]} {meta.get('year', '')}", hdr, rows_, QW, jp_from=JPC, img=(NS, OS))
            for i_, (a_, b_) in enumerate(shots_, 2): put_image(wq_, d, i_, NS, a_, 300, thumbs); put_image(wq_, d, i_, OS, b_, 300, thumbs)
            tt_title = None
            if rows_t:   # TRIPOD-LLM reporting items: their own tab, same columns
                wt_ = tab(f"TRIPOD {ck.split('-')[0]} {meta.get('year', '')}", ['Kind', 'TRIPOD-LLM item'] + hdr[2:], rows_t, QW, jp_from=JPC, img=(NS, OS))
                for i_, (a_, b_) in enumerate(shots_t, 2): put_image(wt_, d, i_, NS, a_, 300, thumbs); put_image(wt_, d, i_, OS, b_, 300, thumbs)
                tt_title = wt_.title
            import tripod_items as TI
            fin_ = {s_: x_['final'] for s_, x_ in E_.get('signals', {}).items() if s_.startswith('tripod-')}; old_ = SRG.vault_tripod(key); new_s = TI.summary(fin_); old_s = TI.summary(old_)
            same_ = [s_ for s_ in fin_ if s_ in old_]; tri_sum.append((meta.get('title', ck)[:60], key, tt_title, new_s, old_s, sum(1 for s_ in same_ if fin_[s_] == old_[s_]), len(same_)))
            sigs_ = [x for x in E_.get('signals', {}).values() if x['ratings']]; st_ = M.get('stage_log', {}); t0_ = (st_.get('qs') or {}).get('started_utc', '')
            cost_ = {}; ends_ = []
            for c_ in calls:
                if c_.get('citekey') == ck and str(c_.get('step', '')).startswith('qs') and str(c_.get('ts_utc', '')) >= t0_: (cost_.__setitem__(c_.get('model'), cost_.get(c_.get('model'), 0) + float((re.search(r'cost_usd=([0-9.]+)', str(c_.get('notes', ''))) or [0, c_.get('cost_usd_est') or 0])[1])), ends_.append(str(c_.get('ts_utc', ''))))   # billed cost from the call note (batch mode is half the list price in cost_usd_est)
            prov_ = E_.get('provenance', []); mv_ = [x for x in sigs_ if x.get('matches_vault') is not None]
            time_rate = (st_.get('qs') or {}).get('elapsed_s') or (round((__import__('datetime').datetime.fromisoformat(max(ends_)) - __import__('datetime').datetime.fromisoformat(t0_)).total_seconds()) if ends_ and t0_ else '')
            qs_sum.append((meta.get('title', ck)[:60], key, ck, wq_.title, tt_title, sum(1 for i in prov_ if i['id'].startswith('link-') and i['status'] == 'ok'), sum(1 for i in prov_ if i['id'].startswith('link-') and i['status'] == 'unavailable'),
                           round(sum(cost_.values()), 3), '; '.join(f"{k}: ${v:.2f}" for k, v in cost_.items()), time_rate, (st_.get('qs_code_checks') or {}).get('papers', {}).get(ck, {}).get('elapsed_s', '')))
        TRI_T = 'TRIPOD-LLM summary'
        if tri_sum:
            k_ = len(tri_sum); thH, thM = f'$C${k_ + 3}', f'$C${k_ + 4}'; tr_rows = []
            for r_, (ttl, key_, tt_t, ns, os_, same_n, cmp_n) in enumerate(tri_sum, 2):
                def cc(v): return f'COUNTIF({rg(tt_t, "Result")},"{v}")' if tt_t else None
                F = lambda c, v: ('=' + cc(v)) if tt_t else ns[v]
                lvl = lambda c: f'=IF({c}{r_}="","",IF({c}{r_}>={thH},"high",IF({c}{r_}>={thM},"moderate","low")))'
                pct = lambda a, b, c_: f'=IFERROR(ROUND(100*({a}{r_}+0.5*{b}{r_})/({a}{r_}+{b}{r_}+{c_}{r_}),0),"")'
                tr_rows.append([ttl, key_, F('C', 'fully'), F('D', 'partial'), F('E', 'not-reported'), F('F', 'not-applicable'), pct('C', 'D', 'E'), lvl('G'), os_['fully'], os_['partial'], os_['not-reported'], os_['not-applicable'], pct('I', 'J', 'K'), lvl('M'), same_n, cmp_n, ('=' + cc('needs_human')) if tt_t else ns['needs_human']])
            tr_rows += [[''] * 17, ['Level thresholds (percent of applicable items): high if the share is at least', '', 75, '', '', '', '', '', '', '', '', '', '', '', '', '', ''], ['moderate if the share is at least (below that: low)', '', 50, '', '', '', '', '', '', '', '', '', '', '', '', '', '']]
            fn_ = 'Formula: counts the rows of this paper\'s TRIPOD tab whose Result cell is '
            tab(TRI_T, ['Paper', 'Vault citekey', 'New: fully reported', 'New: partial', 'New: not reported', 'New: not applicable', 'New: share reported, percent (partial counts half)', 'New: level', 'Old table: fully reported', 'Old: partial', 'Old: not reported', 'Old: not applicable', 'Old table: share reported, percent', 'Old table: level', 'New rating equals old curated rating (items)', 'Items compared', 'New: needs your judgment (needs_human)'], tr_rows, [50, 38, 10, 10, 10, 10, 16, 14, 10, 10, 10, 10, 16, 14, 16, 12, 16],
                notes={'New: fully reported': fn_ + 'fully.', 'New: partial': fn_ + 'partial.', 'New: not reported': fn_ + 'not-reported.', 'New: not applicable': fn_ + 'not-applicable.', 'New: needs your judgment (needs_human)': fn_ + 'needs_human (those rows are left out of the share).',
                       'New: share reported, percent (partial counts half)': 'Formula: 100 x (fully + 0.5 x partial) / (fully + partial + not reported), rounded to a whole percent. Not-applicable and needs_human rows are left out.', 'New: level': 'Formula: high if the share is at least the high threshold, moderate if at least the moderate threshold, otherwise low. The two thresholds are the numbers in the two rows below the table (change them and the levels change).',
                       'Old table: fully reported': 'Value, not a formula: read from the table curated earlier on the website (in the project vault), which is not a tab of this workbook, so there is nothing here to count.', 'Old: partial': 'Value, not a formula: from the curated table in the vault (see Old table: fully reported).', 'Old: not reported': 'Value, not a formula: from the curated table in the vault.', 'Old: not applicable': 'Value, not a formula: from the curated table in the vault.',
                       'Old table: share reported, percent': 'Formula: the same share as for the new ratings, computed from the four old counts in this row.', 'Old table: level': 'Formula: the same thresholds as for the new level (the two rows below the table).',
                       'New rating equals old curated rating (items)': 'Value, not a formula: the pipeline compared the new ratings with the curated table item by item; the curated ratings are not listed in this workbook.', 'Items compared': 'Value, not a formula: items rated both now and in the curated table (see the previous column).'})
        if qs_sum:
            qr_rows_ = []
            for r_, (ttl, key_, ck_, qt_, tt_t, xok, xun, cost_v, cost_by, t_rate, t_code) in enumerate(qs_sum, 2):
                TT = [t_ for t_ in (qt_, tt_t) if t_]
                S = lambda f: '+'.join(f(t_) for t_ in TT)
                rmask = lambda t_: f'({rg(t_, "Kind")}="Signal")*((({rg(t_, "Neon rating")}<>"")+({rg(t_, "Opus rating")}<>"")+({rg(t_, "Sol rating (fallback or third rater)")}<>""))>0)'   # a Signal row with a rating from at least one rater
                rated = S(lambda t_: f'SUMPRODUCT({rmask(t_)})')
                by = lambda col, v: S(lambda t_: f'SUMPRODUCT({rmask(t_)}*({rg(t_, col)}="{v}"))')
                st = lambda v: by('Agreement or status', v); rs = lambda v: by('Result', v); mt = lambda v: by('Matches live-site tag?', v)
                code = lambda v, extra: f'COUNTIFS({rg(qt_, "Kind")},"Code-only check",{rg(qt_, "Agreement or status")},"{v}")' + (f'+{extra}' if extra else '')
                qnf_ = f'COUNTIFS({rg(RAW_T, "Paper")},"{ck_}",{rg(RAW_T, "Quote found in PDF")},"NO*")' if RAW_T in TB else None
                qr_rows_.append([ttl, key_, '=' + rated, '=' + st('agree') + '+' + st('confident'), '=' + rs('no majority'), ('=' + qnf_) if qnf_ else '', '=' + mt('yes'), '=' + mt('yes') + '+' + mt('no'), '=' + code('ok', xok), '=' + code('flag', 0), '=' + code('unavailable', xun), cost_v, cost_by, t_rate, t_code, '=' + rs('needs_human'), '=' + st('fallback')])
            tab('Quality signals run summary', ['Paper', 'Vault citekey', 'Signals rated by models', 'All raters agree', 'No majority', 'Quotes not found in PDF', 'Matches live-site tag (signals)', 'Signals compared with the live-site tag', 'Code-only checks ok', 'Code-only checks flagged', 'Code-only checks unavailable', 'Rating cost USD', 'Cost by model', 'Rating time (s, batch wait included)', 'Code-only check time (s)', 'Needs your judgment (needs_human)', 'Fallback rater decided'], qr_rows_, [50, 38, 12, 12, 10, 12, 14, 14, 12, 12, 12, 10, 46, 14, 14, 16, 14],
                notes={'Signals rated by models': 'Formula: counts the Signal rows of this paper\'s QS tab and TRIPOD tab that have a rating from at least one rater (Neon, Opus or Sol). The other Signal rows are summaries of code-only checks.', 'All raters agree': 'Formula: of those rated rows, counts the ones whose Agreement or status is agree or confident.', 'No majority': 'Formula: of the rated rows, counts the ones whose Result is no majority.',
                       'Quotes not found in PDF': 'Formula: counts the rows of the Quality signals (raw ratings) tab for this paper whose Quote found in PDF cell starts with NO (every rater, counted or benchmark only).', 'Matches live-site tag (signals)': 'Formula: of the rated Signal rows, counts those whose Matches live-site tag? cell is yes.', 'Signals compared with the live-site tag': 'Formula: of the rated Signal rows, counts those whose Matches live-site tag? cell is yes or no.',
                       'Code-only checks ok': 'Formula: counts Code-only check rows with status ok in the QS tab. If the formula ends with + a number, that number is the web-link checks that are not listed one by one (only link problems get a row; the links row sums up the rest).', 'Code-only checks flagged': 'Formula: counts Code-only check rows with status flag in the QS tab (every flagged link has its own row).', 'Code-only checks unavailable': 'Formula: counts Code-only check rows with status unavailable in the QS tab. A + number at the end is the unlisted web-link checks, as for the ok column.',
                       'Needs your judgment (needs_human)': 'Formula: of the rated Signal rows, counts those whose Result is needs_human.', 'Fallback rater decided': 'Formula: of the rated Signal rows, counts those whose Agreement or status is fallback.',
                       'Rating cost USD': 'Value, not a formula: added up from the billed cost written in the notes of the call log (calls.jsonl); the Calls and cost tab shows list prices, which are twice the batch price.', 'Cost by model': 'Value, not a formula: the same billed costs split by model, from the call log.', 'Rating time (s, batch wait included)': 'Value, not a formula: from the stage log (start to last answer); it is a time measured by the runner.', 'Code-only check time (s)': 'Value, not a formula: measured by the runner.'})
    nc_f = d / 'numbers_check.json'
    if nc_f.exists():
        NC = json.load(open(nc_f)); nr = []
        for x in NC['flagged']:
            for t_, f_, c_, r_ in zip(x['tokens'], x['found'], x['control'], x['result']):   # one row per number (was one cell per finding with every number joined)
                nr.append([x['paper'], x['id'], ', '.join(map(str, x['pages'])), x['statement'], t_, round(f_, 2) if f_ is not None else '', round(c_, 2) if c_ is not None else '', r_, '', '', ''])
        tab('Numbers check (EVD findings)', ['Paper', 'Finding', 'Cited PDF pages', 'Statement (first 200 characters)', 'Number not in the text of the cited pages', 'Liquid d1.2-ultra: number appears on the screenshots (probability)', 'Control: same number with one digit changed (should be low)', 'Result', 'Screenshots looked at (image)', 'JP: are the numbers right? (yes/no)', 'JP: notes'], nr, [30, 8, 12, 60, 14, 14, 14, 24, 40, 16, 30], jp_from=10)
        numbers_for_jp_tab(wb, d, NC, tab, thumbs)
    fa_f = d / 'failure_analysis.json'
    if fa_f.exists():
        FA = json.load(open(fa_f)); fr = [[x['paper'], x['ntype'], x['nid'], f"'Verification (all nodes)' row {x['row']} (cells A{x['row']}:AB{x['row']})", x['item'], x['passage'], x['sonnet_reason'], x['who_is_right'], x['failure_type'], x['reason'], x['fix'], '', ''] for x in sorted(FA, key=lambda x: (x['ntype'], x['row']))]
        tab('Revisions to note (sampled)', ['Paper', 'Node type', 'Node id', 'Where the item is', 'Item (as extracted)', 'Passage it was checked against', f'{CN.JD} reason', 'Classifier: who is right', 'Classifier: kind of revision', 'Classifier: reason', 'Classifier: cheapest change', 'JP: is the classifier right? (yes/no)', 'JP: notes'], fr, [30, 10, 14, 34, 60, 60, 40, 16, 22, 50, 40, 16, 30], jp_from=12)
        ft = sorted({x['failure_type'] for x in FA if x['failure_type']}); nt = sorted({x['ntype'] for x in FA}); nF = len(fr) + 1; fs = "'Revisions to note (sampled)'!"
        tab('Revision kinds (sampled)', ['Node type'] + ft + ['Sampled items'], [[t_] + [f'=COUNTIFS({fs}B2:B{nF},"{t_}",{fs}I2:I{nF},"{f_}")' for f_ in ft] + [f'=COUNTIF({fs}B2:B{nF},"{t_}")'] for t_ in nt], [14] + [18] * (len(ft) + 1), notes={f_: f'Formula: counts the rows of the Revisions to note (sampled) tab with this node type and the kind {f_}.' for f_ in ft})
    if qr_rows:
        wq = tab('Quality signals (raw ratings)', RAW_HDR, qr_rows, [30, 22, 8, 12, 16, 12, 70, 24, 10, 60], img=(10,))
        for i, cp in enumerate(qr_crops, 2): put_image(wq, d, i, 10, cp, 420, thumbs, 'qsraw')
    if qa_rows:
        for i_, r_ in enumerate(qa_rows, 2): r_[7] = '=COUNTIFS(' + f"{rg(RAW_T, 'Paper')},$A{i_},{rg(RAW_T, 'Signal')},$B{i_},{rg(RAW_T, 'Counted in the vote')},\"yes\",{rg(RAW_T, 'Quote found in PDF')},\"NO*\")"
        tab(VOTES_T, VOTES_HDR, qa_rows, [30, 22, 16, 16, 16, 16, 10, 10, 10, 16, 30], jp_from=10, notes={'Quotes not found': 'Formula: the number of rows of the Quality signals (raw ratings) tab with this paper and this signal, counted in the vote, whose Quote found in PDF cell starts with NO.', 'Majority': 'A value, not a formula: the pipeline picks it by its confidence rule (the first rater stands when it is confident; otherwise the fallback rater decides), which needs the confidence column of the raw ratings and the rater order.', 'Agreement': 'A value, not a formula: a sentence written by the pipeline when it chose the rating.', })
    qg = d / 'question_groups.tsv'
    if qg.exists():   # from consolidate_questions.py: unified, nested questions proposed for JP to verify
        import csv
        rows_ = list(csv.reader(open(qg, encoding='utf-8'), delimiter='\t'))
        if len(rows_) > 1: tab('Question groups (QUE)', rows_[0], rows_[1:], [8, 10, 10, 60, 34, 8, 60, 14, 60, 14, 30], jp_from=10)
    # ---- Metrics: time, cost and accuracy according to the automatic checkers (JP's labels are added later in the yellow columns)
    # Each count, share and mean is a formula that points at the data tabs (JP, 2026-11-27); a value stays a value only where the number comes from a log or a model answer, and its hover note says so.
    import datetime as dt, collections
    def iso(x): return dt.datetime.fromisoformat(x.replace('Z', '+00:00')) if x else None
    def naive(x): return x.astimezone(dt.timezone.utc).replace(tzinfo=None) if x and x.tzinfo else x
    FIND, QC, DMC, DR, VER, RWT_ = 'Findings (EVD candidates)', 'Quote checks (EVD spans)', 'Decision-model checks (EVD)', 'Drafts (EVD, QUE, CLM, CVT)', 'Verification (all nodes)', CN.RWT
    CALLS_T = 'Calls and cost'; CALLS_HDR = ['Time (UTC)', 'Paper', 'Step', 'Model', 'Effort', 'Tokens in', 'Tokens out (incl. thinking)', 'Cost USD (list price; batch is half)', 'Notes']
    PAPERS_T = 'Papers'; PAPERS_HDR = ['Paper', 'File', 'Pages', 'Status', 'Primary findings', 'Secondary findings', 'Tertiary findings', 'Flagged', 'Disagreements', 'Cost USD']
    crows = []
    f = d / 'calls.jsonl'
    for l in (f.read_text().splitlines() if f.exists() else []):
        r = json.loads(l); t_ = r.get('ts_utc', '')[:19]
        try: t_ = dt.datetime.fromisoformat(t_)   # a real date and time, so that the Metrics formulas can subtract them
        except ValueError: pass
        crows.append([t_, r.get('citekey', ''), r.get('step', ''), r.get('model', ''), r.get('effort', ''), r.get('tokens_in'), r.get('tokens_out'), r.get('cost_usd_est'), (r.get('notes') or '')[:80]])
    TB[CALLS_T] = {'hdr': CALLS_HDR, 'n': len(crows) + 1}; TB[PAPERS_T] = {'hdr': PAPERS_HDR, 'n': len(prow) + 1}   # written below; the formulas above them already point at these two
    mrows = []; mnotes = {}   # mnotes: (row in the Metrics tab, column number) -> hover note on a value that cannot be a formula
    srows = []   # one row per stage with numbers in their own columns (was a sentence in the Metrics tab)
    VAL = 'Value, not a formula: '
    def mrow(area, metric, value, note='', of='', share='', vnote='', onote=''):
        m_ = re.fullmatch(r'(\d+) of (\d+)(?: \((\d+)%\))?', value) if isinstance(value, str) and not value.startswith('=') else None   # 'x of y (z%)' becomes three numeric cells
        if m_: value, of, share = int(m_[1]), int(m_[2]), (int(m_[3]) if m_[3] else '')
        r_ = len(mrows) + 2
        if share == '%': share = f'=IFERROR(ROUND(100*C{r_}/D{r_},0),"")'
        mrows.append([area, metric, value, of, share, note])
        if vnote: mnotes[(r_, 3)] = VAL + vnote
        if onote: mnotes[(r_, 4)] = VAL + onote
    def mcount(area, metric, counter, note='', src=None, blank=None):   # a count per category, one row each (was 'a: 3, b: 2' in one cell); src = (tab, header) makes each count a formula
        for k_, v_ in counter.most_common() or [('none', 0)]:
            if src and has(src[0]) and counter: mrow(area, f'{metric}: {k_}', '=' + cnt(src[0], src[1], '' if k_ == blank or k_ is None else k_), note)
            else: mrow(area, f'{metric}: {k_}', v_, note, vnote='counted by the pipeline; no tab lists these items.')
    sl = M['stage_log']
    if crows:
        TC = rg(CALLS_T, 'Time (UTC)'); mrow('Time and cost', 'First to last model call (minutes; wall clock, includes waiting for batches and any pause)', f'=ROUND((MAX({TC})-MIN({TC}))*1440,0)')
        mrow('Time and cost', 'Model calls logged (rows of Calls and cost)', f'=COUNTA({rg(CALLS_T, "Paper")})')
        mrow('Time and cost', 'Sum of the logged call costs (USD at list price, before the batch discount; Out of = the cap)', f'=ROUND(SUM({rg(CALLS_T, "Cost USD (list price; batch is half)")}),2)', 'Not the amount billed: calls in batch mode cost half of this, and the log covers every batch of the run.', M['cap_usd'], onote='the spending cap set for this batch.')
    mrow('Time and cost', 'Total spent this batch (USD; list prices, batch mode is half; Out of = the cap)', round(M['spent_usd'], 2), (f"Earlier batches of this run: {', '.join('$%.2f' % b['spent_usd'] for b in M.get('spent_previous_batches', []))}" if M.get('spent_previous_batches') else ''), M['cap_usd'], vnote='the runner keeps this running total in manifest.json while it pays for calls; it includes the batch discount, so it differs from the sum of the call log.', onote='the spending cap set for this batch.')
    mrow('Time and cost', 'Papers', f'=COUNTA({rg(PAPERS_T, "Paper")})')
    for k, r in sl.items():
        if isinstance(r, dict) and r.get('started') and r.get('ended'): srows.append([k, None, r.get('mode', ''), r.get('actual_usd', 0), r.get('requests', ''), (r['failed'] if isinstance(r['failed'], int) else len(r['failed'])) if r.get('failed') else 0, r.get('cutoff_retried', 0), naive(iso(r['started'])), naive(iso(r['ended']))])
    for i_, r_ in enumerate(srows, 2): r_[1] = f'=ROUND((I{i_}-H{i_})*1440,1)'
    allf = []; allq = 0; flagged = 0; dis = 0; verd = collections.Counter(); finals = collections.Counter(); nodes = collections.Counter(); how = collections.Counter(); lintp = [0, 0]; ccp = collections.Counter(); st_ = collections.Counter(); qsd = [0, 0, 0, 0, 0]; qnf = [0, 0]; tierc = collections.Counter(); flagc = collections.Counter(); spans = [0, 0]
    for ck, p in M['papers'].items():
        if (d / ck / 'picost.json').exists():
            ps = json.load(open(d / ck / 'picost.json')); allq += len(ps.get('questions', []))
            for f in ps.get('findings', []):
                tierc[f.get('tier')] += 1
                for fl in f.get('flags', []): flagc[fl] += 1
                for sp in f.get('spans', []): spans[1] += 1; spans[0] += 1 if sp.get('found') else 0
            allf += ps.get('findings', [])
        flagged += len(p.get('flagged', [])); dis += len(p.get('disagreements', [])); verd.update(a.get('verdict') for a in (p.get('adjudication') or {}).get('adjudications', []))
        if (d / ck / 'checks.json').exists():
            for v in json.load(open(d / ck / 'checks.json')): finals[v.get('final')] += 1
        if (d / ck / 'drafts.json').exists():
            dd = json.load(open(d / ck / 'drafts.json'))
            for f in dd.get('finals', {}).values():
                nodes[f['node'].get('type')] += 1; how[f['how']] += 1; lintp[1] += 1; lintp[0] += 1 if (f.get('writing_rules') or f['lint']).get('pass') else 0; st_[f.get('status')] += 1; ccp[(f.get('detail_check') or f.get('claim_check') or {}).get('overall', 'not checked')] += 1
        if (d / ck / 'quality_signals.json').exists():
            q = json.load(open(d / ck / 'quality_signals.json'))
            for x in q['aggregate']: qsd[0] += 1; qsd[1] += 0 if x.get('adjudicated') else 1; qsd[2] += 1 if x.get('adjudicated') else 0; qsd[3] += 1 if x['majority'] == 'no majority' else 0; qsd[4] += 1 if x['majority'] == 'needs_human' else 0
            for x in q['raw']:
                if x['quote_found'] is not None: qnf[1] += 1; qnf[0] += 0 if x['quote_found'] else 1
    NF = f'COUNTA({rg(FIND, "Paper")})'; FQ = f'COUNTIF({rg(FIND, "Sent to recheck")},"yes")'
    mrow('Extraction', 'Questions found (all papers, repeats kept)', allq, 'from the Abstract and Introduction; no cap', vnote='counted from the extraction output (picost.json); the questions are not listed one by one in any tab.')
    mrow('Extraction', 'Findings (all tiers)', '=' + NF, 'no cap'); [mrow('Extraction', f'Findings, {t_} tier', '=' + cnt(FIND, 'Tier', t_)) for t_ in ('primary', 'secondary', 'tertiary')]
    mrow('Extraction accuracy (PyMuPDF)', 'Quoted spans found in the PDF text', f'=COUNTIF({rg(QC, "Found in PDF text")},"yes")', '', f'=COUNTA({rg(QC, "Paper")})', '%')
    mrow('Extraction accuracy (PyMuPDF)', 'Findings flagged for a second look', '=' + FQ, '', '=' + NF, '%'); mcount('Extraction accuracy (PyMuPDF)', 'Flags raised', flagc, src=None)
    for i_ in range(len(mrows)):   # flags raised: one formula per flag name (a finding can carry several flags in one cell)
        if mrows[i_][1].startswith('Flags raised: ') and has(FIND): mrows[i_][2] = f'=COUNTIF({rg(FIND, "Flags")},"*{mrows[i_][1][len("Flags raised: "):]}*")'; mnotes.pop((i_ + 2, 3), None)
    EXA = f'Extraction accuracy ({C.short(C.ROLES["recheck"])}, {CN.AD})'
    mrow(EXA, 'Sol and Neon read a different number (Out of = findings rechecked)', f'=COUNTIF({rg(FIND, "Sol vs Neon")},"different")', '', '=' + FQ, '%')
    mcount(EXA, f'{CN.AD} verdicts (A = Neon right, B = Sol right)', verd, src=(FIND, f'{CN.AD} verdict'))
    if finals:
        mcount('Checks (decision models, Sol vision on every crop)', 'Outcomes', finals, 'cannot verify = the crop does not show enough; a person looks', src=(DMC, 'Result')); mrow('Checks (decision models, Sol vision on every crop)', 'Mean decision-model score', f'=ROUND(AVERAGE({rg(DMC, "Score (lowest mean)")}),2)')
    if nodes:
        mcount('Drafting', 'Nodes written', nodes, src=(DR, 'Type')); mcount('Drafting', 'How the winning text was chosen', how, f"only primary EVDs are critiqued and voted on; everything else is one draft by {C.short(C.ROLES['authors'][0])}", src=(DR, 'How decided'))
        mrow('Drafting accuracy (writing-rules and node-detail checks)', 'Writing-rules check pass (length, numbers on the card, plain-language grade, no em dash)', f'=COUNTIF({rg(DR, "Writing rules pass")},"yes")', '', f'=COUNTA({rg(DR, "Paper")})', '%'); mcount('Drafting accuracy (writing-rules and node-detail checks)', 'Node-detail check overall', ccp, src=(DR, 'Node-detail check'), blank='not checked'); mcount('Drafting accuracy (writing-rules and node-detail checks)', 'Status', st_, src=(DR, 'Status'))
    if qsd[0]:
        NV = f'COUNTA({rg(VOTES_T, "Paper")})'; SL = rg(VOTES_T, 'Second look (yes/no)')
        mrow('Quality signals', 'Signals rated', '=' + NV); mrow('Quality signals', 'First rater confident (high or medium), no second look' if cascade else 'Neon (High) and Opus agree', f'=COUNTIF({SL},"no")', '', '=' + NV, '%'); mrow('Quality signals', 'Sent to the fallback rater (low confidence)' if cascade else 'Sol adjudicated', f'=COUNTIF({SL},"yes")')
        mrow('Quality signals', 'Needs your judgment (needs_human)' if cascade else 'Still no majority', f'=COUNTIF({rg(VOTES_T, "Majority")},"{"needs_human" if cascade else "no majority"}")'); mrow('Quality signals', 'Quotes not found in the PDF', f'=COUNTIF({rg(RAW_T, "Quote found in PDF")},"NO*")', '', f'=COUNTIF({rg(RAW_T, "Quote found in PDF")},"yes*")+COUNTIF({rg(RAW_T, "Quote found in PDF")},"NO*")')
    if (d / 'verification.json').exists():
        import lives_verify as VV2
        vx = VV2.queue_order(json.load(open(d / 'verification.json'))); fl_ = collections.Counter(x['ntype'] for x in vx if x.get('flag')); FL = rg(VER, 'Flag for human examination (reason)'); NT = rg(VER, 'Node type')
        mrow('Verification', 'Items flagged for human examination', f'=COUNTIF({FL},"?*")', 'Flag: the judge scored the item below 0.75 or gave no answer; or Perplexity, Liquid or bison-1 scored it below 0.5 and the judge did not pass it; or the judge and the decision-model majority disagree.', f'=COUNTA({rg(VER, "Paper")})')
        for k_, v_ in fl_.most_common() or [('none', 0)]: mrow('Verification', f'Items flagged for human examination, by node type: {k_}', f'=COUNTIFS({NT},"{k_}",{FL},"?*")+COUNTIFS({NT},"{k_} quote",{FL},"?*")')   # a quote row of a claim is listed as 'CLM quote'
    rwn = collections.Counter(); rwacc = 0; before = []; after = []
    for ck in M['papers']:
        if (d / ck / 'drafts.json').exists():
            for f in json.load(open(d / ck / 'drafts.json')).get('finals', {}).values():
                rw = f.get('rework')
                if rw:
                    rwn[rw['verdict']] += 1; rwacc += 1 if rw.get('accepted') else 0; before.append(rw['dm_before']['score'])
                    if rw.get('dm_after'): after.append(rw['dm_after']['score'])
    if rwn:
        mrow(RWT_, 'EVDs with a decision-model score below 0.60 that were checked', f'=COUNTA({rg(RWT_, "Paper")})'); mcount(RWT_, 'Verdicts', rwn, 'ok = the statement stays; rewrite = a new statement was proposed; extraction_problem = a person checks the extraction', src=(RWT_, 'Verdict'))
        mrow(RWT_, 'Rewrites accepted (writing rules pass and decision-model score at least 0.60)', f'=COUNTIF({rg(RWT_, "Rewrite accepted")},"yes")'); mrow(RWT_, 'Mean decision-model score before the rewrites', f'=ROUND(AVERAGE({rg(RWT_, "Decision-model score before")}),2)'); after and mrow(RWT_, 'Mean decision-model score after the rewrites', f'=ROUND(AVERAGE({rg(RWT_, "Decision-model score after")}),2)')
    mrow('About these numbers', 'Accuracy here means agreement between automatic checkers', '', 'It is not accuracy against a person. Fill in the yellow JP columns on the other tabs and these metrics can be recomputed against your labels.')
    wm = tab('Metrics', ['Area', 'Metric', 'Value', 'Out of', 'Share (percent)', 'Note'], mrows, [38, 70, 14, 10, 12, 70], notes={'Value': 'Most cells are formulas that count or average rows in the data tabs: click a cell to see which tab and column it reads. A cell that is a plain number has its own hover note saying where the number comes from.', 'Share (percent)': 'Formula: 100 x Value / Out of, rounded to a whole percent.'})
    for (r_, c_), t_ in mnotes.items(): cm_ = Comment(t_, 'LIVES pipeline'); cm_.width = 340; cm_.height = 40 + 18 * (len(t_) // 48 + 1); wm.cell(r_, c_).comment = cm_
    if srows: tab('Time per stage', ['Stage', 'Minutes', 'Mode', 'Cost USD', 'Requests', 'Requests that did not complete', 'Requests re-run after a cut-off', 'Started (UTC)', 'Ended (UTC)'], srows, [24, 10, 10, 10, 10, 14, 14, 20, 20], fmts={'Minutes': '0.0', 'Started (UTC)': 'yyyy-mm-dd hh:mm:ss', 'Ended (UTC)': 'yyyy-mm-dd hh:mm:ss'},
                              notes={'Minutes': 'Formula: (Ended - Started) x 1440, rounded to 0.1 minute.', 'Started (UTC)': VAL + 'the start time the runner wrote in manifest.json for this stage.', 'Ended (UTC)': VAL + 'the end time the runner wrote in manifest.json for this stage.', 'Cost USD': VAL + 'the stage cost the runner recorded in manifest.json when the stage finished (billed price); the call log does not name the stage.', 'Mode': VAL + 'recorded by the runner.', 'Requests': VAL + 'recorded by the runner.', 'Requests that did not complete': VAL + 'recorded by the runner.', 'Requests re-run after a cut-off': VAL + 'recorded by the runner.'})
    tab(CALLS_T, CALLS_HDR, crows, [20, 30, 12, 20, 8, 10, 14, 14, 50], fmts={'Time (UTC)': 'yyyy-mm-dd hh:mm:ss'}, notes={'Cost USD (list price; batch is half)': VAL + 'the price the runner estimated for each call from the token counts and the list price; it is written in the call log, and sums of this column are in Metrics.'})
    if prow:   # Papers goes last (its counts read the Findings tab) and is moved back to the second place
        pr_ = []
        for i_, r_ in enumerate(prow, 2):
            if r_[3] == 'ok': r_[4:9] = [f'=COUNTIFS({rg(FIND, "Paper")},$A{i_},{rg(FIND, "Tier")},"primary")', f'=COUNTIFS({rg(FIND, "Paper")},$A{i_},{rg(FIND, "Tier")},"secondary")', f'=COUNTIFS({rg(FIND, "Paper")},$A{i_},{rg(FIND, "Tier")},"tertiary")', f'=COUNTIFS({rg(FIND, "Paper")},$A{i_},{rg(FIND, "Sent to recheck")},"yes")', f'=COUNTIFS({rg(FIND, "Paper")},$A{i_},{rg(FIND, "Sol vs Neon")},"different")']
            pr_.append(r_)
        wp = tab(PAPERS_T, PAPERS_HDR, pr_, [40, 50, 7, 12, 10, 10, 10, 9, 12, 10], notes={'Pages': VAL + 'read from the PDF file when the run started.', 'Status': VAL + 'set by the runner (ok, or why there is no extraction).', 'File': VAL + 'the PDF file name.', 'Cost USD': VAL + 'the sum of the stage costs the runner recorded for this paper in manifest.json (billed price); the call log names only some papers, so it cannot give this number.',
                                                                              'Primary findings': 'Formula: counts the rows of the Findings tab with this paper and the tier primary.', 'Secondary findings': 'Formula: counts the rows of the Findings tab with this paper and the tier secondary.', 'Tertiary findings': 'Formula: counts the rows of the Findings tab with this paper and the tier tertiary.', 'Flagged': 'Formula: counts the rows of the Findings tab with this paper whose Sent to recheck cell is yes.', 'Disagreements': 'Formula: counts the rows of the Findings tab with this paper whose Sol vs Neon cell is different.'})
        wb.move_sheet(wp, offset=-(wb.index(wp) - 1))
    SS.polish_about(ab, text_width=80, c_width=60, stripe=True)
    for r_, im_ in about_imgs: put_image(ab, d, r_, 3, im_[0], im_[1], thumbs)
    ab.column_dimensions['C'].width = 60; ab.freeze_panes = 'B1'
    if a.tripod_only:
        for ws_ in list(wb.worksheets):
            if not (ws_.title.startswith('TRIPOD') or ws_.title == 'ABOUT'): wb.remove(ws_)
    wb.save(out); print('saved', out, '| findings', len(frow), '| spans', len(crow), '| pictures', IMG['dropped'], 'left out,', IMG['linked'], 'linked')


def build_workbook(run, out=None, tripod_only=False, max_bytes=6_500_000, link_images=None, link_map=None):
    """Build the review workbook and make it fit the upload limit of the Drive connector (about 7 MB; max_bytes is the target).
    Pictures are embedded as small JPEGs. If the file is larger than max_bytes it is rebuilt with smaller pictures, in steps of width scale and JPEG quality (SIZE_STEPS: 80% q62, 60% q50, 45% q40, 35% q40).
    If it still does not fit, the pictures of whole findings are left out (the quote screenshots stay), then the boxed quote pictures of the raw-ratings tab (the QS tabs show the same quotes); the ABOUT Run row says what was reduced or left out.
    link_images=DIR: write the pictures to files in DIR and put an 'open screenshot' HYPERLINK in each cell instead (the link points at a Drive placeholder; the files must be uploaded to Drive and the placeholder replaced; =IMAGE() would need public URLs). Returns (path, bytes, scale, left out)."""
    a = argparse.Namespace(run=run, tripod_only=tripod_only); d = cl.RUNS / run
    out = out or str(d / ('review_tripod.xlsx' if tripod_only else 'review.xlsx'))
    tries = [(sc, qu, ()) for sc, qu in SIZE_STEPS] + [(sc, qu, dr) for dr in (('finding',), ('finding', 'qsraw')) for sc, qu in SIZE_STEPS]
    IMG['link_map'] = json.load(open(link_map)) if link_map else {}
    if link_images: Path(link_images).mkdir(parents=True, exist_ok=True); tries = [(1.0, 80, ())]
    for sc, qu, dr in tries:
        thumbs = Path(tempfile.mkdtemp(prefix='lives_thumbs_'))
        try: _build(a, out, thumbs, sc, qu, dr, link_images)
        finally: shutil.rmtree(thumbs, ignore_errors=True)
        size = Path(out).stat().st_size
        if size <= max_bytes or link_images: break
        print(f'  {size / 1e6:.1f} MB is over the {max_bytes / 1e6:.1f} MB target; rebuilding with smaller pictures')
    print(f'final size {size / 1e6:.2f} MB; pictures at {round(sc * 100)}% of the nominal width, JPEG quality {qu}; left out: {", ".join(dr) or "nothing"}' + ('' if size <= max_bytes or link_images else '; STILL OVER THE TARGET'))
    return out, size, sc, dr


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('run'); ap.add_argument('--out'); ap.add_argument('--tripod-only', action='store_true', help='write a workbook with the TRIPOD-LLM tabs only (a new file, so labels in an existing sheet are not touched)')
    ap.add_argument('--max-bytes', type=int, default=6_500_000, help='rebuild with smaller pictures until the file is no larger than this (the Drive connector refuses uploads over about 7 MB)')
    ap.add_argument('--link-images', metavar='DIR', help='write the pictures to files in DIR and put an "open screenshot" link (a Drive placeholder URL) in each cell instead of embedding them')
    ap.add_argument('--link-map', metavar='JSON', help='JSON map of <paper>/<folder>/<file> to the Drive URL of the uploaded original; without it the links use a placeholder')
    a = ap.parse_args()
    import timing as TM
    with TM.timed(a.run, 'sheet_build', note='tripod only' if a.tripod_only else 'review workbook'): build_workbook(a.run, a.out, a.tripod_only, a.max_bytes, a.link_images, a.link_map)
if __name__ == '__main__': main()
