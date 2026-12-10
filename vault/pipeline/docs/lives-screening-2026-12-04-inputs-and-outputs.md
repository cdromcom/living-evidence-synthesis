# LIVES-DP, 2026-12-04: inputs and outputs to consult

Written for JP so the prompts and decisions of the day are in one local file. Prompts and search strings below are copied from the files on disk (not retyped); the decision list and results are my summary of the day and say where they come from. Costs are estimates unless marked measured.

## 1. JP decisions of the day (summary of JP's messages, not verbatim)

- Extraction frame is PIRD-OT (Population, Index test, Reference test, Diagnosis of interest, Outcome, Timeframe), per finding; extract model Gemini 4 Neon; the overarching RQ may be PIRD-OT but JP reviews the wording first (`overarching-rq.json` untouched).
- Screening, new runs only: a PIRD-OT screening prompt is used: v1 (hash c55c520d) was approved, then JP found it too permissive, so v2 (hash f81dab15) was approved by JP on 2026-12-05, and the current text is v4 (hash 5c92a023, approved by JP on 2026-12-09; its Population list no longer names peer review reports, citations or references); Sonnet 5.5 (batch API) decides; if a run's estimated Sonnet cost is over $10, Perplexity decides that run. Older records and in-progress runs are not re-screened (TODO for 2027: try PIRD-OT on older records). The six PIRD-OT slots get columns only on new tabs.
- v2 of the prompt (section 4) waits for JP's approval; the first version is section 3.
- Eligibility: all research proposals (grant and student), ethics-review materials and student coursework are excluded; theses and dissertations are included.
- Sources: NBER weekly each Tuesday (1 request per second), all 2023+ papers backfilled; PsyArXiv, OSF, Crossref, bioRxiv, medRxiv, HAL and Zenodo (own tab) weekly; arXiv no longer weekly (one-time snapshot done, OpenAlex covers it); SSRN via Crossref prefix 10.2139; DBLP title-only; IEEE key to be added to `.env`; ACM skipped; Semantic Scholar tested.
- Weekly overlap 28 days (was 14), a record counts if either date is in the window, quarterly full re-run on the first Tuesday of January, April, July and October. Zenodo kept subtypes: article, preprint, dissertation, conference paper (working papers and no-subtype records: decision pending).
- Batch size n = 5 papers per batch. Subscriptions: Elicit Pro $49 per month, Undermind Pro $20 per month (academic rates).
- Memory note: very long classification tasks that are preliminary or exploratory use Haiku 5.5 first (to save money), other models adaptively later.
- Recall check (items 1 and 2) started; a second rater will join later.

## 2. Outputs of the day

### NBER (all 2023+)
Tab "Candidates by source: NBER (all 2023+)" (gid 690276573), 5,277 papers: include 9, maybe 44, exclude 5,224, ERROR 0. New 5,013 papers: include 1, maybe 17. Sonnet batch cost $8.91 (measured from batch usage). Run 16:16 to 20:27. Tab: https://docs.google.com/spreadsheets/d/1-HYOPTTPEb67lKQMMCco2hplE_DNNLs4_XGpRq1JChs/edit#gid=690276573

### Zenodo (8,017 existing matches, screened once with the 12-04 prompt)
Tab "Candidates by source: Zenodo" (gid 930356069): include 88, maybe 1,274, exclude 4,707, ERROR 7, duplicate 1,941. Cost about $10.4 (estimate). JP's review: the Sonnet-3 papers included scoping-review title and abstract screening, benchmarks of screening tools, taxonomy and a teaching paper; "See Something, Say Something?" is on target. This is why v2 was drafted.

### Recall sample
Tab "Recall sample (blind) 2026-12-04" (gid 468494592), 446 records (Zenodo plus NBER first run), labelling columns empty. Scripts: `recall_sample.py`, `recall_estimate.py`.

### Perplexity on the older tabs
Stopped at 10,335 of 26,674 records (about $0.21 measured from token usage), then JP restarted it for the rest with the old prompt (843ec70a); it writes only the Perplexity column of the older tabs. Results and per-tab counts were not reported when this file was written.

