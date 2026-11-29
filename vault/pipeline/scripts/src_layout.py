#!/usr/bin/env python3
"""Page layout for SRC pages (JP, 2026-11-28). Pure text functions, no model, no network; write_src.assemble_page calls them after the model's text has been checked.
  restyle_headings(text)        Findings -> Evidence, Claim supported -> Claims, Caveats get a stop sign, Not reported gets a blank page
  nest_bullets(text)            each node bullet keeps its link; the paragraph and the quote move to labelled sub-bullets (skimmable)
  interleave(text, blocks)      each table or figure crop goes where the page first cites it (after the copied Methods table when there is one)
  readable_title(authors, year, title)   'Woelfle et al. 2024 - Benchmarking Human-AI Collaboration'
  uuid7()                       time-ordered id, the format of Discourse Graph nodeInstanceId values
"""
import os, re, time

HEAD_RENAME = {'❓ Question': '❓ Questions', '📊 Findings': '📊 Evidence', '💡 Claim supported': '💡 Claims', '🚧 Caveats': '🛑 Caveats', '📭 Not reported': '📄 Not reported'}
CITED_RE = re.compile(r'\b(Tables?|Figures?|Fig\.?)\s+(\d+[A-Za-z]?)(?:\s*(?:,|and|&|-|–)\s*(\d+[A-Za-z]?))*', re.I)
BULLET_RE = re.compile(r'^- \[\[(?P<target>[^\]|]+)\|(?P<label>[^\]]+)\]\]\s*(?P<rest>.*)$')
QUOTE_END_RE = re.compile(r'\s*(?P<q>"[^"]{8,}"|“[^”]{8,}”)\s*(?P<cite>\((?:pp?\.)\s*[^)]*\))\.?\s*$')


def restyle_headings(text):
    for old, new in HEAD_RENAME.items(): text = re.sub(rf'^### {re.escape(old)}\s*$', f'### {new}', text, flags=re.M)
    return text


def _section(line, cur):
    m = re.match(r'^###\s+\S+\s+(.*?)\s*$', line)
    return m.group(1) if m else (cur if not line.startswith('## ') else '')


def node_notes(text):
    """The text outside each node link, kept for the node pages and tooltips: {id: {type, target, label, headline, level, result, prose, quote}}. Question bullets keep the reworded question as prose."""
    notes, cur = {}, ''
    for line in text.splitlines():
        cur = _section(line, cur); m = BULLET_RE.match(line)
        if not m: continue
        tgt, label, rest = m.group('target'), m.group('label'), m.group('rest').strip(); node_id = label.split(' - ')[0].strip(); nid = node_id.split()[-1]; d = {'type': node_id.split()[0], 'target': tgt, 'label': label}
        if cur in ('Findings', 'Evidence'):
            h = re.match(r'\*\*(.+?)\*\*\s*(.*)$', rest); head, body = (h.group(1).strip().rstrip('.'), h.group(2).strip()) if h else (None, rest)
            lv = re.match(r'((?:Primary|Secondary|Tertiary)\s+evidence(?:,\s*not yet confirmed by a human)?)\.?\s*(.*)$', body, re.I)
            d.update(headline=head, level=lv.group(1) if lv else None, result=lv.group(2) if lv else body)
        elif cur in ('Caveats',):
            h = re.match(r'\*\*(.+?)\*\*\s*(.*)$', rest); body = h.group(2).strip() if h else rest; q = QUOTE_END_RE.search(body)
            if q: d['quote'] = f"{q.group('q')} {q.group('cite')}"; body = body[:q.start()].strip()
            d.update(headline=h.group(1).strip().rstrip('.') if h else None, prose=body)
        else: d.update(prose=rest)
        notes[nid] = d
    return notes


