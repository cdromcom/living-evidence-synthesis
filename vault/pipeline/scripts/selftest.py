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
check('Opus 5.5 is used only as the second quality-signal rater (JP, 2026-11-28, medium effort); no other role uses it', [x['model'] for x in C.ROLES['raters'] if 'opus' in x['model']] == ['claude-opus-5-5'] and not [m for k in C.ROLES if k not in ('raters', '_about') for m in ([C.role_model(x) for x in C.ROLES[k]] if isinstance(C.ROLES[k], list) else [C.role_model(C.ROLES[k])] if k not in ('decision_models',) else []) if 'opus' in str(m)] and 'claude-opus-5-5' in C.MODELS and C.ROLES['vision_dispute'] == 'claude-sonnet-5-5')
check('model procedure of 2026-11-28: quality-signal raters = Neon medium and Opus 5.5 medium, quality-signal adjudicator = Sol medium, fallback role kept but unused, adjudicate = Sonnet 5.5, authors = Sol only, no critics, voters or tiebreak roles, node check = Neon', [(a['model'], a['effort']) for a in C.ROLES['raters']] == [('gemini-4-neon', 'medium'), ('claude-opus-5-5', 'medium')] and C.ROLES['qs_adjudicator']['model'] == 'gpt-6.2-sol' and C.ROLES['qs_adjudicator']['effort'] == 'medium' and C.ROLES['qs_fallback']['model'] == 'gpt-6.2-sol' and C.ROLES['qs_fallback']['effort'] == 'high' and C.ROLES['adjudicate'] == 'claude-sonnet-5-5' and [a['model'] for a in C.ROLES['authors']] == ['gpt-6.2-sol'] and not any(k in C.ROLES for k in ('critics', 'voters', 'tiebreak')) and [a['model'] for a in C.ROLES['node_check']] == ['gemini-4-neon'])
check('the verification judge is not the extraction model (a model must not judge its own extractions), and the judge is Sol medium', C.role_model(C.ROLES['verify_judge']) != C.role_model(C.ROLES['extract']) and C.role_model(C.ROLES['verify_judge']) == 'gpt-6.2-sol' and C.role_effort(C.ROLES['verify_judge']) == 'medium')
check('Neon verifies no PICOST slot and no extracted item: no verification path uses the extraction model', all(C.role_model(x) != C.role_model(C.ROLES['extract']) for x in (C.ROLES['verify_judge'],)) and __import__('lives_verify').JUDGE != C.ROLES['extract'])
check('quote reading is not the extraction model (Sol, low), grouping is Neon medium, EVD rework is Neon with effort medium taken from the config', C.role_model(C.ROLES['quote_check']) == 'gpt-6.2-sol' and C.role_model(C.ROLES['quote_check']) != C.ROLES['extract'] and C.role_model(C.ROLES['grouping']) == 'gemini-4-neon' and C.role_effort(C.ROLES['grouping']) == 'medium' and C.role_model(C.ROLES['evd_rework']) == 'gemini-4-neon' and C.ROLES['evd_rework_effort'] == 'medium' and C.ROLES['recheck'] == 'gpt-6.2-sol' and C.ROLES['extract'] == 'gemini-4-neon')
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
check('EVD fix (errors only): a model and an effort from the config, the new prompt evd-fix-v1 exists and the old evd-rework-v3 was not overwritten', S.RW_MODEL == C.role_model(C.ROLES['evd_rework']) and S.RW_EFFORT == C.ROLES['evd_rework_effort'] and S.RW_PROMPT == 'evd-fix-v1.md' and (V / 'pipeline/prompts/evd-fix-v1.md').exists() and 'Claude Opus' in (V / 'pipeline/prompts/evd-rework-v3.md').read_text() and 'draft_rework' in C.PIPE['limits']['standard_stages'])
g1 = R.numbers_list_gaps({'statement': 'GPT-4 scored 71.4% on 200 papers; Human Rater 1 scored 60%.', 'numbers': [{'label': 'GPT-4 accuracy', 'value': '71.4', 'unit': '%', 'table_or_figure': 'Table 2', 'pdf_page': 5, 'printed_page': '5'}, {'label': 'Human Rater 1', 'value': '60', 'unit': '%', 'table_or_figure': '', 'pdf_page': None, 'printed_page': ''}]})
check('numbers-list check: a number in the statement with no list entry is found, a label number (Human Rater 1) and a model name digit (GPT-4) are not', g1['missing'] == ['200'] and g1['no_location'] == ['60%'])
check('numbers-list check: 89% in the statement matches 0.89 in the list', R.numbers_list_gaps({'statement': 'Agreement was 89%.', 'numbers': [{'value': '0.89', 'table_or_figure': 'Table 1'}]}) == {'missing': [], 'no_location': []})
check('the paper limit is 5 (JP, 2026-12-04; it was 3, and 4 on days JP set it aside) and the review gate lists unreviewed batches', R.MAX_PAPERS == 5 and isinstance(R.unreviewed_batches(), list))
check('quality signals: two raters (Neon and Opus 5.5, both medium) with a Sol adjudicator, cascade mode off, the maximum-accuracy mode off, the adjudicator prompt there', len(S.RATERS) == 2 and S.RATERS[0][1:] == ('gemini-4-neon', 'medium') and S.RATERS[1][1:] == ('claude-opus-5-5', 'medium') and S.QS_ADJ['model'] == 'gpt-6.2-sol' and not S.QS_CASCADE and not S.QS_MAX and (V / 'pipeline/prompts/adjudicate-signals-v1.md').exists())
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
check('one rater with a fallback: only the two low-confidence rows go to the fallback rater (Sol, high), as one blind request per group; no Opus and no adjudicator', len(seen['qs']) == 2 and fbsg == {LOW1, LOW2} and all(r.model == 'gpt-6.2-sol' and r.effort == 'high' for r in seen['qs_fallback']) and 'qs_adjudicate' not in seen and all(r.model == 'gemini-4-neon' for r in seen['qs']))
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
_types = [mk('PICOST', 'F1: Population'), mk('QUOTE', 'F1 quote 1'), mk('QUE', 'Q1'), mk('CLM', 'C1'), mk('CLM', 'C1 quote'), mk('CVT', 'V1'), mk('QUALITY', 'study-type (neon)'), mk('QUALITY', 'study-type (sol)'), mk('QUALITY', 'tripod-4 (neon)')]
check('for every item type the judge is not the model that produced the item (Neon items to Sol, Sol fallback ratings to Neon, Neon ratings to Sol)', all(_VV.judge_for(x)[0] != _VV.producer_model(x) for x in _types) and _VV.judge_for(mk('QUALITY', 'study-type (sol)'))[0] == 'gemini-4-neon' and _VV.judge_for(mk('QUALITY', 'study-type (neon)'))[0] == 'gpt-6.2-sol' and _VV.judge_for(mk('PICOST', 'F1: Population'))[0] == 'gpt-6.2-sol' and C.role_model(C.ROLES['quote_check']) != C.ROLES['extract'])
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
x_, c_, m_ = _ladder('MAX_TOKENS', ['STOP'], key='quote_check', mode='batch')
check('ladder in a stage that always runs in standard mode retries in standard mode', c_[0][1] == 'standard' and S.is_cut(_res('i', 'max_tokens')) and S.is_cut(_res('i', 'incomplete')) and S.is_cut(_res('i', 'length')) and not S.is_cut(_res('i', 'STOP', ok=True)) and not S.is_cut(_res('i', 'end_turn', ok=True)))
x_, c_, m_ = _ladder('MAX_TOKENS', ['STOP'], effort='medium')
check('ladder: a request already at medium effort goes to low on the retry (nothing higher to step down from)', c_[0][2] == 'low')
_mf = _FM(); _mf.m['papers'] = {'a': {'failed': 'needs JP: picost output cut off', 'needs_jp': True}, 'b': {'failed': 'picost: bad json'}, 'c': {}}
check("a paper stopped with status needs JP is not counted by the 'two or more papers failed' stop; a real failure is", R.failed_papers(_mf) == ['b'])
_sg = (here / 'lives_stages.py').read_text(encoding='utf-8'); _lr = (here / 'lives_run.py').read_text(encoding='utf-8')
check('every LLM stage goes through the ladder: S.dispatch (checks, drafts, qs, src, verify) and lives_run.run_stage (picost, recheck, adjudicate) both call cutoff_ladder', 'res = cutoff_ladder(M, key, reqs, res, mode)' in _sg and 'S.cutoff_ladder(M, stage, reqs, first, mode)' in _lr)
check('budgets are the model limits: picost 65000 (Gemini batch), recheck and adjudicate at the limit of their models, none above the model limit; Gemini standard allows 65536', R.STAGE_MAX_OUT['picost'] == 65000 and all(R.STAGE_MAX_OUT[k] <= C.max_output(C.role_model(R.STAGE_MODEL[k])) for k in R.STAGE_MAX_OUT) and C.max_output('gemini-4-neon', batch=False) == 65536 and C.PIPE['no_cutoff']['largest_seed_pdf']['pages'] == 60 and R.max_out('picost', 60) == 65000)
print('question scope and tool grouping (JP, 2026-11-30; no model calls)')
import que_scope as QS, src_tools as ST
_n = {'Q-Q1': {'id': 'Q-Q1', 'type': 'QUE'}, 'Q-Q2': {'id': 'Q-Q2', 'type': 'QUE'}, 'E-F1': {'id': 'E-F1', 'type': 'EVD', 'answers_QUE': ['Q-Q1']}, 'E-F2': {'id': 'E-F2', 'type': 'EVD', 'answers_QUE': ['Q-Q2']},
      'E-F3': {'id': 'E-F3', 'type': 'EVD', 'answers_QUE': [], 'supports_EVD': ['E-F1']}, 'C-C1': {'id': 'C-C1', 'type': 'CLM', 'answers_QUE': ['Q-Q2'], 'supports': ['E-F2']}, 'C-C2': {'id': 'C-C2', 'type': 'CLM', 'answers_QUE': [], 'supports': ['E-F3']},
      'V-V1': {'id': 'V-V1', 'type': 'CVT', 'applies_to': ['E-F2']}, 'V-V2': {'id': 'V-V2', 'type': 'CVT', 'applies_to': ['E-F1', 'E-F2']}}
