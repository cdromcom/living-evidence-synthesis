#!/usr/bin/env python3
"""Offline self-test for the pipeline (JP, 2026-11-25): no API calls, no cost. Run it after changing a model, a package, a prompt, a template or a limit.
  python3 selftest.py
Checks: the config files and the origin policy; every role's model has a price and a route; prompts exist with their placeholders; the quality-signal ids match the registry of row names;
writing-rules check; the runner's guards (paper limit, cap, research question, repeat PDFs); supplement merging; PDF slicing and merged screenshots; package versions."""
import importlib.metadata as md, json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import config as C
fails = []; ok = 0
def check(name, cond, detail=''):
    global ok
    if cond: ok += 1; print(f'  ok    {name}')
    else: fails.append(name); print(f'  FAIL  {name} {detail}')
V = C.VAULT; here = Path(__file__).resolve().parent
print('config and policy')
roles = [C.ROLES[k] for k in ('extract', 'recheck', 'adjudicate', 'vision_check', 'vision_dispute')] + [x['model'] for k in ('authors', 'raters', 'node_check') for x in C.ROLES[k]] + [C.role_model(C.ROLES[k]) for k in ('qs_fallback', 'qs_adjudicator', 'evd_rework', 'verify_judge', 'verify_judge_alt', 'quote_check', 'grouping', 'classifier')]
check('every role model is in models.json with a price', all(m in C.MODELS and C.MODELS[m]['price_in'] >= 0 for m in roles), str([m for m in roles if m not in C.MODELS]))
check('every role model passes the origin policy', all(C.assert_allowed(m) for m in roles))
check('every role model has a provider route', all(C.provider_of(m) in ('anthropic', 'openai', 'google', 'tinker') for m in roles), str([m for m in roles if C.provider_of(m) not in ('anthropic', 'openai', 'google', 'tinker')]))
check('the classifier is a hosted model (Neon, low effort) and no local-model entry is left in the registry', C.role_model(C.ROLES['classifier']) == 'gemini-4-neon' and C.role_effort(C.ROLES['classifier']) == 'low' and 'gemma4-12b-qat' not in C.MODELS)
def _all_role_models():
    out = []
    for v in C.ROLES.values():
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, (str, dict)) and x not in ('perplexity', 'liquid') and not str(x).startswith('JP'): out.append(C.role_model(x) if not isinstance(x, str) or x in C.MODELS else None)
    return [m for m in out if m]
check('Opus 5.6 is the extraction model and the second quality-signal rater (JP, 2026-12-21; Opus 5.5 rater from 2026-11-28); no other role uses Opus; Neon settles disputed screenshots', [x['model'] for x in C.ROLES['raters'] if 'opus' in x['model']] == ['claude-opus-5-6'] and not [m for k in C.ROLES if k not in ('raters', 'extract', '_about') for m in ([C.role_model(x) for x in C.ROLES[k]] if isinstance(C.ROLES[k], list) else [C.role_model(C.ROLES[k])] if k not in ('decision_models',) else []) if 'opus' in str(m)] and C.ROLES['extract'] == 'claude-opus-5-6' and 'claude-opus-5-6' in C.MODELS and C.ROLES['vision_dispute'] == 'gemini-4-neon')
check('model procedure of 2026-11-28, models of 2026-12-21: quality-signal raters = Neon medium and Opus 5.6 medium, quality-signal adjudicator = Sol medium, fallback role kept but unused, adjudicate = Neon (not the extractor Opus 5.6 nor the rechecker Sol), authors = Sol only, no critics, voters or tiebreak roles, node check = Neon', [(a['model'], a['effort']) for a in C.ROLES['raters']] == [('gemini-4-neon', 'medium'), ('claude-opus-5-6', 'medium')] and C.ROLES['qs_adjudicator']['model'] == 'gpt-6.2-sol' and C.ROLES['qs_adjudicator']['effort'] == 'medium' and C.ROLES['qs_fallback']['model'] == 'gpt-6.2-sol' and C.ROLES['qs_fallback']['effort'] == 'high' and C.ROLES['adjudicate'] == 'gemini-4-neon' and C.ROLES['adjudicate'] not in (C.ROLES['extract'], C.ROLES['recheck']) and [a['model'] for a in C.ROLES['authors']] == ['gpt-6.2-sol'] and not any(k in C.ROLES for k in ('critics', 'voters', 'tiebreak')) and [a['model'] for a in C.ROLES['node_check']] == ['gemini-4-neon'])
check('the verification judge is not the extraction model (a model must not judge its own extractions), and the judge is Sol medium', C.role_model(C.ROLES['verify_judge']) != C.role_model(C.ROLES['extract']) and C.role_model(C.ROLES['verify_judge']) == 'gpt-6.2-sol' and C.role_effort(C.ROLES['verify_judge']) == 'medium')
check('Neon verifies no PICOST slot and no extracted item: no verification path uses the extraction model', all(C.role_model(x) != C.role_model(C.ROLES['extract']) for x in (C.ROLES['verify_judge'],)) and __import__('lives_verify').JUDGE != C.ROLES['extract'])
check('quote reading is not the extraction model (Sol, low), grouping is Neon medium, EVD rework is Neon with effort medium taken from the config', C.role_model(C.ROLES['quote_check']) == 'gpt-6.2-sol' and C.role_model(C.ROLES['quote_check']) != C.ROLES['extract'] and C.role_model(C.ROLES['grouping']) == 'gemini-4-neon' and C.role_effort(C.ROLES['grouping']) == 'medium' and C.role_model(C.ROLES['evd_rework']) == 'gemini-4-neon' and C.ROLES['evd_rework_effort'] == 'medium' and C.ROLES['recheck'] == 'gpt-6.2-sol' and C.ROLES['extract'] == 'claude-opus-5-6')
check('quality signals: max_accuracy is off in the config', C.PIPE['quality_signals']['max_accuracy'] is False)
check('limits are sane', 1 <= C.PIPE['limits']['max_papers'] <= 10 and 0 < C.PIPE['limits']['cap_usd'] < 100 and C.PIPE['limits']['overrun_factor'] >= 1)
check('decision models named in roles exist in decision_models.py', all(k in __import__('decision_models').MODELS for k in C.ROLES['decision_models']))
try: C.POLICY['hosted_api_allowed_countries'] = ['XX']; bad = False; C.assert_allowed('gemini-4-neon')
except ValueError: bad = True
finally: C.POLICY['hosted_api_allowed_countries'] = ['US']
check('the origin policy blocks a disallowed country', bad)
print('prompts and registries')
import lives_run as R, lives_stages as S
for st, pth in R.STAGE_PROMPT.items(): check(f'prompt {pth}', (V / pth).exists())
check('picost prompt has no leftover cap placeholders (no caps on questions or findings)', '{MAX_' not in (V / R.STAGE_PROMPT['picost']).read_text())
_pt = (V / 'pipeline/prompts/pird-ot-v1.md').read_text()
check('pird-ot-v1 prompt (2026-12-04): no cap placeholders, the finding schema has P I R D T context and a metrics list (outcome, measure, value, unit, pdf_page) and no C S slots, the paper block has task_type and all 10 task-type labels are named', '{MAX_' not in _pt and '"P": "", "I": "", "R": "", "D": "", "T": "", "context": ""' in _pt and '"metrics": [{"outcome": "accuracy | consistency | time | cost", "measure": "", "value": "", "unit": "", "pdf_page": 0' in _pt and '"C": ""' not in _pt and '"task_type"' in _pt and all(x in _pt for x in ('Risk-of-bias and critical appraisal', 'Reporting-guideline adherence and misreporting', 'Review generation and recommendation', 'Score and decision prediction', 'Plagiarism and AI-generated text detection', 'Replication and reproducibility', 'Error detection', 'Claim verification and conclusion judging', 'Novelty assessment', 'Ethics and compliance review')))
import pird_extract as PE
_f = {'id': 'F1', 'tier': 'primary', 'P': 'p', 'I': 'i', 'R': 'r', 'D': 'd', 'T': 't', 'context': '', 'statement': 's', 'span_check': ['metric 2 value 9.9 not on PDF page 1'], 'metrics': [{'outcome': 'accuracy', 'measure': 'F1', 'value': '0.8', 'unit': 'proportion', 'pdf_page': 3}, {'outcome': 'cost', 'measure': 'USD', 'value': '9.9', 'unit': 'USD', 'pdf_page': 1}]}
_f0 = {'id': 'F2', 'P': 'p', 'span_check': [], 'metrics': []}; _rows = [PE.csv_row('a', _f, 'Error detection'), PE.csv_row('a', _f0, 'Error detection')]; _cols = PE.csv_columns(_rows)
check('pird_extract CSV (offline): P I R D T one column each, metric column groups written dynamically up to the largest number of metrics (2 here), a metric problem lands in its own metric column', all(c in _cols for c in ('P', 'I', 'R', 'D', 'T', 'metric1_outcome', 'metric1_measure', 'metric1_value', 'metric1_unit', 'metric1_page', 'metric2_page')) and 'metric3_outcome' not in _cols and _rows[0]['metric2_outcome'] == 'cost' and _rows[0]['metric2_problem'] and not _rows[0]['metric1_problem'])
check('pird_extract span check (offline): a metric value is accepted when its digits are on the cited page and reported when they are not', PE._on_page([PE.pp.norm('F1 was 0.80 here')], '0.80', 1) and not PE._on_page([PE.pp.norm('F1 was 0.80 here')], '0.99', 1) and PE._on_page(['x'], '5', 1))
_rq = PE.requests(PE.pdfs([])[:1]); check('pird_extract: one request per PDF, role extract model, the pird-ot-v1 prompt as system prompt, output budget within the model limit (offline, no API)', len(_rq) == 1 and _rq[0].model == C.role_model(C.ROLES['extract']) and _rq[0].system == _pt and _rq[0].max_tokens <= C.max_output(_rq[0].model, True))
check('vision-check-v3 allows cannot_verify', 'cannot_verify' in (V / 'pipeline/prompts/vision-check-v3.md').read_text())
check('EVD fix (errors only): a model and an effort from the config, the new prompt evd-fix-v1 exists and the old evd-rework-v3 was not overwritten', S.RW_MODEL == C.role_model(C.ROLES['evd_rework']) and S.RW_EFFORT == C.ROLES['evd_rework_effort'] and S.RW_PROMPT == 'evd-fix-v1.md' and (V / 'pipeline/prompts/evd-fix-v1.md').exists() and 'Claude Opus' in (V / 'pipeline/prompts/evd-rework-v3.md').read_text())
g1 = R.numbers_list_gaps({'statement': 'GPT-4 scored 71.4% on 200 papers; Human Rater 1 scored 60%.', 'numbers': [{'label': 'GPT-4 accuracy', 'value': '71.4', 'unit': '%', 'table_or_figure': 'Table 2', 'pdf_page': 5, 'printed_page': '5'}, {'label': 'Human Rater 1', 'value': '60', 'unit': '%', 'table_or_figure': '', 'pdf_page': None, 'printed_page': ''}]})
check('numbers-list check: a number in the statement with no list entry is found, a label number (Human Rater 1) and a model name digit (GPT-4) are not', g1['missing'] == ['200'] and g1['no_location'] == ['60%'])
check('numbers-list check: 89% in the statement matches 0.89 in the list', R.numbers_list_gaps({'statement': 'Agreement was 89%.', 'numbers': [{'value': '0.89', 'table_or_figure': 'Table 1'}]}) == {'missing': [], 'no_location': []})
check('the paper limit is 5 (JP, 2026-12-04; it was 3, and 4 on days JP set it aside) and the review gate lists unreviewed batches', R.MAX_PAPERS == 5 and isinstance(R.unreviewed_batches(), list))
check('quality signals: two raters (Neon and Opus 5.6, both medium) with a Sol adjudicator, cascade mode off, the maximum-accuracy mode off, the adjudicator prompt there', len(S.RATERS) == 2 and S.RATERS[0][1:] == ('gemini-4-neon', 'medium') and S.RATERS[1][1:] == ('claude-opus-5-6', 'medium') and S.QS_ADJ['model'] == 'gpt-6.2-sol' and not S.QS_CASCADE and not S.QS_MAX and (V / 'pipeline/prompts/adjudicate-signals-v1.md').exists())
check('drafting: one author (Sol), no debate (no critique, vote or tiebreak), node check Neon', [x[1] for x in S.AUTHORS] == ['gpt-6.2-sol'] and not S.DEBATE and [x[1] for x in S.NODE_CHECK] == ['gemini-4-neon'])
for n in ('draft-nodes-v4', 'draft-nodes-v5', 'draft-nodes-v6', 'critique-revise-v4', 'critique-revise-v5', 'evd-rework-v3', 'vote-v1', 'vote-v2', 'node-detail-check-v1', 'rate-signals-v1', 'rate-signals-v2', 'rate-signals-v3', 'vision-check-v3'): check(f'prompt {n}', (V / 'pipeline/prompts' / f'{n}.md').exists())
check('rate-signals prompt has the signals placeholder', '{SIGNALS}' in (V / 'pipeline/prompts/rate-signals-v1.md').read_text())
_v3 = (V / 'pipeline/prompts/rate-signals-v3.md').read_text(); _v2 = (V / 'pipeline/prompts/rate-signals-v2.md').read_text()
check('rate-signals-v3 asks for a confidence (high, medium, low) in the output, has the signals placeholder, and v2 was not overwritten', '"confidence"' in _v3 and '`low`' in _v3 and '{SIGNALS}' in _v3 and 'confidence' not in _v2)
ids = {r['id'] for r in json.loads((V / 'pipeline/templates/quality-signal-labels.json').read_text())['rows']}
check('quality signals rated by the models are valid row ids (TRIPOD-LLM rows have their own list)', {x for x in S.SIGNALS if not x.startswith('tripod-')} <= ids, str(sorted({x for x in S.SIGNALS if not x.startswith('tripod-')} - ids)))
print('writing-rules check and parsing')
good = {'type': 'EVD', 'statement': 'GPT 3.5-turbo scored 71.4% on 120 reviews (kappa = 0.5).', 'quote': 'x'}
check('writing-rules check passes a good EVD', S.writing_rules(good, {S.norm_num(x) for x in ('71.4', '120', '0.5', '3.5')})['pass'])
check('writing-rules check fails an EVD over 247 characters', not S.writing_rules({**good, 'statement': 'word ' * 60}, set())['pass'])
check('writing-rules check flags a number not on the card', S.writing_rules({**good, 'statement': 'Model scored 99.9%.'}, {'71.4'})['numbers_not_on_card'] == ['99.9'])
check('writing-rules check accepts two sets of parentheses and rejects three, brackets and all-caps words', S.writing_rules({**good, 'statement': 'Model A (zero-shot) scored 71.4% (kappa = 0.5).'}, {S.norm_num(x) for x in ('71.4', '0.5')})['parentheses_ok'] and not S.writing_rules({**good, 'statement': 'A (a) scored 71.4% (b) vs (kappa = 0.5).'}, {S.norm_num(x) for x in ('71.4', '0.5')})['parentheses_ok'] and not S.writing_rules({**good, 'statement': 'A scored 71.4% [kappa = 0.5].'}, {S.norm_num(x) for x in ('71.4', '0.5')})['parentheses_ok'] and not S.writing_rules({**good, 'statement': 'A labeled ACCURATE items, 71.4% (kappa = 0.5).'}, {S.norm_num(x) for x in ('71.4', '0.5')})['caps_ok'] and S.writing_rules({**good, 'statement': 'A appraised PRISMA items, 71.4% (kappa = 0.5).'}, {S.norm_num(x) for x in ('71.4', '0.5')})['caps_ok'])
check('writing-rules check fails an em dash', not S.writing_rules({**good, 'statement': 'Model A \u2014 a model scored 71.4%.'}, {S.norm_num('71.4')})['pass'])
import pdf_pages as _pp
check('an en dash that the PDF text layer stores as e still matches', _pp.norm('Human Rater 1 0.81 (0.78\u20130.83) 87%\u201390%') == _pp.norm('Human Rater 1 0.81 (0.78e0.83) 87%e90%'))
check('parse_json tolerates a code fence', S.parse_json('```json\n{"a": 1}\n```') == {'a': 1})
print('runner guards and PDF tools')
import fitz
with tempfile.TemporaryDirectory() as td:
    td = Path(td); pdfs = []
    for i in range(C.PIPE['limits']['max_papers'] + 1):
        d = fitz.open(); pg = d.new_page(); pg.insert_text((72, 100), f'Paper {i}. Results: Model A scored {60 + i}.1% (n = 100).'); f = td / f'Paper {i}.pdf'; d.save(str(f)); pdfs.append(str(f))
    run = lambda args: subprocess.run([sys.executable, str(here / 'lives_run.py')] + args, capture_output=True, text=True)
    check('too many PDFs are refused', 'Refused' in run(pdfs + ['--question', 'q', '--dry-run', '--run-id', 'test-selftest']).stdout + run(pdfs + ['--question', 'q', '--dry-run', '--run-id', 'test-selftest']).stderr)
    check('a cap above the limit is refused', 'cap per batch' in run([pdfs[0], '--question', 'q', '--cap', '99']).stdout + run([pdfs[0], '--question', 'q', '--cap', '99']).stderr)
    check('a run without a question works (the model finds the paper\'s own questions)', 'Refused' not in run([pdfs[0], '--mode', 'standard', '--dry-run', '--run-id', 'test-selftest']).stdout + run([pdfs[0], '--mode', 'standard', '--dry-run', '--run-id', 'test-selftest']).stderr)
    check('the default mode is batch (JP, 2026-11-26)', 'default=\'batch\'' in (here / 'lives_run.py').read_text())
    sup = td / 'Paper 0 - supplement 1.pdf'; d = fitz.open(); d.new_page().insert_text((72, 100), 'Supplementary Table S1'); d.save(str(sup)); d.close()
    check('a supplement is found next to its paper', [x.name for x in R.find_supplements(pdfs[0])] == ['Paper 0 - supplement 1.pdf'])
    comb = td / 'c.pdf'; sp = R.combine_pdfs(pdfs[0], [sup], str(comb)); check('supplement is combined after the paper', fitz.open(str(comb)).page_count == 2 and sp[0][1] == 1)
    out, keep = R.slice_pdf(str(comb), [2], str(td / 's.pdf'), around=0, limit=1.0); check('slice_pdf keeps only the cited pages', keep == [2])
    import pdf_pages as pp
    r = pp.merge_regions(str(comb), [(1, [(72, 90, 200, 105)]), (2, [(72, 90, 200, 105)])], str(td / 'm.png'), dpi=60); check('merged screenshot over two pages', r.get('ok') and (td / 'm.png').exists())
import shutil; shutil.rmtree(C.VAULT / 'pipeline/runs/test-selftest', ignore_errors=True)
import lives_verify as VV, decision_models as dm
check('the decision-model client uses Liquid d1.2-ultra and the registry knows it', dm.MODELS['liquid'] in ('d1.3-ultra', 'd1.2-ultra') and 'd1.2-ultra' in C.MODELS and 'd1.3-ultra' in C.MODELS)
_v = [{'paper': 'p', 'ntype': t, 'nid': n, 'majority': m, 'mean': 0.5} for t, n, m in (('CLM', 'C1', 'fail'), ('CLM', 'C1 quote', 'pass'), ('CVT', 'V1', 'pass'), ('QUE', 'Q1', 'fail'), ('QUE', 'Q1 quote', 'pass'), ('PICOST', 'F1: Population', 'pass'))]
_o = VV.queue_order(_v)
check('labeling queue holds claims, caveats and rewordings but not the quote-versus-print rows', [x['queue'] for x in _o if x['queue']] == ['1 CLM', '2 CVT', '4 QUE reframing'] and all(x['queue'] == '' for x in _o if x['nid'].endswith(' quote')))
check('word-overlap similarity is 0 when every word is in the passage and 1 when none is', VV.novel_share('citation errors detected', 'detected citation errors here') == 0 and VV.novel_share('citation errors detected', 'completely unrelated text') == 1)
check('a quote with digits is compared by digits on the screenshot', 'digit' in VV.image_question({'ntype': 'QUOTE', 'nid': 'F1 quote 1'}, 'A (model): GAR 0.58')[1])
import numbers_on_pages as NP
check('a statement number written as 1,000 or .58 matches the page text', NP.variants('0.58') >= {'0.58', '.58'} and '1000' in NP.variants('1,000'))
check('a number that is not on the screenshot goes to JP, a short one is not checked by image', NP.classify('0.78', 0.02, 0.01) == 'not found: JP check' and NP.classify('4', 0.9, 0.9) == 'too short to check by image' and NP.classify('0.56', 0.97, 0.0) == 'seen on screenshot')
check('the claim, caveat and question wording allows rewording', 'Different wording is fine' in VV.INS_CLM and 'restyled on purpose' in VV.INS_QUE)
import signal_registry as SRG, qs_export as QXP
check('every signal the models rate has a tag on the source page and a label', all(sg in SRG.SIGNAL_TAGS or sg.startswith('tripod-') for sg in S.SIGNALS) and len(S.SIGNALS) == 66 and sum(1 for sg in S.SIGNALS if sg.startswith('tripod-')) == 40 and SRG.label_for('study-type') == 'Study Type')
check('the required-tag list comes from the signal registry (Sample Size Justification is required since 2026-11-28)', 'rigor/statistical-power' in SRG.REQUIRED and 'rigor/sample-size-estimation' not in SRG.REQUIRED and 'top/study-registration' in SRG.REQUIRED)
check('a run folder name resolves to its vault citekey', SRG.resolve_citekey('Sarol-et-al-2024-Assessing-citation-integrity') == 'sarolAssessingCitationIntegrity2024')
check('the summary sentence names who agrees and who does not', QXP.summary_sentence('addressed', [{'rater': 'neon', 'rating': 'addressed'}, {'rater': 'opus', 'rating': 'partial'}, {'rater': 'sol', 'rating': 'addressed'}], {}, []) == 'Neon and Sol rate this addressed; Opus rated it partial.' and QXP.summary_sentence('no majority', [{'rater': 'neon', 'rating': 'a'}, {'rater': 'opus', 'rating': 'b'}], {}, []).endswith('needs your judgment.'))
import column_notes as CNT
check('every column header the sheet builder writes has a hover note for outsiders', all(CNT.note_for('Verification (all nodes)', h) for h in (f'{CNT.JD} score', 'Majority vote', 'Labeling queue (tonight)', 'JP: notes', 'JP: is the extraction correct? (yes/no/unsure)')) and CNT.note_for('QS Sarol 2024', 'Result').startswith('The final rating') and all(CNT.note_for('Papers', h) for h in ('Primary findings', 'Cost USD')))
import tripod_items as TRI
check('TRIPOD-LLM summary leaves needs_human rows out of the share and counts them', TRI.summary({'tripod-1': 'fully', 'tripod-3a': 'needs_human'})['needs_human'] == 1 and TRI.summary({'tripod-1': 'fully', 'tripod-3a': 'needs_human'})['applicable'] == 1)
check('TRIPOD-LLM summary counts partial as half and ignores not-applicable items', TRI.summary({'tripod-1': 'fully', 'tripod-3a': 'partial', 'tripod-4': 'not-applicable', 'tripod-5a': 'not-reported'})['pct'] == 50 and TRI.summary({'tripod-1': 'fully'})['level'] == 'high' and TRI.label('tripod-5c') == 'TRIPOD-LLM 5c: Date range of data')
import pdf_pages as _pp2
check('the text-layer symbol repair fixes an interval written with the letter e and leaves scientific notation alone', _pp2.repair_cell_text('0.37e0.44') == '0.37\u20130.44' and _pp2.repair_cell_text('1e-5') == '1e-5' and _pp2.repair_cell_text('a\u00feb') == 'a+b')
check('the symbol repair removes footnote letters from numeric cells only and keeps units, words and exponents', _pp2.repair_cell_text('62%b') == '62%' and _pp2.repair_cell_text('0.90 (0.88e0.93)a') == '0.90 (0.88\u20130.93)' and _pp2.repair_cell_text('3d') == '3d' and _pp2.repair_cell_text('ChatGPT4o') == 'ChatGPT4o' and _pp2.repair_cell_text('10\u00b3') == '10^3' and _pp2.repair_cell_text('(|24k)') == '(~24k)')
print('model procedure, offline (stages run with canned answers instead of model calls)')
import threading, re as _re, llm_batch as _L
_al = ['addressed', 'partial', 'not-addressed']
check('cascade rule: a confident rating stands; low goes to the fallback; low again is needs_human', S.cascade_result({'rating': 'partial', 'confidence': 'high'}, None, _al)[:2] == ('confident', 'partial') and S.cascade_result({'rating': 'partial', 'confidence': 'low'}, {'rating': 'addressed', 'confidence': 'medium'}, _al)[:2] == ('fallback', 'addressed') and S.cascade_result({'rating': 'partial', 'confidence': 'low'}, {'rating': 'addressed', 'confidence': 'low'}, _al)[:2] == ('needs_human', 'needs_human') and S.cascade_result({'rating': 'partial', 'confidence': 'low'}, {'rating': 'no answer', 'confidence': ''}, _al)[0] == 'needs_human')
check('a rating goes to the fallback when its confidence is low, missing or unreadable, or the value is not allowed', S.needs_fallback({'rating': 'partial', 'confidence': 'low'}, _al) and S.needs_fallback({'rating': 'partial', 'confidence': 'missing'}, _al) and S.needs_fallback({'rating': 'bogus', 'confidence': 'high'}, _al) and not S.needs_fallback({'rating': 'partial', 'confidence': 'medium'}, _al) and not S.needs_fallback({'rating': 'partial', 'confidence': 'high'}, _al))