def link_only(text):
    """Every node bullet in Question, Evidence, Claims and Caveats is the link and nothing else (JP, 2026-11-28). An Evidence link reads 'EVD E-F1 · headline'; the other links keep their label.
    The text that stood after the link is kept in node_notes() for the node page and for a hover tooltip in the app."""
    out, cur = [], ''
    # merged questions: several bullets point to one page; keep the bullet whose wording is the page's own (the canonical wording)
    own = {}
    for line in text.splitlines():
        cur = _section(line, cur); m = BULLET_RE.match(line)
        if m and cur in ('Question', 'Questions'):
            tgt = m.group('target'); title = re.sub(r'[\\/:*?"<>|#^\[\]]', '', m.group('label').split(' - ', 1)[-1]); stem = tgt.rsplit('/', 1)[-1].split(' - ', 1)[-1]
            if tgt not in own or ' '.join(title.split()).rstrip('?. ') == stem.rstrip('?. '): own[tgt] = line
    seen, cur = set(), ''
    for line in text.splitlines():
        cur = _section(line, cur); m = BULLET_RE.match(line)
        if m and cur in ('Question', 'Questions'):
            if m.group('target') in seen or own.get(m.group('target')) != line: continue
            seen.add(m.group('target'))
        if not m or cur not in ('Question', 'Questions', 'Findings', 'Evidence', 'Claim supported', 'Claims', 'Caveats'): out.append(line); continue
        tgt, label, rest = m.group('target'), m.group('label'), m.group('rest').strip()
        if cur in ('Findings', 'Evidence'):
            h = re.match(r'\*\*(.+?)\*\*', rest)
            if h: label = f"{label.split(' - ')[0].strip()} · {h.group(1).strip().rstrip('.')}"
        out.append(f'- [[{tgt}|{label}]]')
    return '\n'.join(out)


def _mentions(line, kind, num):
    for m in CITED_RE.finditer(line):
        if (('figure' if m.group(1).lower().startswith('fig') else 'table') == kind) and num in re.findall(r'\d+[A-Za-z]?', m.group(0)): return True
    return False


def _end_of_item(lines, i):
    """Index just after the top-level item that contains line i (a list item with its sub-bullets, or a paragraph)."""
    j = i + 1
    while j < len(lines):
        l = lines[j]
        if l.strip() and not l.startswith((' ', '\t')) and not l.startswith('|'): break
        j += 1
    while j > i + 1 and not lines[j - 1].strip(): j -= 1
    return j


def interleave(text, blocks, first_node=None):
    """blocks: {(kind, num): [lines]} (a callout per crop). Each goes after the copied table with that label in Methods ('**Table N, p. P.**' caption then table rows), else after the top-level item
    that first cites it. A table or figure that the text never cites is put at the end of the text (never dropped)."""
    lines = text.split('\n'); place = []   # (index after which to insert, key)
    for (kind, num), blk in blocks.items():
        idx = None
        for i, l in enumerate(lines):   # copied table in Methods
            if re.match(rf'^\*\*{kind.capitalize()} {re.escape(num)}\b', l.strip()):
                j = i + 1
                while j < len(lines) and not lines[j].lstrip().startswith('|'): j += 1
                if j - i <= 4:
                    while j < len(lines) and lines[j].lstrip().startswith('|'): j += 1
                    idx = j; break
        if idx is None and first_node and first_node.get((kind, num)):   # the text that cites it now lives on the node page: put the crop after that node's bullet
            tag = f"{first_node[(kind, num)]} "
            for i, l in enumerate(lines):
                if l.startswith('- [[') and (f'|{tag}' in l or f' {tag}' in l.split('|')[-1][:12] or re.search(rf'\|[A-Z]{{3}} {re.escape(first_node[(kind, num)])}\b', l)): idx = _end_of_item(lines, i); break
        if idx is None:
            for i, l in enumerate(lines):
                if l.startswith(('#', '>', '|')) or '![[' in l: continue
                if _mentions(l, kind, num):
                    k = i
                    while k > 0 and (lines[k].startswith((' ', '\t')) or not lines[k].strip()): k -= 1
                    idx = _end_of_item(lines, k); break
        place.append((idx if idx is not None else len(lines), (kind, num)))
    for idx, key in sorted(place, key=lambda x: -x[0]):   # from the end, so earlier indexes stay valid
        ins = [''] + blocks[key] + ['']
        lines[idx:idx] = ins
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines))


