#!/usr/bin/env python3
"""RETIRED per JP 2026-12-05 (old experiment prompt; the screening prompt is config/screen_prompt_pirdot_2026-12-04.txt through screen_core.py). Sonnet 5.5 with a reworded prompt (no 'You screen papers' framing) and examples, against JP's labels on the Elicit tab (JP, 2026-12-03).
Variant A: new wording, no examples, all labelled records. Variants B1, B2: new wording plus 5 yes examples (random seed papers: title and one-line summary) and 5 no examples (random Elicit records JP labelled no, 2023 or later: title and one-line summary); the 5 no examples are not scored.
One-line summaries are written once by Haiku 5.5 and saved in sonnet_examples.json so they can be read and corrected.
  python3 elicit_sonnet_fewshot.py     writes llm_elicit_labels/sonnet_variants.json"""
if __name__ == '__main__' and __import__('os').environ.get('LIVES_RUN_RETIRED') != '1': raise SystemExit('RETIRED old experiment script (JP 2026-12-05): its prompt is not the approved screening prompt. Use scripts/screen_core.py. To run it anyway for a reproduction, set LIVES_RUN_RETIRED=1.')   # added 2026-12-05 so an old prompt is not run by accident
import json, os, random, re, sys, time, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); os.environ.setdefault('LIVES_LLM_NO_SEEDS', '1')
import llm_batch as L, llm_sonnet_arxiv as S, llm_title_screen as T
D = Path.home() / '.cache/lives-bench/screening/llm_elicit_labels'
rec = json.load(open(D / 'records.json'))['records']; yr = json.load(open(D / 'years.json')); old = json.load(open(D / 'sonnet_answers.json'))
seeds = json.load(open(Path(__file__).resolve().parents[1] / 'config/seed_abstracts.json'))
for s in seeds: s['title'] = re.sub(r'^.*? - (?:19|20)\d\d - ', '', s['pdf'][:-4]).strip()
HEAD = "Review question: experiments that benchmark AI-assisted research evaluation. A paper is eligible when it"
assert S.SYSTEM.startswith('You screen papers for a systematic review. Review question: experiments that benchmark AI-assisted research evaluation. Eligible papers')
SYS = S.SYSTEM.replace('You screen papers for a systematic review. Review question: experiments that benchmark AI-assisted research evaluation. Eligible papers', HEAD.replace('it', 'it', 1) + ' studies', 1).replace('studies study', 'studies', 1).replace('You see the title and the abstract only. Judge from them;', 'Only the title and the abstract are given. Judge from them;')
yes_pool = list(range(len(seeds))); no_pool = [d for d in rec if rec[d]['label'] == 'no' and yr.get(d, 0) >= 2023]
# one-line summaries (Haiku 5.5, standard mode; a few cents)
sf = D / 'sonnet_examples.json'
if sf.exists(): summ = json.load(open(sf))
else:
    import llm_abstract_screen as A
    sm = 'Write one sentence of at most 30 words that says what the study did, what it found and how it was measured. Reply with the sentence only.'
    items = {f'seed{i}': seeds[i]['abstract'] for i in yes_pool}; items.update({d: rec[d]['abstract'] for d in no_pool})
    res = L.run_standard([L.Req(k, A.MODEL, 'Abstract: ' + v, system=sm, effort='none', max_tokens=100) for k, v in items.items()], workers=4)
    summ = {k: r.text.strip() for k, r in res.items() if r.ok}; json.dump(summ, open(sf, 'w'), indent=1)
def block(yes_ids, no_ids):
    t = "\n\nExamples of decisions already made by the human reviewer (title and a one-sentence summary of each abstract):\n"
    t += ''.join(f"- Eligible (relevance 3): {seeds[i]['title']}. Summary: {summ[f'seed{i}']}\n" for i in yes_ids)
    t += ''.join(f"- Not eligible (relevance 0 or 1): {rec[d]['title']}. Summary: {summ[d]}\n" for d in no_ids)
    return t + "Use them to calibrate, but judge each new paper on its own title and abstract."
def run(name, system, ids):
    job = L.submit_batch([L.Req(d, S.MODEL, f"Title: {rec[d]['title']}\nAbstract: {rec[d]['abstract']}", system=system, effort=S.EFFORT, max_tokens=700) for d in ids]); print(name, 'submitted', job['id'], len(ids), time.strftime('%H:%M:%S'), flush=True)
    while L.poll_batch(job) == 'running': time.sleep(30)
    res = L.fetch_batch(job); ans = {}; tin = tout = 0
    for i, r in res.items():
        a = S.parse(r.text) if r.ok else None
        if a: ans[i] = a; tin += r.tin; tout += r.tout
    return ans, round(L.cost(S.MODEL, tin, tout, batch=True), 3), time.strftime('%H:%M:%S')
def met(ids, pred):
    ty = [d for d in ids if rec[d]['label'] == 'yes']; tn = [d for d in ids if rec[d]['label'] == 'no']; tp = sum(pred(d) for d in ty); fp = sum(pred(d) for d in tn)
    P = tp / (tp + fp) if tp + fp else 0; R = tp / len(ty); return {'n': len(ids), 'yes': len(ty), 'no': len(tn), 'tp': tp, 'fp': fp, 'fn': len(ty) - tp, 'tn': len(tn) - fp, 'precision': round(P, 2), 'recall': round(R, 2), 'specificity': round((len(tn) - fp) / len(tn), 2), 'f1': round(2 * P * R / (P + R), 2) if P + R else 0, 'accuracy': round((tp + len(tn) - fp) / len(ids), 2)}
out = {'system_prompt_A': SYS, 'runs': {}}
allids = list(rec); A_, c, t = run('A', SYS, allids); out['runs']['A'] = {'answers': A_, 'cost': c, 'finished': t}
for seed in (1, 2):
    rnd = random.Random(seed); yi = rnd.sample(yes_pool, 5); ni = rnd.sample(no_pool, 5); sysm = SYS + block(yi, ni); test = [d for d in allids if d not in ni]
    a, c, t = run(f'B{seed}', sysm, test); out['runs'][f'B{seed}'] = {'answers': a, 'cost': c, 'finished': t, 'yes_examples': [seeds[i]['title'] for i in yi], 'no_examples': ni, 'system_prompt': sysm}
json.dump(out, open(D / 'sonnet_variants.json', 'w'), ensure_ascii=False)
for key, run_ in out['runs'].items():
    ans = run_['answers']; ex = set(run_.get('no_examples', []))
    for scope, keep in (('2023+', lambda d: yr.get(d, 0) >= 2023), ('all', lambda d: True)):
        ids = [d for d in ans if d in old and d not in ex and keep(d)]
        for thr in (3, 2):
            print(key, scope, f'new >= {thr}', met(ids, lambda d: ans[d]['relevance'] >= thr))
            if key == 'A' or True: print(key, scope, f'ORIGINAL prompt >= {thr} (same records)', met(ids, lambda d: old[d]['relevance'] >= thr))
    print(key, 'cost', run_['cost'], 'finished', run_['finished'])
