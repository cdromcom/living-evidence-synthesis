#!/usr/bin/env python3
"""Generated parts of an SRC page (JP, 2026-11-27). Nothing here calls a model: the Properties table, the Quality appraisal table, the TRIPOD-LLM reporting table, the evidence provenance table
and the AI-use table are written from data (the paper's entry in pipeline/provenance/provenance-quality-signals.json, the run's call log and manifest, the extraction), so a model cannot change a rating,
a quote or a model name. Layout mirrors the older source pages and the LIVES web app (lib/markdown.ts reads '## Quality appraisal' and '## TRIPOD-LLM reporting', a bold first cell, and a cell that holds
one status glyph alone, which it draws as a dot).

  load_paper(citekey)                       the paper's entry in the quality-signals export, or None
  quality_table(paper, printed)             ('## Quality appraisal' section text, [(S-key, signal id)])
  tripod_table(paper, printed, start)       ('## TRIPOD-LLM reporting' section text, keys)
  provenance_table(paper, keys, citekey)    collapsed callout with the quote, locator, models and verifier scores behind every S-key
  properties_table(...)                     collapsed callout 'Properties' in the field order of the older Woelfle source page
  ai_use_table(...)                         collapsed callout 'AI use': one row per model"""
import json, re
from pathlib import Path
from urllib.parse import urlparse
import call_logger as cl, config as C

VAULT = cl.VAULT; STORE = VAULT / 'pipeline' / 'provenance' / 'provenance-quality-signals.json'; SHOTS = 'pipeline/provenance/quality-signal-screenshots'

# ------------------------------------------------------------------ Quality appraisal (rows and order of the older source pages)
QA_ROWS = [
    ('construct-validity', 'Construct validity', 'does the metric actually measure the construct?'),
    ('internal-validity', 'Internal validity', 'could the comparison be biased?'),
    ('external-validity', 'External validity', 'do findings generalize?'),
    ('statistical-rigor', 'Statistical conclusion validity', 'appropriate uncertainty + comparisons?'),
    ('reproducibility', 'Reproducibility', 'code, data, determinism?'),
    ('data-leakage', 'Data leakage', 'could models have seen this data in pretraining?'),
    ('baseline-adequacy', 'Baseline adequacy', 'is there a meaningful floor to beat?'),
    ('train-dev-test', 'Train/dev/test hygiene', 'are data splits kept separate?'),
    ('multiple-comparisons', 'Multiple-comparisons correction', 'controlled for repeated testing?'),
    ('human-baseline', 'Human-baseline comparability', 'is there a human reference point?'),
    ('statistical-power', 'Sample Size Justification', 'does the paper give any justification for the sample size it used?'),
    ('confidence-intervals', 'Uncertainty Intervals', 'are point estimates accompanied by an interval (confidence, prediction, credibility)?'),
    ('chance-corrected-metrics', 'Chance-Corrected Metrics', 'does agreement or accuracy correct for chance?'),
    ('spin', 'Hype/spin', 'are null or negative findings framed plainly?'),
    ('statistic-accuracy', 'Statistical Accuracy', "do the paper's own reported numbers check out?"),
    ('ablation-experiments', 'Ablation Experiment(s)', "does the paper isolate a component's contribution?"),
    ('code-quality-fair', 'Code Quality', 'does the released code follow FAIR-software practices?'),
    ('data-quality-fair', 'Data Quality', 'is the released dataset FAIR?'),
]
RISK_EMOJI = {'low-risk': '🟢', 'some-concerns': '🟡', 'high-risk': '🔴', 'addressed': '🟢', 'partial': '🟡', 'unresolved': '🟡', 'not-addressed': '🔴', 'not-done': '🔴', 'not-applicable': '➖', 'exploratory': '🟡', 'disclosed': '🟢', 'not-disclosed': '🔴', 'justified': '🟢', 'not-justified': '🔴', 'adequate': '🟢', 'confirmatory': '🟢', 'no majority': '❔', 'needs_human': '🧑'}
TOOL_EMOJI = {'ok': '🟢', 'flag': '🟡', 'unavailable': '➖'}
TRIPOD_EMOJI = {'fully': '✅', 'partial': '⚠️', 'not-reported': '❌', 'not-applicable': '➖'}
TRIPOD_FIXED = {'2': ('Abstract', '➖', 'Assessed separately under the TRIPOD-LLM abstract extension, not scored here.'), '17': ('Performance', 'per-EVD', 'Reported per EVD; see each EVD node of this paper.')}
TRIPOD_WORD = {'fully': 'Fully reported', 'partial': 'Partly reported', 'not-reported': 'Not reported', 'not-applicable': 'Not applicable'}
QUOTE_CHARS = 190


def words(s):
    s = str(s).replace('-', ' '); return s[:1].upper() + s[1:]


def load_paper(citekey):
    if not STORE.exists(): return None
    return json.loads(STORE.read_text(encoding='utf-8')).get('papers', {}).get(citekey)


def cell(s):
    return ' '.join(str(s).replace('|', '/').replace('\n', ' ').split())


