#!/usr/bin/env python3
"""Data for the Run Monitor's Question merging and Question tiers tabs, and a check of QUE titles (JP, 2026-12-06).

  python3 que_stop_data.py merges RUN [RUN ...]   JSON for the monitor doc merges/current: the open merge groups of the runs (a group with no JP decision), one entry per question with its extraction quote, PDF page, section and screenshot
  python3 que_stop_data.py tiers  RUN [RUN ...]   JSON for the tiers file the monitor reads (papers, questions, proposed tier and reason), each question with the same quote, page, section and screenshot
  python3 que_stop_data.py names  RUN [RUN ...]   JSON for the Node names tab (names-overnight.json): one row per QUE, CLM, EVD and CVT with the paper's quote, PDF page and screenshot; flagged rows also get their screenshot linked into runs/_links/<LINKS>/ (see --links) for the Drive upload
  python3 que_stop_data.py check  RUN [RUN ...]   list QUE titles that break the title rules (method, sample or comparison detail, "scientific papers", no "research reports"), for JP to see before the merge stop

A question's screenshot is quote_crops/<source id>_q.png of its paper (made by the quote-check stage). `shot_url` is filled from runs/RUN/drive_upload/linkmap.json when the crops were uploaded to Drive;
without a link the monitor shows a Copy path button. No model call, no network."""
import csv, json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, write_src as WS, que_scope as QS

RUNS = C.VAULT / 'pipeline' / 'runs'
BAD = re.compile(r'\busing\b|compared|\bvs\.?\b|automat|fine-tun|\bat scale\b|scientific (papers|articles|abstracts)|\bbenchmark|\bdataset|inserted|\band (how|whether)\b', re.I)


def _urls(run):
    """Drive links of screenshots: the run's own linkmap.json plus those of node-name uploads (runs/*names*/drive_upload/linkmap.json; keys start with the paper folder, so they do not clash)."""
    out = {}
    for f in [RUNS / run / 'drive_upload' / 'linkmap.json'] + sorted(RUNS.glob('*names*/drive_upload/linkmap.json')):
        if f.exists(): out.update(json.loads(f.read_text(encoding='utf-8')))
    return out


def _home(run, folder):
    """The run that holds a paper's folder: a merge group can list a paper of another run."""
    if (RUNS / run / folder).is_dir(): return run
    return next((d.name for d in sorted(RUNS.iterdir(), reverse=True) if (d / folder / 'picost.json').exists()), run)


def _info(run, folder, nid, urls, inp=None):
    """Extraction quote, page, section and screenshot of one question node of a paper."""
    home = _home(run, folder); urls = urls if home == run else _urls(home); run = home
    pf = RUNS / run / folder / 'picost.json'; sid = nid.split('-', 1)[-1]   # node Q-Q3 is the paper's question Q3
    q = next((x for x in json.loads(pf.read_text(encoding='utf-8')).get('questions', []) if x.get('id') == sid), {}) if pf.exists() else {}
    crop = RUNS / run / folder / 'quote_crops' / f'{sid}_q.png'; rel = f'{folder}/quote_crops/{sid}_q.png'
    url = next((v for k, v in urls.items() if k.endswith(rel)), '')
    return dict(quote=q.get('original_wording') or '', page=q.get('pdf_page', ''), section=q.get('section', ''),
                shot=str(crop) if crop.exists() else '', shot_url=url if isinstance(url, str) and url.startswith('https://') else '')


def merges(runs):
    DEC = 'JP decision (merge / separate)'; seen = {}
    for run in runs:
        f = RUNS / run / 'question_merge_proposals.tsv'
        if not f.exists(): continue
        urls = _urls(run); rows = list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t')); groups = {}
        for r in rows: groups.setdefault(r['group'], []).append(r)
        for gid, rs in groups.items():
            if gid in seen or any((r.get(DEC) or '').strip() for r in rs): continue
            head = next((r for r in rs if r['LLM unified wording']), rs[0]); reason = head['LLM reason'].replace('LLM (Claude Sonnet 5.5): ', 'Sonnet 5.5: ')
            qs = []
            for r in rs:
                try: info = _info(run, r['paper'], r['question id'], urls)
                except (Exception, SystemExit): info = {}
                qs.append([re.sub(r'-et-al.*', '', r['paper']), r['question id'], r['wording'], info])
            seen[gid] = dict(id=gid, run=run.split('_', 1)[1], qs=qs, unified=head['LLM unified wording'], reason=reason, rec='merge' if 'duplicate' in reason.lower().split(';')[0] else 'separate')
    return dict(updated=time.strftime('%H:%M'), groups=sorted(seen.values(), key=lambda g: g['id']))