### PIRD-OT screening code (adopted)
`screen_core.py`: Sonnet decides, $10 guard with Perplexity fallback, six slots to `pird.jsonl`. 30-record NBER test: 0 parse failures, $0.0908 (measured, $0.00303 per record); 26 of 30 decisions equal the old Perplexity decision.

### Cost sheet
Tab "Weekly screening cost" in the lives-hackathon sheet (gid 20261204): https://docs.google.com/spreadsheets/d/1MGfw3A5-yjIGBl-WnWq6xBuR9cdokM8o2IpnqNR9Y_s/edit#gid=20261204

### Report page
Zenodo and preprint-server work (artifact, private): https://claude.ai/artifact/4aJyyeoAgvFvRipR3N4Vo1

### Pending
v2 prompt approval; Zenodo filter (keep working papers and no-subtype records?); which new-source routes to turn on; older-tab Perplexity run results; the six PIRD-OT hover notes on new tabs; Search log row of the first NBER run; recall sample decision after the Perplexity run.

## 3. First PIRD-OT prompt, v1, superseded (hash c55c520d, file config/screen_prompt_pirdot_candidate_2026-12-04.txt)

```text

Review question: experiments that benchmark AI-assisted research evaluation. A paper is eligible when it studies AI systems (large language models, fine-tuned or pretrained language models from 2023 onward, agents) that evaluate research outputs (abstracts, preprints, manuscripts, published papers, theses and dissertations, peer review, citations or references), and compare them with human experts or another reference standard using quantitative agreement or accuracy measures. The report itself should be a preprint, a journal article, a conference paper, a thesis or a dissertation. Not eligible: AI evaluation of research proposals of any kind (grant, funding, facility or student proposals), of ethics-review materials (documents submitted to an institutional review board or ethics committee), and of student coursework (student essays, course reports, assignments). Theses and dissertations are not coursework: they are eligible.

Only the title and the abstract are given. Work in two steps and use only what the title and the abstract say.

Step 1. Extract the study in six slots (PIRD-OT). Write each slot as one short plain phrase of at most 25 words, or "Not reported" when the title and the abstract do not say. Never fill a slot with plausible detail.
P (Population): the research outputs the AI was run on (for example "1,200 manuscripts from economics journals"), with size, field and year when stated.
I (Index test): the AI system under test, with model names and versions as given.
R (Reference test): what the AI output is compared with (human experts, reviewer scores, editorial decisions, inserted errors, another model).
D (Diagnosis of interest): the defect, attribute or judgement the AI is meant to detect or make.
O (Outcome): the outcomes the abstract reports, chosen from accuracy (correct, F1, precision, recall, error rates), consistency (correlation, agreement, kappa), time or cost, each with the measure and value when given, for example "consistency: Spearman 0.45". Write "none" when no outcome is reported.
T (Timeframe): the study period and the dates or versions of the models.

Step 2. Decide the relevance from the slots.
3 = likely eligible: I is an AI system, P is a research output (not a proposal, ethics-review material or student coursework), R is a human or other reference standard, and O reports a quantitative accuracy or consistency measure.
2 = possible: I and P fit, and R or O is missing or unclear in the abstract.
1 = unlikely: I and P fit but the study has no reference standard or outcome (for example a tool or opinion paper), or it is off topic in one slot.
0 = clearly not eligible: no AI system, P is not a research output, or P is a proposal, ethics-review material or student coursework.
When you are unsure between two relevance levels, give the higher one (a missed eligible paper costs more than an extra paper to read).

Reply with one JSON object only, with these keys:
P, I, R, D, O, T: as in Step 1.
relevance: 0, 1, 2 or 3 from Step 2.
ai: does the paper study or use an AI system, language model or agent? yes, no or unclear.
research_objects: does the AI evaluate, review, score, check or assess research outputs or scholarly documents (not patient care, student essays, chatbot answers or general text)? yes, no or unclear.
benchmark: does the paper compare with human experts or any other reference standard, or report a benchmark, agreement or accuracy? yes, no or unclear.
study_type: one of "evaluation experiment", "tool or method", "benchmark dataset", "survey or review", "opinion or position", "other".
output_evaluated: what kind of research output the AI evaluates (for example "manuscript", "abstract", "peer review", "citation", "code", "none").
quantitative_agreement: does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard? yes, no or unclear.
reason: one sentence of at most 25 words that names the slots behind the relevance.

Example: {"P":"Manuscripts submitted to one conference, size not reported","I":"GPT-4 reviewer agent","R":"Not reported","D":"Manuscript weaknesses","O":"none","T":"Not reported","relevance":2,"ai":"yes","research_objects":"yes","benchmark":"unclear","study_type":"tool or method","output_evaluated":"manuscript","quantitative_agreement":"no","reason":"I and P fit, but R and O are not reported in the abstract."}
```

