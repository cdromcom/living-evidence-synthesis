#!/usr/bin/env python3
"""Combined review workbook (.xlsx, local file; JP uploads it to Google Sheets) for several LIVES-DP runs: one row per kept node (QUE, CLM, EVD, CVT that connects to a primary question; que_scope.py).

  python3 combined_review_to_gsheet.py --runs RUN [RUN ...] [--link-map FILE] [--out FILE]

Tabs: ABOUT, Run status, 'Nodes - QUE, CLM, EVD, CVT' (one row per kept node), 'Links - CLM to QUE, EVD to CLM' (one row per link between kept nodes), 'Quality signals' (rate-signals ratings, one row per paper and signal).
Screenshot cells hold an 'open screenshot' link, never a picture and never a shrunk file. The link is the Drive URL from --link-map (JSON {local file path or '<paper>/<folder>/<file>' or '<run>/<paper>/<folder>/<file>': url}),
else a URL already in the run's drive_upload/linkmap.json, else a placeholder URL that ends in <paper>/<folder>/<file>. The same keys are written to <out>.screenshots.tsv for the Drive upload.
The run folders are only read, never written. What a run has not produced yet (verification.json, quality_signals.json) leaves its columns empty; the script prints which runs lacked it.
Output goes to runs/_combined/. Reuses que_stop_data._node_info (quote, page, screenshot), que_scope (kept nodes, tiers), sheet_style (house style and header notes)."""
import argparse, csv, json, re, sys, time
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_style as SS, que_scope as QS, que_stop_data as QD

RUNS = QD.RUNS
DRIVE_PLACEHOLDER = 'https://drive.google.com/PASTE-THE-DRIVE-FOLDER-LINK-HERE'   # same placeholder as run_to_gsheet.py --link-images
ORDER = ['QUE', 'CLM', 'EVD', 'CVT']
MODEL_BY = re.compile(r'opus|sonnet|neon|sol\b|gemini|gpt|claude|liquid|perplexity|baseten|model', re.I)   # a jp_link_review 'by' that names a model, not a person
BLUE = '0B5CAD'

NODE_HEAD = ['Run', 'Paper', 'Node type', 'Node id', 'Name or statement', 'Name before restyling', 'Verbatim quote', 'PDF page', 'Section', 'Screenshot of the quote',
             'Question tier', 'Extraction tier', 'Extraction tier reason',
             'Relevancy: Perplexity', 'Relevancy: Liquid', 'Relevancy: Baseten', 'Relevancy: mean',
             'Neon check of the wording', 'Opus screenshot check', 'Sol screenshot check', 'Sol screenshot note', 'Checks agree', 'Final screenshot check',
             'Verifier: judge score', 'Verifier: Perplexity score', 'Verifier: Liquid score', 'Verifier: Baseten score', 'Verifier items passed', 'Verifier items checked',
             'JP node review', 'JP revised name', 'JP link decisions', 'Model link decisions', 'JP content check', 'JP content note']