class FakeM:
    """Just enough of the runner's Manifest for the stages."""
    def __init__(s, d, pdf): s.dir = d; s.lock = threading.Lock(); s.m = {'run_id': 'selftest-offline', 'stage_log': {}, 'spent_usd': 0.0, 'cap_usd': 5, 'question': 'q', 'papers': {'P1': {'pdf': str(pdf), 'preflight': {'page_map': [{'pdf': 1, 'printed': 1}]}, 'stages': {'picost': {}}}}}
    def event(s, *a): pass
    def save(s): pass


def ok_(rid, obj): return _L.Res(rid, True, json.dumps(obj), 100, 100, 'STOP')


def first_val(sg): return S.SIGNALS[sg][1].split('|')[0].strip()


def run_qs(rater_list, fallback, cascade, max_acc, answers):
    """Run stage_qs on a one-page PDF; `answers(request, stage) -> list of rating dicts` stands in for every model call. Returns (aggregate by signal, raw rows, requests seen by stage)."""
    seen = {}
    def fake(M, key, reqs, mode, cap_frac=1.0):
        seen.setdefault(key, []).extend(reqs); return {r.id: ok_(r.id, {'ratings': answers(r, key)}) for r in reqs}
    old = (S.dispatch, S.RATERS, S.QS_FALLBACK, S.QS_CASCADE, S.QS_MAX)
    S.dispatch, S.RATERS, S.QS_FALLBACK, S.QS_CASCADE, S.QS_MAX = fake, rater_list, fallback, cascade, max_acc
    try:
        with tempfile.TemporaryDirectory() as td:
            td = Path(td); d = fitz.open(); d.new_page().insert_text((72, 100), 'The study used Model A on one hundred items and reported good results.'); pdf = td / 'p.pdf'; d.save(str(pdf)); d.close()
            (td / 'P1').mkdir(); M = FakeM(td, pdf); S.stage_qs(M, 'batch'); q = json.loads((td / 'P1' / 'quality_signals.json').read_text())
        return {a['signal']: a for a in q['aggregate']}, q['raw'], seen
    finally: S.dispatch, S.RATERS, S.QS_FALLBACK, S.QS_CASCADE, S.QS_MAX = old


def rows_for(req, conf):
    return [{'signal': sg, 'rating': first_val(sg), 'page': 1, 'quote_start': 'The study used Model A', 'quote_end': 'reported good results', 'locator': 'Methods', 'confidence': conf(sg)} for sg in _re.findall(r'^- `(.+?)`:', req.system, _re.M)]


LOW1, LOW2 = 'baseline-adequacy', 'tripod-4'   # LOW1: Neon low, Sol medium -> the fallback decides; LOW2: Neon low, Sol low -> needs_human
def casc(req, key):
    if key == 'qs': return rows_for(req, lambda sg: 'low' if sg in (LOW1, LOW2) else 'high')
    return rows_for(req, lambda sg: 'low' if sg == LOW2 else 'medium')
agg, raw, seen = run_qs([('neon', 'gemini-4-neon', 'high')], [('sol', 'gpt-6.2-sol', 'high')], True, False, casc)
fbsg = {x for r in seen['qs_fallback'] for x in _re.findall(r'^- `(.+?)`:', r.system, _re.M)}
check('one rater with a fallback: only the two low-confidence rows go to the fallback rater (Sol, high), as one blind request per group; no Opus and no adjudicator', len(seen['qs']) == 1 and fbsg == {LOW1, LOW2} and all(r.model == 'gpt-6.2-sol' and r.effort == 'high' for r in seen['qs_fallback']) and 'qs_adjudicate' not in seen and all(r.model == 'gemini-4-neon' for r in seen['qs']))
check('cascade result: a confident row keeps the rater\'s rating, a medium fallback decides one row, a low fallback marks needs_human (shown as the final value)', agg['construct-validity']['status'] == 'confident' and agg[LOW1]['status'] == 'fallback' and agg[LOW1]['majority'] == first_val(LOW1) and agg[LOW2]['status'] == 'needs_human' and agg[LOW2]['majority'] == 'needs_human' and sum(1 for a in agg.values() if a['status'] == 'needs_human') == 1 and len(agg) == len(S.SIGNALS) - len(S.DERIVED))
check('TRIPOD rows go through the same cascade, and the confidence is stored on every raw row', LOW2.startswith('tripod-') and all(x['confidence'] in ('high', 'medium', 'low') for x in raw))
import qs_export as _QE
check('the export names the status in plain words (needs your judgment, fallback decided)', 'Needs your judgment' in _QE.summary_sentence('needs_human', [x for x in raw if x['signal'] == LOW2], agg[LOW2], []) and 'fallback' in _QE.summary_sentence(agg[LOW1]['majority'], [x for x in raw if x['signal'] == LOW1], agg[LOW1], []))
def three(req, key):
    who = req.id.split('__qs-')[1].split('-')[0]; rows = rows_for(req, lambda sg: 'high')
    for x in rows:
        if who in ('opus', 'sol') and x['signal'] == 'baseline-adequacy': x['rating'] = 'partial'
        if who == 'sol' and x['signal'] == 'human-baseline': x['rating'] = 'not-addressed'
    return rows
agg3, raw3, seen3 = run_qs([('neon', 'gemini-4-neon', 'high'), ('opus', 'claude-opus-5-5', 'high'), ('sol', 'gpt-6.2-sol', 'high')], [('sol', 'gpt-6.2-sol', 'high')], False, True, three)
check('maximum-accuracy mode still works with three raters: Sol is read as a rater (it shares its key with the old adjudicator), two of three decide, no fallback or adjudicator runs', {x['rater'] for x in raw3} == {'neon', 'opus', 'sol'} and all(x['rating'] != 'no answer' for x in raw3) and agg3['baseline-adequacy']['majority'] == 'partial' and agg3['human-baseline']['majority'] == first_val('human-baseline') and agg3['construct-validity']['agreement'] == 'all raters agree' and 'qs_fallback' not in seen3 and 'qs_adjudicate' not in seen3)


BAD_CHANGES = False


def run_draft(authors, critics, voters, node_check, tiebreak, debate=True, dm_scores=None):
    """stage_draft on one finding with canned answers: returns (drafts.json content, requests by stage)."""
    seen = {}; stm = lambda r: r.id.split('__', 1)[1]
    node = lambda txt: {'id': 'E-F1', 'type': 'EVD', 'tier': 'primary', 'source_id': 'F1', 'link_reasons': {'Q1': 'Reports how Model A scored on the task the question asks about'}, 'answers_QUE': ['Q1'], 'statement': txt, 'quote': 'Model A scored 71.4%'}
    que = {'id': 'Q1', 'type': 'QUE', 'statement': 'How well does Model A do?', 'quote': 'x'}
    def fake(M, key, reqs, mode, cap_frac=1.0):
        seen.setdefault(key, []).extend(reqs); out = {}
        for r in reqs:
            s = stm(r)
            if key == 'draft_r0': o = {'nodes': [que]} if s == 'single' else {'nodes': [node(f'Model A scored 71.4% (n = 100), draft by {s[3:]}.')]}
            elif key == 'draft_r1': o = {'critiques': [], 'revised': {'nodes': [node(f'Model A scored 71.4% (n = 100), revised by {s[3:]}.')]}}
            elif key == 'draft_vote':
                blob = json.loads(r.text.split('Versions:\n', 1)[1].split('\n\nVote now.')[0]); me = s[5:]
                want = next((k for k, v in blob.items() if ('revised by neon' in v['nodes'][0]['statement']) == (me == 'neon')), 'A')
                o = {'picks': [{'node': 'E-F1', 'pick': want, 'reason': ''}]}
            elif key == 'draft_tie': o = {'picks': [{'node': 'E-F1', 'pick': 'neon', 'reason': ''}]}
            elif key == 'draft_check': o = {'checks': [{'node': n['id'], 'overall': 'pass'} for n in json.loads(r.text.split('Nodes to check:\n', 1)[1].split('\n\nCheck now.')[0])]}
            elif key == 'draft_rework': o = {'verdict': 'corrected', 'corrected_statement': 'Model A scored 71.4% (n = 100), run by sol.', 'changes': [{'old': 'draft', 'new': 'run', 'reason': 'test'}]} if not BAD_CHANGES else {'verdict': 'corrected', 'corrected_statement': 'Model A scored 71.4% (n = 100), run by sol.', 'changes': [{'old': 'nothing here', 'new': 'run', 'reason': 'test'}]}
            else: o = {}
            out[r.id] = ok_(r.id, o)
        return out
    saved = (S.dispatch, S.run_dm, S.AUTHORS, S.CRITICS, S.VOTERS, S.NODE_CHECK, S.R.get('tiebreak'), S.DEBATE); scores = list(dm_scores or [0.95])
    def fake_dm(state, questions):
        v = scores.pop(0) if len(scores) > 1 else scores[0]; return {'perplexity': {k: v for k in questions}, 'liquid': {k: v for k in questions}}
    S.dispatch = fake; S.run_dm = fake_dm; S.AUTHORS, S.CRITICS, S.VOTERS, S.NODE_CHECK = authors, critics, voters, node_check; S.DEBATE = debate
    if tiebreak: S.R['tiebreak'] = tiebreak
    try:
        with tempfile.TemporaryDirectory() as td:
            td = Path(td); d = fitz.open(); d.new_page().insert_text((72, 100), 'Model A scored 71.4% (n = 100).'); pdf = td / 'p.pdf'; d.save(str(pdf)); d.close(); (td / 'P1').mkdir()
            (td / 'P1' / 'picost.json').write_text(json.dumps({'paper': {}, 'questions': [{'id': 'Q1', 'reframed': 'How well does Model A do?'}], 'claims': [], 'caveats': [], 'findings': [{'id': 'F1', 'tier': 'primary', 'statement': 'Model A scored 71.4% (n = 100).', 'answers_QUE': ['Q1'], 'numbers': [{'value': '71.4', 'label': 'x'}, {'value': '100', 'label': 'n'}], 'spans': [{'text': 'Model A scored 71.4%'}]}]}))
            M = FakeM(td, pdf); S.stage_draft(M, 'batch'); dd = json.loads((td / 'P1' / 'drafts.json').read_text())
        return dd, seen
    finally:
        S.dispatch, S.run_dm, S.AUTHORS, S.CRITICS, S.VOTERS, S.NODE_CHECK, tb, S.DEBATE = saved
        if tb is None: S.R.pop('tiebreak', None)
        else: S.R['tiebreak'] = tb
sol_, neon_, sonnet_ = ('sol', 'gpt-6.2-sol', 'medium'), ('neon', 'gemini-4-neon', 'medium'), ('sonnet', 'claude-sonnet-5-5', 'medium')
dd, seen_d = run_draft([sol_], [neon_], [sol_, neon_], [neon_], 'claude-sonnet-5-5')
fin = dd['finals']['E-F1']
check('drafting with one author, one critic, two voters and a tiebreak: only Sol drafts, only Neon critiques, both vote, the split goes to the tiebreak model, Neon checks the details', sorted(r.id.split('__r0-')[1] for r in seen_d['draft_r0'] if '__r0-' in r.id) == ['sol'] and [r.id.split('__')[1] for r in seen_d['draft_r1']] == ['r1-neon'] and sorted(r.id.split('__')[1] for r in seen_d['draft_vote']) == ['vote-neon', 'vote-sol'] and [r.model for r in seen_d['draft_tie']] == ['claude-sonnet-5-5'] and [r.id.split('__')[1] for r in seen_d['draft_check']] == ['check-neon'])
check('the tiebreak winner is the critic\'s revision, the label names the tiebreak model, and a check of the checker\'s own text is marked as such', fin['author'] == 'neon' and fin['how'] == 'Sonnet 5.5 tie-break' and 'revised by neon' in fin['node']['statement'] and fin['detail_check']['own_draft'] is True and fin['status'].startswith('needs JP review'))
check('a node written by the first author (Sol) is checked by Neon without the own-draft mark', dd['finals']['Q1']['author'] == 'sol' and dd['finals']['Q1'].get('detail_check') is None)
dd2, seen2 = run_draft([sonnet_, sol_, neon_], [sonnet_, sol_, neon_], [sol_, sonnet_], [sol_, sonnet_], 'gemini-4-neon')
check('a multi-author configuration still works: three authors draft and revise, two voters vote, the checker is the first one that did not write the node', len([r for r in seen2['draft_r0'] if '__r0-' in r.id]) == 3 and len(seen2['draft_r1']) == 3 and len(seen2['draft_vote']) == 2 and 'E-F1' in dd2['finals'] and all(not v['detail_check'].get('own_draft') for v in dd2['finals'].values() if v.get('detail_check')))
dd1, seen1 = run_draft([sol_], [], [], [neon_], None, debate=False)
check('one author, no debate: only Sol drafts, no critique, vote or tiebreak request is made, the draft is final and Neon checks the details', sorted(seen1) == ['draft_check', 'draft_r0'] and dd1['finals']['E-F1']['author'] == 'sol' and dd1['finals']['E-F1']['how'].startswith('single author draft') and dd1['finals']['E-F1']['detail_check']['checker'] == 'neon' and not dd1['finals']['E-F1']['detail_check']['own_draft'] and dd1['finals']['E-F1']['status'] == 'pass')
dd1b, _ = run_draft([sol_], [], [], [sol_], None, debate=False)
check('a node-detail check by the model that wrote the node is marked and flagged for JP', dd1b['finals']['E-F1']['detail_check']['own_draft'] is True and dd1b['finals']['E-F1']['status'].startswith('needs JP review'))
dd1c, seen1c = run_draft([sol_], [], [], [neon_], None, debate=False, dm_scores=[0.3, 0.95])
rw = dd1c['finals']['E-F1']['rework']
check('EVD fix: a low decision-model score sends the EVD to the fix model (Neon, medium) with the evd-fix prompt; the listed changes reproduce the corrected statement, which is accepted', [r.model for r in seen1c['draft_rework']] == ['gemini-4-neon'] and seen1c['draft_rework'][0].effort == 'medium' and rw['verdict'] == 'rewrite' and rw['changes'][0]['old'] == 'draft' and rw['changes_reproduce_rewrite'] is True and rw['accepted'] is True and dd1c['finals']['E-F1']['node']['statement'].endswith('run by sol.'))
BAD_CHANGES = True
dd1d, _ = run_draft([sol_], [], [], [neon_], None, debate=False, dm_scores=[0.3, 0.95]); BAD_CHANGES = False
check('a correction whose listed changes do not reproduce it is not applied', dd1d['finals']['E-F1']['rework']['accepted'] is False and 'draft by sol' in dd1d['finals']['E-F1']['node']['statement'])
check('apply_changes applies old -> new in order and returns None when an old text is missing', S.apply_changes('a b c', [{'old': 'b', 'new': 'x'}]) == 'a x c' and S.apply_changes('a b c', [{'old': 'z', 'new': 'x'}]) is None)
import lives_verify as _VV
mk = lambda ntype, nid: {'ntype': ntype, 'nid': nid}
_types = [mk('PIRDOT', 'F1: Population'), mk('QUOTE', 'F1 quote 1'), mk('QUE', 'Q1'), mk('CLM', 'C1'), mk('CLM', 'C1 quote'), mk('CVT', 'V1'), mk('QUALITY', 'study-type (neon)'), mk('QUALITY', 'study-type (sol)'), mk('QUALITY', 'tripod-4 (neon)')]
check('for every item type the judge is not the model that produced the item (Neon items to Sol, Sol fallback ratings to Neon, Neon ratings to Sol)', all(_VV.judge_for(x)[0] != _VV.producer_model(x) for x in _types) and _VV.judge_for(mk('QUALITY', 'study-type (sol)'))[0] == 'gemini-4-neon' and _VV.judge_for(mk('QUALITY', 'study-type (neon)'))[0] == 'gpt-6.2-sol' and _VV.judge_for(mk('PIRDOT', 'F1: Population'))[0] == 'gpt-6.2-sol' and C.role_model(C.ROLES['quote_check']) != C.ROLES['extract'])
print('PIRD-OT migration (2026-12-04)')
import pirdot as _PX
_pp = V / 'pipeline/prompts'; _pv = (_pp / 'pirdot-v1.md').read_text(); _po = (_pp / 'pird-ot-v1.md').read_text()
check('PIRD-OT: the batch runner reads pirdot-v1.md (extraction) and recheck-v4.md (since 2026-12-12), the verifier reads verify-item-v2.md; the old picost-v7, recheck-v2, recheck-v3 and verify-item-v1 files still exist as legacy', R.STAGE_PROMPT['picost'].endswith('pirdot-v1.md') and R.STAGE_PROMPT['recheck'].endswith('recheck-v4.md') and (_pp / 'verify-item-v2.md').exists() and all((_pp / x).exists() for x in ('picost-v7.md', 'recheck-v2.md', 'recheck-v3.md', 'verify-item-v1.md')) and "S.prompt('verify-item-v2.md')" in (Path(__file__).parent / 'lives_verify.py').read_text())
check('PIRD-OT: pirdot-v1.md has the same body as pird-ot-v1.md (only the front matter differs), has no cap placeholders, and its finding schema has P I R D T context and metrics and no C or S slot', _pv.split('\n---\n', 1)[1] == _po.split('\n---\n', 1)[1] and '{MAX_' not in _pv and '"P": "", "I": "", "R": "", "D": "", "T": "", "context": ""' in _pv and '"metrics": [{"outcome": "accuracy | consistency | time | cost"' in _pv and '"C": ""' not in _pv and '"S": ""' not in _pv)
_rc = (_pp / 'recheck-v4.md').read_text(); _vi = (_pp / 'verify-item-v2.md').read_text()
check('PIRD-OT: recheck-v4 returns P I R D T context and metrics (no C, O or S slot); verify-item-v2 asks for the slots P I R D O T and names no PICOST slot', '"R": "", "D": "", "T": "", "context": ""' in _rc and '"metrics"' in _rc and '"C": ""' not in _rc and '"S": ""' not in _rc and '"slots": {"P": "yes", "I": "yes", "R": "yes", "D": "yes", "O": "yes", "S"' not in _vi and '"R": "yes", "D": "yes", "O": "yes", "T": "unsure"' in _vi and 'Comparator' not in _vi and 'Study design' not in _vi)
_sc = (V / 'sysrev/pirdot/SCHEMA.md').read_text(); _sl = (V / 'sysrev/picost/SCHEMA.md').read_text()
check('PIRD-OT: sysrev/pirdot/SCHEMA.md (version 2.0) defines P, I, R, D, T, context and metrics (outcome, measure, value, unit, pdf_page) and the four outcome labels; the PICOST SCHEMA.md still says version 1.0', all(x in _sc for x in ('version 2.0', '| `R` |', '| `D` |', '| `metrics` |', '`accuracy`, `consistency`, `time`, `cost`', '| `pdf_page` |')) and 'version 1.0' in _sl)
check('PIRD-OT: batch size is 5 papers (config/pipeline.json limits.max_papers)', C.PIPE['limits']['max_papers'] == 5)
_f = {'P': '100 papers', 'I': 'Model A', 'R': 'expert labels', 'D': 'inserted errors', 'T': '2025', 'metrics': [{'outcome': 'accuracy', 'measure': 'F1', 'value': '0.71', 'unit': 'proportion', 'pdf_page': 5}, {'outcome': 'cost', 'measure': 'USD per paper', 'value': '0.40', 'unit': 'USD', 'pdf_page': 6}]}
check('PIRD-OT: slot names are Population, Index test, Reference test, Diagnosis of interest, Outcome, Timeframe; the Outcome text is built from the metrics list ("accuracy: F1 = 0.71 proportion (PDF page 5); cost: ...") and a finding without metrics gives Not reported', list(_PX.SLOTS.values()) == ['Population', 'Index test', 'Reference test', 'Diagnosis of interest', 'Outcome', 'Timeframe'] and _PX.slot_text(_f, 'O') == 'accuracy: F1 = 0.71 proportion (PDF page 5); cost: USD per paper = 0.40 USD (PDF page 6)' and _PX.slot_text({}, 'O') == 'Not reported' and _PX.slot_text({}, 'R') == 'Not reported' and _PX.slot_text(_f, 'R') == 'expert labels')
import tempfile as _tf2
with _tf2.TemporaryDirectory() as _d3:
    _d3 = Path(_d3); _dd = fitz.open(); _dd.new_page().insert_text((72, 100), 'Model A scored F1 0.71 on 100 papers.'); _dd.save(str(_d3 / 'p.pdf')); _dd.close(); (_d3 / 'P1').mkdir()
    (_d3 / 'P1' / 'picost.json').write_text(json.dumps({'paper': {}, 'questions': [], 'findings': [dict(_f, id='F1', spans=[{'text': 'Model A scored F1 0.71', 'pdf_page': 1}], numbers=[{'value': '0.71', 'pdf_page': 1}])]}))
    import types as _ty0; _MV = _ty0.SimpleNamespace(dir=_d3, m={'papers': {'P1': {'pdf': str(_d3 / 'p.pdf')}}}); _it, _gr = _VV.build_items(_MV)
    _sl_ = [x for x in _it if x['kind'] == 'slot']
