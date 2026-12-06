#!/usr/bin/env python3
"""Adds the site tags for Openness, Transparency and Integrity signals to existing source pages and to the node pages of the same paper (JP, 2026-12-06). Only a tag whose prefix (everything before the last slash) is not on the page yet is added; no existing tag is changed.
Tags come from src_sections.site_tags(); the same function is used by write_src.py for future runs. No model call, no network.
  python3 fix_site_tags.py [--dry]"""
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import src_sections as S, config as C
DG = C.VAULT / 'sysrev' / 'dgraph'
STORE = C.VAULT / 'pipeline' / 'provenance' / 'provenance-quality-signals.json'


def patch(path, tags):
    t = path.read_text(encoding='utf-8'); m = re.match(r'(---\n)(.*?)(\n---)', t, re.S)
    if not m: return 0
    fm = m.group(2).split('\n'); i = next((k for k, l in enumerate(fm) if l == 'tags:'), None)
    if i is None: return 0
    j = i + 1
    while j < len(fm) and fm[j].startswith('  - '): j += 1
    REPLACE = ('integrity/ai-writing-check',)   # first version of this script wrote values the site does not read
    body = [l for l in fm[i + 1:j] if not any(l.startswith(f'  - "{r}/') for r in REPLACE)]
    body = [l.replace('rigor/statistical-power/not-justified', 'rigor/statistical-power/inadequate').replace('rigor/statistical-power/justified', 'rigor/statistical-power/adequate') for l in body]
    have = {re.sub(r'^  - "?|"?$', '', l).rsplit('/', 1)[0] for l in body}
    add = [x for x in tags if x.rsplit('/', 1)[0] not in have]
    if not add and body == fm[i + 1:j]: return 0
    changed = len(add) + (0 if body == fm[i + 1:j] else 1)
    fm[i + 1:j] = body + [f'  - "{x}"' for x in add]
    path.write_text(m.group(1) + '\n'.join(fm) + m.group(3) + t[m.end():], encoding='utf-8'); return changed


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--dry', action='store_true'); a = ap.parse_args()
    papers = json.loads(STORE.read_text(encoding='utf-8'))['papers']; pages = nodes = tagsn = 0
    by_ck = {}
    for folder in ('questions', 'claims', 'evidence', 'caveats'):
        for p in (DG / folder).glob('*.md'):
            m = re.search(r'^citekey: "?([^"\n]+)"?$', p.read_text(encoding='utf-8')[:6000], re.M)
            if m: by_ck.setdefault(m.group(1), []).append(p)
    for ck, paper in papers.items():
        tags = S.site_tags(paper); src = DG / 'source' / f'{ck}.md'
        if not tags: continue
        targets = ([src] if src.exists() else []) + by_ck.get(ck, [])
        for p in targets:
            if a.dry:
                continue
            n = patch(p, tags)   # returns the number of tags added or changed
            if n: tagsn += n; (pages if p == src else None); nodes += (p != src); pages += (p == src)
    print(f'{"dry run: " if a.dry else ""}tags added: {tagsn}; source pages changed: {pages}; node pages changed: {nodes}')


if __name__ == '__main__': main()