NODE_NOTES = {
    'Run': 'The LIVES-DP run folder the node came from (folder name under pipeline/runs).',
    'Paper': 'Short paper name: first author and year.',
    'Node type': 'QUE = research question, CLM = claim, EVD = evidence finding, CVT = caveat. Only nodes that connect to a primary question are listed.',
    'Node id': 'The draft id of the node inside its paper, for example Q-Q1, C-C1, E-F3, V-V1.',
    'Name or statement': 'The current name of the node: question title (QUE), claim statement (CLM), evidence statement (EVD) or caveat text (CVT).',
    'Name before restyling': 'The first draft wording when the name was rewritten at the node name review; blank when it was not changed.',
    'Verbatim quote': 'The text copied from the paper that the node rests on. For an evidence node the quoted spans are joined with an ellipsis and cut at 700 characters.',
    'PDF page': 'PDF page number (not the printed page number) where the quote starts.',
    'Section': 'Paper section of the quote; blank for evidence nodes.',
    'Screenshot of the quote': 'Link to the full-size crop of the quote in Drive. A link that still starts with PASTE-THE-DRIVE-FOLDER-LINK-HERE means the file has not been uploaded yet. Blank means no crop exists. No picture is embedded.',
    'Question tier': 'Tier of the question (primary, secondary, tertiary) from config/que_tiers.json. For a QUE its own tier; for other nodes the best tier among the questions it connects to.',
    'Extraction tier': 'Tier the extraction model gave the evidence finding (primary, secondary and so on) in picost.json; blank for QUE, CLM and CVT.',
    'Extraction tier reason': 'The extraction model\'s one-line reason for that tier.',
    'Relevancy: Perplexity': 'How relevant the finding is to the question, from 0 to 1, as rated by Perplexity Decider 1.3 in the extraction checks (checks.json); evidence nodes only.',
    'Relevancy: Liquid': 'Same relevancy rating from 0 to 1 by the Liquid decision model; evidence nodes only.',
    'Relevancy: Baseten': 'Same relevancy rating from 0 to 1 by the Baseten bison-1 decision model; evidence nodes only.',
    'Relevancy: mean': 'Mean of the available relevancy ratings, from 0 to 1.',
    'Neon check of the wording': 'Result of the Neon (Gemini 4) check of the node text against its quote: pass or fail. Blank when it was not run.',
    'Opus screenshot check': 'Result of the Claude Opus 5.5 reading of the quote screenshot: pass or fail. Blank when Opus was not asked (it checks disputed findings only).',
    'Sol screenshot check': 'Result of the GPT-6.2 Sol reading of the quote screenshot. Evidence nodes: pass or fail for the whole finding. Other nodes: pass when the quote has the same meaning as the printed text.',
    'Sol screenshot note': 'Sol\'s reason (evidence) or the differences it found between the quote and the printed text (other nodes).',
    'Checks agree': 'yes when every available check above (Neon, Opus, Sol) gave the same result; no when they differ; blank when fewer than two were available.',
    'Final screenshot check': 'The outcome the pipeline kept after any dispute between the screenshot readers (pass or fail); evidence nodes only.',
    'Verifier: judge score': 'Mean over the node\'s verification items (the slots, the quote, the wording) of the judge model score from 0 (not supported) to 1 (supported). Blank until the run writes verification.json.',
    'Verifier: Perplexity score': 'Mean Perplexity Decider 1.3 score from 0 to 1 over the node\'s verification items. Blank until verification.json exists.',
    'Verifier: Liquid score': 'Mean Liquid decision model score from 0 to 1 over the node\'s verification items. Blank until verification.json exists.',
    'Verifier: Baseten score': 'Mean Baseten bison-1 score from 0 to 1 over the node\'s verification items (text only). Blank until verification.json exists.',
    'Verifier items passed': 'How many of the node\'s verification items the majority vote of the verifiers passed.',
    'Verifier items checked': 'How many verification items the node has (an evidence node has one per slot plus one per quote).',
    'JP node review': 'JP\'s decision at the node name review (approved or approve/disapprove from the TSV); blank when no decision is stored.',
    'JP revised name': 'Wording JP wrote to replace the name at the node name review; blank when JP kept the name.',
    'JP link decisions': 'Link decisions made by a person for this node\'s links (keep, remove or change), as target id and decision. Blank when none.',
    'Model link decisions': 'Link decisions made by a model (for example Opus 5.5) for this node\'s links, as target id and decision. A model decision is not a decision by JP.',
    'JP content check': 'JP\'s content verification decision: yes (accurate), partly or no. On 2026-12-06 JP entered a bulk yes after a spot check; a row-by-row check is planned.',
    'JP content note': 'JP\'s note with the content decision (for the bulk yes: the spot check and the planned row-by-row check).'}

LINK_HEAD = ['Run', 'Paper', 'Link type', 'From type', 'From id', 'From text', 'To type', 'To id', 'To text', 'Stance', 'Stance reason', 'Sonnet link reason', 'Sonnet doubt',
             'Opus verdict', 'Opus reason', 'Decision applied', 'Decided by', 'JP decision', 'JP note']
