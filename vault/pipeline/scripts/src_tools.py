#!/usr/bin/env python3
"""Groups the Tools list of the Methods section of an SRC page by type (JP, 2026-11-30). Pure text functions; the model call (Sonnet 5.5, batch API, prompt src-tools-v1) is made by write_src.py, stage src_tools.

The model sees the tool lines as a numbered list and answers with line numbers per type, never with text. rebuild() puts the original lines back under one sub-bullet per type, in a fixed order, so no wording can change.
  tool_lines(body)        the list of '  - **Name.** what it did' lines under '- **Tools.**', or [] when Tools is not a list of two or more lines
  request_text(lines)     the numbered list sent to the model
  parse(answer, n)        {type: [line numbers]} or None when the answer is not valid (a number missing, repeated or out of range)
  rebuild(body, groups)   the body with the Tools list grouped"""
import json, re

TYPES = ['LLMs', 'PLMs', 'Datasets', 'Scripts & Packages', 'Platforms & Apps', 'Instruments & Guidelines', 'Other']
TOOLS_RE = re.compile(r'^- \*\*Tools\.\*\*\s*$')
MIN_LINES = 3   # one or two tools need no grouping


def _span(lines):
    for i, l in enumerate(lines):
        if TOOLS_RE.match(l):
            j = i + 1
            while j < len(lines) and re.match(r'^ {2,}- ', lines[j]): j += 1
            return i, j
    return None


def tool_lines(body):
    lines = body.split('\n'); sp = _span(lines)
    if not sp or sp[1] - sp[0] - 1 < MIN_LINES: return []
    return [re.sub(r'^\s*- ', '', l) for l in lines[sp[0] + 1:sp[1]]]


def request_text(lines):
    return 'TOOLS\n' + '\n'.join(f'{i + 1}. {l}' for i, l in enumerate(lines))


def parse(answer, n):
    m = re.search(r'\{.*\}', answer or '', re.S)
    try: g = json.loads(m.group(0))['groups']
    except Exception: return None
    out = {}; seen = []
    for x in g:
        t = x.get('type') if x.get('type') in TYPES else 'Other'
        for i in x.get('items', []):
            if not isinstance(i, int): return None
            seen.append(i); out.setdefault(t, []).append(i)
    return out if sorted(seen) == list(range(1, n + 1)) else None


def rebuild(body, groups):
    lines = body.split('\n'); sp = _span(lines); items = [re.sub(r'^\s*- ', '', l) for l in lines[sp[0] + 1:sp[1]]]; new = []
    for t in TYPES:
        if t in groups: new += [f'  - **{t}.**'] + [f'    - {items[i - 1]}' for i in sorted(groups[t])]
    return '\n'.join(lines[:sp[0] + 1] + new + lines[sp[1]:])
