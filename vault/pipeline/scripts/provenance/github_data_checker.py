#!/usr/bin/env python3
"""Dataset quality for data hosted in a GitHub, GitLab or Codeberg repository (JP, 2026-11-28; FAIR-Checker cannot score a code host). Six criteria, each reported on its own for benchmarking:
  1 data files in open formats    at least one data file (csv, tsv, json, jsonl, parquet, xml, txt tables and similar) outside code and config folders; the share of data files in an open format is reported
  2 data description              a data card, datasheet, codebook or data dictionary file, or a README section that describes the data (words such as dataset, data, columns, fields, schema)
  3 licence                       GitHub recognises a licence for the repository (it may cover the code only; the note says so)
  4 release or tag                at least one release or tag, so a fixed version of the data can be cited
  5 archived with a DOI           a Zenodo record that points at the repository, or a Zenodo DOI in the README
     Rules: hidden folders (.obsidian, .idea and so on) and code, config and documentation folders are skipped; when a codebook, data card or data dictionary exists, Markdown notes (except README, SCHEMA, CODEBOOK and similar files) count as data.
  6 size and count (information)  number of data files, total size, largest file; not scored
Score = criteria 1 to 5 met, 0 to 5 (same scale as the howfairis code score). This is not FAIR-Checker and not a full FAIR assessment.
  python3 github_data_checker.py https://github.com/OWNER/REPO"""
import base64, json, re, sys
from urllib.parse import quote
import code_checker as cc
from _http import fetch, request_json_meta

OPEN_EXT = {'csv', 'tsv', 'json', 'jsonl', 'ndjson', 'parquet', 'xml', 'txt', 'tab', 'arrow', 'feather', 'yaml', 'yml'}
DATA_EXT = OPEN_EXT | {'xlsx', 'xls', 'sav', 'dta', 'rds', 'rdata', 'rda', 'pkl', 'pickle', 'h5', 'hdf5', 'npy', 'npz', 'sqlite', 'db', 'zip', 'gz'}
NOT_DATA_NAMES = {'package.json', 'package-lock.json', 'tsconfig.json', 'composer.json', 'composer.lock', 'pipfile.lock', 'yarn.lock', 'requirements.txt', 'license.txt', 'readme.txt', 'citation.cff', 'environment.yml', 'environment.yaml', 'conda.yml', 'conda.yaml', 'mkdocs.yml', 'docker-compose.yml', 'dockerfile', 'cmakelists.txt', 'manifest.json', 'settings.json', 'launch.json'}
NOT_DATA_DIRS = ('.git/', '.github/', '.vscode/', '.obsidian/', 'node_modules/', 'venv/', '.venv/', 'docs/', 'doc/', 'src/', 'code/', 'tests/', 'test/', 'scripts/', 'notebooks/')   # folders that hold code, configuration or documentation
DESC_NAMES = ('datacard', 'data_card', 'data-card', 'datasheet', 'data_sheet', 'codebook', 'code_book', 'data_dictionary', 'data-dictionary', 'dictionary', 'data_description', 'data-description', 'datasheet')
DOC_MD_NAMES = {'readme', 'codebook', 'schema', 'data-quality', 'data_quality', 'todo', 'changelog', 'contributing', 'license', 'licence', 'citation', 'code_of_conduct', 'security', 'claude', 'agents'}   # Markdown documentation files, never counted as data
MD_EXT = {'md', 'markdown'}
DESC_WORDS = re.compile(r'\b(dataset|data set|data files?|columns?|fields?|schema|annotations?|labels?|corpus)\b', re.I)


