#!/usr/bin/env python3
"""RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns. The one screening function is screen_core.screen (prompt config/screen_prompt_2026-12-04.txt). This is a one-off script of an earlier cycle (embedding or Haiku based); the live sources (Elicit, Undermind, Boolean searches, arXiv, preprint servers, PubMed, MetaROR, NBER) call it. The code in this file is not deleted and is not part of a run.
Rescore the arXiv rows file (2026-12-02) with the SRC-page seeds (TL;DR, question, methods of the 27 SRC pages) and no text cut (JP, 2026-12-02).

  python3 arxiv_src_rescore.py [src|tldr|abstract]   (src = TL;DR + question + methods, tldr = TL;DR only) writes the rows file in place (a backup of the earlier file is kept) and prints old versus new decisions and the seed leave-one-out check
Three models (EmbeddingGemma 2, harrier-oss-v1-0.6b, DNA-VL-STEER-2B); rule include = 2 or 3 votes, maybe = 1, exclude = 0."""
import collections, json, os, shutil, sys
from datetime import datetime
from pathlib import Path
MODE = sys.argv[1] if len(sys.argv) > 1 else 'src'; assert MODE in ('src', 'tldr', 'abstract'); os.environ['LIVES_SEED_MODE'] = MODE; os.environ.pop('LIVES_SCREEN_MODELS', None)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import daily_candidates as DC, screen_papers as SP

F = DC.DIR / 'rows_20261202_032248.json'
BK = Path('/private/tmp/claude-501/-Users-ppatel/cd57cdae-0add-4dd1-a5df-51fae6fcddf8/scratchpad/rows_032248_before_src_seeds.json')
if not BK.exists(): shutil.copy(F, BK)
shutil.copy(F, BK.with_name(f'rows_032248_before_{MODE}_run.json'))
d = json.loads(F.read_text(encoding='utf-8')); H = d['head']; old = d['rows']
sd = DC.seeds(); assert len(sd) == 25 and all(s.get('text') for s in sd), 'the seeds are not the 25 seed texts'
print(MODE, len(sd), 'SRC seeds; chars', min(len(s['text']) for s in sd), max(len(s['text']) for s in sd), flush=True)
ps = [{'title': r[5], 'abstract': r[16], 'doi': r[12], 'authors': r[15], 'year': r[6], 'venue': r[13], 'urls': r[14], 'source_id': r[17]} for r in old]
src, q = d['summary']['source'], d['summary']['query']
rows, cnt, need = DC.score_rows_embedding_retired(ps, src, q, datetime.strptime(F.stem[5:], '%Y%m%d_%H%M%S'))
for new, o in zip(rows, old): new[0], new[1] = o[0], o[1]; new[2] = o[2]; new[-2:] = o[-2:]
DC.write_rows(F, d['stamp'], d['head'], rows, {**d['summary'], **cnt, 'seeds': ({'tldr': '27 SRC pages, TL;DR only', 'abstract': '27 seed PDFs, abstracts only', 'src': '27 SRC pages (TL;DR, question, methods)'}[MODE]) + ', no text cut'}, need, d.get('dups'))
print('decision counts, new:', dict(cnt))
print('old (title-only seeds) by new decision:')
X = collections.Counter((o[3], n[3]) for o, n in zip(old, rows))
for a in ('include', 'maybe', 'exclude'): print(' ', a, '->', {b: X[(a, b)] for b in ('include', 'maybe', 'exclude')})
texts = [SP.seed_text(s) for s in sd]; t = SP.loo_table(texts); names = list(t[0]['models'])
print('seed leave-one-out (page against the other 26 pages): majority', sum(r['majority'] for r in t), 'of', len(t), '| per model', {n: sum(r['models'][n][2] for r in t) for n in names}, '| any model', sum(r['votes'] >= 1 for r in t))
th = SP.thresholds(SP.vectors(texts), len(texts)); print('thresholds', {k: round(v, 3) for k, v in th.items()})
