#!/usr/bin/env python3
"""Vault pages for the drafted nodes (QUE, CLM, EVD, CVT) of one paper (JP, 2026-11-28). The SRC page links to these pages; before this script they did not exist, so clicking a link made Obsidian create an empty file.
No model call and no network. Inputs: the run folder of the paper (drafts.json, picost.json, crops/, quote_crops/) and the SRC audit written by write_src.py (the text that stood after each node link on the SRC page).
Each page has: properties in the front matter (aliases = the full official node name, title, summary, nodeID, source, run details), Source, Summary, Description with the quote and its screenshot, the PICOST
context and numbers for an EVD, the checks that were run, and the dgraph links (caveats, claims, evidence, questions) in both directions. File names come from node_names.node_stem(), so they agree with the SRC links.
An existing non-empty page that this script did not write is never overwritten. An empty file (Obsidian makes one when a link to a missing page is clicked) is replaced; a page written by this script keeps its nodeID.
  python3 write_nodes.py RUN_ID PAPER_FOLDER CITEKEY [--dry]"""
import argparse, json, re, shutil, sys
from datetime import datetime
from pathlib import Path
import screen_rules as SR, pirdot as PX, que_scope as QS, config as C, node_names as N, src_layout as SL, call_logger as cl, write_src as WS, write_overarching_rq as RQ

VAULT = C.VAULT
DG = VAULT / 'sysrev' / 'dgraph'
SRC = DG / 'source'
ATT = SRC / 'src-attachments'
FOLDER = N.FOLDER
KIND = {'EVD': 'evidence', 'QUE': 'question', 'CLM': 'claim', 'CVT': 'caveat'}
SLOTS = list(PX.SLOTS.items())   # PIRD-OT
MARK = 'status: "test, not validated"'


def q(s): return json.dumps(str(s), ensure_ascii=False)


def uniq_links(links):
    """One entry per target page (JP, 2026-12-20): two local questions merged into one QUE page used to be listed twice
    under Refutes Question(s) on CLM-096. Keeps the first link to each page."""
    seen, out = set(), []
    for x in links:
        key = x.split('|', 1)[0].lower()
        if key not in seen: seen.add(key); out.append(x)
    return out


def link(n, notes):
    t = n['type']; nt = notes.get(n['id']) or {}
    if t == 'EVD' and nt.get('headline'): return f"[[sysrev/dgraph/{FOLDER[t]}/{N.node_stem(n)}|{t} {n['id']} · {nt['headline']}]]"
    return N.node_link(n)


def summary_of(n, notes):
    nt = notes.get(n['id']) or {}
    if n['type'] == 'EVD': s = ' '.join(x for x in (nt.get('headline') and nt['headline'] + '.', nt.get('result')) if x)
    elif n['type'] == 'CVT': s = ' '.join(x for x in (nt.get('headline') and nt['headline'] + '.', nt.get('prose')) if x)
    else: s = nt.get('prose') or ''
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= 400 else s[:400].rsplit(' ', 1)[0] + ' ...'


