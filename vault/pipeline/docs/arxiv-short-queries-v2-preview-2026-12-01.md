# Preview, version 2: short arXiv queries structured by PICOST (not run; waiting for JP's approval)

Written 2026-12-01. Nothing below has been sent to arXiv or to the pipeline. Version 1 is in `arxiv-short-queries-preview-2026-12-01.md`.

## What changed from version 1, and why
1. **Terms harvested from your yes labels.** I read the titles of the papers you labeled yes (14 in DB 2023+ include, 29 in the Elicit tab, SciCoQA in the Precision sample) plus the 28 seed papers, and added the words they use that version 1 lacked: miscitation, citation quotation, claim verification, AI reviewer, OpenReview, ICLR and NeurIPS reviews, flaws, error identification, research limitations, author checklist, compliance checking, TRIPOD, triage, post-publication review, paper-code alignment, novelty assessment, agentic, multi-agent, generative AI, and the model names Claude, Gemini, Llama and DeepSeek.
2. **Title and abstract fields.** Each term searches `ti:` or `abs:` instead of `all:` (which also matches comments and author fields). This makes each query longer (about 900 to 1,400 characters instead of 360 to 470, still about a third of the old long string).
3. **No outcome block in the specific-task queries (1 to 6).** The comparator and outcome words (benchmark, accuracy, agreement, kappa) are often missing from abstracts, and the embedding screen can rank a larger pool. Queries 7 to 10 (reproducibility, research quality and triage, ethics review, experiment design and causal reasoning) use broader task words, so they keep the outcome block.
4. **Two more categories:** cs.IR and cs.MA (multi-agent) are added to the six of version 1.
5. **More outcome terms** where the block is kept: human evaluation, ground truth, human-AI.
6. **Word endings.** The old phrase searches did not cover forms like "reviewing" or "reviewers". Version 2 adds the plain stems (reviewer, referee, miscitation) as their own terms. I do not know how much stemming the arXiv API does, so this is untested.

## The quick check I ran
This is a check of the query logic on text I already have, not a search of arXiv. I matched each query's terms against the title and abstract of the papers that have both: **49 papers** (your yes-labeled papers and the seed papers whose abstracts I could find).

| Version | Papers that would be found, of 49 |
|---|---|
| Version 1 as run (outcome block in all ten) | 31 |
| Version 2 as drafted (outcome block only in queries 7 to 10) | 47 |
| Version 2 with the outcome block removed everywhere | 47 |
| Version 2 with the outcome block in all ten | 35 |

Version 2 missed: Miscitations in Scientific Papers: Dataset and Detection; When AI Co-Scientists Fail SPOT-a Benchmark for Automated Verification.

Limits of this check:
- Your yes labels come from records our own searches and screen returned, so they favor version 1's vocabulary; real recall on papers we never found is probably lower.
- 23 of the 72 titles had no abstract I could find, so they are left out.
- It does not test arXiv's own matching, stemming, categories or the 2023 date limit.
- I have not run any query on arXiv because the API has refused my requests (403). I will give the hit counts once it answers.

## The ten queries
### Query 1 Peer review, meta-review and reviewer reports

Outcome block: no. Length: 1157 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"peer review" OR abs:"peer review") OR (ti:"paper review" OR abs:"paper review") OR (ti:"manuscript review" OR abs:"manuscript review") OR (ti:"review generation" OR abs:"review generation") OR (ti:"meta-review" OR abs:"meta-review") OR (ti:"AI reviewer" OR abs:"AI reviewer") OR (ti:"automated review" OR abs:"automated review") OR (ti:OpenReview OR abs:OpenReview) OR (ti:"ICLR reviews" OR abs:"ICLR reviews") OR (ti:"NeurIPS reviews" OR abs:"NeurIPS reviews") OR (ti:reviewer OR abs:reviewer) OR (ti:referee OR abs:referee)) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 2 Risk of bias and critical appraisal