def is_data_path(p, md_is_data=False):
    """md_is_data: set when a codebook exists, because then Markdown notes are the coded data (for example an Obsidian vault of coded notes)."""
    low = p.lower(); name = low.rsplit('/', 1)[-1]; ext = name.rsplit('.', 1)[-1] if '.' in name else ''
    if any(seg.startswith('.') for seg in low.split('/')[:-1]): return False   # any hidden folder is application or tool configuration (.obsidian, .idea, .vscode, ...)
    if ext in MD_EXT:
        if not md_is_data or name.rsplit('.', 1)[0] in DOC_MD_NAMES or low.startswith('_archive/'): return False
        return True
    if ext not in DATA_EXT or name in NOT_DATA_NAMES: return False
    if any(low.startswith(d) or ('/' + d) in low for d in NOT_DATA_DIRS if d not in ('docs/', 'doc/')) and not re.search(r'(^|/)(data|dataset|datasets|corpus|annotations?)/', low): return False
    return True


ARCHIVE_DOI = re.compile(r'10\.(?:5281/zenodo|6084/m9\.figshare|5061/dryad|7910/DVN|17605/OSF\.IO|18112/openneuro|17632)[^\s)\]>\"\']*', re.I)   # DOI prefixes of Zenodo, Figshare, Dryad, Harvard Dataverse, OSF, OpenNeuro, Mendeley Data


def archive_dois(text): return sorted({m.group(0).rstrip('.,;') for m in ARCHIVE_DOI.finditer(text or '')})[:5]


def decide(files, readme_text, license_id, releases, tags, zenodo, desc_files, host_name='GitHub'):
    """The six criteria from facts already fetched (unit-testable offline). files: [(path, bytes)]."""
    md_is_data = bool(desc_files)   # a codebook or data dictionary means the Markdown notes are the coded data
    data = [(p, s) for p, s in files if is_data_path(p, md_is_data)]; opn = [(p, s) for p, s in data if p.lower().rsplit('.', 1)[-1] in OPEN_EXT | MD_EXT]
    c1 = bool(opn); c2 = bool(desc_files) or bool(readme_text and len(DESC_WORDS.findall(readme_text)) >= 3)
    c3 = bool(license_id and license_id != 'NOASSERTION'); c4 = bool(releases or tags); c5 = bool((zenodo or {}).get('doi_in_readme') or archive_dois(readme_text) or any(r.get('doi') for r in (zenodo or {}).get('records', [])))
    big = max(data, key=lambda x: x[1], default=None)
    line = next((l.strip()[:240] for l in (readme_text or '').splitlines() if len(DESC_WORDS.findall(l)) >= 1 and not l.lstrip().startswith(('#', '|', '[!['))), None)
    dois = sorted(set(list((zenodo or {}).get('doi_in_readme', [])) + archive_dois(readme_text)))[:3]
    ev = {'c1': [{'text': f'data file: {p}'} for p, _ in opn[:2]],
          'c2': [{'text': f'description file: {p}'} for p in desc_files[:2]] + ([{'text': f'README line: {line}'}] if line and not desc_files else []),
          'c3': [{'text': f'licence: {license_id}'}] if c3 else [],
          'c4': [{'text': 'release or tag: ' + ', '.join([r.get('tag') for r in releases if r.get('tag')] + list(tags))[:200]}] if c4 else [],
          'c5': [{'text': f'DOI: {x}'} for x in dois] if c5 else []}
    out = {'c1': {'met': c1, 'markdown_counted_as_data': md_is_data, 'data_files': len(data), 'open_format_files': len(opn), 'examples': [p for p, _ in data[:4]]},
            'c2': {'met': c2, 'description_files': desc_files[:3], 'readme_mentions': len(DESC_WORDS.findall(readme_text or ''))},
            'c3': {'met': c3, 'licence': license_id if c3 else None, 'note': f'{host_name} reports one licence for the whole repository; it may cover the code and not the data.' if c3 else 'No recognised licence.'},
            'c4': {'met': c4, 'releases': [r.get('tag') for r in releases][:3], 'tags': list(tags)[:3]},
            'c5': {'met': c5, 'zenodo_dois': [r.get('doi') for r in (zenodo or {}).get('records', []) if r.get('doi')][:3] + sorted(set(list((zenodo or {}).get('doi_in_readme', [])) + archive_dois(readme_text)))[:5]},
            'c6': {'data_files': len(data), 'total_bytes': sum(s for _, s in data), 'largest': {'path': big[0], 'bytes': big[1]} if big else None},
            'score': sum([c1, c2, c3, c4, c5])}
    for k, v in ev.items(): out[k]['evidence'] = v
    return out