def merge_second_paper(old, new, ck2, short2):
    """The same question asked by two papers is one QUE page (identical file name): keep the first page and add the second paper to it (tag, Key Papers, its quote with grounding screenshot, its Supported By entries)."""
    if f'paper/{ck2}' in old: return old
    old = old.replace('  - "paper/', f'  - "paper/{ck2}"\n  - "paper/', 1)
    src2 = f'[[sysrev/dgraph/source/{ck2}|{short2}]]'
    old = re.sub(r'(### Key Papers Asking Question\n\n> \[!info\] Papers\n>\n(?:> .*\n)+)', lambda m: m.group(1) + f'> {src2}\n', old, count=1)
    def block(t, a, b):
        i = t.index(a); j = t.find(b, i + 1); return t[i:j if j >= 0 else len(t)]
    def body_of(t):   # a section's text without its heading, blank lines or an explainer note (2026-12-20: was split('\n', 4), which dropped the first claim once the note went)
        ls = t.split('\n')[1:]
        while ls and (not ls[0].strip() or ls[0].lstrip().startswith('>')): ls = ls[1:]
        return '\n'.join(ls)
    quote2 = block(new, '### Snippet: Quote(s) & Screenshots', '### ').split('\n', 1)[1] if '### Snippet' in new else ''
    quote2 = quote2.split('\n## ')[0]
    sup2 = body_of(block(new, '## Supported By', '## Refuted By' if '## Refuted By' in new else '> [!info]- AI use')) if '## Supported By' in new else ''   # either stance section may be absent (2026-12-20)
    ref2 = body_of(block(new, '## Refuted By', '> [!info]- AI use')) if '## Refuted By' in new else ''   # JP link model: the second paper's refuting claims belong on the shared page too
    has = lambda t: '/CLM - ' in t or '[[sysrev/dgraph/claims/' in t or 'CLM ' in t
    stance_parts = [f"#### Supported By ({short2})\n\n{sup2.strip()}\n" if has(sup2) else '', f"#### Refuted By ({short2})\n\n{ref2.strip()}\n" if has(ref2) else '']   # empty stance sections are left out (design review fix 2, 2026-12-20)
    add = f"\n### Also asked in {short2}\n{quote2.rstrip()}\n\n" + ("\n".join(x for x in stance_parts if x) or f"#### Supported By ({short2})\n\nNo claim from this paper answers this question yet.\n")
    k = old.find('> [!info]- AI use')
    return (old[:k].rstrip() + '\n' + add + '\n' + old[k:]) if k >= 0 else old.rstrip() + '\n' + add


def existing_ck(path):
    m = re.search(r'^citekey:\s*(\S+)', path.read_text(encoding='utf-8'), re.M) if path.exists() else None
    return m.group(1) if m else None


def existing(path):
    if not path.exists(): return None, 'new'
    t = path.read_text(encoding='utf-8')
    if not t.strip(): return None, 'empty'
    m = re.search(r'^nodeID:\s*"?([0-9a-f-]{36})"?\s*$', t, re.M)
    return (m.group(1) if (m and MARK in t) else None), ('ours' if MARK in t else 'foreign')


def copy_shot(src, name, dry):
    if not src.exists(): return None
    if not dry: ATT.mkdir(parents=True, exist_ok=True); shutil.copy2(src, ATT / name)
    return name


def yl(items):
    return ['  - ' + q(x) for x in items]


def cite(short, page, section=None):
    """(Woelfle et al., 2024, p. 6, Results): the vault's inline citation, printed page and section of the paper."""
    nm = re.sub(r'\s(\d{4})$', r', \1', short)
    return '(' + ', '.join(x for x in (nm, f'p. {page}' if page else '', section or '') if x) + ')'


def crop(pdf, quote, kind, name, dry):
    """Highlighted crop of the quote from the PDF (pdf_pages.crop_quote, pastel color by node type: QUE orange, EVD red, CLM green, CVT gray). Returns the file name or None."""
    import fitz, pdf_pages as pp
    if not quote or not quote.strip(): return None
    tmp = ATT / name
    if dry: return name
    ATT.mkdir(parents=True, exist_ok=True); doc = fitz.open(pdf)
    try: r = pp.crop_quote(doc, quote.strip().strip('"'), str(tmp), kind=kind, pad=0.5, tight_x=True, pad_x=3, max_aspect=8, whole_block=(kind == 'EVD'))   # EVD: a quote in a table or figure gets the whole table or figure with its caption (JP, 2026-12-14)   # (2026-12-07: a one-line quote gets whole lines of context above and below until the crop is at most 8 times wider than tall.) only the quote's own lines and column (JP, 2026-11-28): no neighbouring column, no cut-off lines above or below
    finally: doc.close()
    if r.get('ok') and kind in ('QUE', 'CLM', 'CVT'):   # crop to the highlighted text only, no context lines (JP, 2026-12-14); EVD crops keep their context lines
        import crop_to_highlight; crop_to_highlight.crop_file(tmp, kind)
    return name if r.get('ok') else None


