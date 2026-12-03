# Preview, version 3: arXiv queries in sequence, PICOST structure, `all:` field (not run; waiting for JP's approval)

Written 2026-12-01. Nothing here has been sent to arXiv or to the pipeline. Versions 1 and 2 are in `arxiv-short-queries-preview-2026-12-01.md` and `arxiv-short-queries-v2-preview-2026-12-01.md`.

## What changed from version 2
- **Field:** every term searches `all:` again, as you asked (authors often leave key words out of the title and abstract, and `all:` also covers the other metadata). Each query is back to about 600 to 900 characters.
- **Your approval of the version 2 fixes** is built in: terms harvested from your yes labels, no outcome block in the specific-task queries, cs.IR and cs.MA added to the categories.
- **Terms harvested from the 27 seed papers** (below) are added, and one query (11) is new.

## Term harvest from the 27 seed papers
- **Papers:** the 27 pilot seed papers. The 28th PDF in the vault (`Supp Mat - Wrightson et al 2025.pdf`) is a supplement and is left out. One thing I found: the screening code that builds the seed set still counts 28, because its supplement filter looks for the word "supplement" and this file says "Supp Mat". It also builds the seeds from the PDF file names, so the embedding models saw only seed titles, with no abstracts.
- **Text used:** the title plus the abstract section, which I extracted from the first two pages of each PDF with a rule (the text after the word "Abstract" up to the introduction or keywords; for 1 paper no "Abstract" heading was found and I used the first 2,200 characters). I did not check the extracted abstracts one by one. The PDFs and the extracted text stay on this computer, not in the repository.
- **Method:** I counted the words and two- and three-word phrases that appear in at least 5 (single words) or 3 (phrases) of the 27 papers and are not already covered by a query term.

| Phrase (papers of 27) | Decision | Why |
|---|---|---|
| artificial intelligence (6) | Added to the technology block | Several seeds say "artificial intelligence" and never "LLM" |
| AI-generated (3) | Added to the technology block | Appears in seeds about AI-written reviews |
| randomized controlled trial(s) (3) | New query 11, with the outcome block | Three seeds benchmark trial-report checking (reporting quality, risk of bias) |
| systematic review(s) (4) | Query 11, with the outcome block | Seeds that appraise systematic reviews; alone it would match thousands of unrelated papers |
| feedback (7), "feedback on research papers" | Added to query 1 | A seed title uses it for review-like output |
| F1 score (3), sensitivity, specificity | Back in the outcome block | Version 2 dropped them; seeds report them |
| review process (4), human peer (3) | Not added | Covered by "peer review" and "human reviewer" |
| machine learning (3), tool(s) (6), models (16), performance (8), dataset (8), open access (4), publicly available (3), time-consuming (3), fine-tuned (3) | Not added | Too general; they would add many unrelated papers |
| potential to assist (3) | Not added | One seed title phrase |

**48 of the 112 terms in version 3 appear in none of the 27 seeds** (matched in title plus abstract, with simple word endings): agentic, kappa, human-AI, sensitivity, manuscript review, AI reviewer, ICLR reviews, NeurIPS reviews, referee, critical appraisal, methodological quality, RoB 2, STROBE, TRIPOD, author checklist, compliance checking, adherence to reporting, error detection, error identification, flaws, scientific flaws, paper weakness, limitations of research, paper-code alignment, paper errors, miscitation, hallucinated reference, claim verification, scientific claim, citation error, self-citation, novelty detection, novelty of research ideas, replicability, replication prediction, predicting replicability, research assessment, paper evaluation, triage, post-publication review, paper quality, ethics committee, ethics review, ethical concerns, research ethics, hypothesis, prediction model study, diagnostic accuracy study. Most came from your yes labels, not from the seeds, so I kept them. Under PRESS item 4 a librarian may ask which of these earn their place; the seed-paper test will show.

## PRESS review of the version 2 and version 3 strategies
This is my own grading against the six domains of the PRESS 2015 guideline (McGowan et al.), written from memory without looking the guideline up today. It is a draft for the UMD librarian, not a review by one. "Not verified" means a test on the real arXiv API is still needed, and the API has refused my requests so far.

| PRESS domain | Version 2 (`ti:` and `abs:`) | Version 3 (`all:`) | What would change the grade |
|---|---|---|---|
| 1. Translation of the research question | Partly met. The blocks follow PICOST (technology, task, comparator and outcomes, timing, fields), but the Population block (research reports) is left out on purpose | Partly met. Same, plus the trial and systematic-review query and the terms from the seeds | The seed-paper test; a librarian's view on leaving out the Population block |
| 2. Boolean and proximity operators | Met in design: OR inside blocks, AND between blocks, parentheses around every block. arXiv has no proximity operator, so none is used | Met in design, same | A syntax test on the API (domain 5) |
| 3. Subject headings | Not applicable: arXiv has no controlled vocabulary. Eight arXiv categories act as a subject filter | Not applicable, same | None |
| 4. Text word searching | Partly met. Synonyms, acronyms and model names are covered; plural and "-ing" forms, hyphen variants and spelling variants are not systematically covered | Partly met. Same, plus the seed terms; `all:` also finds terms outside the abstract | A test of arXiv's word-ending handling; deciding which of the 48 zero-seed terms to keep |
| 5. Spelling, syntax and line numbers | Not verified. I generated the strings by program, so typos are unlikely, but I have not run them | Not verified, same | A test run of each query on the API |
| 6. Limits and filters | Partly met. Dates from 2023-01-01 and 8 categories. The categories may drop relevant papers (for example stat, cs.SE, q-bio); the filter is not validated | Partly met, same | Checking how many seed and yes-labeled papers fall outside the 8 categories |