Outcome block: no. Length: 1022 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"risk of bias" OR abs:"risk of bias") OR (ti:"critical appraisal" OR abs:"critical appraisal") OR (ti:"quality assessment" OR abs:"quality assessment") OR (ti:"methodological quality" OR abs:"methodological quality") OR (ti:ROBINS OR abs:ROBINS) OR (ti:AMSTAR OR abs:AMSTAR) OR (ti:QUADAS OR abs:QUADAS) OR (ti:"RoB 2" OR abs:"RoB 2") OR (ti:"evidence appraisal" OR abs:"evidence appraisal")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 3 Reporting guidelines and checklists

Outcome block: no. Length: 1097 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"reporting guideline" OR abs:"reporting guideline") OR (ti:CONSORT OR abs:CONSORT) OR (ti:PRISMA OR abs:PRISMA) OR (ti:STROBE OR abs:STROBE) OR (ti:TRIPOD OR abs:TRIPOD) OR (ti:"reporting quality" OR abs:"reporting quality") OR (ti:"reporting completeness" OR abs:"reporting completeness") OR (ti:"author checklist" OR abs:"author checklist") OR (ti:"compliance checking" OR abs:"compliance checking") OR (ti:"adherence to reporting" OR abs:"adherence to reporting")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 4 Errors, flaws and limitations

Outcome block: no. Length: 1153 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"error detection" OR abs:"error detection") OR (ti:"error identification" OR abs:"error identification") OR (ti:flaws OR abs:flaws) OR (ti:"scientific flaws" OR abs:"scientific flaws") OR (ti:"paper weakness" OR abs:"paper weakness") OR (ti:"limitations of research" OR abs:"limitations of research") OR (ti:"research limitations" OR abs:"research limitations") OR (ti:"critical problems" OR abs:"critical problems") OR (ti:"paper-code alignment" OR abs:"paper-code alignment") OR (ti:"paper errors" OR abs:"paper errors")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 5 Citations, miscitations and claim verification

Outcome block: no. Length: 1153 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"citation accuracy" OR abs:"citation accuracy") OR (ti:"citation integrity" OR abs:"citation integrity") OR (ti:miscitation OR abs:miscitation) OR (ti:"citation quotation" OR abs:"citation quotation") OR (ti:"reference error" OR abs:"reference error") OR (ti:"hallucinated reference" OR abs:"hallucinated reference") OR (ti:"claim verification" OR abs:"claim verification") OR (ti:"scientific claim" OR abs:"scientific claim") OR (ti:"citation error" OR abs:"citation error") OR (ti:"self-citation" OR abs:"self-citation")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 6 Novelty assessment

Outcome block: no. Length: 910 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"novelty assessment" OR abs:"novelty assessment") OR (ti:"novelty evaluation" OR abs:"novelty evaluation") OR (ti:"novelty detection" OR abs:"novelty detection") OR (ti:"novelty of research ideas" OR abs:"novelty of research ideas") OR (ti:"paper novelty" OR abs:"paper novelty")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 7 Reproducibility and replicability