def shorten(q, n=QUOTE_CHARS):
    q = ' '.join(q.split())
    if len(q) <= n: return q
    return q[:n].rsplit(' ', 1)[0].rstrip('.,;: ') + ' ...'


def where(r, printed):
    pg = r.get('pdf_page'); pr = r.get('printed_page') or (printed.get(pg) if pg else None)
    return (f'p. {pr}' if pr else (f'PDF p. {pg}' if pg else ''))


def evidence_cell(sig, key, printed, names=None):
    """Rating word, the shortest quote that carries it with its printed page, and the S-key that opens the provenance row."""
    rs = [r for r in sig.get('ratings', []) if r.get('quote')]
    rating = (names or {}).get(sig['final']) or words(sig['final']) if sig.get('ratings') else None
    if rs:
        r = rs[0]; q = shorten(r['quote']).replace('"', "'"); return f"{rating}. *\"{q}\"* `{where(r, printed)}` [{key}]".replace(' ``', '')
    if rating: return f"{rating}. {cell(shorten(sig.get('summary') or 'No quote: the paper does not say.', 160))} [{key}]"
    return f"{cell(shorten(sig.get('summary') or sig.get('final') or '', 200))} [{key}]"


def tool_status(paper, sig):
    ids = sig.get('tool_checks') or []; prov = {p['id']: p for p in paper.get('provenance', [])}
    st = [prov[i]['status'] for i in ids if i in prov]
    return sig.get('status') if sig.get('status') in TOOL_EMOJI else ('flag' if 'flag' in st else 'ok' if st and all(s == 'ok' for s in st) else 'unavailable' if 'unavailable' in st else None)


def quality_table(paper, printed):
    """## Quality appraisal: Domain, Rating (one glyph), Evidence. Rows follow the older pages; a row with no rating in the export says so."""
    sigs = paper['signals']; keys = []; n = [0]
    def key(sid): n[0] += 1; k = f'S-{n[0]:02d}'; keys.append((k, sid)); return k
    out = ['## Quality appraisal', '',
           '> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.',
           '> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable', '', '| Domain | Rating | Evidence |', '| --- | :---: | --- |']
    for sid, label, q in QA_ROWS:
        s = sigs.get(sid)
        if not s: out.append(f'| **{label}**: {q} | ➖ | Not in the export for this paper. |'); continue
        emoji = RISK_EMOJI.get(s['final']) if s.get('ratings') else TOOL_EMOJI.get(tool_status(paper, s), '➖')
        out.append(f'| **{label}**: {q} | {emoji or "➖"} | {cell(evidence_cell(s, key(sid), printed))} |')
    return '\n'.join(out) + '\n', keys


def item_sort(i):
    m = re.match(r'(\d+)([a-z]?)', i); return (int(m.group(1)), m.group(2))


def tripod_table(paper, printed, start=1):
    sigs = paper['signals']; items = {k[len('tripod-'):]: v for k, v in sigs.items() if k.startswith('tripod-')}; keys = []; n = [start - 1]
    out = ['## TRIPOD-LLM reporting', '', "> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.",
           '> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable', '', '| No. | Item | ✓ | Evidence |', '| ------- | ------------------------------- | :-----: | --- |']
    for i in sorted(set(items) | set(TRIPOD_FIXED), key=item_sort):
        if i in TRIPOD_FIXED and i not in items: name, em, txt = TRIPOD_FIXED[i]; out.append(f'| **{i}** | {name} | {em} | {txt} |'); continue
        s = items[i]; n[0] += 1; k = f'S-{n[0]:02d}'; keys.append((k, 'tripod-' + i)); name = s['label'].split(': ', 1)[-1]
        out.append(f"| **{i}** | {name} | {TRIPOD_EMOJI.get(s['final'], '➖')} | {cell(evidence_cell(s, k, printed, TRIPOD_WORD))} |")
    return '\n'.join(out) + '\n', keys