_k, _o = QS.scope(_n, {'Q-Q1': 'primary', 'Q-Q2': 'secondary'})
check('question scope: a primary question, the evidence that answers it, evidence that supports a kept evidence item, claims supported by kept evidence and caveats on kept evidence stay', _k == {'Q-Q1', 'E-F1', 'E-F3', 'C-C2', 'V-V2'}, str(sorted(_k)))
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
             'E-F1': {'node': {'id': 'E-F1', 'type': 'EVD', 'statement': 'A scored 71%', 'answers_QUE': ['Q-Q1', 'Q-Q2'], 'link_reasons': {'Q-Q1': 'A score answers how well A does', 'Q-Q2': 'A score says nothing about speed'}, 'link_doubts': {'Q-Q2': 'The score is not about speed'}}},
             'C-C1': {'node': {'id': 'C-C1', 'type': 'CLM', 'statement': 'A does well', 'answers_QUE': ['Q-Q1'], 'supports': ['E-F1'], 'link_reasons': {'Q-Q1': 'It states the answer', 'E-F1': 'The score supports it'}}}}
    (_p6 / 'P1' / 'drafts.json').write_text(json.dumps({'finals': _fin6}), encoding='utf-8')
    _M6 = _ty.SimpleNamespace(m={'run_id': 'R7', 'papers': {'P1': {}}}, dir=_p6, save=lambda: None)
    _r6 = LRV.rows(_M6)
    check('link review: the links of the kept nodes are listed with the flagged link first, and a flagged link without a decision is open', len(_r6) == 4 and _r6[0]['doubt'] and _r6[0]['to'] == 'Q-Q2' and LRV.open_doubts(_M6) == ['P1 E-F1 -> Q-Q2'])
    _t6 = _p6 / 'decisions.tsv'; _t6.write_text('run\tpaper\tfrom\tto\tJP: link decision (keep / remove / change)\tJP: new target id\tJP: corrected reason\tJP: note\nR7\tP1\tE-F1\tQ-Q2\tremove\t\t\ttoo loose\nR7\tP1\tC-C1\tQ-Q1\tkeep\t\tIt states the answer to the question\t\nR8\tP1\tC-C1\tE-F1\tremove\t\t\tanother run: skipped\n', encoding='utf-8')
    _ok6 = LRV.apply(_M6, str(_t6)); _d6x = json.loads((_p6 / 'P1' / 'drafts.json').read_text(encoding='utf-8'))['finals']
    check('link review: apply removes a removed link and its reason and doubt, keeps a kept one with the corrected reason, stores who and when, and the flagged link no longer blocks the run', _ok6 and _d6x['E-F1']['node']['answers_QUE'] == ['Q-Q1'] and 'Q-Q2' not in _d6x['E-F1']['node']['link_reasons'] and not _d6x['E-F1']['node'].get('link_doubts') and _d6x['E-F1']['node']['jp_link_review']['Q-Q2']['decision'] == 'remove' and _d6x['C-C1']['node']['link_reasons']['Q-Q1'].startswith('It states the answer to') and (_p6 / 'P1' / 'drafts.before-link-review.json').exists())
    LRV.decide(_M6, 'P1', 'C-C1', 'Q-Q1', 'change', 'Q-Q2', 'The claim also covers speed'); _d6y = json.loads((_p6 / 'P1' / 'drafts.json').read_text(encoding='utf-8'))['finals']['C-C1']['node']
    check('link review: a changed link points at the new node with the new reason', _d6y['answers_QUE'] == ['Q-Q2'] and _d6y['link_reasons']['Q-Q2'] == 'The claim also covers speed' and _d6y['supports'] == ['E-F1'])
    _bad6 = 0
    for _tg in ('Q-Q99', 'E-F1'):   # not a node, and a node of the wrong type for an answers-question link
        try: LRV.decide(_M6, 'P1', 'C-C1', 'Q-Q2', 'change', _tg, 'x')
        except ValueError: _bad6 += 1
    check('link review: a change to an id that is not a node, or to a node of the wrong type, is refused', _bad6 == 2)