Reporting items (PRISMA-S) the run will record: each query exactly as run, the platform (arXiv API), the run date, the date limit, the hit count of each query, and the order of the queries.

## The eleven queries
### Query 1 Peer review, meta-review and reviewer reports

Outcome block: no. Length: 763 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"peer review" OR all:"paper review" OR all:"manuscript review" OR all:"review generation" OR all:"meta-review" OR all:"AI reviewer" OR all:"automated review" OR all:OpenReview OR all:"ICLR reviews" OR all:"NeurIPS reviews" OR all:reviewer OR all:referee OR all:"feedback on research papers" OR all:"reviewer feedback") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 2 Risk of bias and critical appraisal

Outcome block: no. Length: 633 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"risk of bias" OR all:"critical appraisal" OR all:"quality assessment" OR all:"methodological quality" OR all:ROBINS OR all:AMSTAR OR all:QUADAS OR all:"RoB 2" OR all:"evidence appraisal") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 3 Reporting guidelines and checklists

Outcome block: no. Length: 670 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"reporting guideline" OR all:CONSORT OR all:PRISMA OR all:STROBE OR all:TRIPOD OR all:"reporting quality" OR all:"reporting completeness" OR all:"author checklist" OR all:"compliance checking" OR all:"adherence to reporting") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 4 Errors, flaws and limitations

Outcome block: no. Length: 698 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"error detection" OR all:"error identification" OR all:flaws OR all:"scientific flaws" OR all:"paper weakness" OR all:"limitations of research" OR all:"research limitations" OR all:"critical problems" OR all:"paper-code alignment" OR all:"paper errors") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 5 Citations, miscitations and claim verification

Outcome block: no. Length: 698 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"citation accuracy" OR all:"citation integrity" OR all:miscitation OR all:"citation quotation" OR all:"reference error" OR all:"hallucinated reference" OR all:"claim verification" OR all:"scientific claim" OR all:"citation error" OR all:"self-citation") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 6 Novelty assessment

Outcome block: no. Length: 579 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"novelty assessment" OR all:"novelty evaluation" OR all:"novelty detection" OR all:"novelty of research ideas" OR all:"paper novelty") AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 7 Reproducibility and replicability

Outcome block: yes. Length: 782 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:reproducibility OR all:replicability OR all:"replication prediction" OR all:"predicting replicability") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 8 Research quality, evaluation and triage

Outcome block: yes. Length: 875 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"research quality" OR all:"research evaluation" OR all:"research assessment" OR all:"paper evaluation" OR all:"quality score" OR all:triage OR all:"post-publication review" OR all:"paper quality") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 9 Ethics review

Outcome block: yes. Length: 808 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"institutional review board" OR all:"ethics committee" OR all:"ethics review" OR all:"ethical concerns" OR all:"research ethics") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 10 Experiment design and causal reasoning

Outcome block: yes. Length: 784 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:confounder OR all:"experiment design" OR all:"causal inference" OR all:"research idea" OR all:hypothesis) AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

### Query 11 Trial and systematic-review appraisal

Outcome block: yes. Length: 834 characters.

`(all:"large language model" OR all:LLM OR all:"GPT-4" OR all:ChatGPT OR all:"language model" OR all:"generative AI" OR all:"AI-assisted" OR all:"multi-agent" OR all:agentic OR all:Claude OR all:Gemini OR all:Llama OR all:DeepSeek OR all:"artificial intelligence" OR all:"AI-generated") AND (all:"randomized controlled trial" OR all:"clinical trial report" OR all:"systematic review" OR all:"prediction model study" OR all:"diagnostic accuracy study") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:"human evaluation" OR all:agreement OR all:accuracy OR all:kappa OR all:"ground truth" OR all:"human-AI" OR all:"F1 score" OR all:sensitivity OR all:specificity) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC OR cat:cs.IR OR cat:cs.MA) AND submittedDate:[20230101 TO <run date>]`

## What comes next, if you approve
1. **Seed-paper test.** Check each query against the 27 seed papers, first as a logic check on their title and abstract, then on the arXiv API (the seeds on arXiv should come back) once the API answers. I will report which seeds each query finds and which it misses.
2. Revise the terms from the test, then show you the final strings.
3. Run the search in sequence, 3.1 seconds apart, then merge and de-duplicate with the usual rules.

## Decisions for JP
1. Approve, edit or remove each query and each term. Query 11 is new.
2. Keep the model names (Claude, Gemini, Llama, DeepSeek) or drop them.
3. Drop the terms that match none of the 27 seeds, or keep them until the test.
4. Who sends this to the UMD librarian for the PRESS review, and when (before or after the seed-paper test).