LINK_NOTES = {
    'Run': 'The LIVES-DP run folder the link came from.', 'Paper': 'Short paper name: first author and year.',
    'Link type': 'CLM to QUE = a claim answers a primary question; EVD to CLM = an evidence finding supports or refutes a claim. Only links between kept nodes are listed.',
    'From type': 'Node type at the start of the link: CLM or EVD.', 'From id': 'Draft id of that node (for example C-C1 or E-F3).', 'From text': 'Statement of the node at the start of the link.',
    'To type': 'Node type at the end of the link: QUE or CLM.', 'To id': 'Draft id of that node.', 'To text': 'Name or statement of the node at the end of the link.',
    'Stance': 'supports or refutes: what the start node does to the end node, as decided by the stance step (link_stance.py).',
    'Stance reason': 'The model\'s one-line reason for the stance.',
    'Sonnet link reason': 'Claude Sonnet 5.5\'s one-line reason why the two nodes are linked (link_reasons in drafts.json).',
    'Sonnet doubt': 'A doubt Sonnet raised about the link; blank when it raised none.',
    'Opus verdict': 'Claude Opus 5.5\'s verdict on the link: keep or weak (a weak link is kept but marked). Blank when Opus did not check this link.',
    'Opus reason': 'Opus\'s one-line reason for its verdict.',
    'Decision applied': 'The decision stored in drafts.json (keep, remove or change); blank when none was stored.',
    'Decided by': 'Who made the stored decision: Opus 5.5 (a model) or a person. A model decision is not a decision by JP.',
    'JP decision': 'The link decision when a person (not a model) made it: keep, remove or change. Blank means JP has not decided.',
    'JP note': 'The note stored with JP\'s decision.'}

QS_HEAD = ['Run', 'Paper', 'Signal', 'Final rating', 'Status', 'Agreement', 'Neon rating', 'Neon quote', 'Neon PDF page', 'Opus rating', 'Opus quote', 'Opus PDF page', 'Sol rating',
           'Checker: judge score', 'Checker: Perplexity score', 'Checker: Liquid score', 'Checker: Baseten score', 'Neon screenshot', 'Opus screenshot']
QS_NOTES = {
    'Run': 'The LIVES-DP run folder the rating came from.', 'Paper': 'Short paper name: first author and year.',
    'Signal': 'The quality signal or TRIPOD-LLM item rated (id as in the signal registry).',
    'Final rating': 'The rating the pipeline kept after the raters were compared (for example low-risk, some-concerns, high-risk, yes, no, or no majority).',
    'Status': 'confident = the first rater was sure; fallback = another rater decided; needs_human = a person must decide.',
    'Agreement': 'How the raters agreed (both raters agree, Sol sided with one rater, and so on).',
    'Neon rating': 'The rating given by Gemini 4 Neon.', 'Neon quote': 'The quote Neon gave to support its rating.', 'Neon PDF page': 'PDF page of the Neon quote.',
    'Opus rating': 'The rating given by Claude Opus 5.5.', 'Opus quote': 'The quote Opus gave to support its rating.', 'Opus PDF page': 'PDF page of the Opus quote.',
    'Sol rating': 'The rating given by GPT-6.2 Sol when it acted as fallback or third rater; blank when it was not asked.',
    'Checker: judge score': 'Mean score from 0 (quote does not support the rating) to 1 (clearly supports) by the judge model over this signal\'s raters. Blank until the run writes verification.json.',
    'Checker: Perplexity score': 'Same score from Perplexity Decider 1.3.', 'Checker: Liquid score': 'Same score from the Liquid decision model.', 'Checker: Baseten score': 'Same score from Baseten bison-1.',
    'Neon screenshot': 'Link to the crop of the page the Neon quote was found on. No picture is embedded.', 'Opus screenshot': 'Link to the crop of the page the Opus quote was found on. No picture is embedded.'}

STATUS_HEAD = ['Run', 'Run status', 'Papers', 'Kept QUE', 'Kept CLM', 'Kept EVD', 'Kept CVT', 'Links listed', 'verification.json', 'Papers with quality_signals.json', 'Note']
STATUS_NOTES = {
    'Run': 'The LIVES-DP run folder.', 'Run status': 'Status in the run manifest when this workbook was built (running or done).', 'Papers': 'Papers in the run that have a drafts.json.',
    'Kept QUE': 'Questions that are primary.', 'Kept CLM': 'Claims that support or refute a primary question.', 'Kept EVD': 'Evidence findings that support or refute a kept claim.', 'Kept CVT': 'Caveats that apply to a kept evidence finding.',
    'Links listed': 'Rows in the Links tab for this run.', 'verification.json': 'present = the verifier scores were read; missing = the run has not written them yet, so the verifier columns are empty.',
    'Papers with quality_signals.json': 'How many papers have rated quality signals (of all papers in the run).', 'Note': 'What was missing or unusual for this run.'}