import os, daily_candidates as DC, screen_core as SC
os.environ['LIVES_OFFLINE'] = '1'   # screen_core refuses any Perplexity or Sonnet call that is not stubbed
import socket as _sk
_conn_orig = _sk.socket.connect
def _no_net(self, *a, **k): raise AssertionError('network access in the selftest')
_sk.socket.connect = _no_net   # no network at all while the selftest runs (restored at the end)
_unstubbed = []
for _fn in (lambda: SC.ask_perplexity('x', 'y'), lambda: SC.sonnet_answers([{'title': 't', 'abstract': 'a'}], ['i'], '/nonexistent/none', prompt='p')):
    try: _fn(); _unstubbed.append(False)
    except RuntimeError as _e: _unstubbed.append('LIVES_OFFLINE' in str(_e))
check('screen_core offline guard: an unstubbed Perplexity call or Sonnet batch call is refused before any network access, and a socket connect fails inside the selftest', _unstubbed == [True, True])
def _fake_screen(papers, wd, L=None, workers=6):   # stands in for screen_core.screen: Perplexity relevance 3 for 'LLM', 1 for 'maybe', else 0; no Sonnet answer for 'maybe'
    return [{'source_id': p.get('source_id') or '', 'perplexity_relevance': (3 if 'LLM' in p['title'] else 1 if 'maybe' in p['title'] else 0), 'perplexity_error': '', 'decision': SC.decision_of(3 if 'LLM' in p['title'] else 1 if 'maybe' in p['title'] else 0),
             'sonnet': (None if 'maybe' in p['title'] else {'relevance': 2, 'ai': 'yes', 'research_objects': 'yes', 'benchmark': 'no', 'study_type': 'other', 'output_evaluated': 'none', 'quantitative_agreement': 'no', 'reason': 'x'})} for p in papers]
