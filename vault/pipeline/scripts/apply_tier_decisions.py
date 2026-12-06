#!/usr/bin/env python3
"""Applies JP's question-tier decisions from the Run Monitor to config/que_tiers.json and the drafted QUE titles (JP, 2026-12-06).

  python3 apply_tier_decisions.py DECISIONS.json [--dry]

DECISIONS.json is the monitor document tiers/overnight-decisions (field v, parsed): {citekey: {confirmed, q: {Q-Q1: {tier, note}}}}.
Only a paper JP confirmed is written: each question gets his tier (the proposed tier is kept as proposed_tier when it changed), his note as jp_note, and the paper gets confirmed_by 'JP'.
A note that is a question (starts with How, Can, Do, Does or To which and ends with a question mark) replaces that QUE's title in the run's drafts.json (the old file is kept as drafts.before-jp-titles.json once); other notes stay in jp_note only.
A paper JP did not confirm is left as proposed. que_tiers.json is backed up to que_tiers.json.pre-apply once per day first."""
import json, re, shutil, sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C, que_scope as QS

WORDING = re.compile(r'^(How|Can|Do|Does|To which)\b.*\?$')


def apply(dec, dry=False):
    T = QS.load(); log = []; bak = Path(str(QS.FILE) + '.pre-apply-' + date.today().isoformat())
    if not dry and not bak.exists(): shutil.copy(QS.FILE, bak)
    for ck, d in dec.items():
        e = T.get(ck)
        if e is None: log.append(f'{ck}: no entry in que_tiers.json'); continue
        if not d.get('confirmed'): log.append(f'{ck}: not confirmed, left as proposed'); continue
        chg = 0; titles = []
        for qid, v in e['questions'].items():
            x = (d.get('q') or {}).get(qid) or {}
            if x.get('tier') and x['tier'] != v['tier']: v['proposed_tier'] = v['tier']; v['tier'] = x['tier']; chg += 1
            note = (x.get('note') or '').strip()
            if note: v['jp_note'] = note
            if note and WORDING.match(note): titles.append((qid, note))
        e['confirmed_by'] = 'JP'; e['confirmed_on'] = date.today().isoformat()
        if titles and not dry:
            f = C.VAULT / 'pipeline' / 'runs' / e['run'] / e['paper_folder'] / 'drafts.json'; b = f.with_name('drafts.before-jp-titles.json')
            if not b.exists(): shutil.copy(f, b)
            dr = json.loads(f.read_text(encoding='utf-8'))
            for qid, t in titles:
                for part in (dr['finals'].get(qid, {}).get('node'),):
                    if part: part['title'] = t
            f.write_text(json.dumps(dr, indent=1, ensure_ascii=False), encoding='utf-8')
        log.append(f'{ck}: confirmed, {chg} tier(s) changed from the proposal, {len(titles)} title(s) set from JP notes')
    if not dry: QS.FILE.write_text(json.dumps(T, indent=1, ensure_ascii=False), encoding='utf-8')
    return log


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    for line in apply(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')), '--dry' in sys.argv): print(line)