def _zenodo_readme_only(readme):
    return {'records': [], 'doi_in_readme': archive_dois(readme), 'archived': False}   # Zenodo's reverse lookup is by GitHub address only; elsewhere the README is the evidence


def _readme_path(paths): return next((p for p in paths if p.lower().rsplit('/', 1)[-1].startswith('readme') and '/' not in p), None)


def _gitlab(owner, repo):
    pid = quote(f'{owner}/{repo}', safe=''); api = f'https://gitlab.com/api/v4/projects/{pid}'
    r, err, meta = request_json_meta('GET', api, params={'license': 'true'})
    if not r: return None, err, meta
    files, trunc = [], False
    for pg in range(1, 6):
        t, _, _ = request_json_meta('GET', api + '/repository/tree', params={'recursive': 'true', 'per_page': 100, 'page': pg})
        files += [(x['path'], 0) for x in t or [] if x['type'] == 'blob']
        if not t or len(t) < 100: break
    else: trunc = True
    rp = _readme_path([p for p, _ in files]); readme = ''
    if rp:
        f = fetch('GET', f'{api}/repository/files/{quote(rp, safe="")}/raw', params={'ref': r.get('default_branch')}); readme = f['text'] if f['status'] == 200 else ''
    rel, _, _ = request_json_meta('GET', api + '/releases', params={'per_page': 3}); tg, _, _ = request_json_meta('GET', api + '/repository/tags', params={'per_page': 3})
    lic = ((r.get('license') or {}).get('key') or '').upper() or None
    return {'files': files, 'readme': readme, 'license': lic, 'releases': [{'tag': x.get('tag_name')} for x in rel or []], 'tags': [x['name'] for x in tg or []], 'truncated': trunc,
            'url': f'https://gitlab.com/{owner}/{repo}', 'sizes': False}, None, meta


def _codeberg(owner, repo):
    api = f'https://codeberg.org/api/v1/repos/{owner}/{repo}'
    r, err, meta = request_json_meta('GET', api)
    if not r: return None, err, meta
    files, trunc, br = [], False, r.get('default_branch')
    for pg in range(1, 6):
        t, _, _ = request_json_meta('GET', f'{api}/git/trees/{quote(br or "", safe="")}', params={'recursive': 'true', 'per_page': 1000, 'page': pg})
        files += [(x['path'], x.get('size', 0)) for x in (t or {}).get('tree', []) if x['type'] == 'blob']
        if not (t or {}).get('truncated'): break
    else: trunc = True
    rp = _readme_path([p for p, _ in files]); readme = ''
    if rp:
        f = fetch('GET', f'{api}/raw/{quote(rp)}', params={'ref': br}); readme = f['text'] if f['status'] == 200 else ''
    rel, _, _ = request_json_meta('GET', api + '/releases', params={'limit': 3}); tg, _, _ = request_json_meta('GET', api + '/tags', params={'limit': 3})
    lic = next((p for p, _ in files if re.match(r'(licen[cs]e|copying|unlicense)', p.lower()) and '/' not in p), None)   # Codeberg's API does not name the licence; a licence file in the top folder counts
    return {'files': files, 'readme': readme, 'license': ('licence file: ' + lic) if lic else None, 'releases': [{'tag': x.get('tag_name')} for x in rel or []], 'tags': [x['name'] for x in tg or []], 'truncated': trunc,
            'url': f'https://codeberg.org/{owner}/{repo}', 'sizes': True}, None, meta


HOSTS = {'github.com': 'GitHub', 'gitlab.com': 'GitLab', 'codeberg.org': 'Codeberg'}