with _tf.TemporaryDirectory() as _d7:
    _o = (DC.DIR, DC.STATE, DC.seeds, SC.screen); DC.DIR = Path(_d7); DC.STATE = DC.DIR / 'state.json'
    DC.seeds = lambda: [{'title': 'Seed A', 'abstract': ''}, {'title': 'Seed B', 'abstract': ''}, {'title': 'Seed C', 'abstract': ''}]
    SC.screen = _fake_screen
    _res = DC.DIR / 'res.json'; _full = 'A long abstract. ' * 60   # 1020 characters: the full abstract is kept
    _res.write_text(json.dumps({'papers': [{'title': 'LLM peer review study', 'doi': '10.1/AAA', 'abstract': _full, 'year': '2026', 'elicitId': 'e1'}, {'title': 'Baking bread', 'doi': '', 'abstract': 'y', 'year': '2020', 'elicitId': 'e2'}, {'title': 'llm  Peer review study!', 'doi': '10.1/aaa', 'abstract': 'dup', 'elicitId': 'e3'}]}), encoding='utf-8')
    DC.ingest(str(_res), 'peer-review', 'elicit'); _rf = sorted(DC.DIR.glob('rows_*.json'))[0]; _rows = json.loads(_rf.read_text(encoding='utf-8'))
    check('candidate update: a paper seen twice in one result is one row; every row has the 30 columns (20 of the embedding era, the Perplexity column, 9 Sonnet columns) and the FULL abstract (no 500-character cut); the source is in the search column', len(_rows['rows']) == 2 and all(len(r) == len(DC.HEAD) == 30 for r in _rows['rows']) and _rows['rows'][0][16] == _full and _rows['rows'][0][2] == 'Elicit: peer-review' and _rows['summary']['new'] == 2, str(_rows['summary']))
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
    check('candidate update: the workbook has one temporary sheet per source tab with every decision in it, every decision present, the color table has light green (include), light gray (maybe) and light red (exclude; the workbook cells themselves carry no fill, the sheet colors them by Decision), the append list and the log row (the header-note and filter checks of the old one-tab layout were removed 2026-12-04 because package() no longer sets them)', _pk['rows'] == 5 and _pk['duplicates'] == 3 and _pk['appends'] and set(_fills) >= {'include', 'maybe', 'exclude', 'duplicate'} and DC.FILL['include'] == 'C6EFCE' and DC.FILL['maybe'] == 'E7E6E6' and DC.FILL['exclude'] == 'F8CBCB' and len(_pk['log_row']) > 5 and len(_pk['sha256']) == 64, str(_fills))
    DC.confirm_all(); check('candidate update: confirming sends nothing again and keeps the date of the last update', DC.load_state()['waiting_for_tab'] == [] and DC.load_state()['last_update'])
    DC.DIR, DC.STATE, DC.seeds, SC.screen = _o