# ---------------------------------------------------------------- Quality signals table (JP, 2026-11-28)
# Source of each row (pipeline/misc/evd-validation/2026-11-28-quality-signals-matching-list.md): A = copied from the Quality appraisal table, B = copied from the TRIPOD-LLM table (value unchanged),
# P = Prompt Engineering rule from TRIPOD 9a and 6c, C = rated by the two raters (Sol decides differences), L = live-link check, F = FAIR score, S = script.
SIG_ROWS = [
    ('Validity', 'A', 'construct-validity', None), ('Validity', 'A', 'internal-validity', None), ('Validity', 'A', 'external-validity', None), ('Validity', 'A', 'statistical-rigor', None), ('Validity', 'A', 'reproducibility', None),
    ('Rigor', 'A', 'baseline-adequacy', None), ('Rigor', 'A', 'human-baseline', None), ('Rigor', 'A', 'train-dev-test', None), ('Rigor', 'A', 'data-leakage', None), ('Rigor', 'A', 'multiple-comparisons', None), ('Rigor', 'A', 'statistical-power', None),
    ('Rigor', 'C', 'ablation-experiments', None), ('Rigor', 'C', 'confidence-intervals', None), ('Rigor', 'C', 'chance-corrected-metrics', None), ('Rigor', 'C', 'study-type', None), ('Rigor', 'P', 'prompt-engineering', None),
    ('Transparency', 'C', 'effect-size', None), ('Transparency', 'C', 'exact-p-values', None),
    ('Integrity', 'B', 'ethical-approval', '13'), ('Integrity', 'B', 'funding-disclosure', '14a'), ('Integrity', 'B', 'coi-disclosure', '14b'), ('Integrity', 'S', 'ai-writing-check', None),
    ('Openness', 'B', 'registration', '14d'), ('Openness', 'B', 'protocol', '14c'), ('Openness', 'B', 'code-check', '14f'), ('Openness', 'B', 'data-repo-check', '14e'),
    ('Openness', 'L', 'live-code', 'code'), ('Openness', 'L', 'live-data', 'data'), ('Openness', 'L', 'live-registration', 'registration'),
    ('Openness', 'F', 'code-quality-fair', None), ('Openness', 'F', 'data-quality-fair', None), ('Statistics', 'S', 'statistic-accuracy', None),
]
LIVE_NAME = {'live-code': 'Code link live', 'live-data': 'Dataset link live', 'live-registration': 'Registration or protocol link live'}
PROMPT_LEVELS = {1: 'Level 1: none', 2: 'Level 2: some', 3: 'Level 3: extensive'}


def prompt_engineering_level(r9a, r6c):
    """Prompt Engineering from TRIPOD 9a (prompt design) and 6c (inference settings and prompting). 3 when both are fully reported, 1 when both are not reported (or not applicable), 2 otherwise.
    Returns None when either value is missing or needs a person."""
    ok = ('fully', 'partial', 'not-reported', 'not-applicable')
    if r9a not in ok or r6c not in ok: return None
    a, b = ('not-reported' if x == 'not-applicable' else x for x in (r9a, r6c))
    return 3 if a == b == 'fully' else 1 if a == b == 'not-reported' else 2


def live_value(paper, kind):
    it = next((p for p in paper.get('provenance', []) if p['id'] == 'live-links'), None)
    if not it: return '➖ Not checked', 'The live-link check has not run for this paper.'
    rows = (it.get('data') or {}).get(kind) or []; when = (it.get('checked_utc') or '')[:10]
    if not rows: return '➖ No link in the paper', f'No {kind} link was found in the main text (checked {when}).'
    bad = [r for r in rows if r['label'] != 'live']
    hints = set(((next((p for p in paper.get('provenance', []) if p['id'] == 'data-repo'), None) or {}).get('data') or {}).get('github_hosted_data_hints') or []) if kind == 'data' else set()   # JP, 2026-12-05: say which links are code hosts that may hold the data
    ev = '; '.join(f"{r['url']} {r['label']} (HTTP {r['http_status']})" + (' [code host, data mentioned nearby, not a dataset repository]' if r['url'] in hints else '') for r in rows) + f' (checked {when})'
    if not bad: return '🟢 Live', ev
    return ('🟡 ' if all(r['label'].startswith(('blocked', 'no answer')) for r in bad) else '🔴 ') + words(bad[0]['label']), ev


def fair_value(paper, kind):
    prov = {p['id']: p for p in paper.get('provenance', [])}
    if kind == 'code-quality-fair':
        it = prov.get('fair-code'); hf = [h for h in ((it or {}).get('data') or {}).get('howfairis', []) if h.get('top/code-quality-fair') is not None]
        if hf: return f"{hf[0]['top/code-quality-fair']} of 5 (howfairis)", cell(shorten(it['result'], 200))
        hosts = {re.sub(r'^www\.', '', urlparse(k.get('repo', '')).netloc.lower()) for k in ((it or {}).get('data') or {}).get('indicators', []) if k.get('repo')}
        ind = [k for k in ((it or {}).get('data') or {}).get('indicators', []) if k.get('checked')]   # JP, 2026-12-05: when howfairis gives no score, show the repository indicators instead of 'Not assessed'
        if ind:
            best = max(ind, key=lambda k: sum(bool(k.get(n)) for n in ('public', 'licence', 'archived_with_identifier', 'citation_cff', 'readme_instructions', 'release_or_tag')))
            return f"{sum(bool(best.get(n)) for n in ('public', 'licence', 'archived_with_identifier', 'citation_cff', 'readme_instructions', 'release_or_tag'))} of 6 (repository indicators)", cell(shorten(it['result'], 200))
        other = sorted(h for h in hosts if h and h not in ('github.com', 'gitlab.com'))
        if other and not hosts - set(other): return '➖ Analysis unavailable', cell(f"The code is on {', '.join(other)}; code quality analysis is not available for this host yet.")
        return '➖ Not assessed', cell(shorten((it or {}).get('result') or 'No code repository link was found.', 160))
    gd = prov.get('fair-data-github'); gc = [c for c in ((gd or {}).get('data') or {}).get('checks', []) if c.get('assessed')]
    if gc and not [f for f in ((prov.get('fair-data') or {}).get('data') or {}).get('fair_checker', []) if f.get('assessed')]:
        return f"{max(c['score'] for c in gc)} of 5 (repository data check)", cell(shorten(gd['result'], 330))
    it = prov.get('fair-data'); fc = [f for f in ((it or {}).get('data') or {}).get('fair_checker', []) if f.get('assessed')]
    if fc: return f"{fc[0]['raw_total']} of {fc[0]['raw_max']} (FAIR-Checker)", cell(shorten(it['result'], 200))
    return '➖ Not assessed', cell(shorten((it or {}).get('result') or 'No dataset link was found.', 160))


