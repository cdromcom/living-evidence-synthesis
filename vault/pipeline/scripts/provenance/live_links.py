#!/usr/bin/env python3
"""Live-link checks for the Quality Signals table (JP, 2026-11-28). Opens every code, data and registration link found in a paper and reports whether it answers.
Sources of links: the code-repo, data-repo and registration items already in the store, plus body links to ResearchBox (code and data) and AsPredicted or other registries.
A GitHub repository that exists but has no files is reported as live but empty. Labels: live, live but empty, not live, blocked to automated checks, no answer, no link in the paper.
  python3 live_links.py CITEKEY [--write]"""
import json, sys
from urllib.parse import urlparse
import link_check, store

KINDS = ('code', 'data', 'registration')


def _host(u): return urlparse(u if '://' in u else 'https://' + u).netloc.lower().removeprefix('www.')


def collect(items: list) -> dict:
    """{kind: [url, ...]} from the stored provenance items (body links only; the reference list is cited work, not this paper's materials)."""
    by = {i['id']: i for i in items}; out = {k: [] for k in KINDS}
    for r in (by.get('code-repo', {}).get('data') or {}).get('repositories', []): out['code'].append(r.get('repo_url'))
    dd = (by.get('data-repo', {}).get('data') or {})
    out['data'] += [d.get('input') for d in dd.get('datasets', [])] + list(dd.get('github_hosted_data_hints', []))
    out['registration'] += [r.get('url') for r in (by.get('registration', {}).get('data') or {}).get('registrations', [])]
    for i in items:
        if not i['id'].startswith('link-'): continue
        d = i.get('data') or {}; u = d.get('url') or i.get('url')
        if not u or d.get('in_references'): continue
        h = _host(u)
        if h.endswith('researchbox.org'): out['code'].append(u); out['data'].append(u)    # ResearchBox boxes hold code, data and materials
        elif d.get('class') == 'registry' or h.endswith('aspredicted.org'): out['registration'].append(u)
    return {k: sorted({u for u in v if u}) for k, v in out.items()}


def label_of(res: dict, empty=False) -> str:
    lab = res.get('label')
    if lab == 'ok': return 'live but empty' if empty else 'live'
    return {'dead': 'not live', 'redirect-to-login': 'not live (redirects to a login page)', 'blocked': 'blocked to automated checks', 'unreachable': 'no answer'}.get(lab, 'no answer')


def check(items: list) -> dict:
    urls = collect(items); empty = {r.get('repo_url') for i in items if i['id'] == 'code-repo' for r in (i.get('data') or {}).get('repositories', []) if r.get('empty')}
    out = {}
    for k, us in urls.items():
        rows = []
        for u in us:
            r = link_check.check_link({'url': u, 'context': '', 'doi': link_check.doi_of(u)})
            rows.append({'url': u, 'label': label_of(r, u in empty), 'http_status': r.get('http_status'), 'final_url': r.get('final_url')})
        out[k] = rows
    return out


def summarize(res: dict) -> str:
    bits = []
    for k in KINDS:
        rows = res.get(k) or []
        bits.append(f"{k}: " + ('; '.join(f"{r['label']} ({r['url']}, HTTP {r['http_status']})" for r in rows) if rows else 'no link in the paper'))
    return '. '.join(bits) + '.'


def item(items: list):
    res = check(items); n = sum(len(v) for v in res.values())
    bad = [r for v in res.values() for r in v if r['label'] not in ('live',)]
    status = 'unavailable' if n == 0 else ('flag' if bad else 'ok')
    return store.make_item('live-links', 'Live links (code, data, registration)', 'requests (HTTP check made now)', status, summarize(res), 'Each link was opened when this check ran; GitHub repositories also had their file count read.', '', None, None, res)


if __name__ == '__main__':
    ck = sys.argv[1]; st = store.load(); items = st['papers'][ck]['provenance']; it = item([i for i in items if i['id'] != 'live-links'])
    print(it['status'], it['result'])
    if '--write' in sys.argv:
        st['papers'][ck]['provenance'] = [i for i in items if i['id'] != 'live-links'] + [it]; store.STORE.write_text(json.dumps(st, indent=1, ensure_ascii=False)); print('written')