## 4. PIRD-OT prompt v2 (hash f81dab15, approved 2026-12-05; replaced on 2026-12-09 by v4, hash 5c92a023, in config/screen_prompt_pirdot_2026-12-04.txt and config/screen_prompt_pirdot_v4_candidate_2026-12-09.txt; the text quoted below is v2, and v4 differs in the Population list and in two Diagnosis examples)

```text

Review question: experiments that benchmark AI-assisted research evaluation. A paper is eligible when it studies AI systems (large language models, fine-tuned or pretrained language models from 2023 onward, agents) that judge the quality, validity or correctness of research outputs (abstracts, preprints, manuscripts, published papers, theses and dissertations, peer review reports, citations or references), and compare those judgements with human experts or another reference standard using quantitative agreement or accuracy measures. Judging quality means, for example: writing or scoring a peer review, finding errors or flaws, assessing risk of bias or methodological rigor, checking adherence to a reporting guideline, verifying citations or claims, assessing novelty, predicting replicability, or scoring or ranking papers by quality. The report itself should be a preprint, a journal article, a conference paper, a thesis or a dissertation.

Not eligible, give relevance 0:
- AI used to find, screen, select or rank records for a literature review (title and abstract screening, search, reading lists, study selection for systematic or scoping reviews), even when it is compared with human screeners.
- AI used to extract data or metadata from papers, to summarise or classify them, to code studies, or to build taxonomies or databases, unless the abstract says the AI judges the quality, validity or correctness of the papers.
- AI evaluation of research proposals of any kind (grant, funding, facility or student proposals), of ethics-review materials (documents submitted to an institutional review board or ethics committee), and of student coursework (student essays, course reports, assignments), and AI used for teaching or education.
- Papers that study how well an AI generates text, citations or answers without judging research outputs, and AI that only supports writing or discovery.
Theses and dissertations are not coursework: they are eligible.

Only the title and the abstract are given. Work in two steps and use only what the title and the abstract say.

Step 1. Extract the study in six slots (PIRD-OT). Write each slot as one short plain phrase of at most 25 words, or "Not reported" when the title and the abstract do not say. Never fill a slot with plausible detail.
P (Population): the research outputs the AI was run on (for example "1,200 manuscripts from economics journals"), with size, field and year when stated.
I (Index test): the AI system under test, with model names and versions as given.
R (Reference test): what the AI output is compared with (human experts, reviewer scores, editorial decisions, inserted errors, another model).
D (Diagnosis of interest): the quality, validity or correctness judgement the AI makes about the research outputs (for example "errors in math proofs", "risk of bias", "review quality"). If the AI instead finds, screens, extracts from or summarises papers, write that task here.
O (Outcome): the outcomes the abstract reports, chosen from accuracy (correct, F1, precision, recall, error rates), consistency (correlation, agreement, kappa), time or cost, each with the measure and value when given, for example "consistency: Spearman 0.45". Write "none" when no outcome is reported.
T (Timeframe): the study period and the dates or versions of the models.

Step 2. Decide the relevance from the slots.
3 = likely eligible: I is an AI system, P is a research output, D is a quality, validity or correctness judgement (not finding, screening, extracting or summarising), R is a human or other reference standard, and O reports a quantitative accuracy or consistency measure.
2 = possible: I, P and D fit, and R or O is missing or unclear in the abstract.
1 = unlikely: I and P fit but the study has no reference standard or outcome (for example a tool or opinion paper), or one slot is off topic.
0 = clearly not eligible: no AI system, P is not a research output, D is finding, screening, extracting, summarising or coding (see the not eligible list), or P is a proposal, ethics-review material, student coursework or teaching material.
When you are unsure between two relevance levels for a paper whose D is a quality judgement, give the higher one (a missed eligible paper costs more than an extra paper to read). Do not apply this rule when D is one of the not eligible tasks.

Reply with one JSON object only, with these keys:
P, I, R, D, O, T: as in Step 1.
relevance: 0, 1, 2 or 3 from Step 2.
ai: does the paper study or use an AI system, language model or agent? yes, no or unclear.
research_objects: does the AI evaluate, review, score, check or assess the quality of research outputs or scholarly documents (not literature screening, data extraction, patient care, student essays, chatbot answers or general text)? yes, no or unclear.
benchmark: does the paper compare with human experts or any other reference standard, or report a benchmark, agreement or accuracy? yes, no or unclear.
study_type: one of "evaluation experiment", "tool or method", "benchmark dataset", "survey or review", "opinion or position", "other".
output_evaluated: what kind of research output the AI evaluates (for example "manuscript", "abstract", "peer review", "citation", "code", "none").
quantitative_agreement: does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard? yes, no or unclear.
reason: one sentence of at most 25 words that names the slots behind the relevance.

Example: {"P":"Manuscripts submitted to one conference, size not reported","I":"GPT-4 reviewer agent","R":"Not reported","D":"Manuscript weaknesses","O":"none","T":"Not reported","relevance":2,"ai":"yes","research_objects":"yes","benchmark":"unclear","study_type":"tool or method","output_evaluated":"manuscript","quantitative_agreement":"no","reason":"I, P and D fit, but R and O are not reported in the abstract."}
```

