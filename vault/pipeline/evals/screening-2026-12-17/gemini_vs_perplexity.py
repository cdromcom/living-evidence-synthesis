#!/usr/bin/env python3
"""Screening eval, step 5 (Claude Opus 5.5 for JP, 2026-12-18; exploration): Gemini Decision 2 and Perplexity Decider 1.3 on the 447 papers of key.json.
Both get the same question as screen_core.ask_perplexity: perplexity_prompt(approved prompt) + SUFFIX, a choice among relevance 0-3, title and abstract as the input.
Resumable: answers appended to answers_gemini.jsonl and answers_perplexity.jsonl."""
import json, os, sys, time, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
os.environ.setdefault('LIVES_NO_PROBE', '1')
import screen_core as S, decision_models as dm
dm.load_env()
key = json.loads((HERE / 'key.json').read_text()); K = {f'k{n:03d}': o for n, o in enumerate(key)}
Q = S.perplexity_prompt(S.prompt_text()) + S.SUFFIX
state = lambda o: f"Title: {o['title'].strip()}\nAbstract: {(o.get('abstract') or '').strip()}"
lock = threading.Lock(); stats = {'429': 0, 'other_err': 0}
def done(f): return {json.loads(l)['id'] for l in open(f)} if f.exists() else set()
def gemini(i):
    body = {'model': 'gemini-decision-2', 'input': state(K[i]), 'questions': {'relevance': {'type': 'choice', 'instructions': Q, 'criteria': S.OPTIONS}}}
    for a in range(6):
        r = requests.post('https://generativelanguage.googleapis.com/v1beta/decisions', headers={'x-goog-api-key': os.environ['GEMINI_API_KEY']}, json=body, timeout=60)
        if r.status_code == 200:
            x = r.json()['answers']['relevance']; return {'id': i, 'rel': int(x['choice']), 'probs': x['probabilities'], 'tin': r.json()['usage']['total_input_tokens'], 'err': ''}
        with lock: stats['429' if r.status_code == 429 else 'other_err'] += 1
        err = f'HTTP {r.status_code}: {r.text[:200]}'; time.sleep(min(60, 5 * 2 ** a))
    return {'id': i, 'rel': None, 'probs': None, 'tin': 0, 'err': err}
def perplexity(i):
    rel, err, pq = S.ask_perplexity(state(K[i]), Q); return {'id': i, 'rel': rel, 'p123': pq, 'err': err or ''}
for name, fn, workers in (('gemini', gemini, 4), ('perplexity', perplexity, 6)):
    f = HERE / f'answers_{name}.jsonl'; todo = [i for i in K if i not in done(f)]; t = time.time()
    def one(i):
        z = fn(i)
        with lock:
            with open(f, 'a') as fh: fh.write(json.dumps(z) + '\n')
    with ThreadPoolExecutor(workers) as ex: list(ex.map(one, todo))
    print(name, len(todo), 'calls in', round(time.time() - t), 's', time.strftime('%H:%M:%S'), stats if name == 'gemini' else '', flush=True)
