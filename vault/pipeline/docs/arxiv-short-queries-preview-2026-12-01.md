# Preview: short arXiv queries structured by PICOST (not run; waiting for JP's approval)

Written 2026-12-01. Nothing below has been sent to the pipeline. The long arXiv string (about 3,000 characters, 21 categories, 50 evaluation-task terms) found 3,873 records on 2026-12-01 but was never fetched.

## Idea
Run ten short queries one after the other (3.1 seconds apart, as the arXiv API requires), each built from the same PICOST pieces, then merge the results and remove duplicates with the normal pipeline (same DOI, same title, or a title match of 92% or more; also against every earlier source). Each query is about 360 to 470 characters instead of about 3,000.

## How the PICOST pieces map to the query parts
| PICOST element | Where it appears in each query | Terms |
|---|---|---|
| Population (research reports) | Not in the query (it lowers recall, as in the long strings); the task phrases name the report types where it helps (paper review, manuscript review) | |
| Intervention, part 1: AI technology | Same block in all ten queries | large language model, LLM, GPT, ChatGPT, language model |
| Intervention, part 2: evaluation task | The block that changes: one block per query | see the ten queries below |
| Comparator and Outcomes | Same block in all ten queries | benchmark, human expert, human reviewer, agreement, accuracy, kappa |
| Study design (benchmarking experiment) | Carried by the benchmark term in the Comparator and Outcomes block | benchmark |
| Timing | Date limit in every query | submitted 2023-01-01 to the day of the run |
| Fields | arXiv categories, six instead of 21 | cs.CL, cs.AI, cs.DL, cs.LG, cs.CY, cs.HC |

All terms search the arXiv field `all:` (title, abstract and other metadata), as the long string did.

## The ten queries
### Query 1 Peer review and meta-review

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"peer review" OR all:"paper review" OR all:"manuscript review" OR all:"review generation" OR all:"meta-review") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(444 characters)

### Query 2 Risk of bias and critical appraisal

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"risk of bias" OR all:"critical appraisal" OR all:"quality assessment" OR all:ROBINS OR all:AMSTAR OR all:QUADAS) AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(446 characters)

### Query 3 Reporting guideline compliance

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"reporting guideline" OR all:CONSORT OR all:PRISMA OR all:STROBE OR all:"reporting quality" OR all:"reporting completeness") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(457 characters)

### Query 4 Error, limitation and claim checking

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"error detection" OR all:"scientific claim" OR all:"limitations of research" OR all:"paper weakness" OR all:"verification of scientific") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(470 characters)

### Query 5 Citation and reference accuracy

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"citation accuracy" OR all:"citation integrity" OR all:"reference error" OR all:"hallucinated reference") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(438 characters)

### Query 6 Novelty and research ideas

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:novelty OR all:"research idea") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(364 characters)

### Query 7 Reproducibility and replicability

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:reproducibility OR all:replicability) AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(370 characters)

### Query 8 Research quality and evaluation

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"research quality" OR all:"research evaluation" OR all:"research assessment" OR all:"quality score") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(433 characters)

### Query 9 Ethics review

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:"institutional review board" OR all:"ethics committee" OR all:"ethical concerns") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(414 characters)

### Query 10 Confounders and experiment design

`(all:"large language model" OR all:LLM OR all:GPT OR all:ChatGPT OR all:"language model") AND (all:confounder OR all:"experiment design" OR all:"causal inference") AND (all:benchmark OR all:"human expert" OR all:"human reviewer" OR all:agreement OR all:accuracy OR all:kappa) AND (cat:cs.CL OR cat:cs.AI OR cat:cs.DL OR cat:cs.LG OR cat:cs.CY OR cat:cs.HC) AND submittedDate:[20230101 TO 20261201]`

(397 characters)

## What is different from the long string
- Six categories instead of 21. Dropped: cs.IR, cs.MA, cs.SE, cs.SI, cs.DB, cs.CV, stat.ML, stat.ME, stat.AP, stat.OT, econ.EM, econ.GN, physics.soc-ph, q-bio.QM, q-bio.OT. Tell me which of these to put back.
- The technology block is shorter: five terms instead of 22 (dropped Claude, Gemini, Llama, chatbot, BERT, SciBERT, NLP, AI agent, multi-agent, reasoning model, AI-assisted, AI-generated, generative AI, pretrained language model).
- The Comparator and Outcomes block is shorter: six terms instead of 22.
- Query 10 (confounders, experiment design, causal inference) is the noisiest; I would drop it first if you want fewer.

## What I could not check
I wanted the hit count of each query before you read them, but the arXiv API returned HTTP 403 Forbidden to every request from this computer at about 22:55 on 2026-12-01, including a one-term test query (`all:kappa`). Yesterday's count query worked. This may be a temporary block after a burst of requests. I did not retry in a loop. The counts will be added once the API answers.

## Decisions for JP
1. Approve, edit or remove each of the ten queries.
2. Which dropped categories and technology terms to put back.
3. The date limit is 2023-01-01, as you set for all searches (the protocol eligibility text still says 2020).
