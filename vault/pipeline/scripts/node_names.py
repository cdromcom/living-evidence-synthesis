#!/usr/bin/env python3
"""One place for the vault file name and the wikilink of a discourse-graph node (JP, 2026-11-27). write_src.py uses it for the links on SRC pages; the writer that puts drafted nodes into the vault
must import node_stem() for the file name, so that a link on an SRC page and the node file always agree.
  node_stem(node)   'EVD - <title>' shortened so that the path sysrev/dgraph/<folder>/<stem>.md stays at 150 characters or less (Skill-references.md, Naming Conventions)
  node_link(node)   [[sysrev/dgraph/<folder>/<stem>|<TYPE> <id> - <full title>]]  (the vault's own form is [[<short filename>|<PREFIX> - <full title>]]; the draft id is added so a reader can tell which node is meant)
A node is the dict of the drafts file: id, type (EVD, QUE, CLM, CVT) and statement, title or limitation."""
import json, re
from pathlib import Path
FOLDER = {'EVD': 'evidence', 'QUE': 'questions', 'CLM': 'claims', 'CVT': 'caveats'}
MAX_PATH = 150


def node_title(n):
    return n.get('statement') or n.get('title') or n.get('limitation') or n['id']


def clean(t):
    return ' '.join(re.sub(r'[\\/:*?"<>|#^\[\]]', '', t).split())


MERGES_FILE = Path(__file__).resolve().parents[1] / 'provenance' / 'question-merges.json'
_merges = {}


def merges():
    """Approved question merges ({(paper, id): group}) from pipeline/provenance/question-merges.json (written by question_merges.py, approved by JP). A node that is a member of a group
    gets the file name of the group's canonical question, so every SRC page that asks it links to the one page."""
    if not _merges and MERGES_FILE.exists():
        for g in json.loads(MERGES_FILE.read_text(encoding='utf-8')).get('groups', []):
            if g.get('status') == 'approved':
                for m in g['members']: _merges[(m['paper'], m['id'])] = g
        _merges['_loaded'] = True
    return _merges


def group_of(n):
    """The approved merge group of a QUE node that carries `_paper`, or None."""
    return merges().get((n.get('_paper'), n['id'])) if n.get('type') == 'QUE' and n.get('_paper') else None


def set_headlines(nodes, text):
    """The short headline of each EVD and CVT is the bold text that follows its link in the SRC answer, '- [[E-F5]] **Venue documents moved scores toward human ratings.** ...'. It becomes the file name and the title of the node page (JP, 2026-11-29); the complete statement stays in aliases."""
    for m in re.finditer(r'^\s*-\s*\[\[([^\]|\n]+)\]\]\s*\*\*(.+?)\*\*', text, re.M):
        n = nodes.get(m.group(1).strip())
        if n and n.get('type') in ('EVD', 'CVT'): n['headline'] = m.group(2).strip().rstrip('.')


def node_stem(n):
    g = group_of(n)
    if g: n = {'type': 'QUE', 'id': g['canonical']['id'], 'title': g['canonical_title']}   # a merged question is written under its canonical question's file name
    typ = n['type']; room = MAX_PATH - len(f'sysrev/dgraph/{FOLDER[typ]}/') - len('.md') - len(f'{typ} - ')
    t = clean(n['headline'] if typ in ('EVD', 'CVT') and n.get('headline') else node_title(n))   # EVD and CVT: the short headline
    if len(t) > room: t = t[:room].rsplit(' ', 1)[0]
    return f"{typ} - {t.rstrip('.,;: ')}"


def node_link(n):
    typ = n['type']; return f"[[sysrev/dgraph/{FOLDER[typ]}/{node_stem(n)}|{typ} {n['id']} - {clean(node_title(n))}]]"