## 5. Earlier approved prompt (used for older runs, hash 843ec70a, file config/screen_prompt_2026-12-04.txt)

```text

Review question: experiments that benchmark AI-assisted research evaluation. A paper is eligible when it studies AI systems (large language models, fine-tuned or pretrained language models from 2023 onward, agents) that evaluate research outputs (abstracts, preprints, manuscripts, published papers, theses and dissertations, peer review, citations or references), and compare them with human experts or another reference standard using quantitative agreement or accuracy measures. The report itself should be a preprint, a journal article, a conference paper, a thesis or a dissertation. Not eligible: AI evaluation of research proposals of any kind (grant, funding, facility or student proposals), of ethics-review materials (documents submitted to an institutional review board or ethics committee), and of student coursework (student essays, course reports, assignments). Theses and dissertations are not coursework: they are eligible.

Only the title and the abstract are given. Judge from them; use unclear when they do not say. Reply with one JSON object only, with these keys:
relevance: 0 = clearly not eligible, 1 = unlikely, 2 = possible, 3 = likely eligible. Give 0 to a paper whose AI evaluates research proposals, ethics-review materials or student coursework. When you are unsure between two relevance levels, give the higher one (a missed eligible paper costs more than an extra paper to read).

ai: does the paper study or use an AI system, language model or agent? yes, no or unclear.

research_objects: does the AI evaluate, review, score, check or assess research outputs or scholarly documents (not patient care, student essays, chatbot answers or general text)? yes, no or unclear.

benchmark: does the paper compare with human experts or any other reference standard, or report a benchmark, agreement or accuracy? yes, no or unclear.
study_type: one of "evaluation experiment" (an AI evaluator compared with humans or a reference standard), "tool or method" (a new system, with or without an evaluation), "benchmark dataset", "survey or review", "opinion or position", "other".

output_evaluated: what kind of research output the AI evaluates (for example "manuscript", "abstract", "peer review", "citation", "code", "none").

quantitative_agreement: does the abstract report a quantitative agreement or accuracy measure against humans or a reference standard? yes, no or unclear.

reason: one sentence of at most 25 words that says why you chose the relevance.

Example: {"relevance":2,"ai":"yes","research_objects":"yes","benchmark":"unclear","study_type":"tool or method","output_evaluated":"manuscript","quantitative_agreement":"no","reason":"Builds a reviewer agent for manuscripts but the abstract reports no human comparison."}
```

## 6. Search strings (the 11 Boolean v4 queries, scripts/v4_queries.json)