def signals_table(paper, printed, qa_keys, tr_keys, start):
    """## Quality signals: Group, Signal, Value, Where the answer comes from, Evidence. Rows follow the matching list approved by JP on 2026-11-28; a row copied from another table shows that table's value unchanged.
    Returns (markdown, new keys). qa_keys and tr_keys are the (key, signal id) lists of the two tables above it."""
    import signal_registry as SR
    sigs = paper['signals']; keys = []; n = [start - 1]; kmap = {sid: k for k, sid in list(qa_keys) + list(tr_keys)}
    def newkey(sid): n[0] += 1; k = f'S-{n[0]:02d}'; keys.append((k, sid)); return k
    out = ['## Quality signals', '', '> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row\'s value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.',
           '> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.', '', '| Group | Signal | Value | Where the answer comes from | Evidence |', '| --- | --- | --- | --- | --- |']
    lvl = {'low': 0, 'medium': 0, 'high': 0}; tone = {'low-risk': 'low', 'addressed': 'low', 'justified': 'low', 'some-concerns': 'medium', 'partial': 'medium', 'unresolved': 'medium', 'high-risk': 'high', 'not-addressed': 'high', 'not-justified': 'high'}
    def row(g, name, v, src, ev): out.append(f'| {g} | **{name}** | {v} | {src} | {cell(ev)} |')
    for g, kind, sid, arg in SIG_ROWS:
        if kind == 'L': v, ev = live_value(paper, arg); row(g, LIVE_NAME[sid], v, 'script: link opened now', ev); continue
        if kind == 'F': v, ev = fair_value(paper, sid); row(g, SR.label_for(sid), v, 'script (howfairis)' if sid.startswith('code') else ('script (repository data check)' if 'data check' in v and 'FAIR-Checker' not in v else 'script (FAIR-Checker)'), ev); continue
        if kind == 'P':
            a, b = sigs.get('tripod-9a'), sigs.get('tripod-6c'); L = prompt_engineering_level(a and a['final'], b and b['final'])
            row(g, SR.label_for(sid), PROMPT_LEVELS[L] if L else '🧑 Needs a person', 'rule on TRIPOD 9a and 6c', f"9a: {TRIPOD_WORD.get(a and a['final'], a and a['final'])} [{kmap.get('tripod-9a', '')}]; 6c: {TRIPOD_WORD.get(b and b['final'], b and b['final'])} [{kmap.get('tripod-6c', '')}]"); continue
        if kind == 'S':
            s = sigs.get(sid)
            if sid == 'ai-writing-check':
                it = next((p for p in paper.get('provenance', []) if p['id'] == 'ai-writing'), None); d = (it or {}).get('data') or {}
                if not it or it.get('status') == 'unavailable': row(g, SR.label_for(sid), '➖ Not run', 'script (Pangram)', cell(shorten((it or {}).get('result') or 'Pangram has not run for this paper.', 160))); continue
                row(g, SR.label_for(sid), ('🟢 ' if d.get('label') == 'mostly human' else '🟡 ' if d.get('label') == 'some AI-like text' else '🔴 ') + words(d.get('label', '')) + f" ({d.get('fraction_ai', 0) * 100:.0f}% AI)", 'script (Pangram)', cell(shorten(it['result'], 230))); continue
            row(g, SR.label_for(sid), f"{TOOL_EMOJI.get(tool_status(paper, s), '➖')} " + ('Nothing flagged' if tool_status(paper, s) == 'ok' else 'Clues for a person' if tool_status(paper, s) == 'flag' else 'Not available') if s else '➖ Not in the export', 'script (stat_checks)', cell(shorten((s or {}).get('summary') or '', 200))); continue
        if kind == 'B':
            s = sigs.get('tripod-' + arg)
            if not s: row(g, SR.label_for(sid), '➖ Not in the export', f'TRIPOD-LLM item {arg}', ''); continue
            row(g, SR.label_for(sid), f"{TRIPOD_EMOJI.get(s['final'], '🧑')} {TRIPOD_WORD.get(s['final'], words(s['final']))}", f'TRIPOD-LLM table, item {arg}', f"Same value as TRIPOD-LLM item {arg} [{kmap.get('tripod-' + arg, '')}]"); continue
        s = sigs.get(sid)
        if not s: row(g, SR.label_for(sid), '➖ Not in the export', 'Quality appraisal table' if kind == 'A' else 'two raters', ''); continue
        v = f"{RISK_EMOJI.get(s['final'], '➖')} {words(s['final'])}"
        if kind == 'A':
            k = kmap.get(sid) or newkey(sid); row(g, SR.label_for(sid), v, 'Quality appraisal table', f'Same value as the Quality appraisal row [{k}]')
            if tone.get(s['final']): lvl[tone[s['final']]] += 1
        else: row(g, SR.label_for(sid), v, 'two raters' + (', decided by Sol' if s.get('agreement') in ('adjudicated', 'sol-sided', 'fallback') else ''), evidence_cell(s, newkey(sid), printed))
    tr = paper.get('tripod') or {}
    row('Summary', 'Quality appraisal count', f"{lvl['low']} low, {lvl['medium']} medium, {lvl['high']} high", 'script (counted from the A rows)', 'Rows copied from the Quality appraisal table with a risk or addressed value.')
    row('Summary', 'TRIPOD-LLM compliance', f"{tr.get('pct', 'n/a')}% ({tr.get('level', 'n/a')})" if tr else '➖ Not in the export', 'script (counted from the TRIPOD-LLM table)', f"{tr.get('fully', 0)} fully, {tr.get('partial', 0)} partial, {tr.get('not-reported', 0)} not reported, {tr.get('not-applicable', 0)} not applicable.")
    return '\n'.join(out) + '\n', keys