def jload(p, default=None):
    try: return json.loads(Path(p).read_text(encoding='utf-8'))
    except Exception: return default


def tsv(p):
    p = Path(p)
    return list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t')) if p.exists() else []


def short_paper(f):
    m = re.match(r'([A-Za-z]+)-et-al-(\d{4})', f)
    return f'{m.group(1)} {m.group(2)}' if m else f


def nid_key(i):
    m = re.search(r'(\d+)', i); return (int(m.group(1)) if m else 0, i)


def text_of(n): return n.get('title') or n.get('statement') or n.get('limitation') or ''


def clean(s):
    return re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', str(s)) if s is not None else ''


def r2(x): return round(x, 2) if isinstance(x, (int, float)) else ''


def mean(v):
    v = [x for x in v if isinstance(x, (int, float))]; return round(sum(v) / len(v), 2) if v else ''


def opus_overall(txt):
    m = re.search(r'"overall"\s*:\s*"(\w+)"', txt or ''); return m.group(1) if m else ''


class Links:
    """Screenshot URLs: --link-map first, then the run's own linkmap.json, else the placeholder. Records every file for the upload list."""
    def __init__(self, link_map): self.lm = link_map or {}; self.seen = {}

    def cell(self, run, paper, shot, shot_url):
        if not shot: return ''
        p = Path(shot); rel = f'{paper}/{p.parent.name}/{p.name}'; self.seen[rel] = shot
        url = self.lm.get(shot) or self.lm.get(rel) or self.lm.get(f'{run}/{rel}') or shot_url or f'{DRIVE_PLACEHOLDER}/{rel}'
        return f'=HYPERLINK("{url}","open screenshot")'