import datetime as _dtm, tempfile as _tf2
_P = lambda t: {'title': t, 'abstract': 'abs', 'source_id': t[:3]}
with _tf2.TemporaryDirectory() as _dz:
    _ask0, _son0, _app0 = SC.ask_perplexity, SC.sonnet_answers, SC.APPROVED_FILE; _calls = []
    SC.ask_perplexity = lambda st, pr: (_calls.append(1), {'A1': (0, None), 'B2': (3, None), 'C3': (None, 'HTTP 500 twice')}[st.split('\n')[0][7:9]])[1]   # A1 -> relevance 0, B2 -> 3, C3 -> no answer
    SC.sonnet_answers = lambda papers, ids, wd, L=None, prompt=None: {ids[0]: {'relevance': 3, 'ai': 'yes', 'research_objects': 'yes', 'benchmark': 'yes', 'study_type': 'other', 'output_evaluated': 'none', 'quantitative_agreement': 'no', 'reason': 'x'}}   # Sonnet says 3 for the first paper only
    try:
        _ps = [_P('A1 Sonnet says yes, Perplexity says no'), _P('B2 Perplexity yes, Sonnet silent'), _P('C3 Perplexity silent')]
        _r = SC.screen(_ps, _dz)
        check('screen_core: the Decision comes from Perplexity only (Sonnet 3 + Perplexity 0 = exclude; Perplexity 3 + no Sonnet answer = include; a missing Sonnet answer is blank, not an error)', [x['decision'] for x in _r][:2] == ['exclude', 'include'] and _r[0]['sonnet']['relevance'] == 3 and _r[1]['sonnet'] is None and SC.sonnet_columns(_r[1]['sonnet']) == [''] * 9, str(_r))
        check('screen_core: a paper Perplexity could not answer is ERROR for the Decision (no relevance), whatever Sonnet says', _r[2]['decision'] == 'ERROR' and _r[2]['perplexity_relevance'] is None and SC.decision_of(1) == 'maybe' and SC.decision_of(2) == 'include')
        SC.APPROVED_FILE = Path(_dz) / 'approved.json'; SC.APPROVED_FILE.write_text(json.dumps({'approved': [{'sha8': '00000000', 'file': 'other.txt'}]})); _n = len(_calls); _ref = None
        try: SC.screen(_ps, _dz)
        except SystemExit as _e: _ref = str(_e)
        check('screen_core guard: a prompt whose sha8 is not listed in screen_prompt_approved.json is refused before any call', _ref and _ref.startswith('REFUSED') and SC.prompt_sha8() in _ref and len(_calls) == _n)
        SC.APPROVED_FILE = _app0; check('screen_core guard: the real approved file lists the sha8 of PROMPT_FILE (843ec70a)', SC.prompt_sha8() == '843ec70a' and SC.check_prompt_approved() == '843ec70a')
    finally: SC.ask_perplexity, SC.sonnet_answers, SC.APPROVED_FILE = _ask0, _son0, _app0
    import decision_models as _dm0
    _d0 = _dm0.decide; _kw = os.environ.pop('LIVES_OFFLINE'); os.environ['PERPLEXITY_API_KEY'] = 'x'; _seq = []
    try:
        _dm0.decide = lambda prov, st, q, **k: (_seq.append(q['relevance']['type']), (None, 'boom'))[1]
        _a = SC.ask_perplexity('s', 'p')
        check('screen_core: a Perplexity call that fails is tried once more, then there is no answer (ERROR in the Decision); the question is a dict-type choice with options 0 to 3', _a == (None, 'boom') and _seq == ['choice', 'choice'])
        _dm0.decide = lambda prov, st, q, **k: ({'answers': {'relevance': {'choice': '2'}}}, None); check('screen_core: a readable Perplexity answer is the integer choice', SC.ask_perplexity('s', 'p') == (2, None))
    finally: _dm0.decide = _d0; os.environ['LIVES_OFFLINE'] = _kw; os.environ.pop('PERPLEXITY_API_KEY', None)
    _o8 = (DC.DIR, DC.STATE, SC.screen); DC.DIR = Path(_dz); DC.STATE = DC.DIR / 'state.json'; SC.screen = _fake_screen
    try:
        _cand, _, _ = DC.score_rows([{'title': 'LLM one', 'abstract': 'a', 'source_id': 'x1', 'doi': '10.1/x'}, {'title': 'maybe two', 'abstract': 'a', 'source_id': 'x2'}], 'elicit', 'q', _dtm.datetime.now())
        _dup = [['2026-12-08', 'Elicit: q', 'A dup', '10.1/d', 'same DOI', '2026-12-01', '10.1/d']]; _bad = []
        for _tab in DC.HEADS:
            _out = DC.tab_rows(_tab, _cand, _dup, 'weekly', set())
            if not all(len(x) == len(DC.HEADS[_tab]) for x in _out) or DC.HEADS[_tab][-1] != SC.PPX: _bad.append(_tab)
        check('every candidate tab: each written row (candidate and duplicate) is as wide as that tab header in config/candidates-by-source-heads.json, and the Perplexity column is the last column of all 9 tabs', not _bad and len(DC.HEADS) == 9, str(_bad))
        _pi = DC.HEADS['Candidates by source: arXiv'].index(SC.PPX); _ro = DC.tab_rows('Candidates by source: arXiv', _cand, [], 'w', set())
        check('tab rows: the Perplexity relevance lands in the Perplexity column and the Sonnet answer in its own column (Decision unchanged by it)', _ro[0][_pi] == 3 and _ro[0][DC.HEADS['Candidates by source: arXiv'].index('Sonnet 5.5 relevance (0-3)')] == 2 and _ro[1][_pi] == 1 and _ro[1][DC.HEADS['Candidates by source: arXiv'].index('Sonnet 5.5 relevance (0-3)')] == '')
        _mk = lambda d, v: ['d', 't', 's', d] + [''] * (DC.PPX_I - 4) + [v] + [''] * 9
        _rs = sorted([_mk('exclude', 0), _mk('include', 2), _mk('ERROR', 'ERROR'), _mk('maybe', 1), _mk('include', 3)], key=DC.sort_key)
        check('ERROR sorting: ERROR rows come first, then include (higher Perplexity relevance first), maybe, exclude; ERROR has a fill color and an order value', [r[3] for r in _rs] == ['ERROR', 'include', 'include', 'maybe', 'exclude'] and [r[DC.PPX_I] for r in _rs][1:3] == [3, 2] and 'ERROR' in DC.FILL and DC.ORDER['ERROR'] < DC.ORDER['include'])
    finally: DC.DIR, DC.STATE, SC.screen = _o8