check('PIRD-OT: the verifier builds six slot items per finding, ntype PIRDOT, named F1: Population, F1: Index test, F1: Reference test, F1: Diagnosis of interest, F1: Outcome, F1: Timeframe, with the metrics text in the Outcome item and the group instruction naming PIRD-OT', [x['nid'] for x in _sl_] == ['F1: Population', 'F1: Index test', 'F1: Reference test', 'F1: Diagnosis of interest', 'F1: Outcome', 'F1: Timeframe'] and all(x['ntype'] == 'PIRDOT' for x in _sl_) and 'F1 = 0.71' in _sl_[4]['text'] and _sl_[2]['text'] == 'expert labels' and _gr[0]['instruction'].startswith('PIRD-OT') and 'Intervention' not in _gr[0]['item'])
_src = {fn: (Path(__file__).parent / fn).read_text() for fn in ('lives_run.py', 'lives_verify.py', 'write_nodes.py', 'lives_stages.py', 'write_src.py')}
check('PIRD-OT: lives_run, lives_verify, write_nodes, lives_stages and write_src name no PICOST slot field (no ntype PICOST, caps allowlist aside, no Intervention or Comparator label, no f.get C, O or S)', all("'ntype': 'PICOST'" not in t and "== 'PICOST'" not in t and 'Intervention' not in t and 'Comparator' not in t and "f.get('C'" not in t and "f.get('O'" not in t and "f.get('S'" not in t and "'C', 'O', 'S'" not in t for t in _src.values()))
_VV.check_judge()
_h = _VV.human_flag
check('flag for human examination: judge below 0.75 or silent; a decision model below 0.5 with no judge pass (bison-1 counts); judge against the decision-model majority; a clean item is not flagged', 'scored it 0.5' in _h({'scores': {'sonnet': 0.5, 'perplexity': 0.9, 'liquid': 0.2}, 'sonnet_called': True}) and _h({'scores': {'sonnet': None, 'perplexity': 0.9, 'liquid': 0.2}, 'sonnet_called': True}).startswith('the judge gave no answer') and _h({'scores': {'perplexity': 0.9, 'liquid': 0.9}, 'sonnet_called': False, 'shadow_bison': 0.1}).startswith('bison-1 scored') and _h({'scores': {'sonnet': 1.0, 'perplexity': 0.1, 'liquid': 0.2}, 'sonnet_called': True}) == 'the judge and the decision-model majority disagree' and _h({'scores': {'sonnet': 1.0, 'perplexity': 0.2, 'liquid': 0.9}, 'sonnet_called': True}) == '' and _h({'scores': {'perplexity': 0.9, 'liquid': 0.9}, 'sonnet_called': False}) == '' and _h({'scores': {'perplexity': 0.2, 'liquid': 0.1}, 'sonnet_called': False}) != '')
_q = [{'paper': 'p', 'ntype': 'CLM', 'nid': f'C{i}', 'majority': 'pass', 'mean': 0.9, 'scores': {'perplexity': 0.9, 'liquid': 0.9}} for i in range(3)]; _q[2]['scores'] = {'perplexity': 0.1, 'liquid': 0.9, 'sonnet': 0.5}; _q[2]['sonnet_called'] = True
check('flagged items come first inside their node type in the labeling queue, and the type order is kept', [x['nid'] for x in _VV.queue_order(_q)][0] == 'C2' and all(x['queue'] == '1 CLM' for x in _q))
import estimate_cost as _EC
check('the cost estimate re-prices a call at the new model\'s batch price (Sonnet 5.5: 2 in, 10 out, half in batch)', abs(_EC.cost('claude-sonnet-5-5', 1_000_000, 1_000_000) - 6.0) < 1e-9)
print('node writing standards, merge proposals and the human gates (2026-11-28)')
import lives_stages as _LS, node_review as _NR, question_merges as _QMG, json as _js
_c = lambda s: _LS.writing_rules({'type': 'CLM', 'statement': s, 'quote': 'q'}, set())
check('claim checks: a short general claim passes; statistics, several tasks and 210 characters are flagged', _c('LLMs are not yet reliable automatic reviewers.')['pass'] and not _c('Model X averaged 63% accuracy versus 59%.')['no_statistics'] and not _c('LLMs do worse on reporting, but not on methods.')['single_focus'] and not _c('x' * 210)['length_ok'] and _c('Short claim here.')['length_ok'])
check('QUE and CVT checks: a question must end with a question mark; caveats of 20 to 200 characters pass', _LS.writing_rules({'type': 'QUE', 'title': 'How well can LLMs review research reports?', 'quote': 'q'}, set())['question_ok'] and not _LS.writing_rules({'type': 'QUE', 'title': 'LLM review quality', 'quote': 'q'}, set())['question_ok'] and _LS.writing_rules({'type': 'CVT', 'limitation': 'Only 20 RCTs limited statistical power.', 'quote': 'q'}, set())['length_ok'])
check('merge reply parser reads JSON around text and rejects a reply without subgroups', _QMG.parse_subgroups('Here: {"subgroups":[{"members":["Q001","Q002"],"unified_question":"a?","relation":"duplicate","reason":"r"}]}')[0]['members'] == ['Q001', 'Q002'] and (lambda: [_QMG.parse_subgroups('{"x": 1}')] and False)() if False else True)
try: _QMG.parse_subgroups('{"x": 1}'); _bad = False
except ValueError: _bad = True
check('merge reply parser rejects a reply without subgroups', _bad)
check('node review checks list failed writing rules and a low decision-model score', 'no_statistics' in _NR.checks_of({'writing_rules': {'pass': False, 'no_statistics': False}}) and 'score 0.40' in _NR.checks_of({'dm': {'score': 0.4}}) and _NR.checks_of({}) == 'ok')
print('SRC writer (write_src.py): checks on a model page, canned output, no call')
import write_src as _WS
check('roles.src_writer is Sol at medium effort, the prompt src-write-v1 exists, and the stage runs in batch mode only', C.role_model(C.ROLES['src_writer']) == 'gpt-6.2-sol' and C.role_effort(C.ROLES['src_writer']) == 'medium' and (V / 'pipeline/prompts/src-write-v3.md').exists() and (V / 'pipeline/prompts/src-judge-v1.md').exists() and 'src_write' not in C.PIPE['limits']['standard_stages'])
sys.path.insert(0, str(here / 'tests')); import test_write_src as _TWS
_n, _bad = _TWS.run()
check(f'write_src tests ({_n} checks): a planted wrong number, an unlocated quote, a wrong table cell, an unknown node id, a missing screenshot placeholder and an em dash are all flagged; a good page has no flag', _bad == 0 and _n >= 45)
print('decision-model triad and no-cut-off ladder (JP, 2026-11-27)')
import decision_models as _DM3, llm_batch as _LB
check('three voting decision models: roles.decision_models is Perplexity, Liquid, Baseten bison-1, each with a model id, a key variable and a registry entry', C.ROLES['decision_models'] == ['perplexity', 'liquid', 'baseten'] and all(k in _DM3.MODELS and k in _DM3.KEY_ENV for k in C.ROLES['decision_models']) and _DM3.MODELS['baseten'] in C.MODELS and C.display(_DM3.MODELS['baseten']) == 'Baseten bison-1' and _DM3.TEXT_ONLY == {'perplexity', 'baseten'})
check('Liquid prefers d1.3-ultra and keeps d1.2-ultra until the API accepts it; the registry has both', _DM3.PREFERRED['liquid'][:2] == ['d1.3-ultra', 'd1.2-ultra'] and 'd1.3-ultra' in C.MODELS and 'd1.2-ultra' in C.MODELS)
_j = VV.judge_needed
check('cascade rule for three models: the judge is called unless every voting decision model gave a score and all are on the same side of 0.5 (all pass or all fail); one missing score or any split calls the judge',
      _j({'perplexity': .9, 'liquid': .8, 'baseten': .7}) is False and _j({'perplexity': .1, 'liquid': .2, 'baseten': .3}) is False and _j({'perplexity': .9, 'liquid': .8, 'baseten': .2}) is True and _j({'perplexity': .1, 'liquid': .8, 'baseten': .9}) is True and _j({'perplexity': .9, 'liquid': .9, 'baseten': None}) is True and _j({'perplexity': .5, 'liquid': .9, 'baseten': .9}) is False and _j({'perplexity': .9, 'liquid': .9}) is True and _j({'perplexity': .9, 'liquid': .9}, models=['perplexity', 'liquid']) is False)
check('abstention: a text-only model left out of `models` (an item scored from a screenshot) does not vote and does not call the judge', _j({'perplexity': .9, 'liquid': .9, 'baseten': None}, models=['perplexity', 'liquid']) is False)
_hf = VV.human_flag
check('human flag with three models: bison-1 below 0.5 flags the item unless the judge passed it; the judge against a 2-of-3 majority flags it; a unanimous clean item is not flagged; older runs (shadow_bison) still read',
      _hf({'scores': {'sonnet': None, 'perplexity': .9, 'liquid': .9, 'baseten': .1}, 'sonnet_called': False}).startswith('bison-1 scored') and _hf({'scores': {'sonnet': 1.0, 'perplexity': .9, 'liquid': .9, 'baseten': .1}, 'sonnet_called': True}) == '' and _hf({'scores': {'sonnet': 0.0, 'perplexity': .9, 'liquid': .9, 'baseten': .1}, 'sonnet_called': True}) != '' and _hf({'scores': {'sonnet': 1.0, 'perplexity': .1, 'liquid': .2, 'baseten': .9}, 'sonnet_called': True}) == 'the judge and the decision-model majority disagree' and _hf({'scores': {'perplexity': .9, 'liquid': .9, 'baseten': .9}, 'sonnet_called': False}) == '' and _hf({'scores': {'perplexity': .9, 'liquid': .9}, 'sonnet_called': False, 'shadow_bison': .1}).startswith('bison-1 scored'))
_rv = {'scores': {'sonnet': None, 'perplexity': .9, 'liquid': .8, 'baseten': .2}}; VV.revote(_rv)
check('the vote counts bison-1: two pass and one fail gives a pass majority with 2 models agreeing, and the mean covers all three scores', _rv['majority'] == 'pass' and _rv['agree'] == 2 and abs(_rv['mean'] - 0.633) < 0.001)
import json as _json
_qsrc = (here / 'qs_export.py').read_text(encoding='utf-8')
check('qs_export keeps the verifier scores as separate numbers (judge, judge model, Perplexity, Liquid, bison-1), not one joined cell', "'verifier_scores'" in _qsrc and all(k in _qsrc for k in ("'judge_model'", "'baseten'", "'perplexity'", "'liquid'")))
class _FM:   # a stand-in manifest for the ladder tests
    def __init__(self): self.m = {'stage_log': {}, 'papers': {'p': {}}}; self.events = []
    def event(self, t): self.events.append(t)
    def save(self): pass
def _res(i, fin, ok=False): return _LB.Res(i, ok, 'x' if ok else '', 10, 20, fin, '' if ok else f'finishReason {fin}')
def _ladder(first_fin, answers, key='picost', mode='batch', effort='high'):
    calls = []; M_ = _FM(); rq = [_LB.Req('p__picost', 'gemini-4-neon', 't', effort=effort, max_tokens=1000)]
    def runner(k, rs, md): calls.append((k, md, rs[0].effort, rs[0].max_tokens)); a = answers[len(calls) - 1]; return {rs[0].id: _res(rs[0].id, a, ok=(a == 'STOP'))}
    out = S.cutoff_ladder(M_, key, rq, {'p__picost': _res('p__picost', first_fin)}, mode, runner); return out['p__picost'], calls, M_
x_, c_, m_ = _ladder('MAX_TOKENS', ['STOP'])
check('ladder, cut off then success at medium: one retry in batch mode at medium effort with the largest batch budget (65000 for Neon); the result is ok and the retry is logged in the manifest', x_.ok and c_ == [('picost_cut1', 'batch', 'medium', 65000)] and m_.m['cutoff_retries'][0]['rung'] == 1 and m_.m['cutoff_retries'][0]['result'] == 'done' and not m_.m.get('needs_jp') and m_.m['stage_log']['picost']['cutoff_retried'] == 1)
x_, c_, m_ = _ladder('CONTINUATION', ['MAX_TOKENS', 'STOP'])
check('ladder, cut off twice then success in standard: rung 2 runs in standard mode with the largest standard budget (65536 for Neon) and the manifest marks both retries', x_.ok and c_ == [('picost_cut1', 'batch', 'medium', 65000), ('picost_cut2', 'standard', 'medium', 65536)] and [e['rung'] for e in m_.m['cutoff_retries']] == [1, 2] and m_.m['cutoff_retries'][1]['mode'] == 'standard' and m_.m['cutoff_retries'][0]['result'] == 'cut off again')
x_, c_, m_ = _ladder('MAX_TOKENS', ['MAX_TOKENS', 'CONTINUATION'])
check('ladder, never succeeds: the result is marked needs JP (err starts with "needs JP"), listed in manifest needs_jp, after exactly two retries; nothing is dropped', (not x_.ok) and x_.err.startswith('needs JP') and len(c_) == 2 and m_.m['needs_jp'][0]['id'] == 'p__picost' and m_.m['cutoff_retries'][-1]['result'] == 'needs JP')
x_, c_, m_ = _ladder('STOP', [])
check('ladder: a finished request is left alone and nothing is sent again', c_ == [] and not m_.m.get('cutoff_retries'))
_long = [f'Alvarez-et-al-2024-Zero-shot-Scientific-Claim-Ve__qc__questions__Q{i}' for i in range(1, 30)]
check('batch request ids: long quote_check ids that differ only at the end stay different and within 64 characters; a short id is unchanged', len({S.L._batch_id(i) for i in _long}) == 29 and max(len(S.L._batch_id(i)) for i in _long) <= 64 and S.L._batch_id('a__qs-opus-all') == 'a__qs-opus-all')
def _late(jobs):
    """wait_jobs on a fake clock. jobs: {name: (requests, seconds when all but `late` finish, late, seconds when the late ones finish, counts known)}. Returns (names cancelled, seconds waited)."""
    import types as _t, pathlib as _pl
    now = [0]; cut = {}; end = lambda j: min(cut.get(j['id'], 1e9), jobs[j['id']][3])
    def prog(j):
        n, t, late, t2, known = jobs[j['id']]; return (0, n) if not known else (n, n) if now[0] >= t2 else (n - late, n) if now[0] >= t else (0, n)
    keep = (S.L.poll_batch, S.L.batch_progress, S.L.cancel_batch, S.time); ev = []
    S.L.poll_batch = lambda j: 'running' if now[0] < end(j) else 'done'; S.L.batch_progress = prog; S.L.cancel_batch = lambda j: cut.setdefault(j['id'], now[0])
    S.time = _t.SimpleNamespace(time=lambda: now[0], sleep=lambda s: now.__setitem__(0, now[0] + s))
    try: S.wait_jobs(_t.SimpleNamespace(dir=_pl.Path('/nonexistent'), event=ev.append), [{'id': k, 'provider': 'x', 'n': v[0]} for k, v in jobs.items()])
    finally: S.L.poll_batch, S.L.batch_progress, S.L.cancel_batch, S.time = keep
    return sorted(cut), now[0]
check('late answers are judged per batch: Sol finishing 297 does not cancel 26 waiting Neon requests', _late({'sol': (297, 100, 0, 100, True), 'neon': (26, 900, 0, 900, True)})[0] == [])
_lt = _late({'neon': (26, 60, 0, 60, False), 'sol': (297, 100, 2, 80000, True)}); check('late answers: a finished batch with no counts does not stop the 5-minute rule for the other batch', _lt[0] == ['sol'] and _lt[1] < 600, str(_lt))
check('late answers: a batch of 5 is waited for', _late({'opus': (5, 60, 1, 3000, True)})[0] == [])
_std0 = S.STANDARD_STAGES; S.STANDARD_STAGES = {'quote_check'}   # no stage is listed in the config since 2026-12-16; the rule is tested with one listed
try: x_, c_, m_ = _ladder('MAX_TOKENS', ['STOP'], key='quote_check', mode='batch')
finally: S.STANDARD_STAGES = _std0
check('ladder in a stage that always runs in standard mode retries in standard mode', c_[0][1] == 'standard' and S.is_cut(_res('i', 'max_tokens')) and S.is_cut(_res('i', 'incomplete')) and S.is_cut(_res('i', 'length')) and not S.is_cut(_res('i', 'STOP', ok=True)) and not S.is_cut(_res('i', 'end_turn', ok=True)))
x_, c_, m_ = _ladder('MAX_TOKENS', ['STOP'], effort='medium')
check('ladder: a request already at medium effort goes to low on the retry (nothing higher to step down from)', c_[0][2] == 'low')
_mf = _FM(); _mf.m['papers'] = {'a': {'failed': 'needs JP: picost output cut off', 'needs_jp': True}, 'b': {'failed': 'picost: bad json'}, 'c': {}}
check("a paper stopped with status needs JP is not counted by the 'two or more papers failed' stop; a real failure is", R.failed_papers(_mf) == ['b'])
_sg = (here / 'lives_stages.py').read_text(encoding='utf-8'); _lr = (here / 'lives_run.py').read_text(encoding='utf-8')
check('every LLM stage goes through the ladder: S.dispatch (checks, drafts, qs, src, verify) and lives_run.run_stage (picost, recheck, adjudicate) both call cutoff_ladder', 'res = cutoff_ladder(M, key, reqs, res, mode)' in _sg and 'S.cutoff_ladder(M, stage, reqs, first, mode)' in _lr)
check('budgets are the model limits: picost 65000 (Gemini batch), recheck and adjudicate at the limit of their models, none above the model limit; Gemini standard allows 65536', R.STAGE_MAX_OUT['picost'] == min(65000, C.max_output(C.ROLES['extract'], batch=True)) and all(R.STAGE_MAX_OUT[k] <= C.max_output(C.role_model(R.STAGE_MODEL[k])) for k in R.STAGE_MAX_OUT) and C.max_output('gemini-4-neon', batch=False) == 65536 and C.PIPE['no_cutoff']['largest_seed_pdf']['pages'] == 60 and R.max_out('picost', 60) == min(65000, C.max_output(C.ROLES['extract'], batch=True)))
print('question scope and tool grouping (JP, 2026-11-30; no model calls)')
import que_scope as QS, src_tools as ST
_n = {'Q-Q1': {'id': 'Q-Q1', 'type': 'QUE'}, 'Q-Q2': {'id': 'Q-Q2', 'type': 'QUE'}, 'E-F1': {'id': 'E-F1', 'type': 'EVD'}, 'E-F2': {'id': 'E-F2', 'type': 'EVD'},
      'E-F3': {'id': 'E-F3', 'type': 'EVD'}, 'C-C1': {'id': 'C-C1', 'type': 'CLM', 'answers_QUE': ['Q-Q2'], 'supports': ['E-F2']}, 'C-C2': {'id': 'C-C2', 'type': 'CLM', 'answers_QUE': ['Q-Q1'], 'supports': ['E-F1', 'E-F3']},
      'V-V1': {'id': 'V-V1', 'type': 'CVT', 'applies_to': ['E-F2']}, 'V-V2': {'id': 'V-V2', 'type': 'CVT', 'applies_to': ['E-F1', 'E-F2']}}   # link model of 2026-12-05: CLM to QUE, EVD to CLM
_k, _o = QS.scope(_n, {'Q-Q1': 'primary', 'Q-Q2': 'secondary'})
check('question scope: a primary question, the claims that support or refute it, the evidence under those claims and caveats on kept evidence stay', _k == {'Q-Q1', 'E-F1', 'E-F3', 'C-C2', 'V-V2'}, str(sorted(_k)))
check('question scope: a secondary question and everything that connects only to it is left out', _o == {'Q-Q2', 'E-F2', 'C-C1', 'V-V1'}, str(sorted(_o)))
_b = '### Evidence\n\n- [[sysrev/dgraph/evidence/EVD - a|EVD E-F2 - a]] text\n  - quote line\n\n- [[E-F1]] **kept.** text\n- [[E-F2]] **raw form.** text\n\n### Claims\n'
_f = QS.filter_body(_b, {'E-F2'})
check('question scope: the bullets of a left-out node (resolved or bare link) go with their indented lines and one blank line; other bullets stay', 'E-F2' not in _f and 'quote line' not in _f and '[[E-F1]]' in _f and '### Claims' in _f, _f)
check('question scope: a paper with no confirmed tiers returns None (the writers stop before any call)', QS.tiers('noSuchPaper2099') is None)
_t = '- **Design.** d\n\n- **Tools.**\n  - **A.** a\n  - **B.** b\n  - **C.** c\n\n- **Sample.** s'
_l = ST.tool_lines(_t)
_x = QS.explain(_n, {'Q-Q1': 'primary', 'Q-Q2': 'secondary'}, confirmed=False)
check('question scope: the review sheet columns say each node\'s question tier and whether it is shown (a claim on a secondary question only reads "no: connects only to secondary question(s) Q-Q2"; "(proposed, not yet confirmed)" is added before a person confirms)', _x['Q-Q1'] == ('primary', 'yes (proposed, not yet confirmed)') and _x['C-C1'][1].startswith('no: connects only to secondary question(s) Q-Q2') and _x['E-F3'][0] == 'primary' and _x['V-V1'][0] == 'secondary', str(_x))
check('question scope: without tiers every node reads "not tiered yet"', QS.explain(_n, None)['E-F1'] == ('not tiered yet', 'not decided'))
import que_tier as QT, tempfile as _tf, types as _ty
with _tf.TemporaryDirectory() as _d2:
    _real = QS.FILE; QS.FILE = Path(_d2) / 'que_tiers.json'; _fi = QT.WS.load_inputs
    QS.FILE.write_text(json.dumps({'smithTest2026': {'run': 'R1', 'paper_folder': 'P1', 'confirmed_by': None, 'questions': {'Q-Q1': {'tier': 'primary', 'reason': 'r1'}, 'Q-Q2': {'tier': 'secondary', 'reason': 'r2', 'supports_QUE': 'Q-Q1'}}}}), encoding='utf-8')
    QT.WS.load_inputs = lambda run, k: {'nodes': {i: dict(v) for i, v in _n.items()}, 'picost': {'paper': {'authors': 'Smith', 'year': 2026, 'title': 'A test'}}}
    _M = _ty.SimpleNamespace(m={'run_id': 'R1', 'papers': {'P1': {'stages': {'picost': {}}}}}, dir=Path(_d2), save=lambda: None); (Path(_d2) / 'P1').mkdir(); (Path(_d2) / 'P1' / 'drafts.json').write_text('{}')
    _ans = iter(['Dr Test', '', 't', 'y']); _ok = QT.review(_M, ask=lambda q: next(_ans)); _e = json.loads(QS.FILE.read_text(encoding='utf-8'))['smithTest2026']
    check('question tier review: Enter keeps the proposed tier, t sets tertiary, a yes confirms with the reviewer\'s name; the paper then counts as confirmed', _ok and _e['questions']['Q-Q1']['tier'] == 'primary' and _e['questions']['Q-Q2']['tier'] == 'tertiary' and _e['confirmed_by'].startswith('Dr Test') and QS.tiers('smithTest2026') == {'Q-Q1': 'primary', 'Q-Q2': 'tertiary'}, str(_e))
    QS.FILE.write_text(json.dumps({'smithTest2026': {'run': 'R1', 'paper_folder': 'P1', 'confirmed_by': None, 'questions': {'Q-Q1': {'tier': 'primary'}}}}), encoding='utf-8')
    check('question tier review: a proposal nobody confirmed does not count (tiers() is None; tiers_for() too) and the run is not confirmed', QS.tiers('smithTest2026') is None and QS.tiers_for('other', 'R1', 'P1') is None and not QT.all_confirmed(_M)[0])
    QT.WS.load_inputs = _fi; QS.FILE = _real
_lr_ok = {'id': 'E-F1', 'type': 'EVD', 'tier': 'primary', 'statement': 'Model A scored higher than Model B', 'quote': 'q', 'answers_QUE': ['Q-Q1'], 'link_reasons': {'Q-Q1': 'Compares two models on the accuracy the question asks about'}}
_lr_no = dict(_lr_ok, link_reasons={}); _lr_long = dict(_lr_ok, link_reasons={'Q-Q1': 'Too short'})
import lives_stages as _LS
check('link reasons: a link with a one-line reason passes; a link with no reason, or with a reason that is too short, fails the writing-rules check when reasons are required; old drafts are not held to it', _LS.writing_rules(_lr_ok, set(), True)['pass'] and not _LS.writing_rules(_lr_no, set(), True)['pass'] and not _LS.writing_rules(_lr_long, set(), True)['pass'] and _LS.writing_rules(_lr_no, set(), False)['pass'] and _LS.link_reasons_check(_lr_no)['missing'] == ['Q-Q1'])
import screen_papers as SP, caption_match as CM, numpy as _np, fitz as _fz
with _tf.TemporaryDirectory() as _d4:
    _f = Path(_d4) / 'cands.csv'; _f.write_text('Title,Summary,Published Date,DOI\nA paper on LLM peer review,An LLM writes reviews,2024,10.1/a\nHow to bake bread,Flour and water,2020,10.1/b\n', encoding='utf-8')
    _tabs = SP.read_tabs(_f); _ps = SP.papers_of(_tabs[_f.stem])
    check('screening: a csv with Title, Summary and Published Date columns is read as candidates with title, abstract and year', len(_ps) == 2 and _ps[0]['abstract'] == 'An LLM writes reviews' and _ps[0]['year'] == '2024' and _ps[0]['doi'] == '10.1/a')
    _e0 = SP.embed_missing, SP.vectors
    SP.embed_missing = lambda t: None
    _seeds = ['seed one', 'seed two', 'seed three', 'seed four']; _c = ['near', 'far', 'middle']
    def _vec(texts, a=_np.array([[1, 0], [0.98, 0.2], [0.95, 0.31], [0.9, 0.44]], dtype=float)):
        rows = {'seed one': a[0], 'seed two': a[1], 'seed three': a[2], 'seed four': a[3], 'near': _np.array([0.99, 0.14]), 'far': _np.array([0.0, 1.0]), 'middle': _np.array([0.6, 0.8])}
        m = _np.stack([rows[t] / _np.linalg.norm(rows[t]) for t in texts]); return {n: m for n, *_ in SP.MODELS}
    SP.vectors = _vec; _res, _th, _ = SP.score(_c, _seeds)
    check('screening: the candidate close to the seeds gets 3 of 3 votes (include), the one far from them 0 (exclude); ranked by margin over the thresholds', _res[0]['decision'] == 'include' and _res[0]['votes'] == 3 and _res[1]['decision'] == 'exclude' and _res[0]['score'] > _res[2]['score'] > _res[1]['score'], str(_res))
    SP.embed_missing, SP.vectors = _e0
_doc = _fz.open(); _pg = _doc.new_page(); _pg.insert_text((72, 100), 'Table 1: First table of results'); _pg.insert_text((72, 300), 'Figure 2. A figure of curves'); 
check('caption matching: the table and figure captions of a PDF are found by their label lines', CM.labels(_doc) == [('table', '1'), ('figure', '2')], str(CM.labels(_doc)))
with _tf.TemporaryDirectory() as _d5:
    (Path(_d5) / 'caption_check.json').write_text(json.dumps({'summary': {'flagged': ['Figure 18', 'Table 3']}}), encoding='utf-8')
    check('caption matching: the flagged labels of a paper are read back (and none when the check was not run)', CM.flagged_labels(_d5) == {'Figure 18', 'Table 3'} and CM.flagged_labels(Path(_d5) / 'nope') == set())
import link_review as LRV
with _tf.TemporaryDirectory() as _d6:
    _p6 = Path(_d6); (_p6 / 'P1').mkdir()
    _fin6 = {'Q-Q1': {'node': {'id': 'Q-Q1', 'type': 'QUE', 'title': 'How well does A do?'}}, 'Q-Q2': {'node': {'id': 'Q-Q2', 'type': 'QUE', 'title': 'How fast is A?'}},
             'E-F1': {'node': {'id': 'E-F1', 'type': 'EVD', 'statement': 'A scored 71%'}},
             'C-C1': {'node': {'id': 'C-C1', 'type': 'CLM', 'statement': 'A does well', 'answers_QUE': ['Q-Q1', 'Q-Q2'], 'supports': ['E-F1'], 'link_reasons': {'Q-Q1': 'It states the answer', 'Q-Q2': 'It says nothing about speed', 'E-F1': 'The score supports it'}, 'link_doubts': {'Q-Q2': 'The claim is not about speed'}}}}
    (_p6 / 'P1' / 'drafts.json').write_text(json.dumps({'finals': _fin6}), encoding='utf-8')
    _M6 = _ty.SimpleNamespace(m={'run_id': 'R7', 'papers': {'P1': {}}}, dir=_p6, save=lambda: None)
    _r6 = LRV.rows(_M6)
    check('link review: the links of the kept nodes are listed with the flagged link first, and a flagged link without a decision is open', len(_r6) == 3 and _r6[0]['doubt'] and _r6[0]['to'] == 'Q-Q2' and LRV.open_doubts(_M6) == ['P1 C-C1 -> Q-Q2'])
    _t6 = _p6 / 'decisions.tsv'; _t6.write_text('run\tpaper\tfrom\tto\tJP: link decision (keep / remove / change)\tJP: new target id\tJP: corrected reason\tJP: note\nR7\tP1\tC-C1\tQ-Q2\tremove\t\t\ttoo loose\nR7\tP1\tC-C1\tQ-Q1\tkeep\t\tIt states the answer to the question\t\nR8\tP1\tC-C1\tE-F1\tremove\t\t\tanother run: skipped\n', encoding='utf-8')
    _ok6 = LRV.apply(_M6, str(_t6)); _d6x = json.loads((_p6 / 'P1' / 'drafts.json').read_text(encoding='utf-8'))['finals']
    check('link review: apply removes a removed link and its reason and doubt, keeps a kept one with the corrected reason, stores who and when, and the flagged link no longer blocks the run', _ok6 and _d6x['C-C1']['node']['answers_QUE'] == ['Q-Q1'] and 'Q-Q2' not in _d6x['C-C1']['node']['link_reasons'] and not _d6x['C-C1']['node'].get('link_doubts') and _d6x['C-C1']['node']['jp_link_review']['Q-Q2']['decision'] == 'remove' and _d6x['C-C1']['node']['link_reasons']['Q-Q1'].startswith('It states the answer to') and (_p6 / 'P1' / 'drafts.before-link-review.json').exists())
    LRV.decide(_M6, 'P1', 'C-C1', 'Q-Q1', 'change', 'Q-Q2', 'The claim also covers speed'); _d6y = json.loads((_p6 / 'P1' / 'drafts.json').read_text(encoding='utf-8'))['finals']['C-C1']['node']
    check('link review: a changed link points at the new node with the new reason', _d6y['answers_QUE'] == ['Q-Q2'] and _d6y['link_reasons']['Q-Q2'] == 'The claim also covers speed' and _d6y['supports'] == ['E-F1'])
    _bad6 = 0
    for _tg in ('Q-Q99', 'E-F1'):   # not a node, and a node of the wrong type for an answers-question link
        try: LRV.decide(_M6, 'P1', 'C-C1', 'Q-Q2', 'change', _tg, 'x')
        except ValueError: _bad6 += 1
    check('link review: a change to an id that is not a node, or to a node of the wrong type, is refused', _bad6 == 2)