def check(url):
    """Data quality for data on GitHub, GitLab or Codeberg. Other code hosts (Bitbucket, SourceForge) are not assessed."""
    p = cc.parse_repo(url)
    if not p or p[0] not in HOSTS: return {'url': url, 'assessed': False, 'error': 'not a github.com, gitlab.com or codeberg.org repository URL'}
    host, owner, repo = p
    if host != 'github.com':
        d, err, meta = (_gitlab if host == 'gitlab.com' else _codeberg)(owner, repo)
        if not d: return {'url': url, 'host': host, 'assessed': False, 'error': err or 'repository not found', 'http_status': meta['http_status']}
        desc = [pth for pth, _ in d['files'] if any(k in pth.lower().rsplit('/', 1)[-1] for k in DESC_NAMES)]
        out = decide(d['files'], d['readme'], d['license'], d['releases'], d['tags'], _zenodo_readme_only(d['readme']), desc, host_name=HOSTS[host])
        if not d['sizes']: out['c6']['total_bytes'] = None; out['c6']['largest'] = None; out['c6']['note'] = 'file sizes are not returned by this host in the tree listing'
        out.update(url=d['url'], host=host, assessed=True, tree_truncated=d['truncated'], http_status=meta['http_status'], response_sha256=meta['response_sha256']); return out
    r, err, meta = cc.gh(f'/repos/{owner}/{repo}')
    if not r: return {'url': url, 'host': host, 'assessed': False, 'error': err or 'repository not found', 'http_status': meta['http_status']}
    t, terr, _ = cc.gh(f"/repos/{owner}/{repo}/git/trees/{r.get('default_branch')}", {'recursive': 1})
    files = [(x['path'], x.get('size', 0)) for x in (t or {}).get('tree', []) if x['type'] == 'blob']
    rd, _, _ = cc.gh(f'/repos/{owner}/{repo}/readme'); readme = base64.b64decode(rd['content']).decode('utf-8', 'replace') if rd and rd.get('encoding') == 'base64' else ''
    rel, _, _ = cc.gh(f'/repos/{owner}/{repo}/releases', {'per_page': 3}); tags, _, _ = cc.gh(f'/repos/{owner}/{repo}/tags', {'per_page': 3})
    desc = [pth for pth, _ in files if any(k in pth.lower().rsplit('/', 1)[-1] for k in DESC_NAMES)]
    out = decide(files, readme, (r.get('license') or {}).get('spdx_id'), [{'tag': x.get('tag_name')} for x in rel or []], [x['name'] for x in tags or []], cc.zenodo_for(owner, repo, readme), desc)
    out.update(url=f'https://github.com/{owner}/{repo}', host=host, assessed=True, tree_truncated=bool((t or {}).get('truncated')), http_status=meta['http_status'], response_sha256=meta['response_sha256'])
    return out


def summarize(c):
    if not c.get('assessed'): return f"{c.get('url')}: not assessed ({c.get('error')})."
    k = c; cut = ' The file list was cut off (large repository), so counts may be too low.' if c.get('tree_truncated') else ''
    return (f"{c['url']} scores {c['score']} of 5 on the repository data check: (1) open-format data files: {'yes' if k['c1']['met'] else 'no'} ({k['c1']['data_files']} data files, {k['c1']['open_format_files']} open format); (2) data description: {'yes' if k['c2']['met'] else 'no'}; "
            f"(3) licence: {k['c3']['licence'] or 'none recognised'}; (4) release or tag: {'yes' if k['c4']['met'] else 'no'}; (5) archived with a DOI: {'yes' if k['c5']['met'] else 'no'}; (6) {k['c6']['data_files']} data files" + (f", {k['c6']['total_bytes']:,} bytes in total." if k['c6'].get('total_bytes') is not None else ", size not reported by this host.") + cut)


if __name__ == '__main__':
    c = check(sys.argv[1]); print(json.dumps(c, indent=1)); print(summarize(c))