Outcome block: yes. Length: 1209 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:reproducibility OR abs:reproducibility) OR (ti:replicability OR abs:replicability) OR (ti:"replication prediction" OR abs:"replication prediction") OR (ti:"predicting replicability" OR abs:"predicting replicability")) AND ((ti:benchmark OR abs:benchmark) OR (ti:"human expert" OR abs:"human expert") OR (ti:"human reviewer" OR abs:"human reviewer") OR (ti:"human evaluation" OR abs:"human evaluation") OR (ti:agreement OR abs:agreement) OR (ti:accuracy OR abs:accuracy) OR (ti:kappa OR abs:kappa) OR (ti:"ground truth" OR abs:"ground truth") OR (ti:"human-AI" OR abs:"human-AI")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 8 Research quality, evaluation and triage

Outcome block: yes. Length: 1399 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"research quality" OR abs:"research quality") OR (ti:"research evaluation" OR abs:"research evaluation") OR (ti:"research assessment" OR abs:"research assessment") OR (ti:"paper evaluation" OR abs:"paper evaluation") OR (ti:"quality score" OR abs:"quality score") OR (ti:triage OR abs:triage) OR (ti:"post-publication review" OR abs:"post-publication review") OR (ti:"paper quality" OR abs:"paper quality")) AND ((ti:benchmark OR abs:benchmark) OR (ti:"human expert" OR abs:"human expert") OR (ti:"human reviewer" OR abs:"human reviewer") OR (ti:"human evaluation" OR abs:"human evaluation") OR (ti:agreement OR abs:agreement) OR (ti:accuracy OR abs:accuracy) OR (ti:kappa OR abs:kappa) OR (ti:"ground truth" OR abs:"ground truth") OR (ti:"human-AI" OR abs:"human-AI")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 9 Ethics review

Outcome block: yes. Length: 1262 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:"institutional review board" OR abs:"institutional review board") OR (ti:"ethics committee" OR abs:"ethics committee") OR (ti:"ethics review" OR abs:"ethics review") OR (ti:"ethical concerns" OR abs:"ethical concerns") OR (ti:"research ethics" OR abs:"research ethics")) AND ((ti:benchmark OR abs:benchmark) OR (ti:"human expert" OR abs:"human expert") OR (ti:"human reviewer" OR abs:"human reviewer") OR (ti:"human evaluation" OR abs:"human evaluation") OR (ti:agreement OR abs:agreement) OR (ti:accuracy OR abs:accuracy) OR (ti:kappa OR abs:kappa) OR (ti:"ground truth" OR abs:"ground truth") OR (ti:"human-AI" OR abs:"human-AI")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 10 Experiment design and causal reasoning

Outcome block: yes. Length: 1214 characters.

`((ti:"large language model" OR abs:"large language model") OR (ti:LLM OR abs:LLM) OR (ti:"GPT-4" OR abs:"GPT-4") OR (ti:ChatGPT OR abs:ChatGPT) OR (ti:"language model" OR abs:"language model") OR (ti:"generative AI" OR abs:"generative AI") OR (ti:"AI-assisted" OR abs:"AI-assisted") OR (ti:"multi-agent" OR abs:"multi-agent") OR (ti:agentic OR abs:agentic) OR (ti:Claude OR abs:Claude) OR (ti:Gemini OR abs:Gemini) OR (ti:Llama OR abs:Llama) OR (ti:DeepSeek OR abs:DeepSeek)) AND ((ti:confounder OR abs:confounder) OR (ti:"experiment design" OR abs:"experiment design") OR (ti:"causal inference" OR abs:"causal inference") OR (ti:"research idea" OR abs:"research idea") OR (ti:hypothesis OR abs:hypothesis)) AND ((ti:benchmark OR abs:benchmark) OR (ti:"human expert" OR abs:"human expert") OR (ti:"human reviewer" OR abs:"human reviewer") OR (ti:"human evaluation" OR abs:"human evaluation") OR (ti:agreement OR abs:agreement) OR (ti:accuracy OR abs:accuracy) OR (ti:kappa OR abs:kappa) OR (ti:"ground truth" OR abs:"ground truth") OR (ti:"human-AI" OR abs:"human-AI")) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

## Running plan, if you approve
Run the ten queries one after the other, 3.1 seconds apart, with date limit 2023-01-01 to the run date. Keep the hit count of each query in the Search log (one row per query, as PRISMA-S asks). Merge the results, remove duplicates against every earlier source with the usual rules (same DOI, same title, or a 92% title match), screen with the two models, and put the new records in one ranked tab like the Europe PMC tab, with the dropped duplicates in a Duplicates tab at the end.

## Decisions for JP
1. Approve, edit or remove each query and each term.
2. Query length: keep `ti:`/`abs:` (precise, longer) or go back to `all:` (about 400 characters each, noisier).
3. Keep the outcome block off in queries 1 to 6, or put it back.
4. Model names (Claude, Gemini, Llama, DeepSeek): keep, or drop because they date quickly and Gemini and Llama can match unrelated papers.
5. The librarian's PRESS review of these strings before the first run.