def provenance_table(paper, keys, citekey, doc_has_shot=lambda rel: True):
    """Quiet collapsed table (a <details> element, not an info box): one row per S-key with the full quote, locator, rater models and confidence, verifier scores, screenshot, and the scripted checks that bear on the row."""
    sigs = paper['signals']; prov = {p['id']: p for p in paper.get('provenance', [])}
    out = ['<details class="provenance-quiet">', '<summary>Evidence provenance (what each key in the tables above points to)</summary>', '',
           '| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |', '| --- | --- | --- | --- | --- | --- | --- | --- |']
    for k, sid in keys:
        s = sigs[sid]; rs = s.get('ratings', []); rated = '; '.join(f"{r['rater']} ({r.get('confidence') or 'n/a'})" for r in rs) or 'script, no model'
        ver = '; '.join(f"{c['verifier']} {c['score']:.2f}" for c in s.get('checks', []) if c.get('score') is not None) or 'n/a'
        loc = '; '.join(sorted({r.get('locator') for r in rs if r.get('locator')})) or ''
        quote = ' / '.join(f'"{cell(r["quote"])}"' for r in rs if r.get('quote')) or ''
        if not quote:
            t = [prov[i] for i in (s.get('tool_checks') or []) if i in prov]
            quote = cell(s.get('summary') or '') + ((' Checks: ' + '; '.join(f"{p['label']} ({p['status']}, {p['tool']}, {p['checked_utc'][:10]})" for p in t)) if t else '')
        shots = [r['screenshot'] for r in rs if r.get('screenshot')]; shot = ' '.join(f'[[{SHOTS}/{x}|image]]' if doc_has_shot(f'{SHOTS}/{x}') else f'{x} (file missing)' for x in shots) or 'none'
        out.append(f"| {k} | {s['label'].replace('TRIPOD-LLM ', '')} | {words(s['final']) if rs else 'script result'} | {cell(rated)} | {cell(ver)} | {cell(loc)} | {cell(quote)} | {shot} |")
    return '\n'.join(out + ['', '</details>']) + '\n'


# ------------------------------------------------------------------ Properties (field order of the older Woelfle source page)
PROPERTY_ORDER = ['dg_type', 'status', 'keywords', 'rating', 'tags', 'doi', 'license', 'license_source', 'oa_status', 'citationCount', 'citationCountSource', 'predatoryPublisherFlag', 'critiqueStatus', 'authors',
                  'authorTrackRecord', 'pubType', 'selfCitationRate', 'selfCitationChecked', 'doajListed', 'pubpeerCommentCount', 'crossNodeChecked', 'crossNodeCorroborated', 'nameConsistency', 'nameConsistencyNote',
                  'apaTitle', 'apaContainer', 'apaYear', 'apaVolume', 'apaArticleNumber', 'apaLandingUrl', 'apaAuthors', 'peerReviewStatus', 'peerReviewNote', 'curatedWithModel', 'curatedWithModelDate', 'citekey', 'nodeTypeId', 'nodeInstanceId']
NA = 'not available'


