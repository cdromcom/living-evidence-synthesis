#!/usr/bin/env python3
"""The Summary callout and the Methods text of an SRC page structured by the PIRD-OT schema (JP, 2026-12-05). Pure text functions; the model call (Sonnet 5.5, batch API, prompt src-pirdot-v1) is made by write_src.py (stage src_pirdot) or retrofit_src_layout.py.
  methods_text(body)        the Methods section as text, or ''
  summary_text(body)        the Summary callout as text
  request_text(...)         what the model reads
  parse(answer)             {'summary': {...}, 'methods': {...}} or None
  check(obj, source)        numbers in the answer that are not in the source text (must be empty)
  apply(body, obj)          the body with the new Summary (five labelled paragraphs: Question, Method, Results, Claims, Caveats) and Methods bullets in PIRD-OT order"""
import json, re

S_KEYS = ['Question', 'Method', 'Results', 'Claims', 'Caveats']
M_KEYS = ['Design', 'Population', 'Index test', 'Reference test', 'Diagnosis of interest', 'Outcome', 'Timeframe']
M_LABEL = {'Design': 'Design', 'Population': 'Population (P)', 'Index test': 'Index test (I)', 'Reference test': 'Reference test (R)', 'Diagnosis of interest': 'Diagnosis of interest (D)', 'Outcome': 'Outcome (O)', 'Timeframe': 'Timeframe (T)'}
SUMMARY_RE = re.compile(r'^>\s*\[!\w+\]-?\s*\*\*Summary\*\*')


def _methods_span(lines):
    h = next((i for i, l in enumerate(lines) if re.match(r'^###\s+.*Methods\s*$', l)), None)
    if h is None: return None
    e = next((i for i in range(h + 1, len(lines)) if re.match(r'^#{2,3}\s', lines[i])), len(lines))
    return h, e


def methods_text(body):
    lines = body.split('\n'); sp = _methods_span(lines)
    return '\n'.join(lines[sp[0] + 1:sp[1]]).strip() if sp else ''


def summary_text(body):
    lines = body.split('\n'); i = next((k for k, l in enumerate(lines) if SUMMARY_RE.match(l)), None)
    if i is None: return ''
    out = []
    for l in lines[i + 1:]:
        if not l.startswith('>'): break
        out.append(re.sub(r'^>\s?', '', l))
    return ' '.join(' '.join(out).split())


def request_text(summary, methods, pdf):
    return 'SUMMARY\n' + summary + '\n\nMETHODS\n' + methods + '\n\nPDF_PAGES\n' + pdf


def parse(answer):
    m = re.search(r'\{.*\}', answer or '', re.S)
    try: o = json.loads(m.group(0)); s, me = o['summary'], o['methods']
    except Exception: return None
    ok = all(isinstance(s.get(k), str) and s[k].strip() for k in S_KEYS) and all(isinstance(me.get(k), dict) and isinstance(me[k].get('head'), str) and me[k]['head'].strip() and isinstance(me[k].get('details', []), list) for k in M_KEYS)
    return o if ok else None


def _nums(t):
    return {re.sub(r'[,\s]', '', n).rstrip('.') for n in re.findall(r'\d[\d,]*(?:\.\d+)?', t or '')}


def check(obj, source):
    src = _nums(source)
    texts = list(obj['summary'].values()) + [x for v in obj['methods'].values() for x in [v['head']] + [str(d) for d in v.get('details', [])]]
    return sorted({n for v in texts for n in _nums(v) if n not in src})


def summary_words(obj):
    return sum(len(obj['summary'][k].split()) for k in S_KEYS)


def apply(body, obj):
    lines = body.split('\n'); i = next((k for k, l in enumerate(lines) if SUMMARY_RE.match(l)), None)
    if i is not None:
        j = i + 1
        while j < len(lines) and lines[j].startswith('>'): j += 1
        new = [lines[i]]
        for k in S_KEYS: new += [f"> **{k}:** {obj['summary'][k].strip()}", '>']
        lines = lines[:i] + new[:-1] + lines[j:]
    sp = _methods_span(lines)
    if sp:
        sect = lines[sp[0] + 1:sp[1]]; keep = {}
        # pieces of the old Methods section that stay: the Sample and Tools tables with their labels, the Procedure list, and any other bullets (for example Page locators)
        blocks = []; cur = []
        for l in sect:
            if re.match(r'^- \*\*', l) or re.match(r'^\*\*(Sample|Tools)[.:]?\*\*\s*$', l):
                if cur: blocks.append(cur)
                cur = [l]
            else: cur.append(l)
        if cur: blocks.append(cur)
        def name(b): return re.match(r'^(?:- )?\*\*([^*\n]+?)[.:]?\*\*', b[0]).group(1).strip() if re.match(r'^(?:- )?\*\*', b[0]) else ''
        tab = {name(b).lower(): b for b in blocks}
        sample = next((b for b in blocks if name(b).lower().startswith('sample') and any(x.startswith('|') for x in b)), None)
        tools = next((b for b in blocks if name(b).lower() == 'tools'), None)
        proc = next((b for b in blocks if name(b).lower() == 'procedure'), None)
        drop = {'design', 'sample', 'tools', 'procedure', 'metrics', 'metrics, continued', 'other samples', 'sample, continued'} | {v.lower() for v in M_LABEL.values()} | {k.lower() for k in M_KEYS}
        extra = [b for b in blocks if name(b).lower() not in drop and b is not sample and b is not tools and b is not proc and name(b)]
        def strip(b): return [x for x in b if True]
        out = ['']
        for k in M_KEYS:
            mk = obj['methods'][k]; out += [f"- **{M_LABEL[k]}:** {mk['head'].strip()}"] + [f"  - {str(d).strip()}" for d in mk.get('details', []) if str(d).strip()] + ['']
            if k == 'Population' and sample: out += strip(sample) + ([] if sample[-1].strip() == '' else [''])
            if k == 'Index test' and tools: out += strip(tools) + ([] if tools[-1].strip() == '' else [''])
        if proc: out += strip(proc)
        for b in extra: out += [''] + strip(b)
        lines = lines[:sp[0] + 1] + out + [''] + lines[sp[1]:]
    return fix_label_periods('\n'.join(lines))


def fix_label_periods(body):
    """No period after a bold label in Methods (JP, 2026-12-05): a label alone on its line loses the period (**Tools.** becomes **Tools**), a label that starts a sentence takes a colon (**Design.** text becomes **Design:** text), and so does a tool name at the start of a table cell. Only the Methods section is changed."""
    lines = body.split('\n'); sp = _methods_span(lines)
    if not sp: return body
    for k in range(sp[0] + 1, sp[1]):
        l = lines[k]
        l = re.sub(r'^(\s*- )?\*\*([^*\n]+?)\.\*\*\s*$', r'\1**\2**', l)
        l = re.sub(r'^(\s*- )?\*\*([^*\n]+?)\.\*\*\s+(?=\S)', r'\1**\2:** ', l)
        l = re.sub(r'^(\|[^|]*\| )\*\*([^*|\n]+?)\.\*\*\s', r'\1**\2:** ', l)
        lines[k] = l
    return re.sub(r'\n{4,}', '\n\n\n', '\n'.join(lines))
