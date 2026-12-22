#!/usr/bin/env python3
"""Decision (PIRD-based): the include / maybe / exclude rule that follows from the PIRD-OT extraction (JP, 2026-12-09: PIRD is the algorithm that sets the decision).

Two criteria decide (JP, 2026-12-09):
  1. BENCHMARK: the paper reports at least one benchmarking experiment: an AI system is the index test (I), it is compared with a human or other reference standard (R), and a quantitative outcome is reported (O).
  2. OBJECT: the thing the AI evaluates (P) is a scholarly research report (abstract, preprint, manuscript, journal article, conference paper, thesis, published trial or study report) and nothing else.
The judgement itself (D) must be a quality, validity or correctness judgement, not finding, screening, extracting or summarising papers.

Inputs are the PIRD-OT prompt's keys (screen_core.KEYS): ai, research_objects, benchmark, quantitative_agreement, output_evaluated, study_type, and the slots R and O when present.
  include = ai yes AND research_objects yes AND object is a research report AND benchmark yes AND quantitative_agreement yes
  maybe   = ai yes AND research_objects yes AND object is a research report (or unclear) AND a benchmark is not ruled out (benchmark or quantitative_agreement yes or unclear, and neither slot R nor slot O says "Not reported" when both are present and both missing)
  exclude = everything else
decide(...) returns (decision, basis) where basis is a short plain sentence that names which criterion failed or passed, so JP can check each decision.
  python3 pird_decision.py selftest
"""
import re, sys

REPORT = re.compile(r'manuscript|abstract|preprint|\bpapers?\b|article|thesis|theses|dissertation|journal|conference|research report|scientific report|publication|\bstudies\b|\bstudy\b|trial report|rct report|randomi[sz]ed (controlled )?trial|systematic review|meta-analys', re.I)
NOT_REPORT = re.compile(r'deep[- ]research|machine-generated|ai-generated|llm-generated|proposal|grant|student|essay|coursework|code|proof|pull request|patent|video|translation|webpage|web page|radiology|rebuttal|hypothes|idea|protocol|citation|reference list|claim|patient|chatbot|answer|dataset|data set|image|slides|news|tweet|policy|syllabus|exam', re.I)


def is_report(obj):
    """'yes' when the evaluated object is a scholarly research report, 'no' when it is something else, 'unclear' when the text does not say."""
    o = (obj or '').strip().lower()
    if o in ('', 'none', 'unclear', 'not reported', 'n/a'): return 'unclear' if o in ('unclear',) else 'no'
    rep, bad = bool(REPORT.search(o)), bool(NOT_REPORT.search(o))
    if rep and not bad: return 'yes'
    if rep and bad:   # a mixed text such as 'published papers (data extraction)' or 'preprint (human-written peer review)': the report words decide unless the bad word is the thing judged
        return 'yes' if re.match(r'^(published |full-text )?(papers?|manuscripts?|preprints?|abstracts?|articles?|journal articles?|studies|research papers?|trial reports?)\b', o) and not re.search(r'proposal|student|essay|code|proof|patent|video', o) else 'no'
    if re.search(r'citation|reference|quotation|scientific claims?|replicab|reproducib', o) and not re.search(r'proposal|student|essay|code|proof|patent|video|chatbot', o): return 'part'   # a part of a scholarly report (its citations, its claims, its replicability): JP rated such papers yes before the narrower rule, so they are never excluded on this criterion alone but never included either
    return 'no'   # a peer review report alone, code, proofs, plans, data and so on are not scholarly research reports


def _yn(x):
    x = (x or '').strip().lower()
    return x if x in ('yes', 'no', 'unclear') else 'unclear' if x else 'no'