def site_tags(paper):
    """Tags the LIVES site reads for the signals that are not rated by two raters (JP, 2026-12-06: Openness, Transparency and Integrity were missing on the site because only rated signals got a tag).
    Registration, protocol, ethical approval, funding, COI, code check and dataset check are copied from the TRIPOD-LLM rows (14d, 14c, 13, 14a, 14b, 14f, 14e); prompt engineering from the 9a and 6c rule;
    code quality from the howfairis score; the AI writing check from the Pangram label (no tag when it did not run). The levels are the site's vocabulary in lib/data.ts (TopLevel, DisclosureLevel, addressed/partial/not-addressed).
    Not tagged: data quality (the site scale is 0 to 24, the pipeline writes 0 to 5 for repository checks) and statistic accuracy."""
    import signal_registry as SR
    sg = paper['signals']; tr = lambda i: (sg.get('tripod-' + i) or {}).get('final'); out = []
    top = {'fully': 'level-1-disclosed', 'partial': 'level-1-disclosed', 'not-reported': 'not-disclosed', 'not-applicable': 'not-applicable'}
    dis = {'fully': 'disclosed', 'partial': 'partial', 'not-reported': 'not-disclosed', 'not-applicable': 'not-applicable'}
    chk = {'fully': 'addressed', 'partial': 'partial', 'not-reported': 'not-addressed'}
    for sid, item, m in (('registration', '14d', top), ('protocol', '14c', top), ('ethical-approval', '13', dis), ('funding-disclosure', '14a', dis), ('coi-disclosure', '14b', dis), ('code-check', '14f', chk), ('data-repo-check', '14e', chk)):
        v = m.get(tr(item))
        if v: out.append(f"{SR.SIGNAL_TAGS[sid]}/{v}")
    a, b = tr('9a'), tr('6c'); L = prompt_engineering_level(a, b)
    if L: out.append(f"{SR.SIGNAL_TAGS['prompt-engineering']}/{ {3: 'addressed', 2: 'partial', 1: 'not-addressed'}[L] }")
    mm = re.match(r'(\d) of 5 \(howfairis\)', (sg.get('code-quality-fair') or {}).get('final', '') or ''); hf = next((h for h in (next((x for x in paper.get('provenance', []) if x['id'] == 'fair-code'), None) or {}).get('data', {}).get('howfairis', []) if h.get('top/code-quality-fair') is not None), None)
    if hf: out.append(f"top/code-quality-fair/{hf['top/code-quality-fair']}")
    it = next((x for x in paper.get('provenance', []) if x['id'] == 'ai-writing'), None); d = (it or {}).get('data') or {}
    if it and it.get('status') != 'unavailable' and d.get('label') and 'not removed' not in (it.get('detail') or '').lower():   # Tu 2026 was sent with its reference list: no tag until it is rerun (TODO 0-J)
        out.append('integrity/ai-writing-check/' + {'mostly human': 'addressed', 'some AI-like text': 'partial'}.get(d['label'], 'unresolved'))   # the site reads addressed (Human-written), partial (AI-assisted), unresolved (AI-generated)
    if (paper.get('tripod') or {}).get('level') in ('low', 'moderate', 'high'): out.append('tripod-llm/compliance/' + paper['tripod']['level'])   # Transparency group on the site
    return out


def _tags(paper):
    import signal_registry as SR
    out = ['dg/source']
    for sid, tag in {**SR.SIGNAL_TAGS}.items():
        s = paper['signals'].get(sid)
        if s and s.get('ratings'): out.append(f"{tag}/{ {'justified': 'adequate', 'not-justified': 'inadequate'}.get(s['final'], s['final']) if sid == 'statistical-power' else s['final'] }")   # the site reads adequate or inadequate for sample size
    have = {t.rsplit('/', 1)[0] for t in out}
    return out + [t for t in site_tags(paper) if t.rsplit('/', 1)[0] not in have]


MISSING_WORDS = {'', 'not reported', 'not available', 'n/a', 'na', 'none', 'unknown'}


def _given(v):
    """A value the extraction actually gave, or None. The model writes "Not reported" for a missing year, venue or DOI, and
    that string used to land in apaYear, apaContainer, doi and a "https://doi.org/Not reported" link (SRC-058, JP, 2026-12-20)."""
    return None if v is None or str(v).strip().lower() in MISSING_WORDS else v


