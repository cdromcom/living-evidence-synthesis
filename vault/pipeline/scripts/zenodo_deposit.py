#!/usr/bin/env python3
"""Package one LIVES-DP run for Zenodo and upload it as a DRAFT with a reserved DOI (JP, 2026-12-18). Nothing is published unless --publish is given.

  python3 zenodo_deposit.py build RUN_ID REPLAY_DIR OUT_DIR     copy the replayable parts of a run (no PDFs, no page images) into OUT_DIR
  python3 zenodo_deposit.py upload OUT_DIR [--sandbox]          create a Zenodo draft, reserve a DOI, upload the files; prints the draft link and DOI
  python3 zenodo_deposit.py publish DEPOSITION_ID [--sandbox]   publish the draft (permanent: a published Zenodo record and its DOI cannot be deleted)

The token is read from ZENODO_TOKEN (or ZENODO_SANDBOX_TOKEN with --sandbox) in ~/.config/lives-ai-raters/.env; make it at
zenodo.org > Account > Applications > Personal access tokens, with the scopes deposit:write and deposit:actions. The token is never printed."""
import argparse, json, os, re, shutil, sys, zipfile
from pathlib import Path
import urllib.request
sys.path.insert(0, str(Path(__file__).resolve().parent))
import call_logger as cl
HOME = str(Path.home())


def scrub(text):
    """Local paths keep ~ instead of the home folder; links to private Google Sheets, Docs and Drive files are replaced (2026-12-18)."""
    return re.sub(r'https://(docs|drive)\.google\.com/[^\s"\'<>)]+', '<private Google link removed>', text.replace(HOME, '~'))


def build(run_id, replay_dir, out):
    src = cl.RUNS / run_id; rep = Path(replay_dir); out = Path(out); (out / 'run' / 'responses').mkdir(parents=True, exist_ok=True); (out / 'replay').mkdir(exist_ok=True); (out / 'code').mkdir(exist_ok=True)
    m = json.loads((src / 'manifest.json').read_text())
    for f in ('manifest.json', 'calls.jsonl'): (out / 'run' / f).write_text(scrub((src / f).read_text(encoding='utf-8')), encoding='utf-8')
    for f in (src / 'responses').iterdir(): (out / 'run' / 'responses' / f.name).write_text(scrub(f.read_text(encoding='utf-8')), encoding='utf-8')
    for ck in m['papers']:
        if (src / ck / 'picost.json').exists(): (out / 'run' / ck).mkdir(exist_ok=True); (out / 'run' / ck / 'picost.json').write_text(scrub((src / ck / 'picost.json').read_text(encoding='utf-8')), encoding='utf-8')
    for f in ('replay_report.json', 'tape_from_calls.jsonl', 'tape.jsonl'):
        if (rep / f).exists(): (out / 'replay' / f).write_text(scrub((rep / f).read_text(encoding='utf-8')), encoding='utf-8')
    P = cl.VAULT / 'pipeline'; files = sorted((P / 'scripts').glob('*.py')) + [f for f in sorted((P / 'config').rglob('*')) if f.is_file() and '.pre-' not in f.name and f.name != '.DS_Store' and f.stat().st_size < 2e6] + sorted((P / 'prompts').glob('*.md'))
    files = [f for f in files if f.suffix != '.plist' and f.name != 'scheduled_jobs.json']   # this Mac's job schedules are not part of the pipeline
    with zipfile.ZipFile(out / 'code' / 'pipeline_code_2026-12-18.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for f in files:
            try: z.writestr(str(f.relative_to(cl.VAULT)), scrub(f.read_text(encoding='utf-8')))
            except UnicodeDecodeError: z.write(f, str(f.relative_to(cl.VAULT)))
    if (src / 'code_snapshot.zip').exists(): shutil.copy(src / 'code_snapshot.zip', out / 'code' / 'code_snapshot_of_run.zip')
    n = sum(1 for _ in out.rglob('*') if _.is_file()); print(f'{n} files in {out}'); return out


def _token(sandbox):
    cl.load_env(); t = os.environ.get('ZENODO_SANDBOX_TOKEN' if sandbox else 'ZENODO_TOKEN')
    if not t: sys.exit(f"No {'ZENODO_SANDBOX_TOKEN' if sandbox else 'ZENODO_TOKEN'} in ~/.config/lives-ai-raters/.env (see the module text).")
    return t


def _api(sandbox): return 'https://sandbox.zenodo.org/api' if sandbox else 'https://zenodo.org/api'


def _call(method, url, token, data=None, raw=None):
    body = raw if raw is not None else (json.dumps(data).encode() if data is not None else None)
    req = urllib.request.Request(url, data=body, method=method, headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/octet-stream' if raw is not None else 'application/json'})
    with urllib.request.urlopen(req, timeout=600) as r: return json.load(r) if r.status != 204 else {}


def upload(out, sandbox):
    out = Path(out); meta = json.loads((out / 'zenodo_metadata.json').read_text()); tok = _token(sandbox); api = _api(sandbox)
    d = _call('POST', f'{api}/deposit/depositions', tok, {'metadata': {**meta, 'prereserve_doi': True}})
    bucket = d['links']['bucket']; zp = out.parent / f'{out.name}.zip'
    shutil.make_archive(str(zp.with_suffix('')), 'zip', out)
    _call('PUT', f'{bucket}/{zp.name}', tok, raw=zp.read_bytes())
    for f in ('README.md',): _call('PUT', f'{bucket}/{f}', tok, raw=(out / f).read_bytes())
    doi = d['metadata'].get('prereserve_doi', {}).get('doi')
    print(f"Draft created (not published): {d['links']['html']}\nReserved DOI: {doi}\nDeposition id: {d['id']}\nPublish only after review: python3 {Path(__file__).name} publish {d['id']}{' --sandbox' if sandbox else ''}")


def publish(dep_id, sandbox):
    tok = _token(sandbox); r = _call('POST', f'{_api(sandbox)}/deposit/depositions/{dep_id}/actions/publish', tok); print(f"Published: {r['links']['html']} DOI {r.get('doi')}")


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('cmd', choices=['build', 'upload', 'publish']); ap.add_argument('args', nargs='+'); ap.add_argument('--sandbox', action='store_true'); a = ap.parse_args()
    if a.cmd == 'build': build(*a.args[:3])
    elif a.cmd == 'upload': upload(a.args[0], a.sandbox)
    else: publish(a.args[0], a.sandbox)
