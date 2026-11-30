# Review: Sarol-et-al-2024-Assessing-citation-integrity

PDF: Sarol et al. - 2024 - Assessing citation integrity.pdf (9 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [not flagged] For citation context identification, the citance-only baseline achieved 1.00 precision, 0.90 recall, and 0.94 F1, outperforming fine-tuned PubMedBERT (0.97 precision, 0.90 recall, and 0.93 F1). (flags: none)
- **F2** (primary) [agreed by GPT-6.2 Sol] In an additional citation context identification experiment, 5-shot in-context learning with GPT-3.5-turbo achieved 0.89 F1, failing to improve over the citance-only baseline (0.94 F1). (flags: multi_page)
- **F3** (primary) [agreed by GPT-6.2 Sol] For evidence sentence retrieval with BM25 + MonoT5 reranker, full context queries achieved Recall@1 of 0.10, Recall@5 of 0.31, Recall@10 of 0.44, Recall@20 of 0.55, and MRR of 0.33, slightly outperforming ground truth co (flags: multi_page)
- **F4** (primary) [adjudicated: A] Across fine-tuned MultiVerS models using citance as context, micro-F1 ranged from 0.56 to 0.59 and macro-F1 from 0.43 to 0.52; using the top 20 retrieved sentences yielded the best MultiVerS performance (0.59 micro-F1, 0 (flags: multi_page)
- **F5** (primary) [not flagged] Among other MultiVerS evidence retrieval configurations, top 5 retrieved sentences achieved 0.58 micro-F1 and 0.50 macro-F1 (F1: 0.69 ACCURATE, 0.43 NOT_ACCURATE, 0.37 IRRELEVANT), top 10 sentences achieved 0.56 micro-F1 (flags: none)
- **F6** (primary) [adjudicated: A] Few-shot in-context learning with GPT-4 using top 5 retrieved sentences achieved 0.65 micro-F1 and 0.45 macro-F1, outperforming MultiVerS models on ACCURATE (0.80 F1, 0.90 recall) and IRRELEVANT (0.48 F1) citations but s (flags: number_not_in_pdf_text)
- **F7** (primary) [not flagged] Few-shot in-context learning with GPT-3.5-turbo using top 5 retrieved sentences achieved 0.57 micro-F1 and 0.38 macro-F1 (F1: 0.73 ACCURATE, 0.05 NOT_ACCURATE, 0.34 IRRELEVANT), with no statistically significant differen (flags: none)
- **F8** (secondary) [adjudicated: A] In MultiVerS oracle experiments, supplying gold evidence sentences with citance raised performance to 0.73 micro-F1 and 0.75 macro-F1 (F1: 0.79 ACCURATE, 0.52 NOT_ACCURATE, 0.93 IRRELEVANT; 14 and 23 percentage points hi (flags: multi_page)
- **F9** (secondary) [not flagged] In error analysis of model predictions, 63% of predictions were correct when the sentence retriever retrieved at least some gold evidence sentences, compared to 51% when no gold evidence sentence was retrieved. (flags: none)
- **F10** (secondary) [not flagged] Across the first two annotation phases (30 reference articles), average pairwise Cohen's kappa was 0.96 for citation context annotation, improved from 0.20 to 0.37 for evidence sentence annotation, and improved from 0.18 (flags: none)
- **F11** (secondary) [not flagged] Among 3063 annotated citation instances, 1863 (60.82%) were ACCURATE and 1200 (39.18%) contained errors, comprising 552 (18.02%) major errors and 648 (21.16%) minor errors. (flags: none)
- **F12** (tertiary) [not flagged] Among fine-grained error categories in the 3063-citation corpus, major errors comprised 92 CONTRADICT (3.00%), 243 NOT_SUBSTANTIATE (7.93%), and 217 IRRELEVANT (7.08%), while minor errors comprised 38 MISQUOTE (1.24%), 1 (flags: none)
- **F13** (tertiary) [agreed by GPT-6.2 Sol] Across 100 reference articles, 3063 citation instances corresponded to 3420 citation context sentences and 3791 evidence sentences (1.12 context and 1.24 evidence sentences per citation), with a median of 27 citations pe (flags: multi_page)
- **F14** (tertiary) [adjudicated: A] Per paper, the difference between the occurrence of minor and major citation errors was statistically significant (Student's t-test, P = 0.0085). (flags: number_not_in_pdf_text)
- **F15** (tertiary) [agreed by GPT-6.2 Sol] Review articles had slightly fewer citation errors on average than original articles (0.37 vs. 0.4; Student's t-test, P = 0.095, not statistically significant), and a similar average number of error types per paper (0.52 (flags: number_not_in_pdf_text)
