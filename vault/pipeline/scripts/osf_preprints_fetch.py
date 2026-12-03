#!/usr/bin/env python3
"""Downloads the metadata of all preprints created from 2023-01-01 on the OSF preprint servers (PsyArXiv, SocArXiv, EdArXiv, MetaArXiv, OSF Preprints, LISSA, MediArXiv, LawArXiv and the others hosted by OSF) from the public OSF API (no key), JP 2026-12-02.

  python3 osf_preprints_fetch.py [PROVIDER ...]  fetches every provider (or the ones named) with at least one preprint (resumable: run again after an interruption)
Writes ~/.cache/lives-bench/screening/osf/<provider>.jsonl (id, provider, title, abstract, doi, date_created, date_published, tags, url) and <provider>.next (the next page link). The API answers at most 100 records a page; contributors (authors) are not requested (one more call per record)."""
import json, sys, time, urllib.request, urllib.parse
from pathlib import Path
OUT = Path.home() / '.cache/lives-bench/screening/osf'; OUT.mkdir(parents=True, exist_ok=True)
BASE = 'https://api.osf.io/v2/'; START = '2023-01-01'


def get(url, tries=6):
    for k in range(tries):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'lives-pipeline/1.0'}), timeout=90))
        except Exception as e:
            if k == tries - 1: raise
            time.sleep(5 * (k + 1)); print('retry', k + 1, str(e)[:80], flush=True)


def main():
    provs = sys.argv[1:] or [x['id'] for x in get(BASE + 'preprint_providers/?page%5Bsize%5D=50')['data']]; summary = {}   # optional: provider ids to fetch (run several processes at once)
    for p in provs:
        first = BASE + f'preprints/?filter%5Bprovider%5D={p}&filter%5Bdate_created%5D%5Bgte%5D={START}&page%5Bsize%5D=100'
        tot = get(first + '&page%5Bsize%5D=1')['links']['meta']['total']
        if not tot: continue
        f = OUT / f'{p}.jsonl'; nf = OUT / f'{p}.next'; done = OUT / f'{p}.done'
        if done.exists(): summary[p] = (tot, sum(1 for _ in open(f, encoding='utf-8'))); continue
        url = nf.read_text().strip() if nf.exists() and nf.read_text().strip() else first
        if not nf.exists() and f.exists(): f.unlink()
        n = sum(1 for _ in open(f, encoding='utf-8')) if f.exists() else 0
        while url:
            d = get(url)
            with open(f, 'a', encoding='utf-8') as fo:
                for x in d['data']:
                    a = x['attributes']; fo.write(json.dumps({'id': x['id'], 'provider': p, 'title': ' '.join((a.get('title') or '').split()), 'abstract': ' '.join((a.get('description') or '').split()), 'doi': a.get('doi') or '', 'date_created': (a.get('date_created') or '')[:10], 'date_published': (a.get('date_published') or '')[:10], 'tags': a.get('tags') or [], 'url': x.get('links', {}).get('html', '')}, ensure_ascii=False) + '\n'); n += 1
            url = d['links'].get('next') or ''; nf.write_text(url); time.sleep(0.25)
            if n % 2000 < 100: print(p, n, 'of', tot, time.strftime('%H:%M:%S'), flush=True)
        done.write_text(time.strftime('%Y-%m-%d %H:%M:%S')); summary[p] = (tot, n); print('done', p, n, 'of', tot, flush=True)
    (OUT / ('summary_' + '_'.join(provs[:2]) + '.json')).write_text(json.dumps(summary, indent=1)); print(summary)


if __name__ == '__main__': main()