Each query is AI block AND topic block (queries 7, 8, 10 and 11 add a third block). Applied to title and abstract (plus OSF tags); whole words or phrases, hyphens and spaces alike, endings s, es, ing, ed, er, ers; from 2023-01-01. Raw strings below are the arXiv form (the category block and the date are dropped for the other routes).


**1 Peer review, meta-review and reviewer reports**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"peer review" OR all:"paper review" OR all:"manuscript review" OR all:"review generation" OR all:"meta-review" OR all:"AI reviewer" OR all:"automated review" OR all:OpenReview OR all:"ICLR reviews" OR all:"NeurIPS reviews" OR all:reviewer OR all:referee OR all:"feedback on research papers" OR all:"reviewer feedback") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**2 Risk of bias and critical appraisal**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"risk of bias" OR all:"critical appraisal" OR all:"quality assessment" OR all:"methodological quality" OR all:ROBINS OR all:AMSTAR OR all:QUADAS OR all:"RoB 2" OR all:"evidence appraisal") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**3 Reporting guidelines and checklists**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"reporting guideline" OR all:CONSORT OR all:PRISMA OR all:STROBE OR all:TRIPOD OR all:"reporting quality" OR all:"reporting completeness" OR all:"author checklist" OR all:"compliance checking" OR all:"adherence to reporting") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**4 Errors, flaws and limitations**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"error detection" OR all:"error identification" OR all:flaws OR all:"scientific flaws" OR all:"paper weakness" OR all:"limitations of research" OR all:"research limitations" OR all:"critical problems" OR all:"paper-code alignment" OR all:"paper errors" OR all:"verification of scientific") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**5 Citations, miscitations and claim verification**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"citation accuracy" OR all:"citation integrity" OR all:miscitation OR all:"citation quotation" OR all:"reference error" OR all:"hallucinated reference" OR all:"claim verification" OR all:"scientific claim" OR all:"citation error" OR all:"self-citation") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**6 Novelty assessment**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"novelty assessment" OR all:"novelty evaluation" OR all:"novelty detection" OR all:"novelty of research ideas" OR all:"paper novelty") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**7 Reproducibility and replicability**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:reproducibility OR all:replicability OR all:"replication prediction" OR all:"predicting replicability") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**8 Research quality, evaluation and triage**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"research quality" OR all:"research evaluation" OR all:"research assessment" OR all:"paper evaluation" OR all:"quality score" OR all:triage OR all:"post-publication review" OR all:"paper quality") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**9 Ethics review**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"institutional review board" OR all:"ethics committee" OR all:"ethics review" OR all:"ethical concerns" OR all:"research ethics" OR all:IRB) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**10 Experiment design and causal reasoning**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:confounder OR all:"experiment design" OR all:"causal inference" OR all:"research idea" OR all:hypothesis) AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

**11 Trial and systematic-review appraisal**

```text
(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"randomized controlled trial" OR all:"clinical trial report" OR all:"systematic review" OR all:"prediction model study" OR all:"diagnostic accuracy study") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]
```

Route-specific syntax (from the agent reports; not re-verified here): OSF `https://api.osf.io/v2/preprints/?filter[provider]=<id>&filter[date_published][gte]=<since>&page[size]=100`; Crossref `filter=prefix:<P>,from-posted-date:<since>` (prefixes 10.31223, 10.31224, 10.26434, 10.36227, 10.14293, 10.20944, 10.21203, 10.22541, and 10.2139 for SSRN with `from-created-date`); bioRxiv and medRxiv `https://api.biorxiv.org/details/<server>/<since>/<today>/<cursor>`; HAL Solr with `fq=submittedDate_tdate` or `producedDate_s`; Zenodo `created:[<since> TO <today>]` with type publication; Semantic Scholar bulk search with groups joined by ` + `, terms by ` | `.

## 7. Other prompts and files

- Full-text extraction prompt: `pipeline/prompts/pird-ot-v1.md` (run by `pird_extract.py`, dry run only).
- Weekly session prompt: `pipeline/prompts/daily-candidates-v1.md`.
- Decisions file for agents: `/private/tmp/claude-501/-Users-ppatel/cd57cdae-0add-4dd1-a5df-51fae6fcddf8/scratchpad/decisions_2026-12-04.md`.
- Log: `pipeline/logs/Log.md`; open items: `TODO-JP.md`.