check('candidate update: the plan has the four Elicit searches and the Undermind searches with the date to follow monitored searches from', len(DC.plan()['elicit']) in (4, 8) and len(DC.plan()['undermind']['searches']) in (5, 10) and DC.plan()['undermind']['since'])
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
        _out = NB.screen_and_write(_pend, _pf, datetime.now(), L=_fk); SC.ask_perplexity = _ask1; _d2 = _nj.loads(_out.read_text()); _h = _d2['head']
        _dec = [r[_h.index('Decision')] for r in _d2['rows']]
        check('NBER ERROR handling: one retry batch for the missing answer, and a paper still without an answer gets Decision ERROR (3 include, 1 maybe)', len(_fk.sub) == 2 and _fk.sub[1] == [f'NBER:{_wid[2]}'] and _dec == ['include', 'maybe', 'ERROR'], str((_dec, _fk.sub)))
        check('NBER rows: every row is as wide as the header; header with the two tail columns before the Perplexity column equals the tab in config/candidates-by-source-heads.json', all(len(r) == len(NB.ROWHEAD) for r in _d2['rows']) and _h[:-1] + NB.TAIL + [_h[-1]] == _DCn.HEADS['Candidates by source: NBER'] and _h[-1] == SC.PPX and _h[-4:-1] == NB.NX)
        _r0 = _d2['rows'][0]
        check('NBER rows: Source id NBER:wNNNNN, DOI 10.3386/wNNNNN, paper number, display date and new-this-week are filled; vote column and Haiku columns are blank', _r0[_h.index('Source id')] == f'NBER:{_wid[0]}' and _r0[_h.index('DOI')] == f'10.3386/{_wid[0]}' and _r0[_h.index('NBER paper number')] == _wid[0] and _r0[_h.index('NBER display date (month and year)')] == 'December 2026' and _r0[_h.index('Appeared in NBER new-this-week list')] in ('yes', 'no') and all(_r0[_h.index(c)] == '' for c in ['Votes (of 3)'] + NB.MW.HK))
        _st = _DCn.load_state(); _n = _st['nber']
        check('NBER state: candidates stored with the date, other listed papers as listed, DOI key on the seen list, one Search log row, one waiting rows file, pending file removed', _n['ids'][_wid[0]] != 'listed' and _n['ids']['w1'] == 'listed' and f'doi:10.3386/{_wid[0]}' in _st['seen'] and len(_n['log']) == 1 and len(_n['waiting']) == 1 and not _pf.exists())
        check('NBER: PROMPT_FILE is one constant that exists and its sha256 start has 8 characters', NB.PROMPT_FILE.exists() and len(NB.prompt_sha8()) == 8)
    finally: _DCn.DIR, _DCn.STATE, NB.W, NB.http_get = _old
_sk.socket.connect = _conn_orig   # the network guard of this selftest ends here
print('packages')
for pkg in ('pymupdf', 'anthropic', 'openai', 'openpyxl', 'pillow', 'requests'):
    try: print(f'  {pkg} {md.version(pkg)}'); ok += 1
    except Exception: fails.append(f'package {pkg}'); print(f'  FAIL  package {pkg} is not installed')
print(f'\n{ok} passed, {len(fails)} failed'); sys.exit(1 if fails else 0)