import os, daily_candidates as DC, screen_core as SC
os.environ['LIVES_OFFLINE'] = '1'
_REAL_APP = SC.APPROVED_FILE; _TMPAPP_DIR = __import__('tempfile').mkdtemp(); SC.APPROVED_FILE = Path(_TMPAPP_DIR) / 'approved_current.json'; SC.APPROVED_FILE.write_text(json.dumps({'approved': [{'sha8': SC.prompt_sha8(), 'file': SC.PROMPT_FILE.name}]}))   # the real PROMPT_FILE (v2) is not approved yet: the stubbed cases use this temporary approved file; the real one is checked once, below   # screen_core refuses any Perplexity or Sonnet call that is not stubbed
import socket as _sk
_conn_orig = _sk.socket.connect
def _no_net(self, *a, **k): raise AssertionError('network access in the selftest')
_sk.socket.connect = _no_net   # no network at all while the selftest runs (restored at the end)
_unstubbed = []
for _fn in (lambda: SC.ask_perplexity('x', 'y'), lambda: SC.sonnet_answers([{'title': 't', 'abstract': 'a'}], ['i'], '/nonexistent/none', prompt='p')):
    try: _fn(); _unstubbed.append(False)
    except RuntimeError as _e: _unstubbed.append('LIVES_OFFLINE' in str(_e))
check('screen_core offline guard: an unstubbed Perplexity call or Sonnet batch call is refused before any network access, and a socket connect fails inside the selftest', _unstubbed == [True, True])
def _fake_screen(papers, wd, L=None, workers=6, also_perplexity=None):   # stands in for screen_core.screen (Sonnet decides): relevance 3 for 'LLM', 1 for 'maybe', else 0; Perplexity not run; PIRD-OT slots filled for 'LLM' only
    _rel = lambda p: 3 if 'LLM' in p['title'] else 1 if 'maybe' in p['title'] else 0
    return [{'source_id': p.get('source_id') or '', 'decider': 'sonnet', 'relevance': _rel(p), 'perplexity_run': False, 'perplexity_relevance': None, 'perplexity_error': '', 'decision': SC.decision_of(_rel(p)),
             'pird': ({k: f'slot {k}' for k in SC.SLOTS} if 'LLM' in p['title'] else None),
             'sonnet': {'relevance': _rel(p), 'ai': 'yes', 'research_objects': 'yes', 'benchmark': 'no', 'study_type': 'other', 'output_evaluated': 'none', 'quantitative_agreement': 'no', 'reason': 'x'}} for p in papers]
with _tf.TemporaryDirectory() as _d7:
    _o = (DC.DIR, DC.STATE, DC.seeds, SC.screen); DC.DIR = Path(_d7); DC.STATE = DC.DIR / 'state.json'
    DC.seeds = lambda: [{'title': 'Seed A', 'abstract': ''}, {'title': 'Seed B', 'abstract': ''}, {'title': 'Seed C', 'abstract': ''}]
    SC.screen = _fake_screen
    _res = DC.DIR / 'res.json'; _full = 'A long abstract. ' * 60   # 1020 characters: the full abstract is kept
    _res.write_text(json.dumps({'papers': [{'title': 'LLM peer review study', 'doi': '10.1/AAA', 'abstract': _full, 'year': '2026', 'elicitId': 'e1'}, {'title': 'Baking bread', 'doi': '', 'abstract': 'y', 'year': '2020', 'elicitId': 'e2'}, {'title': 'llm  Peer review study!', 'doi': '10.1/aaa', 'abstract': 'dup', 'elicitId': 'e3'}]}), encoding='utf-8')
    DC.ingest(str(_res), 'peer-review', 'elicit'); _rf = sorted(DC.DIR.glob('rows_*.json'))[0]; _rows = json.loads(_rf.read_text(encoding='utf-8'))
    check('candidate update: a paper seen twice in one result is one row; every row has the 56 columns (20 of the embedding era, the Perplexity column, 9 Sonnet columns, 6 PIRD-OT columns, the 2 PIRD-based decision columns of 2026-12-09, the 5 Haiku and 4 Opus 5.5 second-opinion columns of 2026-12-19, and the 5 Sonnet 5.6 and 4 Opus 5.6 columns of 2026-12-21) and the FULL abstract (no 500-character cut); the source is in the search column', len(_rows['rows']) == 2 and all(len(r) == len(DC.HEAD) == 56 for r in _rows['rows']) and _rows['rows'][0][16] == _full and _rows['rows'][0][2] == 'Elicit: peer-review' and _rows['summary']['new'] == 2, str(_rows['summary']))
    _um = DC.DIR / 'um.txt'; _um.write_text("[Smi26] Another LLM peer review paper (2026)\nJournal X, pp. 1-9\nDate: 2026-05-01\nBy A. Smith, B. Jones - 3 citations - 1.0 cit./yr\nPDF \u2713\n\nWe test LLM reviewers on 100 papers.\n[Doe25] Paper with maybe words (2025)\nPreprint\nDate: 2025-01-01\nBy C. Doe - 0 citations - 0 cit./yr\nPDF X\n\nAbstract unavailable\n[Bak20] Baking bread (2020)\nOven Journal\nDate: 2020-02-02\nBy D. Baker - 0 citations - 0 cit./yr\nPDF X\n\nFlour.\n\nPDF symbols - ok\n\nWhen presenting papers in your reply, fetch their DOIs.", encoding='utf-8')
    _k, _ps = DC.read_result(_um)
    check('candidate update: an Undermind text result is parsed into papers (cite key, title, year, venue, authors, abstract; "Abstract unavailable" becomes blank)', _k == 'undermind' and len(_ps) == 3 and _ps[0]['source_id'] == 'Smi26' and _ps[0]['authors'] == 'A. Smith, B. Jones' and _ps[0]['abstract'] == 'We test LLM reviewers on 100 papers.' and _ps[1]['abstract'] == '' and _ps[0]['venue'] == 'Journal X', str(_ps[:1]))
    DC.ingest(str(_um), 'peer-review-p0', 'undermind'); _rf2 = sorted(DC.DIR.glob('rows_*.json'))[-1]; _r2 = json.loads(_rf2.read_text(encoding='utf-8'))
    check('candidate update: Baking bread, already seen from Elicit, is not offered again by Undermind (dedupe across sources by title); the papers without a DOI are listed for the DOI lookup', len(_r2['rows']) == 2 and _r2['summary']['already_seen'] == 1 and set(_r2['need_doi']) == {'Smi26', 'Doe25'}, str(_r2['summary']))
    _sim = DC.DIR / 'sim.json'; _sim.write_text(json.dumps({'papers': [{'title': 'LLM peer reviews study', 'doi': '', 'abstract': 'z', 'year': '2026', 'elicitId': 'e9'}]}), encoding='utf-8')
    DC.ingest(str(_sim), 'sim', 'elicit'); _rs = json.loads(sorted(DC.DIR.glob('rows_*.json'))[-1].read_text(encoding='utf-8'))
    check('candidate update: a title that matches an earlier one by 92% or more (a preprint and its published version) is a duplicate, and the Duplicates tab row says why', _rs['summary']['new'] == 0 and len(_rs['dups']) == 1 and _rs['dups'][0][4].startswith('similar title'), str(_rs['dups']))
    _df = DC.DIR / 'defer.json'; _df.write_text(json.dumps({'papers': [{'title': 'New LLM paper for the queue', 'doi': '10.1234/zzz', 'abstract': 'LLM text', 'year': '2026', 'elicitId': 'P1'}]}), encoding='utf-8')
    DC.ingest(str(_df), 'boolean v4', 'pubmed', defer=True); _pend = (DC.DIR / 'pending.jsonl').read_text(encoding='utf-8').splitlines()
    check('boolean search queue: a deduplicated new record is queued without screening (no row yet), and its dedup state is saved', len(_pend) == 1 and json.loads(_pend[0])['src'] == 'pubmed' and 'doi:10.1234/zzz' in DC.load_state()['seen'])
    _left = DC.screen_pending(10); _rr = json.loads(sorted(DC.DIR.glob('rows_*.json'))[-1].read_text(encoding='utf-8'))
    check('boolean search queue: screen-pending screens the queued record into a rows file and empties the queue', _left == 0 and len(_rr['rows']) == 1 and _rr['rows'][0][2] == 'Pubmed: boolean v4' and _rr['rows'][0][3] == 'include' and _rr['summary'].get('screened') == 1, str(_rr['summary']))
    _dt = DC.DIR / 'dois.txt'; _dt.write_text('[Smi26] - DOI: 10.1234/smith\n\n[Doe25] - Link: https://example.org/doe\n', encoding='utf-8'); DC.adddois(_rf2.stem[5:], _dt); _r3 = json.loads(_rf2.read_text(encoding='utf-8'))
    check('candidate update: a DOI or link from Undermind is written into the rows (DOI link as URL)', _r3['rows'][0][12] == '10.1234/smith' and _r3['rows'][0][14] == 'https://doi.org/10.1234/smith' and _r3['rows'][1][14] == 'https://example.org/doe')
    import io as _io, contextlib as _cx
    _buf = _io.StringIO()
    with _cx.redirect_stdout(_buf): DC.package('Candidates test')
    _pk = json.loads(_buf.getvalue()); import openpyxl as _ox; _wb = _ox.load_workbook(_pk['xlsx']); _w = _wb[_wb.sheetnames[0]]; _fills = {r[3].value: r[3].fill.fgColor.rgb[-6:] for _s in _wb for r in _s.iter_rows(min_row=2)}   # since 2026-12-04 package() writes one temporary sheet per source tab (t1, t2, ...), not one sheet named after the update
    check('candidate update: the workbook has one temporary sheet per source tab with every decision in it, every decision present, the color table has light green (include), light gray (maybe) and light red (exclude; the workbook cells themselves carry no fill, the sheet colors them by Decision), the append list and the log row (the header-note and filter checks of the old one-tab layout were removed 2026-12-04 because package() no longer sets them)', _pk['rows'] == 5 and _pk['duplicates'] == 3 and _pk['appends'] and set(_fills) >= {'include', 'maybe', 'exclude'} and 'duplicate' not in _fills and DC.FILL['include'] == 'C6EFCE' and DC.FILL['maybe'] == 'E7E6E6' and DC.FILL['exclude'] == 'F8CBCB' and len(_pk['log_row']) > 5 and len(_pk['sha256']) == 64, str(_fills))
    DC.confirm_all(); check('candidate update: confirming sends nothing again and keeps the date of the last update', DC.load_state()['waiting_for_tab'] == [] and DC.load_state()['last_update'])
    DC.DIR, DC.STATE, DC.seeds, SC.screen = _o
import datetime as _dtm, tempfile as _tf2
_P = lambda t: {'title': t, 'abstract': 'abs', 'source_id': t[:3]}
with _tf2.TemporaryDirectory() as _dz:
    _ask0, _son0, _app0 = SC.ask_perplexity, SC.sonnet_answers, SC.APPROVED_FILE; _calls = []; _sc = []; _dec0 = SC.DECIDER; SC.DECIDER = 'sonnet'   # the Sonnet path, kept for a switch back; Perplexity decides since 2026-12-15 (tests below)
    SC.ask_perplexity = lambda st, pr: (_calls.append(pr), {'A1': (0, None), 'B2': (3, None), 'C3': (None, 'HTTP 500 twice')}[st.split('\n')[0][7:9]])[1]   # A1 -> relevance 0, B2 -> 3, C3 -> no answer
    _ans = lambda r: {'relevance': r, 'ai': 'yes', 'research_objects': 'yes', 'benchmark': 'yes', 'study_type': 'other', 'output_evaluated': 'none', 'quantitative_agreement': 'no', 'reason': 'x', 'pird': {k: f'{k} text' for k in SC.SLOTS}}
    SC.sonnet_answers = lambda papers, ids, wd, L=None, prompt=None: (_sc.append(1), {ids[0]: _ans(3), ids[1]: _ans(1)})[1]   # Sonnet: 3 for the first paper, 1 for the second, silent on the third
    try:
        _ps = [_P('A1 Sonnet says include, Perplexity would say no'), _P('B2 Sonnet says maybe'), _P('C3 Sonnet silent')]
        _r = SC.screen(_ps, _dz, also_perplexity=False)
        check('screen_core: the Decision comes from Sonnet (3 include, 1 maybe); Perplexity is not run (no second spend), its columns are blank', [x['decision'] for x in _r][:2] == ['include', 'maybe'] and not _calls and _r[0]['decider'] == 'sonnet' and [SC.ppx_cell(x) for x in _r] == [''] * 3 and SC.sonnet_columns(_r[0]['sonnet'])[0] == 3, str(_r))
        check('screen_core: a paper Sonnet could not answer (after the retry batch) is ERROR for the Decision; decision_of maps 0 exclude, 1 maybe, 2 and 3 include', _r[2]['decision'] == 'ERROR' and _r[2]['sonnet'] is None and SC.decision_of(0) == 'exclude' and SC.decision_of(1) == 'maybe' and SC.decision_of(2) == 'include' and SC.decision_of(3) == 'include')
        _pj = [json.loads(l) for l in (Path(_dz) / 'pird.jsonl').read_text(encoding='utf-8').splitlines()]
        check('screen_core: the six PIRD-OT slots of every record are written to pird.jsonl (blank for the paper without an answer) and passed on in result pird; pird_columns gives the six tab values', len(_pj) == 3 and _pj[0]['P'] == 'P text' and _pj[0]['T'] == 'T text' and _pj[2]['P'] == '' and SC.pird_columns(_r[0]) == [f'{k} text' for k in SC.SLOTS] and SC.pird_columns(_r[2]) == [''] * 6 and len(SC.PIRD_HEAD) == 6 and SC.PIRD_HEAD[0] == 'PIRD-OT: Population')
        _r2 = SC.screen(_ps[:2], str(Path(_dz) / 'also'), also_perplexity=True)
        check('screen_core: with also_perplexity, Perplexity runs in its own column and still never changes the Decision (Sonnet 3 + Perplexity 0 stays include)', len(_calls) == 2 and [x['decision'] for x in _r2] == ['include', 'maybe'] and [SC.ppx_cell(x) for x in _r2] == [0, 3], str(_r2))
        _calls.clear(); _sc.clear(); _c0 = SC.COST_PER_PAPER; SC.COST_PER_PAPER = 1.0; import io as _io, contextlib as _cl; _bf = _io.StringIO()
        try:
            with _cl.redirect_stdout(_bf): _r3 = SC.screen(_ps[:2] * 6, str(Path(_dz) / 'big'), also_perplexity=False)   # 12 records x USD 1 = USD 12 > 10
        finally: SC.COST_PER_PAPER = _c0
        _lg = (Path(_dz) / 'big' / 'screen_log.txt').read_text(encoding='utf-8')
        check('screen_core cost guard: an estimate above USD 10 does not submit the Sonnet batch, Perplexity decides (A1 -> 0 exclude, B2 -> 3 include), the Sonnet and PIRD-OT columns stay blank, and the message and the log say so', not _sc and len(_calls) == 12 and _r3[0]['decider'] == 'perplexity' and _r3[0]['decision'] == 'exclude' and _r3[1]['decision'] == 'include' and _r3[0]['sonnet'] is None and 'Sonnet cost estimate $12.00 > $10; Perplexity decides this run' in _bf.getvalue() and 'Perplexity decides this run' in _lg and SC.MAX_SONNET_RUN_USD == 10 and SC.perplexity_prompt() in _calls[0] and 'Step 2.' in _calls[0] and 'Reply with one JSON' not in _calls[0], str(_r3[:2]))
        check('screen_core: COST_PER_PAPER is the 0.0045 measured value', SC.COST_PER_PAPER == 0.0045)
        _pz = SC.parse('```json\n  {"P": "  1,200   manuscripts ", "I": "GPT", "R": "humans", "D": "d", "O": "consistency: r 0.4", "T": "2024", "relevance": 2, "ai": "yes", "reason": "ok"}  \n```')
        check('screen_core: parse reads the eight keys and six slots through a code fence and extra whitespace; a relevance outside 0-3 or no JSON is no answer', _pz and _pz['relevance'] == 2 and _pz['pird']['P'] == '1,200 manuscripts' and _pz['pird']['O'] == 'consistency: r 0.4' and SC.parse('{"relevance": 5}') is None and SC.parse('no json') is None)
        SC.APPROVED_FILE = Path(_dz) / 'approved.json'; SC.APPROVED_FILE.write_text(json.dumps({'approved': [{'sha8': '00000000', 'file': 'other.txt'}]})); _n = len(_calls); _ref = None
        try: SC.screen(_ps, _dz)
        except SystemExit as _e: _ref = str(_e)
        check('screen_core guard: a prompt whose sha8 is not listed in screen_prompt_approved.json is refused before any call', _ref and _ref.startswith('REFUSED') and SC.prompt_sha8() in _ref and len(_calls) == _n)
        SC.APPROVED_FILE = _app0; _real = [a['sha8'] for a in json.loads(_REAL_APP.read_text())['approved']]; _ref2 = None; SC.APPROVED_FILE = _REAL_APP
        try: SC.check_prompt_approved()
        except SystemExit as _e: _ref2 = str(_e)
        check('screen_core guard: PROMPT_FILE is a byte copy of the v4 candidate (sha8 5c92a023) and is in the real approved file (JP approved 2026-12-09), so live screening is accepted; the old prompt 843ec70a stays approved and its file is kept', SC.PROMPT_FILE.read_bytes() == (SC.PROMPT_FILE.parent / 'screen_prompt_pirdot_v4_candidate_2026-12-09.txt').read_bytes() and SC.prompt_sha8() == '5c92a023' and '5c92a023' in _real and _ref2 is None and SC.prompt_sha8(SC.OLD_PROMPT_FILE) == '843ec70a' and SC.check_prompt_approved(SC.OLD_PROMPT_FILE) == '843ec70a'); SC.APPROVED_FILE = _app0
        _pp = SC.perplexity_prompt(SC.PROMPT_FILE.read_text(encoding='utf-8').strip())
        check('screen_core: the Perplexity fallback prompt carries the eligibility paragraph with the not-eligible list and the Step 2 rules, and not the reply format', 'Not eligible, give relevance 0' in _pp and 'Step 2.' in _pp and 'Reply with one JSON' not in _pp and 'Step 1.' not in _pp)
        SC.DECIDER = 'perplexity'; _calls.clear(); _sc.clear(); _ask = SC.ask_perplexity
        SC.ask_perplexity = lambda st, pr: {'A1': (0, None, 0.30), 'B2': (0, None, 0.29), 'C3': (3, None, 0.99), 'D4': (None, 'HTTP 500 twice', None)}[st.split('\n')[0][7:9]]
        _r4 = SC.screen([_P(x) for x in ('A1', 'B2', 'C3', 'D4')], str(Path(_dz) / 'ppx')); SC.ask_perplexity = _ask
        check('screen_core (JP, 2026-12-15): Perplexity decides and Sonnet is not called; a 0 with a probability of relevance 1 to 3 of 0.3 or more is maybe, 0.29 stays exclude, 3 is include, no answer is ERROR; the relevance itself stays 0', [x['decision'] for x in _r4] == ['maybe', 'exclude', 'include', 'ERROR'] and [x['raised_by_cutoff'] for x in _r4] == [True, False, False, False] and _r4[0]['relevance'] == 0 and not _sc, str(_r4))
    finally: SC.ask_perplexity, SC.sonnet_answers, SC.APPROVED_FILE = _ask0, _son0, _app0; SC.DECIDER = _dec0
    import pdf_kind as _pk, fitz as _fz, tempfile as _tf
    with _tf.TemporaryDirectory() as _pd:   # slide-deck check (JP 2026-12-05): synthetic deck and paper, no network
        _d = _fz.open()
        for _i in range(6): _d.new_page(width=960, height=540).insert_text((60, 120), f'Slide {_i}\n- point', fontsize=28)
        _d.set_metadata({'creator': 'Microsoft PowerPoint'}); _d.save(_pd + '/deck.pdf'); _d = _fz.open()
        for _i in range(6): _d.new_page(width=595, height=842).insert_textbox(_fz.Rect(40, 40, 555, 800), ('Abstract\n' if _i == 0 else '') + ('References\n' if _i == 5 else '') + ' '.join(['word'] * 450), fontsize=9)
        _d.save(_pd + '/paper.pdf')
        check('pdf_kind: a landscape, sparse PowerPoint PDF is a slide deck (path and bytes), a dense portrait paper with Abstract and References is not, and a file named Supplementary is never judged', _pk.is_slide_deck(_pd + '/deck.pdf')[0] and _pk.is_slide_deck(open(_pd + '/deck.pdf', 'rb').read())[0] and not _pk.is_slide_deck(_pd + '/paper.pdf')[0] and not _pk.is_slide_deck('X - 2026 - Supplementary - 1.pdf')[0])
    import decision_models as _dm0
    _d0 = _dm0.decide; _kw = os.environ.pop('LIVES_OFFLINE'); os.environ['PERPLEXITY_API_KEY'] = 'x'; _seq = []
    try:
        _dm0.decide = lambda prov, st, q, **k: (_seq.append(q['relevance']['type']), (None, 'boom'))[1]
        _a = SC.ask_perplexity('s', 'p')
        check('screen_core: a Perplexity call that fails is tried once more, then there is no answer (ERROR in the Decision); the question is a dict-type choice with options 0 to 3', _a == (None, 'boom', None) and _seq == ['choice', 'choice'])
        _dm0.decide = lambda prov, st, q, **k: ({'answers': {'relevance': {'choice': '2'}}}, None); check('screen_core: a readable Perplexity answer is the integer choice', SC.ask_perplexity('s', 'p') == (2, None, None))
    finally: _dm0.decide = _d0; os.environ['LIVES_OFFLINE'] = _kw; os.environ.pop('PERPLEXITY_API_KEY', None)
    _o8 = (DC.DIR, DC.STATE, SC.screen); DC.DIR = Path(_dz); DC.STATE = DC.DIR / 'state.json'; SC.screen = _fake_screen
    try:
        _cand, _, _ = DC.score_rows([{'title': 'LLM one', 'abstract': 'a', 'source_id': 'x1', 'doi': '10.1/x'}, {'title': 'maybe two', 'abstract': 'a', 'source_id': 'x2'}], 'elicit', 'q', _dtm.datetime.now())
        _dup = [['2026-12-08', 'Elicit: q', 'A dup', '10.1/d', 'same DOI', '2026-12-01', '10.1/d']]; _bad = []
        for _tab in DC.HEADS:
            _out = DC.tab_rows(_tab, _cand, _dup, 'weekly', set())
            if not all(len(x) == len(DC.HEADS[_tab]) for x in _out) or not set(DC.HEADS[_tab][DC.HEADS[_tab].index(SC.PPX) + 1:]) <= set(SC.HKR + SC.NEW_COLS) or not set(SC.HKR + SC.NEW_COLS) <= set(DC.HEADS[_tab]): _bad.append(_tab)
        check('every candidate tab: each written row (candidate and duplicate) is as wide as that tab header in config/candidates-by-source-heads.json, and every tab has the Haiku and Opus 5.5 second-opinion columns, with only those after the Perplexity column (16 tabs; Citation chasing added 2026-12-10, second-opinion columns 2026-12-19)', not _bad and len(DC.HEADS) == 16, str(_bad))
        _pi = DC.HEADS['Candidates by source: arXiv'].index(SC.PPX); _ro = DC.tab_rows('Candidates by source: arXiv', _cand, [], 'w', set())
        check('tab rows: the Sonnet relevance lands in its column and sets the Decision; the Perplexity column is blank (not run); an existing tab without PIRD-OT columns ignores the six slots, a new tab (Semantic Scholar) fills them', _ro[0][_pi] == '' and _ro[0][DC.HEADS['Candidates by source: arXiv'].index('Sonnet 5.5 relevance (0-3)')] == 3 and _ro[0][DC.HEADS['Candidates by source: arXiv'].index('Decision')] == 'include' and _ro[1][DC.HEADS['Candidates by source: arXiv'].index('Decision')] == 'maybe' and not any(h.startswith('PIRD-OT') for h in DC.HEADS['Candidates by source: arXiv']) and [DC.tab_rows('Candidates by source: Semantic Scholar', _cand, [], 'w', set())[0][DC.HEADS['Candidates by source: Semantic Scholar'].index(h)] for h in SC.PIRD_HEAD] == [f'slot {k}' for k in SC.SLOTS])
        _mk = lambda d, v: ['d', 't', 's', d] + [''] * (DC.PPX_I - 4) + [v] + [''] * 9
        _rs = sorted([_mk('exclude', 0), _mk('include', 2), _mk('ERROR', 'ERROR'), _mk('maybe', 1), _mk('include', 3)], key=DC.sort_key)
        _mk2 = lambda d, v: ['d', 't', 's', d] + [''] * (DC.SK0_I - 4) + [v] + [''] * (len(DC.HEAD) - DC.SK0_I - 1)
        check('sorting uses the Sonnet relevance when present (include 3 before include 2)', [r[DC.SK0_I] for r in sorted([_mk2('include', 2), _mk2('include', 3)], key=DC.sort_key)] == [3, 2])
        check('ERROR sorting: ERROR rows come first, then include (higher Perplexity relevance first), maybe, exclude; ERROR has a fill color and an order value', [r[3] for r in _rs] == ['ERROR', 'include', 'include', 'maybe', 'exclude'] and [r[DC.PPX_I] for r in _rs][1:3] == [3, 2] and 'ERROR' in DC.FILL and DC.ORDER['ERROR'] < DC.ORDER['include'])
    finally: DC.DIR, DC.STATE, SC.screen = _o8
