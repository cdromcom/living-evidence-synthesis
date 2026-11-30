# Review: Sarol-et-al-2024-Assessing-citation-integrity

PDF: Sarol et al. - 2024 - Assessing citation integrity.pdf (9 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (tertiary) [agreed by GPT-6.2 Sol] The annotated corpus comprises 100 highly-cited PMC-OA reference articles with 3063 citation instances, 3420 citation context sentences (mean 1.12 per citation), and 3791 evidence sentences (mean 1.24 per citation), with (flags: multi_page)
- **F2** (secondary) [not flagged] Of the 3063 annotated citations, 1863 (60.82%) were ACCURATE and 1200 (39.18%) contained accuracy errors, comprising 552 (18.02%) MAJOR errors (CONTRADICT 92 [3.00%], NOT_SUBSTANTIATE 243 [7.93%], IRRELEVANT 217 [7.08%]) (flags: none)
- **F3** (tertiary) [adjudicated: B] Per paper, there was a statistically significant difference between the occurrence of minor and major citation errors (Student's t-test, P = .0085). (flags: span_not_found)
- **F4** (tertiary) [not flagged] Review articles had fewer citation errors on average than original articles (0.37 versus 0.4), though the difference was not statistically significant (Student's t-test, P = .095), and the average number of error types p (flags: none)
- **F5** (secondary) [agreed by GPT-6.2 Sol] Across the first two annotation phases (30 reference articles), average pairwise Cohen's κ was 0.96 for citation context identification, increased from 0.20 in phase 1 to 0.37 in phase 2 for evidence sentence identificat (flags: span_not_found)
- **F6** (primary) [not flagged] For sentence-level citation context identification, the simple citance baseline achieved 1.00 precision, 0.90 recall, and 0.94 F1, whereas fine-tuned PubMedBERT achieved 0.97 precision, 0.90 recall, and 0.93 F1. (flags: none)
- **F7** (primary) [not flagged] In an additional experiment for citation context identification, 5-shot in-context learning with GPT-3.5-turbo achieved 0.89 F1, failing to improve over the citance baseline (0.94 F1). (flags: none)
- **F8** (primary) [agreed by GPT-6.2 Sol] Evidence sentence retrieval with BM25 (top 60) plus MonoT5 reranker achieved Recall@20 of 0.54 (ground truth context query), 0.53 (citance query), and 0.55 (full context query), with corresponding MRR of 0.31, 0.32, and  (flags: multi_page)
- **F9** (primary) [adjudicated: B] Across five automatic evidence retrieval strategies, fine-tuned MultiVerS achieved 0.56-0.59 micro-F1 and 0.43-0.52 macro-F1, with top-20 BM25+MonoT5 sentences performing best overall (0.59 micro-F1, 0.52 macro-F1; F1 of (flags: multi_page)
- **F10** (secondary) [adjudicated: B] Oracle MultiVerS using gold evidence sentences with the citance achieved 0.73 micro-F1 and 0.75 macro-F1 (14 and 23 percentage points higher than top-20 MultiVerS; F1 of 0.79 ACCURATE, 0.52 NOT_ACCURATE, 0.93 IRRELEVANT) (flags: multi_page, span_not_found)
- **F11** (primary) [not flagged] Four-shot in-context learning with GPT-3.5-turbo-0613 using top-5 retrieved evidence sentences achieved 0.57 micro-F1 and 0.38 macro-F1 (0.73 ACCURATE, 0.05 NOT_ACCURATE, 0.34 IRRELEVANT), and differences from the MultiV (flags: none)
- **F12** (primary) [not flagged] Four-shot in-context learning with GPT-4 using top-5 retrieved sentences achieved the highest non-oracle micro-F1 (0.65), ACCURATE F1 (0.80, 0.90 recall), and IRRELEVANT F1 (0.48), but lagged on NOT_ACCURATE (0.09 F1) an (flags: none)
- **F13** (secondary) [not flagged] In error analysis of model predictions, 63% of citation accuracy predictions were correct when at least some gold evidence sentences were retrieved by the sentence retriever, compared with 51% when no gold evidence sente (flags: none)
