#!/usr/bin/env python3
"""The Sample part of the Methods section of an SRC page as small tables: initial sample, screened out (with sub-rows), final sample (with sub-rows) (JP, 2026-12-05). Pure text functions; the model call (Sonnet 5.5, batch API, prompt src-sample-v1) is made by write_src.py (stage src_sample) or retrofit_src_layout.py.
  sample_text(body)            the Sample bullets of Methods as text, or ''
  request_text(sample, pdf)    what the model reads
  parse(answer)                the groups, or None when the answer is not the expected JSON
  check(groups, source)        the numbers and page references in the groups that are not in the source text (must be empty)
  apply(body, groups)          the body with the Sample bullets replaced by '**Sample.**' and one table per group"""
import json, re

BULLET = re.compile(r'^- \*\*(Sample|Other samples?)\b[^*]*\*\*')


def _span(lines):
    idx = [i for i, l in enumerate(lines) if BULLET.match(l)]
    if not idx: return None
    first = idx[0]; last = first; k = first + 1
    while k < len(lines):   # the bullets that follow, with blank lines between
        if BULLET.match(lines[k]): last = k
        elif lines[k].strip() and re.match(r'^- ', lines[k]): break
        elif lines[k].strip() and not lines[k].startswith(' '): break
        k += 1
    return first, last + 1


def sample_text(body):
    lines = body.split('\n'); sp = _span(lines)
    return '\n'.join(l for l in lines[sp[0]:sp[1]] if l.strip()) if sp else ''


def request_text(sample, pdf):
    return 'SAMPLE\n' + sample + '\n\nPDF_PAGES\n' + pdf


def parse(answer):
    m = re.search(r'\{.*\}', answer or '', re.S)
    try: g = json.loads(m.group(0))['groups']
    except Exception: return None
    ok = isinstance(g, list) and g and all(isinstance(x, dict) and isinstance(x.get('rows'), list) and x['rows'] and all(isinstance(r, dict) and r.get('label') for r in x['rows']) for x in g)
    return g if ok else None


def _nums(t):
    return {re.sub(r'[,\s]', '', n).rstrip('.') for n in re.findall(r'\d[\d,]*(?:\.\d+)?', t or '')}


def check(groups, source):
    """Numbers (commas removed) and page references that appear in the groups but not in the source (the SAMPLE bullets and the paper's text)."""
    src = _nums(source); bad = []
    for g in groups:
        for r in g['rows']:
            for n in _nums(' '.join(str(r.get(k, '')) for k in ('number', 'details'))):
                if n not in src: bad.append(n)
    return sorted(set(bad))


def _cell(t):
    return str(t or '').replace('|', '/').replace('\n', ' ').strip()


def render(groups):
    out = ['**Sample.**', '']
    for g in groups:
        if g.get('title'): out += [f"**{_cell(g['title'])}**", '']
        out += ['| Step | Number | Details |', '| --- | --- | --- |']
        parent = ''
        for r in g['rows']:   # a sub-row names its parent row in words; no bullet characters in table cells (JP, 2026-12-05)
            if not r.get('sub'): parent = _cell(r['label'])
            lab = f"{parent}, {_cell(r['label'])[:1].lower() + _cell(r['label'])[1:]}" if r.get('sub') and parent else _cell(r['label'])
            out.append(f"| {lab} | {_cell(r.get('number')) or 'Not reported'} | {_cell(r.get('details'))} |")
        out.append('')
    return out


def apply(body, groups):
    lines = body.split('\n'); sp = _span(lines)
    if not sp: return body
    return '\n'.join(lines[:sp[0]] + render(groups) + lines[sp[1]:])