def properties_rows(citekey, pic_paper, paper, models, date):
    p = {k: _given(v) for k, v in (pic_paper or {}).items()}; prov = {x['id']: x for x in (paper or {}).get('provenance', [])}
    def res(i): return (prov.get(i) or {}).get('result', '')
    def m(rx, i, g=1):
        mm = re.search(rx, res(i)); return mm.group(g) if mm else None
    cit = m(r'OpenAlex counts (\d+)', 'citations'); selfc = re.search(r'(\d+) of (\d+) references with author data \((\d+)%\)', res('self-citation')); pub = m(r'PubPeer lists (\d+)', 'pubpeer')
    doaj = res('doaj'); peer = res('peer-review-status'); typ = re.search(r'Published as ([\w-]+)', peer)
    # When the extraction gives no year or venue, take them from the OpenAlex record ("Published as journal-article in <venue> (<year>)"),
    # then the year from the citekey, so every source has a year on the home page's chart (design review, 2026-12-20).
    oa = re.search(r'Published as [\w-]+ in (.+?) \((\d{4})\)', peer or '')
    if not p.get('venue') and oa: p['venue'] = oa.group(1)
    if not p.get('year'): p['year'] = (oa.group(2) if oa else None) or (re.search(r'(\d{4})$', citekey or '') or [None, None])[1]
    if p.get('doi') and not str(p['doi']).startswith('10.'): p['doi'] = None
    auths = [a.strip() for a in str(p.get('authors', '')).split(',') if a.strip()]
    lic = next((re.match(r'(\S+):', x['result']).group(1) for k, x in prov.items() if k.startswith('link-') and 'creativecommons' in x['result']), None)
    rows = {
        'dg_type': ('Source', 'template'), 'status': ('test, not validated', 'write_src.py'), 'keywords': (NA, 'not extracted by the pipeline yet'), 'rating': ('not rated', 'set by JP after review'),
        'tags': (', '.join(_tags(paper)) if paper else NA, 'quality-signals export (signal tag plus rating)'), 'doi': (p.get('doi') or NA, p.get('doi_source') or 'extraction (picost)'),
        'license': (lic or NA, 'link check in the provenance store'), 'license_source': ('provenance link check' if lic else NA, ''), 'oa_status': (NA, 'needs the open-access lookup (oa_lookup.py)'),
        'citationCount': (cit or NA, 'OpenAlex, provenance store'), 'citationCountSource': ('OpenAlex' if cit else NA, ''), 'predatoryPublisherFlag': (NA, 'not checked'), 'critiqueStatus': (NA, 'not checked'),
        'authors': ('; '.join(auths) or NA, 'extraction (picost)'), 'authorTrackRecord': (res('author-track-record') or NA, 'OpenAlex, provenance store'), 'pubType': (typ.group(1) if typ else NA, 'provenance store'),
        'selfCitationRate': (f'{int(selfc.group(1)) / int(selfc.group(2)):.3f}' if selfc else NA, 'provenance store'), 'selfCitationChecked': (f'{selfc.group(1)} of {selfc.group(2)} references had author metadata sharing an author' if selfc else NA, 'provenance store'),
        'doajListed': (('no' if 'not listed' in doaj else 'yes') if doaj else NA, 'DOAJ, provenance store'), 'pubpeerCommentCount': (pub or NA, 'PubPeer, provenance store'),
        'crossNodeChecked': (NA, 'needs the cross-node check'), 'crossNodeCorroborated': (NA, 'needs the cross-node check'), 'nameConsistency': (NA, 'not checked'), 'nameConsistencyNote': (NA, ''),
        'apaTitle': (p.get('title') or NA, 'extraction (picost)'), 'apaContainer': (p.get('venue') or NA, 'extraction (picost)'), 'apaYear': (p.get('year') or NA, 'extraction (picost)'),
        'apaVolume': (NA, 'needs the Crossref record'), 'apaArticleNumber': (NA, 'needs the Crossref record'), 'apaLandingUrl': (f"https://doi.org/{p['doi']}" if p.get('doi') else NA, 'built from the DOI'),
        'apaAuthors': ('; '.join(auths) or NA, 'extraction (picost)'), 'peerReviewStatus': ('peer-reviewed' if typ and typ.group(1) == 'journal-article' else NA, 'provenance store'), 'peerReviewNote': (peer or NA, 'provenance store'),
        'curatedWithModel': (models, 'call log of the run'), 'curatedWithModelDate': (date, 'call log of the run'), 'citekey': (citekey, 'vault'),
        'nodeTypeId': (NODE_TYPE_ID_SOURCE, 'Discourse Graph node type of Source pages'), 'nodeInstanceId': ('assigned when the page is first written', 'new time-ordered id (UUID 7) on first write, kept on every rewrite')}
    return [(k, *rows[k]) for k in PROPERTY_ORDER]


def properties_table(rows):
    """Quiet collapsed table of where each Properties value came from (the values themselves are in the page's front matter)."""
    out = ['<details class="provenance-quiet">', '<summary>Property sources (where each value in the Properties above came from)</summary>', '', '| Property | Source |', '| --- | --- |']
    out += [f'| `{k}` | {cell(src) or "n/a"} |' for k, v, src in rows]
    return '\n'.join(out + ['', '</details>']) + '\n'


NODE_TYPE_ID_SOURCE = 'node_WloBZlAOaEodMKQ82S_Dn'   # the Discourse Graph node type of every Source page (the same value on all 27 older source pages)
LIST_KEYS = {'tags', 'authors', 'apaAuthors', 'aliases', 'cssclasses'}


def _yv(k, v):
    import json as _j
    if k == 'apaAuthors':   # the web app reads apaAuthors as a list of {given, family} (lib/apa.ts), as the older source pages wrote it
        names = v if isinstance(v, list) else [x.strip() for x in str(v).split(';') if x.strip()]
        return '\n' + '\n'.join(f'  - given: {_j.dumps(" ".join(n.split()[:-1]), ensure_ascii=False)}\n    family: {_j.dumps(n.split()[-1] if n.split() else n, ensure_ascii=False)}' for n in names) if names else ' []'
    if k in LIST_KEYS:
        items = v if isinstance(v, list) else [x.strip() for x in str(v).replace(', ', '; ').split(';') if x.strip()] if k != 'tags' else [x.strip() for x in str(v).split(',') if x.strip()]
        return '\n' + '\n'.join(f'  - {_j.dumps(x, ensure_ascii=False)}' for x in items) if items else ' []'
    if v in ('yes', 'no') and k in ('doajListed',): return ' ' + ('true' if v == 'yes' else 'false')
    if isinstance(v, str) and re.fullmatch(r'\d+', v) and k in ('citationCount', 'pubpeerCommentCount', 'apaYear'): return f' {v}'
    if isinstance(v, str) and re.fullmatch(r'0\.\d+', v) and k == 'selfCitationRate': return f' {v}'
    return ' ' + _j.dumps(v, ensure_ascii=False)