def load_run(run, L, miss):
    """Rows for one run: (node rows, link rows, quality-signal rows, status row). Reads the run folder only."""
    d = RUNS / run; M = jload(d / 'manifest.json', {}); urls = QD._urls(run)
    ver = jload(d / 'verification.json'); verx = {}
    if ver:
        for x in ver: verx.setdefault((x['paper'], x['ntype']), []).append(x)
    else: miss.setdefault(run, []).append('verification.json')
    opus = jload(d / 'stage_checks_opus.json', {}); nr = {(r['paper'], r['id']): r for r in tsv(d / 'node_name_review.jp-approved.tsv') or tsv(d / 'node_name_review.tsv')}
    cv = {(r['paper'], r['id']): r for r in tsv(d / 'content_verification.jp-approved.tsv')}
    opn = jload(d / 'link_check_opus_new.json', {}); opo = jload(d / 'link_check_opus.json', {})
    nodes_out, links_out, qs_out = [], [], []; cnt = {t: 0 for t in ORDER}; npapers = 0; qs_have = 0; notes = []
    for f in M.get('papers', {}):
        df = d / f / 'drafts.json'
        if not df.exists(): notes.append(f'{short_paper(f)}: no drafts.json'); continue
        npapers += 1; dr = jload(df)['finals']; nodes = {i: v['node'] for i, v in dr.items()}
        ck, e = QS.entry_for_run(run, f); tiers = {q: v['tier'] for q, v in e['questions'].items()} if e and e.get('confirmed_by') else None
        if tiers is None: kept = set(nodes); notes.append(f'{short_paper(f)}: no confirmed question tiers, every node listed')
        else: kept = QS.scope(nodes, tiers)[0]
        expl = QS.explain(nodes, tiers, True) if tiers is not None else {i: ('not tiered', '') for i in nodes}
        pico = jload(d / f / 'picost.json', {}); chk = {x['id']: x for x in (jload(d / f / 'checks.json', []) or []) if x.get('ck') == f}
        finds = {x['id']: x for x in pico.get('findings', [])}; claims = {x['id']: x for x in pico.get('claims', [])}; cavs = {x['id']: x for x in pico.get('caveats', [])}; ques = {x['id']: x for x in pico.get('questions', [])}
        for nid in sorted(kept, key=lambda i: (ORDER.index(nodes[i]['type']), nid_key(i))):
            n = nodes[nid]; t = n['type']; cnt[t] += 1; sid = n.get('source_id') or nid.split('-', 1)[-1]
            try: info = QD._node_info(run, f, nid, t, urls)
            except Exception: info = {}
            ex = {'EVD': finds, 'CLM': claims, 'CVT': cavs, 'QUE': ques}[t].get(sid, {}); c = chk.get(sid, {}) if t == 'EVD' else {}
            dm = c.get('dm') or {}; rel = lambda k: (dm.get(k) or {}).get('relevancy'); relm = (c.get('summary') or {}).get('means', {}).get('relevancy')
            neon = ((dr[nid].get('detail_check') or {}).get('overall') or '')
            ov = opus.get(f'{f}__opusvis__{sid}') if t == 'EVD' else None; opus_v = opus_overall(ov.get('text')) if ov else ''
            if t == 'EVD': sol = (c.get('sol') or {}).get('overall') or ''; solnote = (c.get('sol') or {}).get('reason') or ''; fin = c.get('final') or ''
            else:
                v = ex.get('vision') or {}; sol = '' if not v else ('fail' if v.get('a_changes_meaning') else 'pass'); solnote = '; '.join(v.get('a_differences') or []) if v else ''; fin = ''
            vs = [x for x in (neon, opus_v, sol) if x]; agree = '' if len(vs) < 2 else ('yes' if len(set(vs)) == 1 else 'no')
            items = [x for ty in ((t,) if t != 'EVD' else ('PIRDOT', 'EVD')) for x in verx.get((f, ty), []) if x['nid'] == sid or x['nid'].startswith(sid + ':') or x['nid'].startswith(sid + ' quote')] if ver else []
            if ver and t == 'EVD': items += [x for x in verx.get((f, 'QUOTE'), []) if x['nid'].startswith(sid + ' quote')]
            sc = lambda k: mean([(x.get('scores') or {}).get(k) for x in items])
            passed = sum(1 for x in items if x.get('majority') == 'pass')
            jr = n.get('jp_review') or {}; nrow = nr.get((f, nid), {}); jrev = nrow.get('JP revision (wording)', '')
            jpl, mdl = [], []
            for tgt, x in (n.get('jp_link_review') or {}).items(): (mdl if MODEL_BY.search(x.get('by', '')) else jpl).append(f"{tgt} {x.get('decision', '')}" + (f" ({x['by']})" if x.get('by') and not MODEL_BY.search(x['by']) else ''))
            cr = cv.get((f, nid), {}); jc = n.get('jp_content') or {}
            cdec = cr.get('JP: content accurate? (yes / partly / no)') or {'accurate': 'yes', 'partly corrected': 'partly', 'corrected': 'no'}.get(jc.get('decision'), jc.get('decision', ''))
            cnote = cr.get('JP: note') or jc.get('note', '')
            nodes_out.append([run.split('_', 1)[-1], short_paper(f), t, nid, clean(text_of(n)), clean(nrow.get('first draft (if different)', '')), clean(info.get('quote') or n.get('quote') or n.get('original_wording') or ''), info.get('page', n.get('page', '')), info.get('section', ''),
                              L.cell(run, f, info.get('shot'), info.get('shot_url')), expl[nid][0], ex.get('tier', '') if t == 'EVD' else '', clean(ex.get('tier_reason', '')) if t == 'EVD' else '',
                              r2(rel('perplexity')), r2(rel('liquid')), r2(rel('baseten')), r2(relm), neon, opus_v, sol, clean(solnote), agree, fin,
                              sc('sonnet'), sc('perplexity'), sc('liquid'), sc('baseten'), passed if items else '', len(items) if items else '',
                              clean(jr.get('decision') or nrow.get('JP decision (approve / disapprove)', '')), clean(jrev), '; '.join(jpl), '; '.join(mdl), cdec, clean(cnote)])
        # links between kept nodes: CLM to QUE and EVD to CLM
        def link_row(frm, to, kind):
            n = nodes[frm]; ent = (n.get('jp_link_review') or {}).get(to) or (nodes[to].get('jp_link_review') or {}).get(frm) or {}
            st = (n.get('link_stance') or {}).get(to) or {}; by = ent.get('by', '')
            ov, ow = '', ''
            if MODEL_BY.search(by) and ent.get('note'):
                m = re.match(r'(?:Opus 5\.5\s+)?(\w+):\s*(.*)', ent['note'], re.S); ov, ow = (m.group(1), m.group(2)) if m else ('', ent['note'])
            if not ov:
                for src in (opn, opo):
                    lk = ((src or {}).get(f) or {}).get('links') or {}; z = lk.get(f'{to}|{frm}') or lk.get(f'{frm}|{to}')
                    if z: ov, ow = z.get('verdict', ''), z.get('why', ''); break
            person = bool(ent) and not MODEL_BY.search(by)
            return [run.split('_', 1)[-1], short_paper(f), kind, nodes[frm]['type'], frm, clean(text_of(nodes[frm])), nodes[to]['type'], to, clean(text_of(nodes[to])), st.get('stance', ''), clean(st.get('why', '')),
                    clean((n.get('link_reasons') or {}).get(to, '')), clean((n.get('link_doubts') or {}).get(to, '')), ov, clean(ow), ent.get('decision', ''), by, ent.get('decision', '') if person else '', clean(ent.get('note', '')) if person else '']
        for c in sorted((i for i in kept if nodes[i]['type'] == 'CLM'), key=nid_key):
            for q in nodes[c].get('answers_QUE') or []:
                if q in kept and q in nodes: links_out.append(link_row(c, q, 'CLM to QUE'))
            for ev in nodes[c].get('supports') or []:
                if ev in kept and ev in nodes: links_out.append(link_row(c, ev, 'EVD to CLM')); links_out[-1][3:9] = [nodes[ev]['type'], ev, clean(text_of(nodes[ev])), 'CLM', c, clean(text_of(nodes[c]))]
        qf = jload(d / f / 'quality_signals.json')
        if qf:
            qs_have += 1; raws = qf.get('raw', []); aggs = {a['signal']: a for a in qf.get('aggregate', [])}
            qv = {}
            for x in verx.get((f, 'QUALITY'), []): qv[x['nid']] = x
            for sg in sorted({r['signal'] for r in raws}):
                rr = {r['rater']: r for r in raws if r['signal'] == sg}; a = aggs.get(sg, {}); chk_ = [qv.get(f"{sg} ({k})") for k in rr]; chk_ = [x for x in chk_ if x]
                score = lambda k: mean([(x.get('scores') or {}).get(k) for x in chk_])
                def sh(k): r = rr.get(k); return L.cell(run, f, r.get('crop'), '') if r and r.get('crop') else ''
                g = lambda k, fld: clean((rr.get(k) or {}).get(fld, '')) if (rr.get(k) or {}).get(fld) is not None else ''
                qs_out.append([run.split('_', 1)[-1], short_paper(f), sg, a.get('majority', ''), a.get('status', ''), clean(a.get('agreement', '')), g('neon', 'rating'), g('neon', 'quote'), g('neon', 'pdf_page'), g('opus', 'rating'), g('opus', 'quote'), g('opus', 'pdf_page'), g('sol', 'rating'),
                               score('sonnet'), score('perplexity'), score('liquid'), score('baseten'), sh('neon'), sh('opus')])
    if qs_have < npapers: miss.setdefault(run, []).append(f'quality_signals.json ({npapers - qs_have} of {npapers} papers)')
    status = [run, M.get('status', ''), npapers, cnt['QUE'], cnt['CLM'], cnt['EVD'], cnt['CVT'], len(links_out), 'present' if ver else 'missing', f'{qs_have} of {npapers}', '; '.join(notes)]
    return nodes_out, links_out, qs_out, status