def cited_tables(text):
    """[('table', '2'), ...] for every table cited in a text, in order."""
    out = []
    for m in CITED_RE.finditer(text or ''):
        kind = 'figure' if m.group(1).lower().startswith('fig') else 'table'
        for num in re.findall(r'\d+[A-Za-z]?', m.group(0)):
            if (kind, num) not in out: out.append((kind, num))
    return out


def first_citing_nodes(notes, kinds_nums):
    """{(kind, num): id of the first node whose text cites it}, from node_notes() (ids in the order of the page)."""
    out = {}
    for kn in kinds_nums:
        for nid, d in notes.items():
            if any(_mentions(str(d.get(k) or ''), *kn) for k in ('result', 'prose')): out[kn] = nid; break
    return out


def cited_by_notes(notes, kind, num):
    return [nid for nid, d in notes.items() if any(_mentions(str(d.get(k) or ''), kind, num) for k in ('result', 'prose'))]


def cited_by(text, kind, num):
    """Node ids (E-F1, C-C2, V-V3) of the bullets that cite this table or figure."""
    ids, cur = [], None
    for l in text.split('\n'):
        m = BULLET_RE.match(l)
        if m: cur = re.search(r'\b([A-Z]-[A-Z]\d+)\b', m.group('label')); cur = cur.group(1) if cur else None
        elif l.strip() and not l.startswith((' ', '\t')): cur = None
        if cur and _mentions(l, kind, num) and cur not in ids: ids.append(cur)
    return ids


_SMALL = {'a', 'an', 'the', 'of', 'and', 'or', 'for', 'in', 'on', 'to', 'with', 'by', 'at', 'vs'}


def readable_title(authors, year, title):
    """'Woelfle et al. 2024 - Benchmarking Human-AI Collaboration': first author's family name (two authors: both, joined with 'and'), the year, and the title cut at a colon or at the first
    preposition after the first two words, in title case, with en dashes written as hyphens."""
    names = [a.strip() for a in re.split(r';|,(?![^()]*\))', str(authors or '')) if a.strip()]
    fam = lambda n: n.split()[-1] if n.split() else n
    who = '' if not names else (fam(names[0]) if len(names) == 1 else f'{fam(names[0])} and {fam(names[1])}' if len(names) == 2 else f'{fam(names[0])} et al.')
    t = re.sub(r'[–—]', '-', str(title or '')).split(':')[0].strip(); w = t.split()
    for i in range(2, len(w)):
        if w[i].lower() in ('for', 'in', 'with', 'on', 'using', 'via', 'from', 'to', 'of') and len(w) - i > 1: w = w[:i]; break
    cap = ' '.join(x if (x.isupper() or '-' in x and x[:2].isupper()) else (x.lower() if k and x.lower() in _SMALL else x[:1].upper() + x[1:]) for k, x in enumerate(w))
    return ' - '.join(x for x in (f'{who} {year}'.strip(), cap) if x)


def uuid7():
    """UUID version 7: 48-bit millisecond timestamp, version and variant bits, random rest."""
    ms = int(time.time() * 1000); r = int.from_bytes(os.urandom(10), 'big')
    n = (ms << 80) | (0x7 << 76) | (((r >> 62) & 0xFFF) << 64) | (0x2 << 62) | (r & ((1 << 62) - 1))
    h = f'{n:032x}'; return f'{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}'


if __name__ == '__main__':
    print(readable_title('Tim Woelfle, Julian Hirt, P Janiaud', 2024, 'Benchmarking Human–AI collaboration for common evidence appraisal tools')); print(uuid7())
