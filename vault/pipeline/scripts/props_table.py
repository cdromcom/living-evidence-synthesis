#!/usr/bin/env python3
"""A collapsed Properties table at the end of every SRC page and node page (JP, 2026-12-05): one row per front-matter property with its value, so that the tags, node IDs, aliases and the rest can be read in the page body as well as in the Properties panel. On an SRC page it replaces the older table that listed only where each value came from ('Property sources') and keeps that source as a third column. No bullet characters in cells: lists are joined with semicolons. Runs after write_nodes.py, src_node_props.py and node_props.py (write_nodes.py calls it last); safe to run again.
Usage: python3 props_table.py CITEKEY [CITEKEY ...]"""
import re, sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).parent))
import config as C

DG = C.VAULT / 'sysrev/dgraph'; SRC = DG / 'source'; MARK = '<!-- properties-table -->'
OLD = re.compile(r'<details class="provenance-quiet">\s*\n<summary>Property sources.*?</details>\n?', re.S)
NEW = re.compile(re.escape(MARK) + r'.*?</details>\n?', re.S)


def _val(v):
    if isinstance(v, list): return '; '.join(_val(x) for x in v)
    if isinstance(v, dict): return ' '.join(str(x) for x in v.values())
    return '' if v is None else str(v)


def _cell(t):
    return re.sub(r'\s+', ' ', t.replace('|', '/')).strip()


def table(fm, sources=None):
    rows = ['| Property | Value |' if not sources else '| Property | Value | Source |', '| --- | --- |' if not sources else '| --- | --- | --- |']
    for k, v in fm.items():
        r = f'| `{k}` | {_cell(_val(v))} |'
        rows.append(r if not sources else r + f' {_cell(sources.get(k, ""))} |')
    return '\n'.join(rows)


def _block(fm, sources=None):
    return f'{MARK}\n<details class="provenance-quiet">\n<summary>Properties (every value in the Properties panel above)</summary>\n\n{table(fm, sources)}\n\n</details>\n'


def _apply(path, with_sources):
    t = path.read_text(encoding='utf-8'); m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: return False
    fm = yaml.safe_load(m.group(1)); src = {}
    if with_sources:
        o = OLD.search(t)
        if o: src = {k: s.strip() for k, s in re.findall(r'^\| `([^`]+)` \| (.*?) \|$', o.group(0), re.M)}
        else:
            n = NEW.search(t); src = {}
            if n: src = {k: s.strip() for k, s in re.findall(r'^\| `([^`]+)` \| .*? \| (.*?) \|$', n.group(0), re.M)}
    block = _block(fm, src if with_sources else None)
    if OLD.search(t): t = OLD.sub(block, t)
    elif NEW.search(t): t = NEW.sub(block, t)
    else: t = t.rstrip('\n') + '\n\n' + block
    path.write_text(t, encoding='utf-8'); return True


def apply(ck):
    n = 0
    if (SRC / f'{ck}.md').exists(): n += _apply(SRC / f'{ck}.md', True)
    for fol in ('questions', 'claims', 'evidence', 'caveats'):
        for f in sorted((DG / fol).glob('*.md')):
            h = f.read_text(encoding='utf-8')[:12000]
            if re.search(rf'^citekey:\s*{re.escape(ck)}\s*$', h, re.M): n += _apply(f, False)
    return n


if __name__ == '__main__':
    for ck in sys.argv[1:]: print(ck, apply(ck), 'pages')
