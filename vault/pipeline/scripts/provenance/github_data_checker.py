#!/usr/bin/env python3
"""Dataset quality for data hosted in a GitHub repository (JP, 2026-11-28; FAIR-Checker cannot score a code host). Six criteria, each reported on its own for benchmarking:
  1 data files in open formats    at least one data file (csv, tsv, json, jsonl, parquet, xml, txt tables and similar) outside code and config folders; the share of data files in an open format is reported
  2 data description              a data card, datasheet, codebook or data dictionary file, or a README section that describes the data (words such as dataset, data, columns, fields, schema)
  3 licence                       GitHub recognises a licence for the repository (it may cover the code only; the note says so)
  4 release or tag                at least one release or tag, so a fixed version of the data can be cited
  5 archived with a DOI           a Zenodo record that points at the repository, or a Zenodo DOI in the README
  6 size and count (information)  number of data files, total size, largest file; not scored
Score = criteria 1 to 5 met, 0 to 5 (same scale as the howfairis code score). This is not FAIR-Checker and not a full FAIR assessment.
  python3 github_data_checker.py https://github.com/OWNER/REPO"""
import base64, json, re, sys
import code_checker as cc

OPEN_EXT = {'csv', 'tsv', 'json', 'jsonl', 'ndjson', 'parquet', 'xml', 'txt', 'tab', 'arrow', 'feather', 'yaml', 'yml'}
DATA_EXT = OPEN_EXT | {'xlsx', 'xls', 'sav', 'dta', 'rds', 'rdata', 'rda', 'pkl', 'pickle', 'h5', 'hdf5', 'npy', 'npz', 'sqlite', 'db', 'zip', 'gz'}
NOT_DATA_NAMES = {'package.json', 'package-lock.json', 'tsconfig.json', 'composer.json', 'composer.lock', 'pipfile.lock', 'yarn.lock', 'requirements.txt', 'license.txt', 'readme.txt', 'citation.cff', 'environment.yml', 'environment.yaml', 'conda.yml', 'conda.yaml', 'mkdocs.yml', 'docker-compose.yml', 'dockerfile', 'cmakelists.txt', 'manifest.json', 'settings.json', 'launch.json'}
NOT_DATA_DIRS = ('.git/', '.github/', '.vscode/', 'node_modules/', 'venv/', '.venv/', 'docs/', 'doc/', 'src/', 'code/', 'tests/', 'test/', 'scripts/', 'notebooks/')   # folders that hold code, configuration or documentation
DESC_NAMES = ('datacard', 'data_card', 'data-card', 'datasheet', 'data_sheet', 'codebook', 'code_book', 'data_dictionary', 'data-dictionary', 'dictionary', 'data_description', 'data-description', 'datasheet')
DESC_WORDS = re.compile(r'\b(dataset|data set|data files?|columns?|fields?|schema|annotations?|labels?|corpus)\b', re.I)


def is_data_path(p):
    low = p.lower(); name = low.rsplit('/', 1)[-1]; ext = name.rsplit('.', 1)[-1] if '.' in name else ''
    if ext not in DATA_EXT or name in NOT_DATA_NAMES: return False
    if any(low.startswith(d) or ('/' + d) in low for d in NOT_DATA_DIRS if d not in ('docs/', 'doc/')) and not re.search(r'(^|/)(data|dataset|datasets|corpus|annotations?)/', low): return False
    return True