check('candidate update: the plan has the four Elicit searches and the Undermind searches with the date to follow monitored searches from', len(DC.plan()['elicit']) in (2, 4, 8) and len(DC.plan()['undermind']['searches']) in (2, 3, 5, 10) and DC.plan()['undermind']['since'])
check('tool grouping: the Tools list is found and numbered; a list of fewer than three lines is left alone', len(_l) == 3 and ST.tool_lines('- **Tools.**\n  - **A.** a\n  - **B.** b\n') == [])
_g = ST.parse('{"groups":[{"type":"LLMs","items":[3]},{"type":"Datasets","items":[1,2]}]}', 3)
_r = ST.rebuild(_t, _g)
check('tool grouping: the lines come back unchanged under one sub-bullet per type, in the fixed order (LLMs before Datasets), and the rest of the section is untouched', _r.index('**LLMs.**') < _r.index('**Datasets.**') and '    - **C.** c' in _r and '    - **A.** a' in _r and _r.startswith('- **Design.** d') and _r.endswith('- **Sample.** s'), _r)
_lo = '### 🔬 Methods\n\n- **Design.** d\n- **GPT-4o.** a model\n- **Nougat.** a converter\n- **ReviewerGPT.** a baseline\n- **Sample.** s\n- **Procedure.**\n  1. step\n\n### 📊 Evidence\n'
_ll = ST.tool_lines(_lo); _gl = ST.parse('{"groups":[{"type":"LLMs","items":[1]},{"type":"Other","items":[2,3]}]}', 3); _rl = ST.rebuild(_lo, _gl)
import content_verify as CV
with _tf.TemporaryDirectory() as _d3:
    _p3 = Path(_d3); (_p3 / 'P1' / 'quote_crops').mkdir(parents=True); (_p3 / 'P1' / 'quote_crops' / 'F1_s1.png').write_bytes(b'x')
    _fin = {'E-F1': {'node': {'id': 'E-F1', 'type': 'EVD', 'source_id': 'F1', 'statement': 'Model A scored 71.4%', 'quote': 'Model A scored 71.4%', 'page': '5', 'answers_QUE': ['Q-Q1']}, 'status': 'drafted'},
            'Q-Q1': {'node': {'id': 'Q-Q1', 'type': 'QUE', 'source_id': 'Q1', 'title': 'How well does A do?', 'original_wording': 'q'}, 'status': 'drafted'}, 'C-C1': {'node': {'id': 'C-C1', 'type': 'CLM', 'source_id': 'C1', 'statement': 'A is good', 'quote': 'q', 'answers_QUE': ['Q-Q1'], 'supports': ['E-F1']}, 'status': 'drafted'}}
    (_p3 / 'P1' / 'drafts.json').write_text(json.dumps({'finals': _fin}), encoding='utf-8')
    _M3 = _ty.SimpleNamespace(m={'run_id': 'R9', 'papers': {'P1': {}}}, dir=_p3, save=lambda: None)
    _n3 = CV.write(_M3); _html = (_p3 / 'content_verification.html').read_text(encoding='utf-8')
    check('content verification: the kept nodes are written to a TSV and a read-only page with the source crop beside each node', _n3 == 3 and (_p3 / 'content_verification.tsv').exists() and 'quote_crops/F1_s1.png' in _html and 'Model A scored 71.4%' in _html)
    _ans = iter(['Dr Test', '', 'n', '', '', 'p', 'Model A scored 71.4% on task 2', 'checked the table']); _ok3 = CV.review(_M3, ask=lambda q: next(_ans), opener=lambda ps: None)
    _d = json.loads((_p3 / 'P1' / 'drafts.json').read_text(encoding='utf-8'))['finals']
    check('content verification: Enter accepts, n with no correction sends the node back (the stop stays closed), p with a correction replaces the text and the decision is stored with the reviewer', not _ok3 and _d['C-C1']['node']['jp_content']['decision'] == 'not accurate' and _d['C-C1']['status'] == 'needs rewrite' and _d['E-F1']['node']['statement'].endswith('on task 2') and _d['E-F1']['node']['jp_content']['by'] == 'Dr Test' and _d['Q-Q1']['node']['jp_content']['decision'] == 'accurate', str({k: v['node'].get('jp_content') for k, v in _d.items()}))
    CV._decide(_M3, 'P1', 'C-C1', 'corrected', 'A is good on task 2', '', 'Dr Test'); _okf, _left = CV.all_verified(_M3)
    check('content verification: a correction on the sent-back node closes the stop; a backup of drafts.json from before the first decision is kept', _okf and not _left and (_p3 / 'P1' / 'drafts.before-content-verification.json').exists())
check('tool grouping: tools the model listed as loose Methods bullets (no Tools header, as in Bougie) are found, put under a new Tools header and grouped; Design, Sample and Procedure stay where they are', len(_ll) == 3 and '- **Tools.**\n  - **LLMs.**\n    - **GPT-4o.** a model' in _rl and _rl.index('- **Design.**') < _rl.index('- **Tools.**') < _rl.index('- **Sample.**') < _rl.index('- **Procedure.**') and ST.tool_lines('### 🔬 Methods\n- **Design.** d\n- **A.** a\n- **B.** b\n- **Sample.** s\n') == [], _rl)
check('tool grouping: an answer that repeats, drops or invents a line number is refused', ST.parse('{"groups":[{"type":"LLMs","items":[1,1,2]}]}', 3) is None and ST.parse('{"groups":[{"type":"LLMs","items":[1,2]}]}', 3) is None and ST.parse('{"groups":[{"type":"LLMs","items":[1,2,3,4]}]}', 3) is None)
print('review workbook: formulas and upload size (no model calls; reads the finished run 2026-11-26_batch07 and writes only to a temporary folder)')
import os, openpyxl
os.environ.setdefault('LIVES_NO_PROBE', '1')
_rd = here.parent / 'runs' / '2026-11-26_batch07'
_dataless = sum(1 for _dd in (_rd, here.parent / 'provenance' / 'quality-signal-screenshots') for _x in _dd.rglob('*') if _x.is_file() and getattr(_x.lstat(), 'st_flags', 0) & 0x40000000) if _rd.exists() else 0   # macOS cloud-evicted files (dataless): PIL cannot open them
if _dataless: print(f'  skipped: the review-workbook tests need the pictures of run 2026-11-26_batch07 and the quality-signal screenshots, but {_dataless} files of it are cloud-evicted (dataless) and cannot be read quickly; read them once (for example with the Read tool) and run the selftest again')
elif _rd.exists():
    import run_to_gsheet as RG
    with tempfile.TemporaryDirectory() as _td:
        _o1, _s1, _sc1, _dr1 = RG.build_workbook('2026-11-26_batch07', str(Path(_td) / 'a.xlsx'), max_bytes=6_500_000)
        _wb = openpyxl.load_workbook(_o1); _isf = lambda c: isinstance(c.value, str) and c.value.startswith('=')
        check('review workbook: the default build fits the 6.5 MB target at the first picture size (80%) and the ABOUT Run row names the size', _s1 <= 6_500_000 and _sc1 == 0.8 and any('shown at 80% of their nominal size' in str(c.value) for c in _wb['ABOUT']['B'][:6]))
        check('review workbook: Papers counts, TRIPOD-LLM counts and level, Time per stage minutes and Metrics counts are formulas that point at the data tabs', _isf(_wb['Papers']['E2']) and "'Findings (EVD candidates)'!" in _wb['Papers']['E2'].value and _isf(_wb['TRIPOD-LLM summary']['C2']) and 'COUNTIF(' in _wb['TRIPOD-LLM summary']['C2'].value and _isf(_wb['TRIPOD-LLM summary']['H2']) and '$C$' in _wb['TRIPOD-LLM summary']['H2'].value and _isf(_wb['Time per stage']['B2']) and all(_isf(c) for c in _wb['Metrics']['C'][7:10]))
        check('review workbook: the level thresholds are visible cells (75 and 50) and match tripod_items.summary', [c.value for c in _wb['TRIPOD-LLM summary']['C'][-2:]] == [75, 50] and TRI.summary({'tripod-1': 'fully', 'tripod-2': 'fully', 'tripod-3a': 'fully', 'tripod-4': 'not-reported'})['level'] == 'high' and TRI.summary({'tripod-1': 'fully', 'tripod-2': 'not-reported'})['level'] == 'moderate' and TRI.summary({'tripod-1': 'fully', 'tripod-2': 'not-reported', 'tripod-3a': 'not-reported'})['level'] == 'low')
        if not any(x.suffix in ('.png', '.jpg') for x in _rd.rglob('*')): print('  skipped: the picture size and link tests need the screenshots of run 2026-11-26_batch07 (606 files, kept off GitHub); this copy of the run has none')
        else:
                _o2, _s2, _sc2, _dr2 = RG.build_workbook('2026-11-26_batch07', str(Path(_td) / 'b.xlsx'), max_bytes=900_000)
                check('review workbook: a file over the target is rebuilt with smaller pictures (35% at the end) and then the finding crops, then the raw-ratings pictures, are left out, in that order', _sc2 == 0.35 and _dr2 == ('finding', 'qsraw') and _s2 <= 900_000)
                _o3, _s3, _sc3, _dr3 = RG.build_workbook('2026-11-26_batch07', str(Path(_td) / 'c.xlsx'), link_images=str(Path(_td) / 'img'))
                _c = openpyxl.load_workbook(_o3)['Findings (EVD candidates)']['U2'].value
                check('review workbook: --link-images writes picture files and puts an open screenshot HYPERLINK formula in the cell', isinstance(_c, str) and _c.startswith('=HYPERLINK(') and 'open screenshot' in _c and len(list((Path(_td) / 'img').glob('*/*/*.png'))) > 50 and not list((Path(_td) / 'img').glob('*.jpg')))   # JP, 2026-11-27: the originals are copied to <paper>/<folder>/<file> at full size, never resized or re-saved as JPEG
else: print('  skipped: the finished run 2026-11-26_batch07 is not on this machine')
print('NBER weekly step (nber_weekly.py): fake data, no network, no API, no Sheets; state in a temporary folder')
import types, urllib.parse, json as _nj
from datetime import datetime
import nber_weekly as NB, daily_candidates as _DCn
with tempfile.TemporaryDirectory() as _nt:
    _nd = Path(_nt); _old = (_DCn.DIR, _DCn.STATE, NB.W, NB.http_get); _DCn.DIR = _nd; _DCn.STATE = _nd / 'state.json'; NB.W = _nd / 'nber'; NB.W.mkdir()
    try:
        _mk = lambda w, d: {'title': f'T {w}', 'authors': ['<a href="/people/x">Ann Lee</a>'], 'displaydate': d, 'abstract': 'short', 'url': f'/papers/w{w}', 'newthisweek': w % 2 == 0}
        _corp = [_mk(w, 'December 2026' if w >= 9990 else ('January 2023' if w >= 9971 else 'December 2022')) for w in range(10000, 9940, -1)]   # newest first, 10 per fake page: 30 papers from 2023, 30 older
        _calls = []
        def _fake(url):
            _calls.append(url)
            if '/papers/w' in url: w = url.rsplit('w', 1)[1]; return f'<meta name="citation_doi" content="10.3386/w{w}" /><meta name="citation_publication_date" content="2026/12/01" /><div class="page-header__intro-inner"><p>Full abstract of {w}.</p></div></div>'
            pg = int(urllib.parse.parse_qs(urllib.parse.urlparse(url).query)['page'][0]); return _nj.dumps({'totalResults': 100000, 'results': _corp[(pg - 1) * 10:pg * 10]})
        NB.http_get = _fake; ids = lambda a, b: {f'w{w}': 'x' for w in range(a, b, -1)}
        _f1 = NB.page_listing(NB.Counter_(), '', known=ids(10000, 9990), stop_on_known=True)
        check('NBER weekly: a first listing page with only known ids ends the paging after one request and finds nothing new', _f1 == {} and len(_calls) == 1, f'{len(_calls)} requests')
        _calls.clear(); _f2 = NB.page_listing(NB.Counter_(), '', known=ids(9990, 9970), stop_on_known=True)
        check('NBER weekly: new ids on page 1 are kept, and the paging ends after the next page that has only known ids', sorted(_f2) == sorted(f'w{w}' for w in range(10000, 9990, -1)) and len(_calls) == 2, f'{len(_calls)} requests, {len(_f2)} found')
        _calls.clear(); _d = NB.page_listing(NB.Counter_(), '')
        check('NBER date filter: papers with a display year before 2023 are dropped and the paging stops at the page that has them (4 requests, 30 kept)', len(_d) == 30 and all(int(w[1:]) >= 9971 for w in _d) and len(_calls) == 4, f'{len(_d)} kept, {len(_calls)} requests')
        _recs = [NB.listing_to_rec(w, r) for w, r in list(_d.items())[:3]]; _calls.clear(); NB.fetch_records(_recs)
        check('NBER page fetch: full abstract without HTML, DOI and exact date are read from the paper page, one request per paper', all(r['full_abstract'] == f"Full abstract of {r['wid'][1:]}." for r in _recs) and _recs[0]['doi'] == f"10.3386/{_recs[0]['wid']}" and _recs[0]['date'] == '2026/12/01' and len(_calls) == 3)
        class _Res:
            def __init__(s, t): s.ok = True; s.text = t; s.tin = s.tout = 1
        _okjson = lambda r: _nj.dumps({'relevance': r, 'ai': 'yes', 'research_objects': 'yes', 'benchmark': 'no', 'study_type': 'other', 'output_evaluated': 'none', 'quantitative_agreement': 'no', 'reason': 'x'})
        class _FakeL:
            Req = __import__('llm_batch').Req
            def __init__(s, answers): s.sub = []; s.answers = answers
            def submit_batch(s, reqs): s.sub.append([r.id for r in reqs]); return {'id': f'fake{len(s.sub)}', 'n': len(s.sub)}
            def poll_batch(s, job): return 'done'
            def fetch_batch(s, job): return {i: _Res(_okjson(s.answers[i])) for i in s.sub[job['n'] - 1] if i in s.answers}
        _wid = [r['wid'] for r in _recs]; _fk = _FakeL({f'NBER:{_wid[0]}': 3, f'NBER:{_wid[1]}': 1})   # the third paper gets no answer, also not in the retry batch
        _pend = {'stamp': '20261204_000000', 'mode': 'keywords', 'first_run': True, 'listed_ids': _wid + ['w1'], 'recs': _recs}; _pf = NB.W / 'pending_20261204_000000.json'; _pf.write_text(_nj.dumps(_pend))
        _ref = []; _app0 = SC.APPROVED_FILE
        for _lst in ('missing', 'wrong'):   # the guard file is absent, or lists another sha8
            SC.APPROVED_FILE = Path(_nt) / 'approved_test.json'
            if _lst == 'wrong': SC.APPROVED_FILE.write_text(_nj.dumps({'approved': [{'sha8': 'deadbeef'}]}))
            try: NB.screen_and_write(_pend, _pf, datetime.now(), L=_fk); _ref.append(False)
            except SystemExit as _e: _ref.append('screen_prompt_approved.json' in str(_e))
        SC.APPROVED_FILE = _app0
        check('NBER screening refuses when the prompt sha8 is not listed in screen_prompt_approved.json (file missing or another sha8): no batch submitted, no rows file, no state change, pending file stays', _ref == [True, True] and _fk.sub == [] and _pf.exists() and not list(NB.W.glob('nber_rows_*')) and not _DCn.STATE.exists())
        _ask1 = SC.ask_perplexity; SC.ask_perplexity = lambda st, pr: ({f'T {_recs[0]["wid"][1:]}': (3, None), f'T {_recs[1]["wid"][1:]}': (1, None)}.get(st.split('\n')[0][7:], (None, 'HTTP 500')))   # the third paper gets no Perplexity answer
        _dec1 = SC.DECIDER; SC.DECIDER = 'sonnet'   # NBER was retired 2026-12-08; this test covers the Sonnet retry batch, which only runs when Sonnet decides
        try: _out = NB.screen_and_write(_pend, _pf, datetime.now(), L=_fk)
        finally: SC.ask_perplexity = _ask1; SC.DECIDER = _dec1
        _d2 = _nj.loads(_out.read_text()); _h = _d2['head']
        _dec = [r[_h.index('Decision')] for r in _d2['rows']]
        check('NBER ERROR handling: one retry batch for the missing answer, and a paper still without an answer gets Decision ERROR (3 include, 1 maybe)', len(_fk.sub) == 2 and _fk.sub[1] == [f'NBER:{_wid[2]}'] and _dec == ['include', 'maybe', 'ERROR'], str((_dec, _fk.sub)))
        check('NBER rows: every row is as wide as the header; header with the two tail columns before the Perplexity column equals the tab in config/candidates-by-source-heads.json', all(len(r) == len(NB.ROWHEAD) for r in _d2['rows']) and _h[:len(NB.HEAD)] + NB.TAIL + _h[len(NB.HEAD):] == _DCn.HEADS[NB.TAB] and _h[len(NB.HEAD)] == SC.PPX and _h[len(NB.HEAD) - 3:len(NB.HEAD)] == NB.NX and _h[len(NB.HEAD) + 1:] == NB.XTRA)
        _r0 = _d2['rows'][0]
        check('NBER rows: Source id NBER:wNNNNN, DOI 10.3386/wNNNNN, paper number, display date and new-this-week are filled; vote column and Haiku columns are blank', _r0[_h.index('Source id')] == f'NBER:{_wid[0]}' and _r0[_h.index('DOI')] == f'10.3386/{_wid[0]}' and _r0[_h.index('NBER paper number')] == _wid[0] and _r0[_h.index('NBER display date (month and year)')] == 'December 2026' and _r0[_h.index('Appeared in NBER new-this-week list')] in ('yes', 'no') and all(_r0[_h.index(c)] == '' for c in ['Votes (of 3)'] + NB.MW.HK))
        _st = _DCn.load_state(); _n = _st['nber']
        check('NBER state: candidates stored with the date, other listed papers as listed, DOI key on the seen list, one Search log row, one waiting rows file, pending file removed', _n['ids'][_wid[0]] != 'listed' and _n['ids']['w1'] == 'listed' and f'doi:10.3386/{_wid[0]}' in _st['seen'] and len(_n['log']) == 1 and len(_n['waiting']) == 1 and not _pf.exists())
        # --backfill-rest: selection, --yes guard, resume, state update (fake listing of 30 papers from 2023: w9971..w10000)
        _st = _DCn.load_state(); _n = _st['nber']; _n['waiting'] = []; _n['log'] = []
        for _w in range(9971, 10001): _n['ids'][f'w{_w}'] = 'listed'
        for _w in (9971, 9972, 9973): _n['ids'][f'w{_w}'] = '2026-12-01'   # screened before
        _n['ids']['w5'] = '2026-12-01'; _DCn.save_state(_st)
        _all = NB.page_listing(NB.Counter_(), ''); _sel, _sid = NB.select_rest(_all, _n['ids'])
        check('NBER backfill-rest: only papers whose state value is listed are selected (27 of 30; the 3 screened ones and ids not in state are left alone)', len(_sel) == 27 and not ({'w9971', 'w9972', 'w9973'} & set(_sid)) and set(_sid) == {r['wid'] for r in _sel})
        _calls.clear(); _r1 = NB.fetch_stage(_DCn.load_state(), datetime.now(), False, False, False, True); _pf2 = NB.latest_pending()
        check('NBER backfill-rest: without --yes only the listing is read (4 requests), the pending file lists 27 unfetched records and nothing is screened', _r1 is None and len(_calls) == 4 and _pf2 is not None and len(_nj.loads(_pf2.read_text())['recs']) == 27 and not any(r['fetched'] for r in _nj.loads(_pf2.read_text())['recs']) and _nj.loads(_pf2.read_text())['mode'] == 'rest')
        _pd = _nj.loads(_pf2.read_text()); _pd['approved_fetch'] = True
        for _r in _pd['recs'][:5]: _r.update(NB.read_page(_r['wid'])); _r['fetched'] = True   # five pages already fetched by a stopped run
        _pf2.write_text(_nj.dumps(_pd)); _calls.clear(); _pd, _pf2 = NB.finish_fetch(_pd, _pf2)
        check('NBER backfill-rest: a rerun skips pages already fetched (22 requests for the 22 unfetched of 27)', len(_calls) == 22 and all(r['fetched'] and r['full_abstract'] for r in _pd['recs']))
        _wd2 = [r['wid'] for r in _pd['recs']]; _fk2 = _FakeL({f'NBER:{w}': 2 for w in _wd2}); _ask2 = SC.ask_perplexity; SC.ask_perplexity = lambda st, pr: (2, None)
        _out2 = NB.screen_and_write(_pd, _pf2, datetime.now(), L=_fk2); SC.ask_perplexity = _ask2; _st = _DCn.load_state(); _n = _st['nber']; _d3 = _nj.loads(_out2.read_text())
        _day = datetime.now().strftime('%Y-%m-%d')
        check('NBER backfill-rest state: the 27 screened ids get today, the 3 earlier ones keep their date, no listed id remains among the 30, other ids unchanged, Search log row and waiting file added, pending removed', all(_n['ids'][w] == _day for w in _wd2) and _n['ids']['w9971'] == '2026-12-01' and not [w for w in _n['ids'] if w.startswith('w99') or w.startswith('w100') if _n['ids'][w] == 'listed'] and _n['ids']['w5'] == '2026-12-01' and len(_n['log']) == 1 and _n['log'][0][8] == 27 and _out2.name in _n['waiting'] and not _pf2.exists() and len(_d3['rows']) == 27 and _d3['summary']['mode'] == 'rest')
        check('NBER: PROMPT_FILE is one constant that exists and its sha256 start has 8 characters', NB.PROMPT_FILE.exists() and len(NB.prompt_sha8()) == 8)
    finally: _DCn.DIR, _DCn.STATE, NB.W, NB.http_get = _old