def add_tab(wb, title, head, rows, notes, jp_from=None, link_cols=(), widths=None):
    ws = wb.create_sheet(title); ws.append(head)
    for r in rows: ws.append(r)
    SS.polish(ws, jp_from=jp_from, notes=notes)
    for col, w in (widths or {}).items(): ws.column_dimensions[col].width = w
    for c in link_cols:
        for r in range(2, ws.max_row + 1):
            cell = ws.cell(r, head.index(c) + 1)
            if isinstance(cell.value, str) and cell.value.startswith('=HYPERLINK'): cell.font = Font(name=SS.FONT, size=SS.SIZE, color=BLUE, underline=None)
    ws.freeze_panes = 'E2' if title.startswith('Nodes') else 'C2'
    return ws


def main():
    t0 = time.time()
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('--runs', nargs='+', required=True); ap.add_argument('--link-map', help='JSON {local file path or key: Drive url}'); ap.add_argument('--out')
    a = ap.parse_args()
    out_dir = RUNS / '_combined'; out_dir.mkdir(exist_ok=True)
    out = Path(a.out) if a.out else out_dir / f"LIVES - Combined review - {time.strftime('%Y-%m-%d')} - Nodes, links and checks of {len(a.runs)} runs.xlsx"
    L = Links(jload(a.link_map, {}) if a.link_map else {}); miss = {}; N, K, Q, S = [], [], [], []; per = {}
    for run in a.runs:
        if not (RUNS / run / 'manifest.json').exists(): sys.exit(f'run folder not found: {RUNS / run}')
        n, k, q, s = load_run(run, L, miss); N += n; K += k; Q += q; S.append(s); per[run] = (len(n), len(k), len(q))
    wb = Workbook(); ab = wb.active; ab.title = 'ABOUT'
    for r in [('Combined review', f"{len(a.runs)} LIVES-DP runs: {', '.join(a.runs)}. Built {time.strftime('%Y-%m-%d %H:%M')} from the run folders (read only). Nothing here is in the vault or the LIVES app yet."),
              ('Nodes - QUE, CLM, EVD, CVT', 'One row per kept node: a question that is primary, a claim that supports or refutes a primary question, an evidence finding that supports or refutes a kept claim, and a caveat that applies to a kept evidence finding. Each row has the name, the verbatim quote and PDF page, a link to the screenshot of the quote, the extraction models\' relevancy ratings, the checks by Neon, Opus, Sol and the other verifiers, and JP\'s decisions.'),
              ('Links - CLM to QUE, EVD to CLM', 'One row per link between kept nodes, with the stance (supports or refutes), the reasons Sonnet and Opus gave, and the decision applied. Opus 5.5 in Decided by means a model decided, not JP; the JP decision column is filled only when a person decided.'),
              ('Quality signals', 'The quality-signal ratings of each paper by the raters (Neon, Opus, Sol) with the checker scores. A run that has not finished has no rows here.'),
              ('Screenshots', 'Screenshot cells are links to full-size files in Drive, never pictures. A link that starts with PASTE-THE-DRIVE-FOLDER-LINK-HERE is a placeholder until the files are uploaded and the link map is applied (the list of files is in the .screenshots.tsv next to this workbook).'),
              ('Empty cells', 'A blank verifier or quality-signal cell means the run has not produced that file yet; the Run status tab says which. A blank JP cell means no decision is stored.'),
              ('Content check', 'JP entered a bulk yes in the content check on 2026-12-06 after a spot check; a row-by-row check is planned for the week of 2026-12-07.'),
              ('Source', 'pipeline/scripts/combined_review_to_gsheet.py')]: ab.append(r)
    SS.polish_about(ab, key_width=30, text_width=88)
    add_tab(wb, 'Run status', STATUS_HEAD, S, STATUS_NOTES)
    add_tab(wb, 'Nodes - QUE, CLM, EVD, CVT', NODE_HEAD, N, NODE_NOTES, jp_from=None, link_cols=('Screenshot of the quote',), widths={'E': 60, 'F': 40, 'G': 70, 'M': 40, 'U': 40, 'AI': 40})
    add_tab(wb, 'Links - CLM to QUE, EVD to CLM', LINK_HEAD, K, LINK_NOTES, widths={'F': 50, 'I': 50, 'K': 40, 'L': 40, 'M': 30, 'O': 40, 'S': 40})
    add_tab(wb, 'Quality signals', QS_HEAD, Q, QS_NOTES, link_cols=('Neon screenshot', 'Opus screenshot'), widths={'H': 50, 'K': 50})
    out.parent.mkdir(parents=True, exist_ok=True); wb.save(out)
    with open(str(out) + '.screenshots.tsv', 'w', encoding='utf-8') as fh:
        fh.write('key\tlocal file\n'); [fh.write(f'{k}\t{v}\n') for k, v in sorted(L.seen.items())]
    print('saved', out); print('rows per tab:', {ws.title: ws.max_row - 1 for ws in wb if ws.title != 'ABOUT'})
    print('rows per run (nodes, links, quality signals):', per)
    for r, m in miss.items(): print(f'MISSING in {r}: ' + '; '.join(m))
    if SS.MISSING_NOTES: print('headers without a note:', SS.MISSING_NOTES)
    print(f'{len(L.seen)} screenshot files referenced; elapsed {time.time() - t0:.1f} s')


if __name__ == '__main__': main()