def decide(files, readme_text, license_id, releases, tags, zenodo, desc_files):
    """The six criteria from facts already fetched (unit-testable offline). files: [(path, bytes)]."""
    data = [(p, s) for p, s in files if is_data_path(p)]; opn = [(p, s) for p, s in data if p.lower().rsplit('.', 1)[-1] in OPEN_EXT]
    c1 = bool(opn); c2 = bool(desc_files) or bool(readme_text and len(DESC_WORDS.findall(readme_text)) >= 3)
    c3 = bool(license_id and license_id != 'NOASSERTION'); c4 = bool(releases or tags); c5 = bool((zenodo or {}).get('doi_in_readme') or any(r.get('doi') for r in (zenodo or {}).get('records', [])))
    big = max(data, key=lambda x: x[1], default=None)
    return {'c1': {'met': c1, 'data_files': len(data), 'open_format_files': len(opn), 'examples': [p for p, _ in data[:4]]},
            'c2': {'met': c2, 'description_files': desc_files[:3], 'readme_mentions': len(DESC_WORDS.findall(readme_text or ''))},
            'c3': {'met': c3, 'licence': license_id if c3 else None, 'note': 'GitHub reports one licence for the whole repository; it may cover the code and not the data.' if c3 else 'No recognised licence.'},
            'c4': {'met': c4, 'releases': [r.get('tag') for r in releases][:3], 'tags': list(tags)[:3]},
            'c5': {'met': c5, 'zenodo_dois': [r.get('doi') for r in (zenodo or {}).get('records', []) if r.get('doi')][:3] + list((zenodo or {}).get('doi_in_readme', []))},
            'c6': {'data_files': len(data), 'total_bytes': sum(s for _, s in data), 'largest': {'path': big[0], 'bytes': big[1]} if big else None},
            'score': sum([c1, c2, c3, c4, c5])}


def check(url):
    p = cc.parse_repo(url)
    if not p or p[0] != 'github.com': return {'url': url, 'assessed': False, 'error': 'not a github.com repository URL'}
    _, owner, repo = p; r, err, meta = cc.gh(f'/repos/{owner}/{repo}')
    if not r: return {'url': url, 'assessed': False, 'error': err or 'repository not found', 'http_status': meta['http_status']}
    t, terr, _ = cc.gh(f"/repos/{owner}/{repo}/git/trees/{r.get('default_branch')}", {'recursive': 1})
    files = [(x['path'], x.get('size', 0)) for x in (t or {}).get('tree', []) if x['type'] == 'blob']
    rd, _, _ = cc.gh(f'/repos/{owner}/{repo}/readme'); readme = base64.b64decode(rd['content']).decode('utf-8', 'replace') if rd and rd.get('encoding') == 'base64' else ''
    rel, _, _ = cc.gh(f'/repos/{owner}/{repo}/releases', {'per_page': 3}); tags, _, _ = cc.gh(f'/repos/{owner}/{repo}/tags', {'per_page': 3})
    desc = [pth for pth, _ in files if any(k in pth.lower().rsplit('/', 1)[-1] for k in DESC_NAMES)]
    out = decide(files, readme, (r.get('license') or {}).get('spdx_id'), [{'tag': x.get('tag_name')} for x in rel or []], [x['name'] for x in tags or []], cc.zenodo_for(owner, repo, readme), desc)
    out.update(url=f'https://github.com/{owner}/{repo}', assessed=True, tree_truncated=bool((t or {}).get('truncated')), http_status=meta['http_status'], response_sha256=meta['response_sha256'])
    return out


def summarize(c):
    if not c.get('assessed'): return f"{c.get('url')}: not assessed ({c.get('error')})."
    k = c
    return (f"{c['url']} scores {c['score']} of 5 on the GitHub data check: (1) open-format data files: {'yes' if k['c1']['met'] else 'no'} ({k['c1']['data_files']} data files, {k['c1']['open_format_files']} open format); (2) data description: {'yes' if k['c2']['met'] else 'no'}; "
            f"(3) licence: {k['c3']['licence'] or 'none recognised'}; (4) release or tag: {'yes' if k['c4']['met'] else 'no'}; (5) archived with a DOI: {'yes' if k['c5']['met'] else 'no'}; (6) {k['c6']['data_files']} data files, {k['c6']['total_bytes']:,} bytes in total.")


if __name__ == '__main__':
    c = check(sys.argv[1]); print(json.dumps(c, indent=1)); print(summarize(c))