def grounding(label, caption, img):
    return ['', f'> [!grounding]- Grounding screenshot: {label}', f'> ![[{img}]]', '']   # no Caption line (JP, 2026-12-14); `caption` stays in the signature for callers


def table_grounding(ck, short, notes_nt):
    """Callouts for the tables that the node text cites, when the SRC page has their crop (src-attachments)."""
    out, seen = [], set()
    for kind, num in SL.cited_tables(' '.join(str(notes_nt.get(k) or '') for k in ('result', 'prose'))):
        f = sorted(ATT.glob(f'{ck}-src-{kind}{num}-p*.png')) if ATT.exists() else []
        if f and (kind, num) not in seen:
            seen.add((kind, num)); pg = re.search(r'-p(\d+)', f[0].name).group(1); out += grounding(f'{kind.capitalize()} {num}, p. {pg}', f'{kind.capitalize()} {num} of {short}, the table that the numbers come from.', f[0].name)
    return out


def build(n, nodes, notes, ck, short, pic, pdf, pdir, run_id, nid, today, dry, calls, also=()):
    """One node page in the style of the vault templates (pipeline/templates/T - Evidence.md, T - Claim.md, T - Caveat.md, T - Question.md and Skill-templates.md): the template's front matter keys, the template's sections,
    the quote with its screenshot hidden in a grounding callout, the checks as properties, the AI-use footer."""
    t = n['type']; i = n['id']; sid = n.get('source_id'); title = N.node_title(n); full = f"{t} - {title}"; nt = notes.get(i) or {}
    summ = summary_of(n, notes) if t != 'QUE' else ''; src = f'[[sysrev/dgraph/source/{ck}|{short}]]'
    pg, sec = (n.get('page') or ''), ''
    item = next((x for x in (pic or {}).get({'QUE': 'questions', 'CLM': 'claims', 'CVT': 'caveats', 'EVD': 'findings'}[t], []) if x['id'] == sid), None) or {}
    sp = item.get('span') or ((item.get('spans') or [{}])[0] if t == 'EVD' else {})
    pg = pg or str(item.get('printed_page') or sp.get('printed_page') or sp.get('pdf_page') or item.get('pdf_page') or ''); sec = item.get('section') or ''
    f = next((x for x in (pic or {}).get('findings', []) if x['id'] == sid), None) if t == 'EVD' else None
    ids = lambda lst: uniq_links([link(nodes[x], notes) for x in lst if x in nodes])
    def why(a_, b_):   # the one-line reason of the link between two nodes, from whichever node holds it (JP, 2026-11-30)
        for x_, y_ in ((a_, b_), (b_, a_)):
            r_ = ((nodes.get(x_) or {}).get('link_reasons') or {}).get(y_)
            if r_: return str(r_).strip().rstrip('.')
        return ''
    def stance(clm_id, target):   # JP link model 2026-12-05: the stance of a link is stored on the claim (CLM to QUE, EVD to CLM); no stance recorded counts as supports
        return (((nodes.get(clm_id) or {}).get('link_stance') or {}).get(target) or {}).get('stance') or 'supports'
    ids2 = lambda lst, other: uniq_links([link(nodes[x], notes) for x in lst if x in nodes])   # link only (JP, 2026-12-14): the one-line reason after a link repeated the node and is no longer written; why() stays for the link stance checks
    fm = ['---', 'NodeFormality: draft', 'human_reviewed: no', 'status: "test, not validated"']
    if t == 'CLM': fm += ['TruthValue:', 'TruthValueRatedBy:']   # empty until a person rates the claim; the site shows "Not rated yet" (design review fix 5, 2026-12-20; was TruthValue: 0.5, which read as a real score)
    fm += ['aliases:', f'  - {q(full)}'] + [f'  - {q("QUE - " + N.node_title(m))}' for m in also]   # a merged question keeps every wording as an alias
    if t == 'EVD':
        fm += [f'evd_tier: {n.get("tier", "")}', f'evd_tier_reason: {q((f or {}).get("tier_reason", ""))}'] + ['supports_CLM:'] + yl(ids([x for x, v in nodes.items() if v['type'] == 'CLM' and i in (v.get('supports') or []) and stance(x, i) == 'supports'])) + ['refutes_CLM:'] + yl(ids([x for x, v in nodes.items() if v['type'] == 'CLM' and i in (v.get('supports') or []) and stance(x, i) == 'refutes']))
    if t == 'CLM': fm += ['supports_QUE:'] + yl(ids([x for x in (n.get('answers_QUE') or []) if stance(i, x) == 'supports'])) + ['refutes_QUE:'] + yl(ids([x for x in (n.get('answers_QUE') or []) if stance(i, x) == 'refutes']))
    if t == 'CVT': fm += ['appliesTo:'] + yl(ids(n.get('applies_to') or []))
    short_title = (n.get('headline') or '').strip() if t in ('EVD', 'CVT') else ''   # an EVD or CVT page is titled (and its file named) with the short headline; the complete statement stays in aliases (JP, 2026-11-29)
    if t == 'QUE': fm.append(f'overarchingRQ: {q(RQ.rq_link())}')
    fm += [f'created: {today}', f'updated: {today}', f'nodeID: {nid}', f'draftID: {i}', f'title: {q(short_title or title)}']
    if summ: fm.append(f'summary: {q(summ)}')
    fm += [f'source: {q(src)}', f'citekey: {ck}', f'run_id: {run_id}', 'tags:', f'  - "dg/{t.lower()}"', f'  - "paper/{ck}"']
    if pg: fm.append(f'page: {q(pg)}')
    # the checks that were run, as properties (they were a Checks section before; JP, 2026-11-28)
    dc = n.get('_detail_check') or {}; dm = n.get('_dm') or {}; wr = n.get('_rules') or {}
    if dc.get('overall'): fm.append(f'check_detail_check: {q(dc["overall"] + " (" + ", ".join(d.get("verdict", "") for d in dc.get("details", [])) + "; by another model)")}')
    if dm.get('score') is not None: fm.append(f'check_decision_model_score: {dm["score"]:.2f}')
    if wr:
        bad = [k for k in ('length_ok', 'parentheses_ok', 'caps_ok', 'has_quote', 'no_emdash') if wr.get(k) is False]; extra = f"numbers not on the extraction card: {', '.join(wr['numbers_not_on_card'])}" if wr.get('numbers_not_on_card') else ''   # links_to_question is no longer a rule: an EVD reaches a question through a claim (JP link model, 2026-12-05)
        fm.append('check_writing_rules: ' + q('pass' if not bad and not extra else '; '.join(x for x in ('flagged: ' + ', '.join(bad) if bad else '', extra) if x) or 'flagged'))
    if n.get('_status'): fm.append(f'check_review_status: {q(n["_status"])}')
    fm += [f'drafted_by: {q(n.get("_author", ""))}', 'checked_by: "scripts and decision models only; no human has read this page"', '---']
    out = list(fm) + ['']
    kind = {'EVD': 'EVD', 'CLM': 'CLM', 'CVT': 'CVT', 'QUE': 'QUE'}[t]
    quote = {'EVD': n.get('quote'), 'CLM': n.get('quote'), 'CVT': n.get('quote'), 'QUE': n.get('original_wording')}[t]
    shot = crop(pdf, quote, kind, f'{ck}-{t.lower()}-{i}-quote.png', dry) if quote else None
    qline = ['> ' + f'"{quote.strip()}" {cite(short, pg, sec)}'] if quote else []
    gl = grounding(f'quote{", p. " + str(pg) if pg else ""}', f'The quote from {cite(short, pg, sec)[1:-1]}, highlighted on the page.', shot) if shot else ['']
    qlines = qline + gl   # EVD: the quote, then its hidden screenshot
    if t == 'EVD':
        out += ['## Source', '', src, '', '## Evidence', '', N.node_title(n), ''] + qlines + table_grounding(ck, short, nt)   # the complete evidence statement first (JP, 2026-11-29), then its quote
        if f:
            what = f"> **Diagnosis of interest:** {f.get('D', '')}.\n>\n> **Outcome measured:** {PX.metrics_text(f)}.\n>\n> **Index test (AI system):** {f.get('I', '')}."
            out += ['## Methods Context', '', '### What?', '', what, '', '### How?', '', f"> **Reference test:** {f.get('R', '')}.", '', '### When?', '', f"> **Timeframe:** {f.get('T', '')}.", '', '### Who?', '', f"> **Population:** {f.get('P', '')}.", '']
            nums = f.get('numbers') or []
            out += ['## Other Notes', '', f'> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/{ck}#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].', '']
            if nums: out += ['| Measure | Value | Unit | PDF page |', '| --- | --- | --- | --- |'] + [f"| {x.get('label', '')} | {x.get('value', '')} | {x.get('unit', '')} | {x.get('pdf_page', '')} |" for x in nums] + ['']
        cv = [x for x, v in nodes.items() if v['type'] == 'CVT' and i in (v.get('applies_to') or [])]; cl_ = [x for x, v in nodes.items() if v['type'] == 'CLM' and i in (v.get('supports') or [])]
        if cv: out += ['## Caveats', ''] + [f'- {x}' for x in ids2(cv, i)] + ['']
        cs_ = [x for x in cl_ if stance(x, i) == 'supports']; cr_ = [x for x in cl_ if stance(x, i) == 'refutes']
        if cs_: out += ['## Supports Claim(s)', ''] + [f'- {x}' for x in ids2(cs_, i)] + ['']
        if cr_: out += ['## Refutes Claim(s)', '', '> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)', ''] + [f'- {x}' for x in ids2(cr_, i)] + ['']
        if not cl_: out += ['## Supports Claim(s)', '', '> [!info] No claim of this paper covers this evidence yet.', '']
    elif t == 'CLM':
        sup = [x for x in (n.get('supports') or []) if x in nodes]
        out += ['## Claim', '', N.node_title(n), '', '### Key Papers Making This Claim', '', '> [!info] Papers', '>', f'> {src}', '', '### Snippet: Quote(s) & Screenshots', '', '> [!info] Quotes', '>'] + qline + gl
        sup_s = [x for x in sup if stance(i, x) == 'supports']; sup_r = [x for x in sup if stance(i, x) == 'refutes']
        out += ['### Supporting Evidence', ''] + [f'- {x}' for x in ids2(sup_s, i)] + ['']
        if sup_r: out += ['### Refuting Evidence', ''] + [f'- {x}' for x in ids2(sup_r, i)] + ['']
        aq = [x for x in (n.get('answers_QUE') or []) if x in nodes]
        if [x for x in aq if stance(i, x) == 'supports']: out += ['### Supports Question(s)', ''] + [f'- {x}' for x in ids2([x for x in aq if stance(i, x) == 'supports'], i)] + ['']
        if [x for x in aq if stance(i, x) == 'refutes']: out += ['### Refutes Question(s)', ''] + [f'- {x}' for x in ids2([x for x in aq if stance(i, x) == 'refutes'], i)] + ['']
        cv = sorted({c for e in sup for c, v in nodes.items() if v['type'] == 'CVT' and e in (v.get('applies_to') or [])})
        if cv: out += ['### Caveats', ''] + [f'- {x}' for x in ids(cv)] + ['']   # no explainer notes on claim pages (JP, 2026-12-14)
    elif t == 'CVT':
        out += ['## Source', '', src, '', '### Caveat', '', n.get('limitation', ''), '', '### Supporting Quote', '', '> [!info] Quotes', '>'] + qline + gl
        out += ['### Applies To', ''] + [f'- {x}' for x in ids2(n.get('applies_to') or [], i)] + ['']
    else:   # QUE: the title and aliases carry the question; no Summary section
        mem = [i] + [m['id'] for m in also]
        clm = [x for x, v in nodes.items() if v['type'] == 'CLM' and any(k in (v.get('answers_QUE') or []) for k in mem)]   # JP link model: only claims link to a question; evidence reaches it through a claim
        out += ['## Question', '', N.node_title(n), '', '### Overarching Question', '', '> [!info] The project-level research question that every question from a paper serves', '', f'- {RQ.rq_link()}', '', '### Key Papers Asking Question', '', '> [!info] Papers', '>', f'> {src}', '', '### Snippet: Quote(s) & Screenshots', '', '> [!info] Quotes', '>'] + qline + gl
        for m in also:   # the other wordings of the same question in this paper
            mq = m.get('original_wording'); mi = next((x for x in (pic or {}).get('questions', []) if x['id'] == m.get('source_id')), {}); mpg = str(mi.get('printed_page') or mi.get('pdf_page') or ''); msec = mi.get('section') or ''
            mshot = crop(pdf, mq, 'QUE', f'{ck}-que-{m["id"]}-quote.png', dry) if mq else None
            same = re.sub(r'\W+', ' ', N.node_title(m)).strip().lower() == re.sub(r'\W+', ' ', N.node_title(n)).strip().lower()   # a wording that repeats the question gets no heading (JP, 2026-12-21)
            out += ([''] if same else ['', f'#### Also stated as: {N.node_title(m)}', '']) + ['> [!info] Quotes', '>', '> ' + f'"{mq.strip()}" {cite(short, mpg, msec)}'] + (grounding(f'quote{", p. " + mpg if mpg else ""}', f'The quote from {cite(short, mpg, msec)[1:-1]}, highlighted on the page.', mshot) if mshot else [''])
        # Supported By and Refuted By carry the relations: claims by stance, with the evidence under each claim and its own stance (JP link model, 2026-12-05)
        def claim_block(c, k_):
            kids = [e for e in (nodes[c].get('supports') or []) if e in nodes]
            return [f'- {link(nodes[c], notes)}'] + [f'    - {link(nodes[e], notes)} ({stance(c, e)})' for e in kids] + ['']   # links only, no reason after them (JP, 2026-12-14)
        # An empty stance section is left out when the other one has claims, so the page never reads
        # "Supported By: None recorded" above claims that answer the question (design review fix 2, 2026-12-20).
        # With no claim either way, one Supported By section says so.
        by_stance = {want: [c for c in clm if any(stance(c, k_) == want for k_ in mem if k_ in (nodes[c].get('answers_QUE') or []))] for want in ('supports', 'refutes')}
        for head, want in (('## Supported By', 'supports'), ('## Refuted By', 'refutes')):
            sel = by_stance[want]
            if sel:
                out += [head, ''] + [ln for c in sel for ln in claim_block(c, mem)]   # no explainer note under the heading (JP, 2026-12-13)
            elif want == 'supports' and not by_stance['refutes']:
                out += [head, '', 'No claim from this paper answers this question yet.', '']
    out += ['', cl.render_footer(calls, roles='extracted and drafted this node from the PDF', sections='all') if calls else '']
    return '\n'.join(out).rstrip() + '\n', shot


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('run_id'); ap.add_argument('paper'); ap.add_argument('citekey'); ap.add_argument('--dry', action='store_true'); ap.add_argument('--all-nodes', action='store_true', help='write every drafted node, not only those that connect to a primary question (que_scope.py)'); ap.add_argument('--allow-pre-2023', action='store_true', help='write nodes for a paper published before 2023 (outside the review)'); a = ap.parse_args()
    inp = WS.load_inputs(a.run_id, a.paper); pdir = inp['paper_dir']; pdf = str(inp['pdf']); dr = json.loads((pdir / 'drafts.json').read_text(encoding='utf-8')); pic = inp['picost']
    calls = [c for c in cl.read_calls(a.run_id) if c.get('citekey') == a.paper and not c['step'].startswith(('qs', 'src_', 'quote_check', 'checks_', 'verify'))]
    aud = SRC / 'src-audits' / f'{a.citekey}.audit.json'
    if not aud.exists(): sys.exit(f'{aud} not found: run write_src.py for this paper first (it saves the node notes there)')
    notes = json.loads(aud.read_text(encoding='utf-8')).get('page_parts', {}).get('node_notes') or {}
    nodes = {}
    for k, v in dr['finals'].items():
        n = dict(v['node']); n['_author'] = v.get('author', ''); n['_detail_check'] = v.get('detail_check'); n['_dm'] = v.get('dm'); n['_rules'] = v.get('writing_rules'); n['_status'] = v.get('status'); n['_paper'] = a.paper; nodes[n['id']] = n
    if not a.all_nodes:   # JP, 2026-11-30: only nodes that connect to a primary question get a page
        tm = QS.tiers_for(a.citekey, a.run_id, a.paper)
        if tm is None: sys.exit(f'no question tiers for {a.citekey} in pipeline/config/que_tiers.json: run que_tier.py propose {a.run_id} and que_tier.py review {a.run_id} (a person confirms the tiers), or pass --all-nodes')
        kept, out_ = QS.scope(nodes, tm); nodes = {i: n for i, n in nodes.items() if i in kept}; print(f'{len(kept)} of {len(kept) + len(out_)} nodes connect to a primary question; left out: {sorted(out_)}')
    if not SR.year_ok(pic['paper'].get('year')) and not a.allow_pre_2023:   # the review covers 2023 onward (JP, 2026-12-20)
        sys.exit(f"{a.citekey} was published in {pic['paper'].get('year')}, before {SR.YEAR_FROM}, the review's start year: no node pages written (pass --allow-pre-2023 to override)")
    p = pic['paper']; short = SL.readable_title(p.get('authors', ''), p.get('year', ''), '').strip(' -') or a.citekey; today = datetime.now().strftime('%Y-%m-%d'); res = {'written': 0, 'replaced_empty': 0, 'kept_ours': 0, 'skipped_foreign': [], 'screenshots': 0}
    for i, n in nodes.items():
        if n['type'] in ('EVD', 'CVT') and (notes.get(i) or {}).get('headline'): n['headline'] = notes[i]['headline']
    for i, n in nodes.items():
        g = N.group_of(n)
        if g and g['canonical']['paper'] == a.paper and g['canonical']['id'] != n['id']: continue   # an approved merge: this wording is written on the canonical page of its paper
        also = [nodes[m['id']] for m in (g or {}).get('members', []) if g and m['paper'] == a.paper and m['id'] != n['id'] and g['canonical']['paper'] == a.paper and g['canonical']['id'] == n['id'] and m['id'] in nodes]
        path = DG / FOLDER[n['type']] / f'{N.node_stem(n)}.md'; nid, state = existing(path)
        if state == 'foreign': res['skipped_foreign'].append(path.name); continue
        old_ck = existing_ck(path) if state == 'ours' else None
        page, shot = build(n, nodes, notes, a.citekey, short, pic, pdf, pdir, a.run_id, nid or SL.uuid7(), today, a.dry, calls, also)
        if old_ck and old_ck != a.citekey and n['type'] == 'QUE': page = merge_second_paper(path.read_text(encoding='utf-8'), page, a.citekey, short)   # same question in two papers: one page
        if not a.dry: path.write_text(page, encoding='utf-8')
        res['written'] += 1; res['replaced_empty'] += state == 'empty'; res['kept_ours'] += state == 'ours'; res['screenshots'] += bool(shot)
    print(json.dumps(res, indent=1, ensure_ascii=False))
    if not a.dry: RQ.main()   # keeps the overarching question page and its list of sub-questions current
    if not a.dry: import src_node_props as SNP; print('SRC page properties:', SNP.apply(a.citekey)); import node_props as NP; print('node page properties:', NP.apply(a.citekey)); import node_task as NT; print('task types written:', NT.apply([a.citekey])); import props_table as PT; print('properties tables:', PT.apply(a.citekey), 'pages'); import cite_hover as CH; print('citation hover markers (pages, markers):', CH.apply())   # the SRC page lists its nodes as aliases and node IDs in its front matter (JP, 2026-12-05)


if __name__ == '__main__':
    main()