def properties_yaml(rows, head, tail):
    """The page's front matter, in the field order of the older source pages. rows: [(key, value, source)]; head and tail are (key, value) pairs written before and after (aliases first, run details last).
    Values that a list takes (tags, authors, apaAuthors, aliases) become YAML lists, so Obsidian shows them in its Properties panel."""
    d = {k: v for k, v, _ in rows}; order = [k for k, _ in head] + [k for k, _, _ in rows if k not in dict(head) and k not in dict(tail)] + [k for k, _ in tail]
    vals = {**d, **dict(head), **dict(tail)}
    return '\n'.join(['---'] + [f'{k}:{_yv(k, vals[k])}' for k in order] + ['---'])


# ------------------------------------------------------------------ AI use (GAMER key elements)
STEP = {
    'picost': ('extracted findings from the PDF', 'quotes located by script; second read'),
    'recheck': ('second read of the findings', 'compared with the first read by script'),
    'adjudicate': ('settled read disagreements', 'person spot-checks'),
    'checks_vision': ('looked at finding crops', 'disputes to another model'),
    'checks_opus': ('settled crop disputes', 'person spot-checks'),
    'draft_r0': ('drafted nodes', 'writing-rules script; detail check by another model'),
    'draft_r1': ('revised nodes', 'same checks'), 'draft_vote': ('voted between drafts', 'same checks'), 'draft_tie': ('settled a split vote', 'same checks'),
    'draft_check': ('checked node details', 'flagged nodes go to a person'), 'draft_rework': ('fixed low-scoring EVDs', 'decision models rescore'),
    'qs': ('rated quality signals and TRIPOD items', 'quote found in PDF by script; verifier models score it'),
    'qs_adjudicate': ('settled rating disagreements', 'person reviews'),
    'quote_check': ('read quote screenshots', 'compared with quote text by script'),
    'src_write': ('wrote this page', 'script checks numbers, quotes, links, tables; Neon judges Evidence bullets'),
    'src_judge': ('judged Evidence bullets', 'verdicts are audit flags for a person'),
}
PAGE_TASK = {'src_write': 'wrote the prose', 'src_judge': 'judged the Evidence bullets', 'qs': 'rated the two tables', 'qs_adjudicate': 'rated the two tables'}


def ai_use_table(calls, human, extra_note=''):
    """One row per model: its task on this page and in the pipeline, version and date, prompt ids, effort, human oversight and how its output was verified. Key elements of the GAMER checklist
    (tool and version, purpose, prompts, who reviewed, how verified; the nine items are answered for the project in pipeline/provenance/AI-disclosure.md)."""
    by = {}
    for c in calls: by.setdefault(c['model_id'], []).append(c)
    rows = []
    for mid, cs in by.items():
        steps = list(dict.fromkeys(c['step'] for c in cs)); dates = sorted({c['ts_utc'][:10] for c in cs}); eff = ', '.join(sorted({str(c.get('effort')) for c in cs if c.get('effort')})) or 'n/a'
        prompts = '<br>'.join(sorted({Path(c['prompt_file']).stem for c in cs if c.get('prompt_file')})) or 'n/a'   # one prompt id per line (JP, 2026-11-28)
        here = '; '.join(dict.fromkeys(PAGE_TASK[s] for s in steps if s in PAGE_TASK)) or 'made the nodes this page links to'
        pipe = ', '.join(dict.fromkeys(STEP[s][0] for s in steps if s in STEP)) or 'n/a'; ver = '; '.join(dict.fromkeys(STEP[s][1] for s in steps if s in STEP)) or 'n/a'
        rows.append((cs[0]['model'], here, pipe, f"`{mid}`, {dates[0] if len(dates) == 1 else dates[0] + ' to ' + dates[-1]}", prompts, eff, human, ver))
    rows.append(('Scripts (no model)', 'built the tables from data; cut the crops from the PDF', 'checks',
                 '`write_src.py`, `src_sections.py`, `src_crops.py`', 'n/a', 'n/a', human, 'tests in selftest.py; checks listed in the audit'))
    models = ', '.join(dict.fromkeys(r[0] for r in rows[:-1])); when = sorted({c['ts_utc'][:10] for c in calls})
    out = ['<details class="provenance-quiet">', f"<summary>AI use: {models} · {when[0] if when else ''} · {human}</summary>", '',
           '| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |', '| --- | --- | --- | --- | --- | --- | --- | --- |']
    out += [f'| {" | ".join(cell(x).replace("&lt;br&gt;", "<br>") for x in r)} |' for r in rows]
    out += ['', f"Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.{extra_note}", '', '</details>']
    return '\n'.join(out) + '\n', models, (when[0] if when else '')