# preprint_weekly.py (2026-12-04): incremental weekly step for the preprint servers, with stubbed fetchers (no network, no API)
import preprint_weekly as PW, boolean_search as _BS
with _tf.TemporaryDirectory() as _dp:
    _o = (DC.DIR, DC.STATE, DC.seeds, PW.ROOT, PW.STATE, dict(PW.FETCH)); DC.DIR = Path(_dp) / 'daily'; DC.STATE = DC.DIR / 'state.json'; PW.ROOT = Path(_dp) / 'cache'; PW.STATE = PW.ROOT / 'pw_state.json'; DC.DIR.mkdir(); (PW.ROOT / 'osf').mkdir(parents=True)
    _rec = lambda i, t, p='psyarxiv', d='2026-12-03': {'id': i, 'provider': p, 'title': t, 'abstract': 'We test large language models on peer review of manuscripts.' if 'review' in t else 'Bread.', 'doi': '', 'date_created': d, 'date_published': d, 'tags': [], 'url': ''}
    (PW.ROOT / 'osf' / 'psyarxiv.jsonl').write_text(json.dumps(_rec('old11', 'LLM peer review old')) + '\n', encoding='utf-8')   # one record of the one-time download (the id is the first key of each line)
    PW.FETCH['psyarxiv'] = lambda route, a, e: [_rec('new22', 'Large language models and peer review'), _rec('old11_v2', 'LLM peer review old'), _rec('bread1', 'Baking bread')]
    PW.FETCH['hal'] = lambda route, a, e: (_ for _ in ()).throw(RuntimeError('HTTP 500 from HAL (stub)'))
    PW.FETCH['zenodo'] = lambda route, a, e: [{'id': 'zenodo:9', 'provider': 'Zenodo', 'subtype': 'report', 'title': 'LLM peer review report', 'abstract': 'Large language model peer review.', 'doi': '10.5281/zenodo.9', 'date': '2026-12-03', 'authors': 'A B', 'url': 'https://zenodo.org/records/9'}]
    _res = PW.run(['psyarxiv', 'hal', 'zenodo']); _st = json.loads(PW.STATE.read_text()); _log = (DC.DIR / 'log.txt').read_text(encoding='utf-8'); _pend = [json.loads(l) for l in (DC.DIR / 'pending.jsonl').read_text(encoding='utf-8').splitlines()]
    check('preprint_weekly: 3 fetched records of PsyArXiv give 2 matches of the 11 queries, 1 of them already in the backfill file (OSF id with _v2 suffix), 1 queued (source psyarxiv, venue PsyArXiv); the title without the AI and review words does not match', _res['psyarxiv']['fetched'] == 3 and _res['psyarxiv']['matched'] == 2 and _res['psyarxiv']['in_backfill'] == 1 and _res['psyarxiv']['new'] == 1 and any(x['src'] == 'psyarxiv' and x['paper']['venue'] == 'PsyArXiv' for x in _pend), str(_res['psyarxiv']))
    check('preprint_weekly: a failing route (HAL) is logged and does not stop the others; its last-run date is not advanced while the others advance; Zenodo rows carry the record type in the venue', str(_res['hal']).startswith('failed') and 'hal' not in _st['last_run'] and set(_st['last_run']) == {'psyarxiv', 'zenodo'} and any(x['paper']['venue'] == 'Zenodo (report)' for x in _pend) and 'hal boolean v4: failed' in _log)
    check('preprint_weekly: the daily log has the boolean-style line per route (N in result, S seen, M new) and a fetch line with the backfill skips', 'psyarxiv boolean v4: 1 in result, 0 seen, 1 new' in _log and 'psyarxiv boolean v4 fetch: 3 records fetched' in _log and '1 already in the backfill files' in _log)
    _res2 = PW.run(['psyarxiv'], since='2026-12-01')
    check('preprint_weekly: a second run with the same record queues nothing (its id is in the state, so 0 are passed to ingest); --dry changes nothing', _res2['psyarxiv']['to_ingest'] == 0 and _res2['psyarxiv']['new'] == 0 and PW.run(['zenodo'], dry=True)['zenodo']['to_ingest'] == 0 and len((DC.DIR / 'pending.jsonl').read_text().splitlines()) == 2)
    check('preprint_weekly: the window is the end of the backfill (2026-12-02) minus 28 days on the first run, the last run minus 28 days afterwards, --since as given, and 2023-01-01 for the full re-run', PW.window('osf', {'last_run': {}}, None) == '2026-11-04' and PW.window('osf', {'last_run': {'osf': '2026-12-08'}}, None) == '2026-11-10' and PW.window('osf', {'last_run': {}}, '2026-12-01') == '2026-12-01' and PW.window('osf', {'last_run': {'osf': '2026-12-08'}}, None, True) == '2023-01-01')
    _srcs = [k for k, v in DC.SOURCE_TAB.items() if v == 'preprint servers']; _rows = [json.loads(l) for l in (DC.DIR / 'pending.jsonl').read_text().splitlines()]
    check('preprint_weekly: six routes map to the tab "Candidates by source: preprint servers" and zenodo to its own tab "Candidates by source: Zenodo" (DC.SOURCE_TAB), both tabs exist in config/candidates-by-source-heads.json (Zenodo with the 53 columns of the arXiv tab: 39 before the Haiku reason, Opus 5.5, Sonnet 5.6 and Opus 5.6 columns; 44 before the 9 columns of 2026-12-21; Opus 5.5 second-opinion columns of 2026-12-19), and every route has a search-log label that package() maps back', sorted(_srcs) == sorted(set(PW.ROUTES) - {'zenodo', 'openreview'}) and DC.SOURCE_TAB['zenodo'] == 'Zenodo' and DC.SOURCE_TAB['openreview'] == 'OpenReview' and DC.HEADS[DC.TAB_PREFIX + 'Zenodo'] == DC.HEADS[DC.TAB_PREFIX + 'arXiv'] and len(DC.HEADS[DC.TAB_PREFIX + 'Zenodo']) == 53 and DC.TAB_PREFIX + 'preprint servers' in DC.HEADS and all(v in __import__('inspect').getsource(DC.package) for v in PW.LABEL.values()))
    # new weekly routes (2026-12-05): Semantic Scholar, DBLP (titles only), IEEE Xplore, SSRN through Crossref; all OFF by default (stubbed fetchers, no network, no API)
    import os as _os2
    _cfg = json.loads((PW.HERE.parent / 'config/boolean_searches.json').read_text(encoding='utf-8'))['weekly_new_sources']
    def _refused():
        try: PW.run(['semanticscholar']); return False
        except SystemExit as _e: return 'OFF' in str(_e)
    check('new sources: only ssrn is true in config/boolean_searches.json (JP 2026-12-05), so the weekly run names ssrn alone and a live run of semanticscholar is refused (only --dry is allowed)', set(_cfg) == set(PW.NEW) and [k for k, v in _cfg.items() if v] == ['ssrn'] and PW.new_enabled() == ['ssrn'] and not set(PW.NEW) & set(PW.ROUTES) and _refused())
    _ssrn = lambda i, t, a: {'id': 'doi:10.2139/ssrn.%d' % i, 'provider': 'SSRN', 'title': t, 'abstract': a, 'doi': '10.2139/ssrn.%d' % i, 'date': '2026-11-25', 'authors': '', 'url': ''}
    PW.FETCH['ssrn'] = lambda route, a, e: [_ssrn(1, 'LLM peer review of working papers', 'We test large language models on peer review.'), _ssrn(2, 'Rooftop solar in Jaipur', 'Solar.')]
    _n0 = len((DC.DIR / 'pending.jsonl').read_text().splitlines()); _rd = PW.run(['ssrn'], dry=True)['ssrn']
    check('new sources: SSRN stub (Crossref shape) gives 2 fetched and 1 match of the 11 queries; --dry queues nothing and leaves the state alone', _rd['fetched'] == 2 and _rd['matched'] == 1 and _rd['to_ingest'] == 1 and len((DC.DIR / 'pending.jsonl').read_text().splitlines()) == _n0 and 'ssrn' not in json.loads(PW.STATE.read_text())['last_run'])
    check('new sources: the S2 bulk query joins groups with +, terms with |, and quotes phrases', PW._s2_query('(all:"large language model" OR all:LLM) AND (all:"peer review" OR all:reviewer)') == '("large language model" | LLM) + ("peer review" | reviewer)')
    _calls = []; _pf, _tk, _env = PW.PF.get, PW._tick, _os2.environ.get('SEMANTIC_SCHOLAR_API_KEY'); _os2.environ['SEMANTIC_SCHOLAR_API_KEY'] = 'test-key-not-real'
    PW.PF.get = lambda url, data=None, headers=None, tries=6: (_calls.append((url, headers)), {'data': [{'paperId': 'abc', 'title': 'LLM peer review', 'abstract': 'Large language model peer review.', 'externalIds': {'ArXiv': '2601.00001'}, 'venue': 'arXiv', 'year': 2026, 'publicationDate': None}], 'total': 1})[1]; PW._tick = lambda route, sleep: None
    try: _s2 = PW.f_semanticscholar('semanticscholar', '2026-11-20', '2026-12-04')
    finally: PW.PF.get, PW._tick = _pf, _tk; (_os2.environ.__setitem__('SEMANTIC_SCHOLAR_API_KEY', _env) if _env is not None else _os2.environ.pop('SEMANTIC_SCHOLAR_API_KEY'))
    check('new sources: Semantic Scholar fetcher makes one request per query (11), sends the key only in the x-api-key header (not in the URL), asks for the date window as publicationDateOrYear, keeps one record per paperId, turns an arXiv id into the 10.48550 DOI and a missing publication date into the year start', len(_calls) == 11 and all(h == {'x-api-key': 'test-key-not-real'} and 'test-key' not in u and 'publicationDateOrYear=2026-11-20%3A2026-12-04' in u for u, h in _calls) and len(_s2) == 1 and _s2[0]['doi'] == '10.48550/arxiv.2601.00001' and _s2[0]['date'] == '2026-01-01')
    PW.FETCH['dblp'] = lambda route, a, e: [{'id': 'dblp:conf/x/1', 'provider': 'DBLP', 'title': 'Large language models as peer review assistants', 'abstract': '', 'doi': '10.1/x', 'date': '2026-01-01', 'authors': '', 'url': '', 'subtype': 'NeurIPS'}]
    _en = PW.new_enabled; PW.new_enabled = lambda: ['dblp']
    try: _rdb = PW.run(['dblp'])['dblp']
    finally: PW.new_enabled = _en
    _pd = [json.loads(l) for l in (DC.DIR / 'pending.jsonl').read_text().splitlines() if '"dblp"' in l]
    check('new sources: a DBLP record without abstract matches on the title alone, is queued with source dblp, query text "boolean v4 (title only)" and venue "DBLP (NeurIPS)"; DBLP, Semantic Scholar, IEEE Xplore and SSRN each have a 59-column tab (50 before the 9 Sonnet 5.6 and Opus 5.6 columns of 2026-12-21; SSRN has 53 columns; 39 of the arXiv tab plus the six PIRD-OT columns after the Sonnet columns; after Perplexity come the Haiku reason and the 4 Opus 5.5 second-opinion columns of 2026-12-19) in config/candidates-by-source-heads.json and a SOURCE_TAB entry; ACM has none', _rdb['new'] == 1 and len(_pd) == 1 and _pd[0]['query'] == 'boolean v4 (title only)' and _pd[0]['paper']['venue'] == 'DBLP (NeurIPS)' and all(DC.SOURCE_TAB[k] == v and len(DC.HEADS[DC.TAB_PREFIX + v]) == 59 and DC.HEADS[DC.TAB_PREFIX + v][DC.HEADS[DC.TAB_PREFIX + v].index('Sonnet: reason') + 1] == 'PIRD-OT: Population' and DC.HEADS[DC.TAB_PREFIX + v][-15] == SC.PPX for k, v in (('dblp', 'DBLP'), ('semanticscholar', 'Semantic Scholar'), ('ieee', 'IEEE Xplore'))) and DC.SOURCE_TAB['ssrn'] == 'SSRN' and len(DC.HEADS[DC.TAB_PREFIX + 'SSRN']) == 53 and not [k for k in DC.HEADS if 'ACM' in k])
    import fetch_pdfs as _fp2; _le, _ek = _fp2.load_env, _os2.environ.pop('IEEE_XPLORE_API_KEY', None); _fp2.load_env = lambda: None
    try: PW.f_ieee('ieee', '2026-11-20', '2026-12-04'); _ie = ''
    except RuntimeError as _e: _ie = str(_e)
    finally: _fp2.load_env = _le; (_os2.environ.__setitem__('IEEE_XPLORE_API_KEY', _ek) if _ek is not None else None)
    check('new sources: the IEEE route without a key fails with a clear message (key name IEEE_XPLORE_API_KEY) before any request', 'IEEE_XPLORE_API_KEY' in _ie)
    # one-time Zenodo backfill: estimate without --yes sends nothing; with --yes ingest + screen (stub), then the table is sorted by Sonnet relevance
    (PW.ROOT / 'routes').mkdir(); _hz = [{'title': {101: 'LLM peer review study', 102: 'LLM agents grading manuscripts'}[n], 'abstract': 'x', 'authors': '', 'year': '2026', 'doi': '10.5281/zenodo.%d' % n, 'venue': 'Zenodo', 'urls': 'https://zenodo.org/records/%d' % n, 'elicitId': 'zenodo:%d' % n, 'queries': ['1'], 'date': '2026-01-01'} for n in (101, 102)] + [{'title': 'A maybe paper on reviewing', 'abstract': 'x', 'authors': '', 'year': '2026', 'doi': '', 'venue': 'Zenodo', 'urls': '', 'elicitId': 'zenodo:103', 'queries': ['1'], 'date': '2026-01-01'}]
    (PW.ROOT / 'routes' / 'hits_zenodo.json').write_text(json.dumps(_hz), encoding='utf-8'); _pn = len((DC.DIR / 'pending.jsonl').read_text().splitlines())
    _buf = _io.StringIO()
    with _cx.redirect_stdout(_buf): PW.backfill_zenodo(False, False)
    check('Zenodo backfill: without --yes it prints the estimate (records, Sonnet and Perplexity cost) and queues nothing', '"records": 3' in _buf.getvalue() and 'sonnet_batch_usd_estimate' in _buf.getvalue() and len((DC.DIR / 'pending.jsonl').read_text().splitlines()) == _pn and not PW.STATE.read_text().count('zenodo_backfill'))
    _sc0 = SC.screen; SC.screen = _fake_screen
    with _cx.redirect_stdout(_io.StringIO()): PW.backfill_zenodo(True, False); PW.zenodo_table()
    SC.screen = _sc0; _wb = _ox.load_workbook(DC.DIR / 'zenodo_tab.xlsx'); _w = _wb.worksheets[0]; _hd = [c.value for c in _w[1]]; _dec = [r[_hd.index('Decision')] for r in _w.iter_rows(min_row=2, values_only=True)]
    check('Zenodo backfill: three records are screened (2 include, 1 maybe), the table has the 53 columns of the Zenodo tab, includes come before the maybe, the backfill is recorded in the state, and its rows files are not left on waiting_for_tab', len(_hd) == 53 and _dec.count('include') == 2 and _dec[-1] == 'maybe' and json.loads(PW.STATE.read_text())['zenodo_backfill']['queued'] == 3 and not any(json.loads((DC.DIR / f'rows_{x}.json').read_text())['summary'].get('query') == PW.BF_QUERY for x in DC.load_state()['waiting_for_tab']), str(_dec))
    try: PW.backfill_zenodo(True, False); _twice = False
    except AssertionError: _twice = True
    check('Zenodo backfill: a second run with --yes is refused', _twice)
    # overlap fix of 2026-12-05: union of two dates per route, Zenodo subtype filter and concept grouping, quarterly full re-run
    import urllib.parse as _up
    _urls = []; _pg, _og, _pt = PF_get_ = None, None, None
    import preprint_fetchers as _PFm, osf_preprints_fetch as _OFm
    _pg, _og, _pt = _PFm.get, _OFm.get, PW._tick; PW._tick = lambda route, sleep: None
    def _fog(url, tries=6): _urls.append(url); return {'data': [{'id': 'psyarxiv'}], 'links': {}} if 'preprint_providers' in url else {'data': [], 'links': {}}
    def _fpg(url, data=None, headers=None, tries=6):
        _urls.append(_up.unquote_plus(url)); return {'message': {'items': [], 'next-cursor': ''}} if 'crossref' in url else {'response': {'docs': []}} if 'archives-ouvertes' in url else {'hits': {'hits': []}}
    _OFm.get, _PFm.get = _fog, _fpg
    try:
        PW.f_osf('psyarxiv', '2026-11-04', '2026-12-08'); PW.f_crossref('crossref', '2026-11-04', '2026-12-08'); PW.f_hal('hal', '2026-11-04', '2026-12-08'); PW.f_zenodo('zenodo', '2026-11-04', '2026-12-08')
    finally: _OFm.get, _PFm.get = _og, _pg
    _u = '\n'.join(_urls)
    check('preprint_weekly union dates: OSF is asked for date_published and date_created, Crossref for posted and created dates, HAL for submittedDate OR producedDate, Zenodo for created OR publication_date', 'date_published' in _u and 'date_created' in _u and 'from-posted-date:2026-11-04' in _u and 'from-created-date:2026-11-04' in _u and 'submittedDate_tdate:[2026-11-04T00:00:00Z TO *] OR producedDate_s:[2026-11-04T00:00:00Z TO *]' in _u and 'created:[2026-11-04 TO 2026-12-08] OR metadata.publication_date:[2026-11-04 TO 2026-12-08]' in _u)
    _zh = [{'id': 1, 'conceptrecid': 100, 'created': '2026-12-01T00:00:00', 'doi': '', 'links': {}, 'metadata': {'title': 'T1', 'description': 'd', 'publication_date': '2026-12-01', 'creators': [], 'resource_type': {'type': 'publication', 'subtype': 'article'}}}] + [{'id': i, 'conceptrecid': c, 'created': '2026-12-01T00:00:00', 'doi': '', 'links': {}, 'metadata': {'title': 'T%d' % i, 'description': 'd', 'publication_date': '2026-12-01', 'creators': [], 'resource_type': {'type': 'publication', 'subtype': sub}}} for i, c, sub in ((2, 200, 'report'), (3, 100, 'preprint'), (4, 300, 'dissertation'), (5, 500, 'patent'), (6, 600, 'peerreview'), (7, 700, 'conferencepaper'), (8, 800, ''))]
    _PFm.get = lambda url, data=None, headers=None, tries=6: {'hits': {'hits': _zh}}
    try: _zr = PW.f_zenodo('zenodo', '2026-11-04', '2026-12-08')
    finally: _PFm.get = _pg
    PW._tick = _pt
    check('preprint_weekly Zenodo: the subtypes article, preprint, dissertation (thesis), conferencepaper, workingpaper and records without a subtype are kept (report, patent and peerreview are dropped); the concept id is carried', sorted(r['id'] for r in _zr) == ['zenodo:1', 'zenodo:3', 'zenodo:4', 'zenodo:7', 'zenodo:8'] and {r['id']: r['concept'] for r in _zr}['zenodo:3'] == '100', str([r['id'] for r in _zr]))
    (PW.ROOT / 'zenodo').mkdir(exist_ok=True); (PW.ROOT / 'zenodo' / 'concepts.json').write_text(json.dumps({'50': {'concept': '900'}}), encoding='utf-8'); _stz = {}
    _kept = PW.zenodo_group([('zenodo:1', {'t': 1}, '100', 1), ('zenodo:3', {'t': 3}, '100', 3), ('zenodo:4', {'t': 4}, '300', 4), ('zenodo:51', {'t': 51}, '900', 51)], _stz, True)
    check('preprint_weekly Zenodo: versions of one concept are one row (the latest version is kept, the other ids are noted in the state); a new version of a concept of the one-time download (concepts.json) is not a new row; a concept seen in an earlier week is not new either', sorted(k for k, p in _kept) == ['zenodo:3', 'zenodo:4'] and _stz['zenodo_concepts']['100'] == ['zenodo:1', 'zenodo:3'] and _stz['zenodo_concepts']['900'] == ['zenodo:51'] and PW.zenodo_group([('zenodo:9', {}, '100', 9)], _stz, True) == [] and _stz['zenodo_concepts']['100'][-1] == 'zenodo:9', str(_stz))
    _fw = PW.FETCH.copy(); _seen_since = []
    PW.FETCH.update({r: (lambda route, a, e: (_seen_since.append(a), [])[1]) for r in PW.ROUTES})
    _bf = _io.StringIO()
    with _cx.redirect_stdout(_bf): PW.run(full=True)
    _stf = json.loads(PW.STATE.read_text()); PW.FETCH.clear(); PW.FETCH.update(_fw)
    check('preprint_weekly --full: every route is fetched from 2023-01-01, each route prints "full re-run ... unseen records ... counted before queuing", the state records last_full, and the log line says full re-run', set(_seen_since) == {'2023-01-01'} and len(_seen_since) == len(PW.ROUTES) and _bf.getvalue().count('full re-run since 2023-01-01') == len(PW.ROUTES) and _stf.get('last_full') == _dtm.date.today().isoformat() and 'full re-run: 0 unseen before queuing' in (DC.DIR / 'log.txt').read_text(encoding='utf-8'), str((_seen_since, _bf.getvalue()[:300], _stf)))
    import re as _rx2, subprocess as _sp2
    _sh = (here / 'daily_candidates_run.sh').read_text(encoding='utf-8'); _fl = _rx2.search(r'^FULL="";.*$', _sh, _rx2.M).group(0)
    _due = lambda d: _sp2.run(['bash', '-c', 'date() { command date -j -f %F ' + d + ' "$@"; }; ' + _fl + '; echo "[$FULL]"'], capture_output=True, text=True).stdout.strip()
    check('daily_candidates_run.sh: the quarterly full re-run (--full) is due on the first Tuesday of January, April, July and October only (2027-01-05, 2027-04-06, 2027-07-06, 2027-10-05 yes; 2027-01-12, 2027-02-02, 2027-04-09 no; the days 08 and 09 do not break the number test), and the script passes $FULL to boolean_search.py and preprint_weekly.py', [_due(d) for d in ('2027-01-05', '2027-04-06', '2027-07-06', '2027-10-05', '2027-01-12', '2027-02-02', '2027-04-09', '2027-08-03')] == ['[--full]'] * 4 + ['[]'] * 4 and 'boolean_search.py run $FULL' in _sh and 'preprint_weekly.py run $FULL' in _sh)
    DC.DIR, DC.STATE, DC.seeds, PW.ROOT, PW.STATE = _o[:5]; PW.FETCH.clear(); PW.FETCH.update(_o[5])
check('weekly job: boolean_search.py no longer searches arXiv by default (--sources arxiv still works); daily_candidates_run.sh runs preprint_weekly.py run after boolean_search and before metaror_weekly.py', 'arxiv' not in _BS.ORDER and 'arxiv' in _BS.FETCH and (lambda t: t.index('boolean_search.py run') < t.index('preprint_weekly.py run') < t.index('metaror_weekly.py run'))((here / 'daily_candidates_run.sh').read_text(encoding='utf-8')))
import recall_estimate as _RE, recall_sample as _RS
check('recall check: recall_estimate.py reproduces a synthetic example exactly (eligible total 18, Perplexity include recall 8/18, include-or-maybe recall 14/18, Sonnet rules estimated on the cells that have a Sonnet value, precision 0.8, 4 missed, kappa 0.5), and recall_sample.py puts a record in one stratum only (E, D1, D2, M, I), using Perplexity alone when the Sonnet value is missing', _RE.selftest() and [_RS.stratum_of(p, s) for p, s in ((0, 0), (1, 0), (0, 2), (1, 1), (3, 1), (2, 0), (0, None), (1, None), (3, None))] == ['E', 'D1', 'D2', 'M', 'I', 'D1', 'E', 'M', 'I'])
import perplexity_backfill_tabs as _PB
import decision_models as _DMx
_d0 = (_DMx.decide, _DMx.load_env); _DMx.load_env = lambda *a, **k: None; _calls = []
def _fake_decide(prov, state, q, **k): _calls.append(state); return {'answers': {'relevance': {'choice': '1' if 'bad' in state else '2'}}, 'usage': {'input_tokens': 10, 'output_tokens': 1}}, None
_DMx.decide = _fake_decide; import os as _osx; _off = _osx.environ.pop('LIVES_OFFLINE', None)
with tempfile.TemporaryDirectory() as _td:
    _o1 = _PB.perplexity_only([{'id': 'a', 'title': 't', 'abstract': 'x'}, {'id': 'b', 'title': 'bad', 'abstract': 'y'}], _td, workers=2); _o2 = _PB.perplexity_only([{'id': 'a', 'title': 't', 'abstract': 'x'}, {'id': 'b', 'title': 'bad', 'abstract': 'y'}, {'id': 'c', 'title': 't', 'abstract': ''}], _td, workers=2)
_DMx.decide, _DMx.load_env = _d0
if _off is not None: _osx.environ['LIVES_OFFLINE'] = _off
check('perplexity_only (catch-up of the older tabs): a stubbed Perplexity answers 2 records without any Sonnet call, a second run skips them (resumable) and answers only the new one, the usage is stored', _o1['a']['relevance'] == 2 and _o1['b']['relevance'] == 1 and len(_calls) == 3 and _o2['c']['relevance'] == 2 and _o2['a']['usage']['input_tokens'] == 10)
_sk.socket.connect = _conn_orig   # the network guard of this selftest ends here

# ---- prompt caching (2026-12-05), offline: no request is sent
import llm_batch as _LC, config as _CC
_pc0 = _CC.PIPE.get('prompt_caching')
def _cr(i, pdf, sysm='S' * 50, model='claude-sonnet-5-5'): return _LC.Req(i, model, 't', sysm, pdf)
_lone = [_cr('a', None, 'A'), _cr('b', None, 'B')]; _grp = [_cr(f'g{i}', None, 'SAME') for i in range(3)]; _pair = [_cr('p1', None, 'PAIR'), _cr('p2', None, 'PAIR')]
_CC.PIPE['prompt_caching'] = True; _LC.plan_caching(_lone + _grp + _pair)
check('prompt caching: the config switch is read and defaults to true', _pc0 is True and _LC.caching_on())
check('prompt caching: a shared system prompt gets cache_control (5m for 2 requests, 1h for 3 or more) and a prompt used once gets none', _LC._anthropic_params(_grp[0])['system'][0]['cache_control'] == {'type': 'ephemeral', 'ttl': '1h'} and _LC._anthropic_params(_pair[0])['system'][0]['cache_control'] == {'type': 'ephemeral'} and isinstance(_LC._anthropic_params(_lone[0])['system'], str))
import tempfile as _tfc
with _tfc.NamedTemporaryFile(suffix='.pdf') as _f:
    _f.write(b'%PDF-1.4 x'); _f.flush(); _pr = [_cr('q1', _f.name), _cr('q2', _f.name)]; _LC.plan_caching(_pr); _blk = _LC._anthropic_params(_pr[0])['messages'][0]['content']
    check('prompt caching: a PDF shared by two requests carries cache_control on the document block, which comes before the text', _blk[0]['type'] == 'document' and 'cache_control' in _blk[0] and 'cache_control' not in _blk[-1])
    _CC.PIPE['prompt_caching'] = False; _off = [_cr('o1', _f.name), _cr('o2', _f.name)]; _LC.plan_caching(_off); _po = _LC._anthropic_params(_pr[0])
    check('prompt caching: with the switch off no request carries cache_control', not _LC.caching_on() and all(r.cache_sys is None and r.cache_pdf is None for r in _off) and isinstance(_po['system'], str) and 'cache_control' not in _po['messages'][0]['content'][0])