def tiers(runs):
    T = QS.load(); MG = json.loads((C.VAULT / 'pipeline' / 'provenance' / 'question-merges.json').read_text(encoding='utf-8')); merged = {}
    for g in MG['groups']:
        if g['status'] == 'approved':
            for m in g['members']: merged[(m['paper'], m['id'])] = g['id'] + ' merged: ' + g['canonical_title']
    papers = []
    for run in runs:
        urls = _urls(run)
        for ck, e in T.items():
            if e.get('run') != run: continue
            f = e['paper_folder']; inp = WS.load_inputs(run, f); qs = []
            for qid, x in e['questions'].items():
                n = inp['nodes'][qid]; info = _info(run, f, qid, urls, inp)
                link = ('answers ' + x['answers_RQ']) if x.get('answers_RQ') else ('supports ' + x['supports_QUE']) if x.get('supports_QUE') else ''
                qs.append(dict(id=qid, title=n.get('title') or n.get('original_wording'), link=link, reason=x['reason'], tier=x['tier'],
                               merge='Dropped by you at question merging' if x.get('dropped') else merged.get((f, qid), ''), **info))
            y = re.search(r'-(\d{4})-', f); papers.append(dict(key=ck, short=f.split('-et-al')[0].split('-')[0] + ' ' + (y.group(1) if y else '') + ' (' + run.split('_')[1] + ')', qs=qs))
    return dict(run='batch', ts=int(time.time() * 1000), papers=papers)


def _node_info(run, folder, nid, ntype, urls):
    """Quote, PDF page, section and screenshot of one QUE, CLM, EVD or CVT node, from the extraction (picost.json) and the crops of the quote-check stage."""
    if ntype == 'QUE': return _info(run, folder, nid, urls)
    d = RUNS / run / folder; pf = d / 'picost.json'; df = d / 'drafts.json'
    if not pf.exists() or not df.exists(): return {}
    P = json.loads(pf.read_text(encoding='utf-8')); sid = (json.loads(df.read_text(encoding='utf-8'))['finals'].get(nid, {}).get('node') or {}).get('source_id') or nid.split('-', 1)[-1]
    key, tag = {'CLM': ('claims', 'c'), 'CVT': ('caveats', 'c'), 'EVD': ('findings', '')}[ntype]
    it = next((x for x in P.get(key, []) if x.get('id') == sid), {})
    if ntype == 'EVD':
        sp = it.get('spans') or []; quote = ' … '.join(x.get('text', '') for x in sp)[:700]; page = (sp[0].get('pdf_page') if sp else ''); section = ''
        shot = d / 'crops' / f'{sid}.png'; shot = shot if shot.exists() else d / 'quote_crops' / f'{sid}_s1.png'
    else:
        sp = it.get('span') or {}; quote = sp.get('text', ''); page = sp.get('pdf_page') or ''; section = it.get('section', ''); shot = d / 'quote_crops' / f'{sid}_{tag}.png'
    home = run; rel = f"{folder}/{'crops' if shot.parent.name == 'crops' else 'quote_crops'}/{shot.name}"
    url = next((v for k, v in (urls or {}).items() if k.endswith(rel)), '')
    return dict(quote=quote, page=page, section=section, shot=str(shot) if shot.exists() else '', shot_url=url if isinstance(url, str) and url.startswith('https://') else '')


def names(runs, links=None):
    """Rows of the Node names tab. With links (a folder name), the screenshots of flagged rows are linked into runs/_links/<links>/<paper>/<kind>/<file> for drive_upload_plan.py."""
    papers = []; rows = []; todo = 0
    for run in runs:
        f = RUNS / run / 'node_name_review.tsv'; urls = _urls(run)
        if not f.exists(): continue
        order = {}
        for r in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'):
            if r['paper'] not in order:
                order[r['paper']] = len(papers); y = re.search(r'-(\d{4})-', r['paper']); papers.append(r['paper'].split('-et-al')[0].split('-')[0] + ' ' + (y.group(1) if y else '') + ' (' + run.split('_', 1)[1] + ')')
            try: info = _node_info(run, r['paper'], r['id'], r['type'], urls)
            except Exception: info = {}
            flagged = r['checks'] != 'ok'
            if links and flagged and info.get('shot') and not info.get('shot_url'):
                src = Path(info['shot']); dst = RUNS / '_links' / links / src.parent.parent.name / src.parent.name / src.name; dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.exists(): dst.symlink_to(src)
                todo += 1
            rows.append([order[r['paper']], r['type'], r['id'], r['name after restyling'], r['first draft (if different)'], r['checks'], info])
    if links: print(f'{todo} screenshot(s) of flagged rows linked for upload in {RUNS}/_links/{links}', file=sys.stderr)
    return dict(papers=papers, rows=rows, ts=int(time.time() * 1000))


def check(runs):
    out = []
    for run in runs:
        M = json.loads((RUNS / run / 'manifest.json').read_text(encoding='utf-8'))
        for f in M['papers']:
            try: inp = WS.load_inputs(run, f)
            except (Exception, SystemExit): continue
            for nid, n in inp['nodes'].items():
                if n['type'] != 'QUE': continue
                t = n.get('title') or ''; why = [w for w, bad in (('method, sample or comparison detail', BAD.search(t)), ('no "research reports"', 'research reports' not in t and 'peer review' not in t.lower())) if bad]
                if why: out.append((run.split('_', 1)[1], f.split('-et-al')[0], nid, t, '; '.join(why)))
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('merges', 'tiers', 'check', 'names'): sys.exit(__doc__)
    mode, runs = sys.argv[1], sys.argv[2:]
    if mode == 'check':
        for r in check(runs): print(' | '.join(r))
    elif mode == 'names':
        lk = None
        if runs[0] == '--links': lk, runs = runs[1], runs[2:]
        print(json.dumps(names(runs, lk), ensure_ascii=False, separators=(',', ':')))
    else: print(json.dumps(merges(runs) if mode == 'merges' else tiers(runs), ensure_ascii=False, separators=(',', ':')))
