#!/usr/bin/env python3
"""Groups the Tools list of the Methods section of an SRC page by type (JP, 2026-11-30). Pure text functions; the model call (Sonnet 5.5, batch API, prompt src-tools-v1) is made by write_src.py, stage src_tools.

The model sees the tool lines as a numbered list and answers with line numbers per type, never with text. rebuild() puts the original lines back under one sub-bullet per type, in a fixed order, so no wording can change.
  tool_lines(body)        the list of '  - **Name.** what it did' lines under '- **Tools.**', or the loose bullets of Methods that are not Design, Sample or Procedure (a Tools header is added); [] when there are fewer than three
  request_text(lines)     the numbered list sent to the model
  parse(answer, n)        {type: [line numbers]} or None when the answer is not valid (a number missing, repeated or out of range)
  rebuild(body, groups)   the body with the Tools list grouped"""
import json, re

import json, re

TYPES = ['LLMs', 'PLMs', 'Datasets', 'Scripts & Packages', 'Platforms & Apps', 'Instruments & Guidelines', 'Other']
TOOLS_RE = re.compile(r'^- \*\*Tools\.\*\*\s*$')
MIN_LINES = 3   # one or two tools need no grouping
KNOWN = {'design', 'tools', 'sample', 'samples', 'other samples', 'procedure'}   # the top-level fields of Methods; any other bold bullet between Design and Sample is a tool the model listed without a Tools header (Bougie, 30 Nov)


def _loose(lines):
    """(first, last) line numbers of the top-level Methods bullets that are not a known field, when they are contiguous, each one line long, and at least MIN_LINES of them; else None."""
    h = next((i for i, l in enumerate(lines) if re.match(r'^###\s+.*Methods\s*$', l)), None)
    if h is None: return None
    end = next((i for i in range(h + 1, len(lines)) if re.match(r'^#{2,3}\s', lines[i])), len(lines))
    tops = [(i, (re.match(r'^- \*\*([^*]+?)\*\*', lines[i]) or [None, None])[1]) for i in range(h + 1, end) if re.match(r'^- ', lines[i])]
    stray = [i for i, n in tops if n and n.strip().rstrip('.:').lower() not in KNOWN]
    if len(stray) < MIN_LINES: return None
    first, last = stray[0], stray[-1]
    if any(i < first or i > last for i, n in tops if n and n.strip().rstrip('.:').lower() not in KNOWN): return None
    if [i for i, n in tops if first <= i <= last] != stray: return None   # a known field sits among them
    if any(lines[k].strip() and not re.match(r'^- ', lines[k]) for k in range(first, last + 1)): return None   # continuation lines: leave the page alone
    return first, last


def _span(lines):
    """(start, end, kind): a '- **Tools.**' bullet with its nested lines (kind 'list'), or loose tool bullets of Methods (kind 'loose'); None when there is nothing to group."""
    for i, l in enumerate(lines):
        if TOOLS_RE.match(l):
            j = i + 1
            while j < len(lines) and re.match(r'^ {2,}- ', lines[j]): j += 1
            return i, j, 'list'
    lo = _loose(lines)
    return (lo[0], lo[1] + 1, 'loose') if lo else None


def _items(lines, sp):
    i, j, kind = sp
    return [re.sub(r'^\s*- ', '', l) for l in lines[i + 1:j]] if kind == 'list' else [re.sub(r'^- ', '', l) for l in lines[i:j] if l.strip()]


def tool_lines(body):
    lines = body.split('\n'); sp = _span(lines)
    if not sp: return []
    its = _items(lines, sp)
    return its if len(its) >= MIN_LINES else []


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
    lines = body.split('\n'); sp = _span(lines); items = _items(lines, sp); new = []
    for t in TYPES:
        if t in groups: new += [f'  - **{t}.**'] + [f'    - {items[i - 1]}' for i in sorted(groups[t])]
    i, j, kind = sp
    return '\n'.join(lines[:i] + ['- **Tools.**'] + new + lines[j:]) if kind == 'loose' else '\n'.join(lines[:i + 1] + new + lines[j:])