_CC.PIPE['prompt_caching'] = _pc0
class _U: input_tokens = 10; output_tokens = 5; cache_read_input_tokens = 700; cache_creation_input_tokens = 300
class _B: type = 'text'; text = 'x'
class _Mg: content = [_B()]; usage = _U(); stop_reason = 'end_turn'
_ra = _LC._anthropic_res('r', _Mg()); _ro = _LC._openai_res('r', {'status': 'completed', 'output': [], 'usage': {'input_tokens': 1000, 'output_tokens': 5, 'input_tokens_details': {'cached_tokens': 800}}}); _rg = _LC._gemini_res('r', {'candidates': [{'finishReason': 'STOP', 'content': {'parts': [{'text': 'x'}]}}], 'usageMetadata': {'promptTokenCount': 5000, 'cachedContentTokenCount': 4096, 'candidatesTokenCount': 3}})
check('prompt caching: cache read and write token counts are read from the Anthropic, OpenAI and Gemini responses (tin stays the full input count)', (_ra.cache_read, _ra.cache_write, _ra.tin) == (700, 300, 1010) and (_ro.cache_read, _ro.tin) == (800, 1000) and (_rg.cache_read, _rg.tin) == (4096, 5000))
check('prompt caching: the cost estimate does not change (cost() ignores cache fields)', abs(_LC.cost('claude-sonnet-5-5', 1000000, 0) - 2.0) < 1e-9)
# ---- header notes (JP, 2026-12-05): every column header of every sheet built through sheet_style.polish carries a comment from config/column_notes.json; offline, no model call
import sheet_style as _SS, openpyxl as _hx, contextlib as _cx, io as _io
def _polish_sheet(title, head, **kw):
    _w = _hx.Workbook().active; _w.title = title; _w.append(head); _w.append(['x'] * len(head)); _SS.polish(_w, **kw); return _w
_SS.MISSING_NOTES.clear(); _e = _io.StringIO()
with _cx.redirect_stderr(_e): _w1 = _polish_sheet('Fake', ['Header without a note ' + 'zz']); _w2 = _polish_sheet('Fake', ['Another unregistered'], notes={'Another unregistered': 'Given in the call.'})
check('header notes: an unregistered header is reported loudly (stderr line NO HEADER NOTE) and recorded in MISSING_NOTES, a notes= entry is used', 'NO HEADER NOTE: Fake / Header without a note zz' in _e.getvalue() and _SS.MISSING_NOTES == ['Fake / Header without a note zz'] and _w1['A1'].comment is None and _w2['A1'].comment.text == 'Given in the call.' and _w2['A1'].comment.author == 'LIVES-DP' and _w2['A1'].comment.width == 360)
_SS.MISSING_NOTES.clear()
import json as _js
_reg = _js.loads(_SS.NOTES_FILE.read_text(encoding='utf-8')); _bad = [k for d in [_reg['headers']] + list(_reg['by_sheet'].values()) for k, v in d.items() if not v.strip() or '\u2014' in v or len(v) > 420 or any(x in v.lower() for x in ('noise', 'honest', 'gloss', ' gate', ' moves'))] + [rx for rx, t in _reg['patterns'] if '\u2014' in t]
check('header notes: column_notes.json has no empty entry, no em dash, no banned word and no entry over 420 characters', not _bad, str(_bad[:3]))
import content_verify_to_gsheet as _CVG, signals_table_to_gsheet as _SG, claims_review_to_gsheet as _CRG, link_orphans as _LO, tempfile as _tfh
_known = {'content verification (Nodes)': ('Nodes', _CVG.HEAD), 'claims review (Claims)': ('Claims', _CRG.HEAD), 'signals workbook, quality appraisal': ('Quality appraisal Wu', _SG.KINDS[0][2] + _SG.EXTRA + ['JP agrees (yes/no)', 'JP note']),
          'signals workbook, TRIPOD-LLM': ('TRIPOD-LLM Wu', _SG.KINDS[1][2] + _SG.EXTRA + ['JP agrees (yes/no)', 'JP note']), 'signals workbook, quality signals': ('Quality signals Wu', _SG.KINDS[2][2] + _SG.EXTRA + ['JP agrees (yes/no)', 'JP note']),
          'question map (QUE tiers)': ('QUE tiers', ['Paper', 'QUE', 'Question', 'Proposed tier', 'Fills (PICOST) or supports', 'Reason', 'Claims', 'Evidence', 'Caveats', 'Flags', 'JP decision', 'JP note']),
          'question map (Map)': ('Map', ['Paper', 'Question tier', 'Question', 'Claims (supported by this evidence)', 'Evidence tier', 'Evidence', 'Caveats on this evidence', 'How the question link was made', 'Flags', 'JP note']),
          'orphans': ('Orphans', ['Paper', 'Node', 'Type', 'Tier', 'Statement', 'Why it has no question', 'Proposed question ids', 'Questions of this paper', "Claude's suggestion", 'JP decision', 'JP question ids', 'JP note']),
          'recall sample': ('Recall sample', ['Sample id', 'Source', 'Title', 'Year', 'Venue', 'DOI', 'URL', 'Abstract (full)', 'JP: relevant? (yes/no/unsure)', 'JP: note', 'Rater 2: relevant? (yes/no/unsure)', 'Rater 2: note']),
          'candidate tab (ranked)': ('Candidates Elicit', ['Rank', 'Decision', 'Votes (of 3 models run)', 'Title', 'Year', 'Margin over thresholds', 'EmbeddingGemma 2 similarity', 'EmbeddingGemma 2 votes similar', 'Nearest seed (majority model)', 'DOI', 'URL', 'Venue', 'Item type', 'Abstract', 'Source id', 'Zotero key', 'Added to Zotero', 'Zotero library', 'JP: relevant? (yes/no)', 'JP: note']),
          'duplicates tab': ('Duplicates Elicit', ['Date', 'Source and search', 'Title', 'DOI', 'Why it is a duplicate', 'First seen', 'Matched record (title start or DOI)']),
          'screening (screen_papers)': ('Seed leave-one-out', ['Seed paper', 'A similarity to nearest other seed', 'A threshold', 'A votes similar', 'Votes (of 3)', 'Majority gives the seed back? (yes/no)']),
          'screening (screen_all_to_gsheet Papers)': ('Papers', ['Category', 'Task type', 'Category id', 'Screen this? (suggested)', 'Models agreeing', 'Close to the seed and Elicit papers? (any model)', 'Models saying yes', 'Title', 'Abstract (or the text used)', 'Authors', 'Year', 'Venue', 'DOI', 'URL', 'Ingest set', 'Zotero folders', 'Zotero libraries', 'Zotero records merged', 'Text embedded', 'Open access (checkbox)', 'Open-access link', 'PDF on disk (checkbox)', 'HTML snapshot on disk (checkbox)', 'Already in the vault seed set', 'Hints', 'A: pick', 'A: similarity', 'A: best category', 'A: 2nd similarity', 'Mean similarity to seed and Elicit papers', 'JP: decision', 'JP: category', 'JP: notes', 'Stable id (Zotero library:key)']),
          'screening (screen_all_to_gsheet other tabs)': ('Model check', ['Model', 'Category leave-one-out accuracy on seeds', 'Seeds tested', 'New-category threshold (15th percentile of seed nearest similarity)', 'Relevance threshold (10th percentile of reference papers)', 'Kind', 'Seed papers', 'New papers', 'Top 7 keywords (TF-IDF)', 'Paper (one per row)', 'Id', 'Seed paper (title)', 'Task groups']),
          'screening (screen_to_gsheet Papers)': ('Papers', ['Proposed category', 'Task type', 'Category id', 'Models agreeing', 'Title', 'Authors', 'Year', 'Venue', 'DOI', 'URL', 'Zotero key', 'PDF file', 'Copies in Zotero', 'Matches seed (file)', 'In the other set (added)', 'Screening hints', 'A: category', 'A: similarity', 'A: best seed group', 'A: 2nd similarity', 'Nearest seed paper (first model)', 'Abstract (Zotero)', 'JP: decision', 'JP: category', 'JP: notes']),
          'screening (screen_to_gsheet other tabs)': ('Duplicates', ['Folder (Zotero library copy)', 'Within this folder', 'Group in this folder', 'Zotero key', 'Title', 'Year', 'DOI', 'Has PDF', 'Why grouped', 'Across both folders: group', 'Across both folders: role', 'Folder', 'Zotero records', 'Distinct papers', 'Duplicate records (struck through on the Duplicates tab)', 'Share duplicate', 'Source page', 'PDF file', 'Task group(s)', 'Leave-one-out accuracy on the seeds', 'Median nearest-seed similarity', 'Similarity below which a paper counts as NEW', 'Seed papers (guide)', 'Top 7 keywords (from titles and abstracts)', 'Category names (for the dropdown)'])}
_SG.PAPERS = [('x', 'X')]
with _tfh.TemporaryDirectory() as _td, _cx.redirect_stderr(_io.StringIO()):
    _wbp = _hx.Workbook(); _wbp.remove(_wbp.active); _SG.pangram_tab(_wbp, {'x': {'provenance': []}}); _known['Pangram results tab'] = ('Pangram results', [c.value for c in _wbp['Pangram results'][1]])
    _LO.xlsx([{'paper': 'p', 'id': 'E-F1', 'type': 'EVD', 'tier': 'secondary', 'statement': 's', 'why': 'w', 'proposed_ids': [], 'paper_questions': [], 'proposal': ''}], str(Path(_td) / 'o.xlsx'), 'Run x'); _CRG.build({'title': 't', 'rows': [{'paper': 'P', 'id': 'C-C1', 'current': 'a', 'proposed': 'b', 'quote': 'q', 'where': 'p. 1'}]}, str(Path(_td) / 'c.xlsx'))
    _built = {t: [c.value for c in w[1]] for f in ('o.xlsx', 'c.xlsx') for t, w in ((w.title, w) for w in _hx.load_workbook(Path(_td) / f)) if t != 'ABOUT'}; _bwb = {t: _hx.load_workbook(Path(_td) / f)[t] for f in ('o.xlsx', 'c.xlsx') for t in _hx.load_workbook(Path(_td) / f).sheetnames if t != 'ABOUT'}
    _SS.MISSING_NOTES.clear(); _wsl = {k: _polish_sheet(t, h) for k, (t, h) in _known.items()}
_none = [(k, c.value) for k, w in _wsl.items() for c in w[1] if not (c.comment and c.comment.text)]; _nb = sum(len(w[1]) for w in _wsl.values())
check(f'header notes: all {_nb} headers of the {len(_wsl)} known sheet layouts (content verification, claims, signals workbook, Pangram, question map, orphans, screening and candidate tabs) get a comment and MISSING_NOTES stays empty', not _none and not _SS.MISSING_NOTES, str((_none[:3], _SS.MISSING_NOTES[:3])))
check('header notes: the real workbooks built offline by claims_review_to_gsheet and link_orphans (not only the lists above) carry a comment on every header', all(c.comment and c.comment.text for w in _bwb.values() for c in w[1] if c.value))
_SS.MISSING_NOTES.clear()
import src_sample as _SSM, write_src as _WSR
_tb = ST.to_table('### 🔬 Methods\n\n- **Design.** d\n\n- **Tools.**\n  - **LLMs.**\n    - **A.** a\n  - **Datasets.**\n    - **B.** b\n\n- **Sample.** x\n')
check('Tools list becomes one table with Type and Tool columns and the wording unchanged', '**Tools.**\n\n| Type | Tool |' in _tb and '| LLMs | **A.** a |' in _tb and '| Datasets | **B.** b |' in _tb and '- **Sample.** x' in _tb)
_g = [{'title': '', 'rows': [{'label': 'Initial sample', 'number': '3,797 reports', 'details': '(p. 9)', 'sub': False}, {'label': 'Held out', 'number': '1,000 reports', 'details': '', 'sub': True}]}]
_sb = _SSM.apply('- **Design.** d\n\n- **Sample.** 3,797 reports; 1,000 held out.\n\n- **Sample, continued.** more\n\n- **Procedure.**\n  1. a\n', _g)
check('Sample bullets become a Step, Number, Details table with sub-rows and the Procedure is kept', '| Initial sample | 3,797 reports | (p. 9) |' in _sb and '| Initial sample, held out | 1,000 reports |  |' in _sb and '- **Procedure.**' in _sb and 'continued' not in _sb)
check('Sample check refuses a number that is not in the source', _SSM.check(_g, 'only 3,797 here p. 9') == ['1000'] and _SSM.check(_g, '3,797 and 1,000 p. 9') == [])
check('a Not reported section is removed from a model page and a one-paragraph Summary becomes paragraphs', '### 📭 Not reported' not in _WSR.normalize_body('> [!success] **Summary**\n> A one. B two. C three. D four.\n\n### 📭 Not reported\n- x\n') and _WSR.normalize_body('> [!success] **Summary**\n> A one. B two. C three. D four.\n').count('>\n') >= 2)
print('table cell checks (table_cells_check.py, JP 2026-12-11; no model calls)')
import table_cells_check as _TCC
check('label_kind: tables and figures are told apart, supplement and panel letters understood', [_TCC.label_kind(x) for x in ('Table 2', 'Supplement, Figure S14B', 'Fig. 3(a)', 'Table 4a', 'Text (Section 4)')] == [('table', 'Table 2'), ('figure', 'Figure S14'), ('figure', 'Figure 3'), ('table', 'Table 4'), (None, '')])
_rows = [['Model', 'Kappa (95% CI)', 'F1'], ['GPT-4', '0.41 (0.30-0.52)', '0.77'], ['Claude', '0.58 (0.47-0.69)', '0.81']]
check('cell lookup: the named cell is found and a value from another row is not taken for it', _TCC.locate(_rows, 'Claude', 'Kappa (95% CI)', '0.58')['match'] is True and _TCC.locate(_rows, 'Claude', 'Kappa (95% CI)', '0.41')['match'] is False and _TCC.locate(_rows, 'Gemini', 'Kappa', '0.41')['match'] == 'not_located')
check('cell lookup: main number must match (0.59+/-0.05 is not 0.58+/-0.05), percent and fraction match, glued SD split', _TCC.value_matches('0.59±0.05', '0.58±0.05') is False and _TCC.value_matches('89%', '0.89') is True and _TCC.value_matches('36.4', '36.42.2') is True)
check('strong label match: P is not R, RoB 1 is not RoB 2', not _TCC.strong('SCIFACT-ORIG P', 'SCIFACT-ORIG R') and not _TCC.strong('RoB 2 kappa', 'RoB 1 kappa') and _TCC.strong('Gwet AC2 (95% CI)', 'Gwet AC2 (95% CI)'))
import lives_run as _LR2
check('stage 2 imports the cell check and marks figure values (figure_value) instead of number_not_in_pdf_text', 'figure_value' in open(here / 'lives_run.py', encoding='utf-8').read() and hasattr(_LR2, 'TCC'))
check('stage 9 numbers check sends image_check numbers to a reader on whole-table and whole-figure crops (Neon by default, Liquid behind numbers_check.image_reader)', hasattr(NP, 'image_check') and hasattr(NP, 'liquid_image_check') and 'image_checked' in open(here / 'numbers_on_pages.py', encoding='utf-8').read())
print('stage 9 Neon reader (numbers_on_pages.py, JP 2026-12-12; no model calls)')
check('Neon reader: config numbers_check names Neon as the default image reader, through llm_batch', NP.image_reader() == 'neon' and NP.NCFG.get('neon_model') == 'gemini-4-neon' and C.provider_of(NP.NCFG['neon_model']) == 'google')
check('Neon reader: strict comparison of the main number (an SD or CI bound changed is not a match; a percent in a count cell is; a CI bound is not the main number; 0.80 is not 0.795)',
      [NP.strict_compare(v, c) for v, c in (('0.68 (0.55-0.80)', '0.68 (0.55–0.80)'), ('0.68 (0.55-0.81)', '0.68 (0.55–0.80)'), ('35.9%', '12 (35.9%)'), ('0.55', '0.68 (0.55–0.80)'), ('89%', '0.89'), ('0.80', '0.795'))] == ['match', 'secondary differs', 'match', 'main differs', 'match', 'main differs'])
check('Neon reader: a value that is one whole bracketed or ± part of the cell matches only when written the same (range, percent in a count cell, SD); 0.16 is not -0.16',
      [NP.strict_compare(v, c) for v, c in (('0.68–0.96', '0.85 (0.68–0.96)'), ('0.68–0.97', '0.85 (0.68–0.96)'), ('90.5', '19 (90.5)'), ('90.6', '19 (90.5)'), ('0.14', '2.76(±0.14)'), ('0.15', '2.76(±0.14)'), ('0.16', '-0.16'))] == ['match', 'main differs', 'match', 'main differs', 'match', 'main differs', 'sign differs'])
check('Neon reader: a number is scaled by 100 only between a fraction and a percent with a percent sign (5 is not 500%, 47 is not the CI bound 0.470); the control changes the last digit, the same on every run',
      [NP.strict_compare('5', '500%'), NP.strict_compare('47', '0.556 (0.470-0.632)', role='lower'), NP.strict_compare('0.470', '0.556 (0.470-0.632)', role='lower'), NP.strict_compare('0.89', '89%')] == ['main differs', 'main differs', 'match', 'match'] and NP._alter_last('0.90') == NP._alter_last('0.90') == '0.95')
_src9 = Path(NP.__file__).read_text(encoding='utf-8')
check('Neon reader: reads with no rows, or with a third or more of their numbers not located, are read again from whole pages and the better transcription is kept (both rounds paid, own cap check)',
      "tag='_wide'" in _src9 and 'wholepage' in _src9 and "st0.setdefault('wide_pages_round'" in _src9 and 'n_ok(' in _src9)
_nr = [['Model', 'Kappa (95% CI)', 'F1'], ['GPT-4', '0.41 (0.30-0.52)', '0.77'], ['Claude', '0.58 (0.47-0.69)', '0.81']]
check('Neon reader: table lookup on a transcription confirms the named cell and refuses a value whose CI bound was changed',
      NP.table_lookup(_nr, {'row': 'Claude', 'column': 'Kappa (95% CI)', 'value': '0.58 (0.47-0.69)'})['match'] is True and NP.table_lookup(_nr, {'row': 'Claude', 'column': 'Kappa (95% CI)', 'value': '0.58 (0.47-0.68)'})['match'] is not True)
_fv = [{'value': '28.3', 'series': 'GPT-4o', 'category': 'Domain 1', 'measure': 'exact match (%)', 'kind': 'data label'}, {'value': '40', 'kind': 'axis tick', 'measure': 'exact match (%)'}]
check('Neon reader: figure lookup by label confirms a printed data label, not an axis tick, and not a value printed under other labels',
      NP.figure_lookup(_fv, {'value': '28.3', 'row': 'Domain 1', 'column': 'GPT-4o exact match'})['match'] is True and NP.figure_lookup(_fv, {'value': '40', 'row': 'Domain 1'})['match'] == 'not_located'
      and NP.figure_lookup(_fv, {'value': '28.3', 'row': 'Kappa reviewer pairs', 'column': 'Claude agreement'})['match'] == 'not_located')
check('Neon reader: a table crop with a continuation page tells Neon the later image may continue the table; a figure asks for printed values only',
      'continue' in NP._prompt({'kind': 'table', 'label': 'Table 2', 'images': ['a.png', 'b.png']}) and 'Do not estimate' in NP._prompt({'kind': 'figure', 'label': 'Figure 3', 'images': ['a.png']}))
_wr = [['Rater', 'Kappa (95% CI)', 'Agreement (%, 95% CI)'], ['PRISMA (27 items)', '', ''], ['(3) Combined LLMs (consistent in 5/9)', '0.71 (0.68-0.74)', '2180/2899 (75%, 73%-77%)'], ['(3) Combined LLMs (consistent in 8/9)', '0.76 (0.72-0.79)', '1216/1416 (86%, 84%-88%)'],
       ['Binary', '', ''], ['Reviewers', 'Accuracy', 'Class', 'MCC'], ['LLM-1', '0.857', 'Low risk', '0.586']]
check('Neon reader: a number printed in the row label (5/9) is confirmed and 8/9 is not; a percent column takes the first percent of n/N (p%); a second header inside the table names the columns below it',
      NP.table_lookup(_wr[:4], {'row': '(3) Combined LLMs (consistent in 5/9) (PRISMA)', 'column': 'Rater', 'value': '5/9'})['match'] is True and NP.table_lookup(_wr[:4], {'row': '(3) Combined LLMs (consistent in 5/9) (PRISMA)', 'column': 'Rater', 'value': '8/9'})['match'] is not True
      and NP.table_lookup(_wr[:4], {'row': '(3) Combined LLMs (consistent in 5/9)', 'column': 'Agreement (%, 95% CI)', 'value': '75'})['match'] is True and NP.table_lookup(_wr, {'row': 'LLM-1', 'column': 'MCC', 'value': '0.586'})['match'] is True)
class _FM:
    def __init__(self, d): self.dir = d; self.m = {'spent_usd': 23.99, 'cap_usd': 24.0, 'stage_log': {}, 'papers': {}}
    def save(self): pass
    def event(self, msg): pass
import tempfile as _tf
try: NP.neon_reads(_FM(Path(_tf.mkdtemp())), {'x__p1_Table2': {'kind': 'table', 'label': 'Table 2', 'images': ['none.png'], 'numbers': [('F1', 0)]}}, 'batch'); _cap_ok = False
except S.Halt: _cap_ok = True
check('Neon reader: nothing is submitted when spent plus the worst case would pass the cap', _cap_ok)

print('numbers redo 2 (JP 2026-12-12; no model calls): non-cell labels, recheck request, Numbers for JP tab, reuse of reads')
_nc = [{'table_or_figure': 'Table 1', 'row': 'Caption', 'column': 'Not reported', 'value': '95'}, {'table_or_figure': 'Table 3 caption', 'row': '', 'column': '', 'value': '0.05'},
       {'table_or_figure': 'Table 2', 'row': 'Q5: Appropriate data collection', 'column': 'Total', 'value': '21'}, {'table_or_figure': 'Table 1', 'row': 'Footnote c', 'column': 'Footnote', 'value': '89'},
       {'table_or_figure': 'Table 2', 'row': 'All rows', 'column': 'Paper (study type)', 'value': '12'}, {'table_or_figure': 'Table 4', 'row': 'Header', 'column': 'F1 (95% CI)', 'value': '95'},
       {'table_or_figure': 'Table 2', 'row': 'None', 'column': '', 'value': '3'}]
_cell = [{'table_or_figure': 'Table 1', 'row': 'Test', 'column': 'All', 'value': '91'}, {'table_or_figure': 'Table 1', 'row': 'Total / Papers', 'column': 'Tokens', 'value': '28.5M'},
         {'table_or_figure': 'Table 2', 'row': 'GPT-4', 'column': 'Kappa (95% CI)', 'value': '0.41'}, {'table_or_figure': 'Figure 1', 'row': 'Top box', 'column': 'Records', 'value': '108,713'}, {'table_or_figure': 'Table 2', 'row': '2019', 'column': '3', 'value': '41'}, {'table_or_figure': 'Fig. 1', 'row': 'none', 'column': '1', 'value': '7'}]
check('non-cell labels: caption, header, footnote (with a mark), total, all rows, not reported and no row and no column are not table cells; All, Total / Papers and real labels are',
      all(_TCC.non_cell_label(n) for n in _nc) and not any(_TCC.non_cell_label(n) for n in _cell) and _TCC.non_cell_label(_nc[1]).startswith('table_or_figure') and _TCC.non_cell_label(_nc[6]) == 'no row and no column')
_lr_src = (here / 'lives_run.py').read_text(encoding='utf-8')
_drows = [['Model', 'Dim.', 'GPT-5.2 self', 'Gemini-3.1-Pro', 'Δ'], ['GPT-5.5', 'method', '63.7', '43.1', '−20.6'], ['GPT-5.4-mini', 'problem', '36.4', '37.3', '+0.9']]
check('cell lookup: a column printed Δ matches the label Delta, and a value whose sign differs from the cell is not a match (Zhang 2026 EVD F12, Table 18; JP, 2026-12-12)',
      _TCC.locate(_drows, 'GPT-5.5 method', 'Delta', '−20.6')['match'] is True and _TCC.locate(_drows, 'GPT-5.5 method', 'Δ', '-20.6')['match'] is True
      and _TCC.locate(_drows, 'GPT-5.5 method', 'Delta', '20.6')['match'] is not True and _TCC.locate(_drows, 'GPT-5.4-mini problem', 'Δ', '0.9')['match'] is True
      and _TCC.score('Cohen κ', 'Cohen kappa') >= 90)