def decide(ai, research_objects, benchmark, quantitative_agreement, output_evaluated, study_type='', slot_r='', slot_o=''):
    ai, ro, bm, qa = _yn(ai), _yn(research_objects), _yn(benchmark), _yn(quantitative_agreement); obj = is_report(output_evaluated)
    st = (study_type or '').strip().lower()
    why = f"AI system: {ai}; judges quality of research outputs: {ro}; object evaluated ({(output_evaluated or 'none')[:40]}): research report {obj}; benchmark against humans or reference: {bm}; quantitative agreement: {qa}"
    if ai != 'yes': return 'exclude', 'No AI system under test. ' + why
    if ro != 'yes': return 'exclude', 'The AI does not judge the quality, validity or correctness of research outputs. ' + why
    if obj == 'no': return 'exclude', 'The object evaluated is not a scholarly research report. ' + why
    if obj == 'part': return ('maybe', 'The object evaluated is a part of a research report (citations, claims or replicability); a Human Expert decides. ' + why) if (bm != 'no' or qa != 'no') else ('exclude', 'Part of a research report with no benchmark. ' + why)
    if st in ('survey or review', 'opinion or position') and bm != 'yes': return 'exclude', 'Survey, review or opinion without a benchmark. ' + why
    if bm == 'yes' and qa == 'yes' and obj == 'yes': return 'include', 'Benchmarking experiment on scholarly research reports. ' + why
    if bm == 'no' and qa == 'no': return 'exclude', 'No benchmarking experiment (no reference standard, no quantitative outcome). ' + why
    r_missing = (slot_r or '').strip().lower() in ('not reported', ''); o_missing = (slot_o or '').strip().lower() in ('not reported', 'none', '')
    if slot_r != '' and slot_o != '' and r_missing and o_missing and bm != 'yes' and qa != 'yes': return 'exclude', 'Reference test and outcome not reported. ' + why
    return 'maybe', 'Fits the object and the judgement, but the benchmark or the object is not clear from the abstract. ' + why


def decide_row(r):
    """The two tab cells [Decision (PIRD-based), PIRD decision basis] of one screen() result r (keys 'sonnet' and 'pird'); ERROR when Sonnet gave no answer."""
    z = r.get('sonnet') or r.get('first') or r.get('haiku'); s = r.get('pird') or {}   # Sonnet 5.6 decides since 2026-12-21 (result['first']); Haiku 5.5 from 2026-12-17
    if not z and str(r.get('decider')).startswith('perplexity'): return ['', 'Not run: Perplexity Decider 1.3 screened this row and does not extract PIRD.']   # JP, 2026-12-15
    if not z: return ['ERROR', f"No {'Haiku' if r.get('decider') == 'haiku' else 'first-pass' if r.get('decider') == 'first' else 'Sonnet'} answer, so no PIRD extraction for this row."]
    return list(decide(z.get('ai'), z.get('research_objects'), z.get('benchmark'), z.get('quantitative_agreement'), z.get('output_evaluated'), z.get('study_type'), s.get('R', ''), s.get('O', '')))


def selftest():
    assert decide('yes', 'yes', 'yes', 'yes', 'manuscript')[0] == 'include'
    assert decide('yes', 'yes', 'yes', 'yes', 'code')[0] == 'exclude'
    assert decide('yes', 'yes', 'yes', 'yes', 'peer review')[0] == 'exclude'
    assert decide('yes', 'yes', 'yes', 'unclear', 'abstract')[0] == 'maybe'
    assert decide('yes', 'yes', 'no', 'no', 'manuscript')[0] == 'exclude'
    assert decide('no', 'yes', 'yes', 'yes', 'manuscript')[0] == 'exclude'
    assert decide('yes', 'no', 'yes', 'yes', 'manuscript')[0] == 'exclude'
    assert decide('yes', 'yes', 'yes', 'yes', 'mathematical proof')[0] == 'exclude'
    assert decide('yes', 'yes', 'yes', 'yes', 'grant proposal')[0] == 'exclude'
    assert is_report('published papers (data extraction for systematic review)') == 'yes'
    print('selftest ok')


if __name__ == '__main__':
    if sys.argv[1:] == ['selftest']: selftest()
    else: print(__doc__)