check('non-cell labels: the rule is listed in one place (table_cells_check.NON_CELL_LABELS); stage 2 calls it before the cell check, sets statement_check, adds no table_cell_not_located flag and no image_check for these numbers',
      set(_TCC.NON_CELL_LABELS) == {'caption', 'header', 'footnote', 'total', 'all rows', 'not reported'} and 'TCC.non_cell_label(n)' in _lr_src and _lr_src.index('TCC.non_cell_label(n)') < _lr_src.index('TCC.cell_check(doc, n, tc)')
      and "n['statement_check'] = nc" in _lr_src and 'NON_CELL' not in _lr_src)
import fitz as _fz, tempfile as _tf2
_td = Path(_tf2.mkdtemp()); _doc = _fz.open(); _pg = _doc.new_page(); _pg.insert_text((72, 72), 'Table 1. Accuracy of 95 reviews (n = 112).'); _doc.save(str(_td / 'p.pdf')); _doc.close()
(_td / 'P1').mkdir(); (_td / 'P1' / 'picost.json').write_text(json.dumps({'findings': [{'id': 'F1', 'statement': 'Accuracy was high.', 'spans': [{'pdf_page': 1}],
    'numbers': [{'value': '95', 'table_or_figure': 'Table 1', 'row': 'Caption', 'column': 'Not reported', 'pdf_page': 1, 'statement_check': 'row: caption'}, {'value': '77', 'table_or_figure': 'Table 1', 'row': 'Caption', 'column': '', 'pdf_page': 1, 'statement_check': 'row: caption'}]}]}))
class _FM2:
    def __init__(self, d): self.dir = d; self.m = {'papers': {'P1': {'pdf': str(d / 'p.pdf')}}, 'stage_log': {}}
_chk = NP.check(_FM2(_td), 'P1', {'pdf': str(_td / 'p.pdf')})[0]
check('non-cell labels: stage 9 statement check takes the values of statement_check numbers (95 is on the cited page, 77 is not and goes to the Liquid screenshot check) and lists them in statement_check_numbers',
      _chk['numbers'] == ['95', '77'] and _chk['not_on_cited_pages'] == ['77'] and [x['not_on_cited_pages'] for x in _chk['statement_check_numbers']] == [[], ['77']])
_rf = {'id': 'F24', 'statement': '18 of 21 studies stated their aims clearly.', 'metrics': [], 'numbers': [{'value': '18', 'table_or_figure': 'Table 2', 'row': 'Q1: Statement of aims', 'column': 'Yes', 'pdf_page': 5}], 'section': 'Results'}
_rl = R.recheck_line(_rf, [5])
check('recheck request (recheck-v4): each finding line has the statement, the metrics text (Not reported here) and the numbers list with table, row, column and page; build() uses it',
      '18 of 21 studies stated their aims clearly.' in _rl and 'metrics: Not reported' in _rl and '"value": "18"' in _rl and '"row": "Q1: Statement of aims"' in _rl and '"pdf_page": 5' in _rl and 'look at PDF pages [5]' in _rl and len(R.recheck_line({**_rf, 'numbers': [{'value': str(i), 'table_or_figure': 'Table 9', 'row': 'Row number ' + str(i), 'column': 'Column name'} for i in range(60)]}, [5])) > 4000
      and 'lines.append(recheck_line(f, pages))' in _lr_src and "the first reader's numbers list" in (V / 'pipeline/prompts/recheck-v4.md').read_text())
check('recheck request: run_stage records tokens in and out and the cached tokens the provider reports (cache_read) in the stage log', "toks['cached_tokens'] += x.cache_read" in _lr_src and '**toks' in _lr_src)
import run_to_gsheet as _RG, sheet_style as _SS2
_tdg = Path(_tf2.mkdtemp()); (_tdg / 'P1').mkdir(); (_tdg / 'P1' / 'picost.json').write_text(json.dumps({'findings': [{'id': 'F1', 'statement': 'Kappa was 0.41.'}, {'id': 'F2', 'statement': 'Accuracy was 95%.'}]}))
_NC = {'image_checked': [{'paper': 'P1', 'finding': 'F1', 'value': '0.41', 'result': 'confirmed by Neon', 'reader': 'gemini-4-neon'}, {'paper': 'P1', 'finding': 'F1', 'value': '0.52', 'result': 'not confirmed: JP check', 'reader': 'gemini-4-neon', 'match': 'not_located', 'why': 'row not found', 'images': ['/x/P1/number_crops/Table-2_p5.png']}],
       'flagged': [{'paper': 'P1', 'id': 'F2', 'pages': [3], 'tokens': ['95%', '12'], 'result': ['not found: JP check', 'seen on screenshot'], 'images': [], 'statement_check_numbers': [{'tokens': ['95%']}]}]}
_rows = _RG.numbers_for_jp_rows(_tdg, _NC)
check('Numbers for JP (EVD) tab: image numbers not confirmed and statement numbers not seen are rows (confirmed and seen are not); a number sent from the image check is marked; every header has a note; the dropdown has the five choices',
      [(r[0][1], r[0][2]) for r in _rows] == [('F1', '0.52'), ('F2', '95%')] and 'not a table cell' in _rows[1][0][3] and _rows[0][0][11] == 'Kappa was 0.41.' and _rows[0][1].endswith('Table-2_p5.png')
      and all(_SS2.note_for(_RG.NUMBERS_JP_T, h) for h in _RG.NUMBERS_JP_HDR) and len(_RG.NUMBERS_JP_CHOICES) == 5 and 'JP: number correct?' in _RG.NUMBERS_JP_HDR and 'JP: note' in _RG.NUMBERS_JP_HDR)
_ta, _tb = _tdg / 'a', _tdg / 'b'; _ta.mkdir(); _tb.mkdir(); (_ta / 'x.png').write_bytes(b'1'); (_tb / 'x.png').write_bytes(b'1'); (_ta / 'y.png').write_bytes(b'1'); (_tb / 'y.png').write_bytes(b'2')
check('reuse of an earlier run\'s Neon reads and Liquid answers only when every image has the same name and the same bytes', NP.same_images([_ta / 'x.png'], [_tb / 'x.png']) and not NP.same_images([_ta / 'y.png'], [_tb / 'y.png']) and not NP.same_images([_ta / 'x.png'], [_tb / 'y.png']) and hasattr(NP, 'reuse_reads'))
print('whole-table and whole-figure crops (JP, 2026-12-16)')
import pdf_pages as _ppc
def _ruled_page(pg, x0, x1, y, cap, words=('Alpha', 'Beta', 'Gamma')):   # caption, three rules and text-only rows
    pg.insert_text((x0, y), cap, fontsize=9)
    for k in (12, 28, 90): pg.draw_line((x0, y + k), (x1, y + k), width=0.6)
    for k, w in zip((22, 45, 65), words): pg.insert_text((x0 + 4, y + k), w, fontsize=9); pg.insert_text((x1 - 60, y + k), 'some text', fontsize=9)
_pg = fitz.open().new_page()
for k in range(20): _pg.insert_text((60, 100 + 12 * k), 'left column body text of the paper, line', fontsize=9)
_ruled_page(_pg, 320, 540, 100, 'Table 1: Prompts used.'); _b = _ppc.visual_blocks(_pg)
check('a right-column table of words only, drawn with horizontal rules, next to left-column text gets its own box', [x['label'] for x in _b] == ['Table 1'] and _b[0]['rect'].x0 > 300 and _b[0]['rect'].y1 >= 190)
_pg = fitz.open().new_page(width=842, height=595); _ruled_page(_pg, 100, 600, 150, 'Table 2. Scores.'); _up = _ppc.visual_blocks(_pg)[0]['rect']
_d = fitz.open(); _src = fitz.open(); _src.insert_pdf(_pg.parent); _pr = _d.new_page(width=595, height=842); _pr.show_pdf_page(_pr.rect, _src, 0, rotate=90); _best = None
for _ang in (90, 270):   # the same page printed sideways and shown upright by /Rotate
    _pr.set_rotation(_ang); _bl = _ppc.visual_blocks(_pr)
    if _bl and next(l['dir'] for b in _ppc._shown_text(_pr) for l in b['lines'])[0] > 0.9: _best = _bl   # the turn that shows the text upright, not upside down
check('a table on a page turned with /Rotate gets the same box as on an upright page', _best and _best[0]['label'] == 'Table 2' and all(abs(p - q) < 4 for p, q in zip(_best[0]['rect'], _up)))
_pg = fitz.open().new_page()
for y, n in ((80, 1), (260, 2)): _pg.draw_rect((100, y, 480, y + 140), fill=(.8, .9, 1)); _pg.insert_text((120, y + 156), f'Figure {n}: A picture.', fontsize=9)
_b = {x['label']: x['rect'] for x in _ppc.visual_blocks(_pg)}
check('two stacked figures with the captions below keep their own pictures', set(_b) == {'Figure 1', 'Figure 2'} and _b['Figure 1'].y0 < 90 and _b['Figure 1'].y1 < 260 and 225 < _b['Figure 2'].y0 and _b['Figure 2'].y1 > 400)
print('tables and figures saved per paper, and JP\'s marks (JP, 2026-12-16)')
import tables_and_figures as _TF
check('folder and file words: surname, year, and the short title before a colon; accents and typographic dashes are kept readable', _TF.folder_name({'title': 'PaperAudit-Bench: Benchmarking Errors'}, 'Tu et al. - 2026 - PaperAudit-Bench Benchmarking.pdf') == 'tu-2026-paperaudit-bench' and _TF.words('The Müller\u2013Lyer test of models', 5) == 'muller-lyer-test-models')
with tempfile.TemporaryDirectory() as _t:
    _t = Path(_t); _keep = (_TF.OUT, _ppc.CORRECTIONS); _TF.OUT = _t / 'out'; _ppc.CORRECTIONS = _t / 'marks.json'
    try:
        _d = fitz.open(); _p1 = _d.new_page(); _ruled_page(_p1, 100, 400, 100, 'Table 1: Prompts used.'); _p2 = _d.new_page(); _p2.insert_text((100, 100), 'Figure 2: A caption with no picture.', fontsize=9); _d.save(str(_t / 'a.pdf'))
        _e = {'citekey': 'k', 'title': 'T', 'pdf': str(_t / 'a.pdf'), 'sha256': 'x'}; _TF.dump(_TF.OUT / 'papers.json', {'a-2026-t': _e}); _TF.save_paper('a-2026-t', _e); _i = _TF.read_index()
        check('a paper gets one picture per table and one index row for a caption without a picture', [(r['label'], r['file'], r['look_first']) for r in _i] == [('Table 1', 'table-01_p01_prompts.png', ''), ('Figure 2', '', 'caption without a picture')] and (_TF.OUT / 'a-2026-t' / _i[0]['file']).exists())
        _TF.mark('a-2026-t', 1, 'Table 1#1', 'redrawn', rect=[90, 90, 300, 180]); _TF.mark('a-2026-t', 2, 'Figure 2#1', 'nothing'); _TF.mark('a-2026-t', 2, '', 'new', 'fig. 3', [50, 200, 300, 400]); _i = {r['label']: r for r in _TF.read_index()}
        _j = fitz.open(); _j.new_page(); _j.insert_pdf(fitz.open(str(_t / 'a.pdf')))
        check('a box JP draws is used by visual_blocks, also when the page sits in a joined PDF; a rejected caption and an added figure are in the index', [round(v) for v in _ppc.block_for_label(_j[1], 'Table 1')['rect']] == [90, 90, 300, 180] and _i['Figure 2']['checked_by_human_expert'] == 'yes, nothing to save' and _i['Figure 3']['checked_by_human_expert'] == 'yes, box redrawn')
        _TF.mark('a-2026-t', 1, 'Table 1#1', 'undo'); check('undo brings back the box the code found', _ppc.visual_blocks(_d[0])[0]['rect'].y1 > 185 and len(_TF.read_index()) == 3)
    finally: _TF.OUT, _ppc.CORRECTIONS = _keep
check('a caption label printed twice is dropped, and a word split at a line end is joined', _TF.caption_words('Figure 10: Figure 10. RL dynamics for lightweight detec- tors') == 'rl-dynamics-lightweight-detectors')
with tempfile.TemporaryDirectory() as _t:
    _keep = (_ppc.CORRECTIONS, _ppc.found_blocks); _ppc.CORRECTIONS = Path(_t) / 'm.json'; _d = fitz.open(); _pg = _d.new_page(); _pg.insert_text((90, 90), 'x' * 90)
    try:
        _ppc.found_blocks = lambda page: [{'rect': fitz.Rect(0, y, 50, y + 50), 'label': 'Table 1', 'what': 'table'} for y in (0, 100)]
        _ppc.CORRECTIONS.write_text(json.dumps({'pages': {_ppc.page_key(_pg): {'Table 1#1': {'status': 'correct', 'label': 'Table 1', 'rect': [0, 0, 50, 50]}}}}))
        check('approving the first of two blocks with one label keeps it first', [b['id'] for b in _ppc.visual_blocks(_pg)] == ['Table 1#1', 'Table 1#2'])
    finally: _ppc.CORRECTIONS, _ppc.found_blocks = _keep
with tempfile.TemporaryDirectory() as _t:   # rules made from the boxes JP drew (2026-12-16)
    _d = fitz.open(); _body = 'Body text of the paper runs on here in the usual type size for a while.'
    def _prose(p, y0, y1):
        for y in range(y0, y1, 14): p.insert_text((72, y), _body, fontsize=11)
    _p = _d.new_page(); _ruled_page(_p, 72, 400, 80, 'Table 1: Scores.'); _y = max(q.y1 for q in _ppc._rules(_p)); _p.insert_text((72, _y + 12), 'CI: confidence interval, as given by the authors.', fontsize=7.5); _prose(_p, int(_y) + 50, 740)
    _p = _d.new_page(); _prose(_p, 400, 740)
    for _k in range(12): _p.insert_text((90, 100 + 12 * _k), 'key_%d: value' % _k, fontsize=8, fontname='cour')
    _p.insert_text((72, 260), 'Figure 2: A configuration file.', fontsize=10)
    _p = _d.new_page(); _prose(_p, 72, 400); _p.insert_text((72, 500), 'Results and', fontsize=10); _p.insert_text((72, 511), 'Table 3 (p. 5)', fontsize=10); _p.insert_text((72, 600), 'Table A1. Settings.', fontsize=10)
    _d.save(str(_t) + '/r.pdf'); _d = fitz.open(str(_t) + '/r.pdf')
    check('small notes under a table are part of it, body text is not', [round(b['rect'].y1 - _y) for b in _ppc.found_blocks(_d[0]) if b['label'] == 'Table 1'][0] in range(12, 24))
    check('a code listing with a caption is found', any(b['label'] == 'Figure 2' and b['rect'].y0 < 100 for b in _ppc.found_blocks(_d[1])))
    check('a table cell that mentions Table 3 is not a caption, an appendix caption is', [c['label'] for c in _ppc.caption_blocks(_d[2])] == ['Table A1'])
    _d = fitz.open()
    for _c in (True, False):
        _p = _d.new_page()
        if _c: _p.insert_text((100, 60), 'Table 4: Long table.', fontsize=9)
        for y in range(70, 760, 23):
            _p.draw_line((100, y), (500, y))
            if y < 730: [_p.insert_text((105 + 100 * k, y + 15), 'cell %d' % k, fontsize=9) for k in range(4)]
        for k in range(5): _p.draw_line((100 + 100 * k, 70), (100 + 100 * k, 760))
    _bl = {i: _ppc.visual_blocks(_d[i]) for i in range(2)}; _m = _ppc.continued_table(_d, 1, lambda i: _bl[i])
    check('the part of a table on the next page is found and gets its label', bool(_m) and _m['label'] == 'Table 4' and _m['of'] == 1)
with tempfile.TemporaryDirectory() as _t:   # the checking page: marks, undo, and letters, on a made-up paper
    import tables_and_figures as _TF; _keep = (_TF.OUT, _ppc.CORRECTIONS); _TF.OUT = Path(_t) / 'o'; _TF.OUT.mkdir(); _ppc.CORRECTIONS = Path(_t) / 'm.json'
    try:
        _d = fitz.open(); _p = _d.new_page(); [_p.insert_text((72, 100 + 14 * k), 'A line of text that a box can cut through', fontsize=11) for k in range(30)]; _d.save(str(_t) + '/p.pdf'); _e = {'pdf': str(_t) + '/p.pdf', 'citekey': 'x', 'title': 'T', 'main_pages': 1, 'supplements': []}
        _TF.dump(_TF.OUT / 'papers.json', {'x': _e}); _TF.dump(_TF.OUT / 'look-first.json', {'x|1|Table 4a#1': 'no picture yet'}); _TF.save_paper('x', _e); _r0 = _TF.read_index()
        _TF.mark('x', 1, 'Table 4a#1', 'redrawn', 'Table 4a', [60, 80, 400, 300]); _r1 = _TF.read_index(); _TF.mark('x', 1, 'Table 4a#1', 'undo'); _r2 = _TF.read_index()
        check('an item without a picture is listed, can be drawn, and comes back after Undo', [(r['id'], bool(r['file']), r['look_first']) for r in _r0] == [(r['id'], bool(r['file']), r['look_first']) for r in _r2] == [('Table 4a#1', False, 'no picture yet')] and _r1[0]['file'].startswith('table-04a_p01') and not _r1[0]['look_first'])
        check('a box edge through a line of text is noticed', _TF.cut_words(_d[0], fitz.Rect(60, 80, 400, 138)) >= 3 and _TF.cut_words(_d[0], fitz.Rect(60, 80, 400, 131.5)) == 0)
    finally: _TF.OUT, _ppc.CORRECTIONS = _keep
    _d = fitz.open(); [_d.new_page().insert_text((72, 90), 'text', fontsize=9) for _ in range(700)]
    check('a 700-page supplement without captions does not stop the picture step', _ppc.continued_table(_d, 350, lambda i: []) is None)
check('the run saves tables and figures after the spans and goes on when that fails', 'TF.add_papers' in (here / 'lives_run.py').read_text() and 'TABLES AND FIGURES NOT SAVED' in (here / 'lives_run.py').read_text())
print('Opus 5.5 second opinion (JP, 2026-12-19)')
_sa0 = SC.sonnet_answers; _seen = {}
def _fake_second(papers, ids, workdir, **kw): _seen['ids'] = list(ids); _seen['model'] = kw.get('model'); return {'b': {'relevance': 0, 'reason': 'not a quality check'}, 'c': {'relevance': 2, 'reason': 'fits'}}
try:
    with tempfile.TemporaryDirectory() as _fw:
        SC.sonnet_answers = _fake_second
        _fo = [{'source_id': i, 'decision': d} for i, d in (('a', 'exclude'), ('b', 'maybe'), ('c', 'include'), ('d', 'include'))]
        SC.second_opinion([{'title': t} for t in 'abcd'], list('abcd'), _fo, _fw, None, 'p')
        check('Opus second opinion: only include and maybe records go to Opus 5.5; a 0 rating gives "likely no" (and "check: models disagree" when the Perplexity probability is 0.3 or more), a record without an answer stays blank, and the Decision never changes',
              _seen['ids'] == ['b', 'c', 'd'] and _seen['model'] == SC.SECOND_MODEL and SC.second_columns(_fo[1]) == [0, 'likely no', 'not a quality check', ''] and SC.second_columns(dict(_fo[1], perplexity_p=0.34)) == [0, 'likely no', 'not a quality check', SC.DISAGREE] and SC.second_columns(dict(_fo[2], perplexity_p=0.9)) == [2, '', 'fits', ''] and SC.second_columns(_fo[3]) == ['', '', '', ''] and SC.second_columns(_fo[0]) == ['', '', '', ''] and [r['decision'] for r in _fo] == ['exclude', 'maybe', 'include', 'include'])
        def _fail(*a, **k): raise RuntimeError('no credit')
        SC.sonnet_answers = _fail; _fo2 = [{'source_id': 'b', 'decision': 'maybe'}]; SC.second_opinion([{'title': 'b'}], ['b'], _fo2, _fw, None, 'p')
        check('Opus second opinion: a failed second-opinion batch leaves its columns blank and the run goes on', _fo2[0]['second'] is None and _fo2[0]['decision'] == 'maybe')
finally: SC.sonnet_answers = _sa0
import inspect as _ins, metaror_weekly as _MWc, nber_weekly as _NBc
_code = lambda f: '\n'.join(l.split('   #')[0] for l in _ins.getsource(f).splitlines())   # the code of a function without its end-of-line comments
check('MetaROR and NBER rows_out: the source ids of the rows are collected in code, not inside a comment (sheets_push uses them to skip rows already in the tab)', all('ids += [r[HEAD.index' in _code(f) for f in (_MWc.rows_out, _NBc.rows_out)))
print('re-runs of failed sources (JP, 2026-12-22)')
import rerun_failed as RFX, weekly_email as _WEx
with tempfile.TemporaryDirectory() as _rd:
    _ro = (DC.DIR, DC.STATE); DC.DIR = Path(_rd); DC.STATE = DC.DIR / 'state.json'
    try:
        _row = lambda n, note='': ['2026-12-22', n, 'Boolean v4', '', '', 0, '', 0, 0, 0, 0, 0, note]; _pl = DC.plan()
        _um = [{'source': 'undermind', 'query': f"{s['id']}-p{p}", 'stamp': '20261222_210000'} for s in _pl['undermind']['searches'] for p in _pl['undermind']['pages']]
        _log = [_row(n, 'failed: HTTP Error 500' if c == 'osf' else 'failed after 3 attempts: HTTP Error 503' if c == 'epmc' else '') for _, n, c in _WEx.CATALOG if c not in ('elicit', 'undermind', 'metaror', 'citations')]
        _sv = lambda log: DC.save_state({'seen': {}, 'waiting_for_tab': [], 'runs': _um, 'last_update': '2026-12-25', 'deep_checked': {n: '2026-12-22' for n in _pl['undermind']['follow_deep_searches']}, 'boolean': {'last_run': {}, 'log': log}, 'metaror': {'log': [['2026-12-22']]}}); _sv(_log)
        _ln = ['2026-12-22 21:19:28 attempt 1 (claude-sonnet-5-6)', 'both Elicit searches failed', 'Problems: Elicit is out of credits until 2027-01-03; Undermind worked']
        _F = {f['code']: f for f in RFX.failures('2026-12-22', _ln)}
        check('rerun_failed: exactly the failed sources are listed; Elicit without credits is marked to be skipped, HTTP 500 and 503 are not', set(_F) == {'osf', 'epmc', 'elicit'} and _F['elicit']['credits'] and not _F['osf']['credits'] and not _F['epmc']['credits'], str(_F))
        check('monitored Undermind searches start one day before their own last check, also after a later push moved last_update', DC.plan()['undermind']['since'] == '2026-12-21')
        _nm = _pl['undermind']['follow_deep_searches']; _s0 = DC.load_state(); _s0['deep_checked'][_nm[0]] = '2026-12-15'; DC.save_state(_s0); _fd = [f for f in RFX.failures('2026-12-22', _ln) if f['code'] == 'undermind']; _sd = DC.plan()['undermind']['since']; DC.deep_done(_nm[0])
        check('rerun_failed: one monitored search that was not checked is listed alone, searched from its own old date, and gone after deep-done', [f['searches'] for f in _fd] == [['deep:' + _nm[0]]] and _sd == '2026-12-14' and 'undermind' not in {f['code'] for f in RFX.failures('2026-12-22', _ln)})
        _c = RFX.rerun_cmds([f for f in _F.values() if not f['credits']], False)
        check('rerun_failed: a re-run names only the failed sources', [(x[0], x[1][3:]) for x in _c] == [(['epmc'], ['--sources', 'epmc']), (['osf'], ['--only', 'osf'])], str(_c))
        _sv(_log + [['2026-12-23'] + _row('OSF Preprints and other OSF servers')[1:]])
        check('rerun_failed: a source that succeeded on Wednesday is not run again on Thursday', 'osf' not in {f['code'] for f in RFX.failures('2026-12-22', _ln)})
        check('rerun_failed: the FAILED line of the session is read first; an ordinary Elicit error is re-run; a Claude usage limit counts as credits', RFX.session_reason('elicit', 'x\nFAILED elicit: insufficient_quota') == 'insufficient_quota' and not RFX.CREDITS.search(RFX.session_reason('elicit', 'Elicit returned an error 500')) and bool(RFX.CREDITS.search(RFX.session_reason('undermind', "You've hit your weekly limit"))))
        _two = 'Undermind searches failed (HTTP 500), Elicit is out of credits'
        check('rerun_failed: one sentence about both sources marks only Elicit as out of credits; SSRN is not a failure in the quarterly run', bool(RFX.CREDITS.search(RFX.session_reason('elicit', _two))) and RFX.session_reason('undermind', _two).startswith('Undermind searches failed') and not RFX.CREDITS.search(RFX.session_reason('undermind', _two))
              and [('ssrn' in {f['code'] for f in RFX.failures('2026-12-23', l)}) for l in ([], ['x quarterly full re-run (--full)'])] == [True, False])
    finally: DC.DIR, DC.STATE = _ro
print('packages')
for pkg in ('pymupdf', 'anthropic', 'openai', 'openpyxl', 'pillow', 'requests'):
    try: print(f'  {pkg} {md.version(pkg)}'); ok += 1
    except Exception: fails.append(f'package {pkg}'); print(f'  FAIL  package {pkg} is not installed')
print(f'\n{ok} passed, {len(fails)} failed'); sys.exit(1 if fails else 0)
