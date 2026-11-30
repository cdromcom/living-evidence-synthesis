# Review: Sarol-et-al-2024-Assessing-citation-integrity

PDF: Sarol et al. - 2024 - Assessing citation integrity.pdf (9 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [adjudicated: A] Few-shot GPT-4 in-context learning (using citance and top-5 retrieved evidence sentences) achieved the highest non-oracle micro-F1 (0.65), ACCURATE F1 (0.80; recall 0.90), and IRRELEVANT F1 (0.48), differing significantl (flags: number_not_in_pdf_text)
- **F2** (primary) [not flagged] Few-shot GPT-3.5-turbo-0613 in-context learning (using citance and top-5 retrieved evidence sentences) yielded 0.57 micro-F1 and 0.38 macro-F1 (0.73 ACCURATE F1, 0.05 NOT_ACCURATE F1, 0.34 IRRELEVANT F1), with difference (flags: none)
- **F3** (primary) [agreed by GPT-6.2 Sol] Fine-tuned MultiVerS models across five evidence retrieval strategies yielded 0.56–0.59 micro-F1 and 0.43–0.52 macro-F1, with top-20 BM25 + MonoT5 retrieval achieving the highest macro-F1 (0.52) and tying for highest non (flags: multi_page, number_not_in_pdf_text)
- **F4** (primary) [not flagged] For citation context identification, the simple baseline of labeling only the citation sentence (citance) achieved 0.94 F1 (1.00 precision, 0.90 recall), outperforming fine-tuned PubMedBERT (0.93 F1; 0.97 precision, 0.90 (flags: none)
- **F5** (primary) [agreed by GPT-6.2 Sol] Evidence sentence retrieval with BM25 + MonoT5 reranker missed nearly half of annotated evidence sentences even at top-20 retrieval, achieving Recall@20 of 0.54 (ground truth context), 0.53 (citance), and 0.55 (full cont (flags: multi_page)
- **F6** (primary) [not flagged] In an additional citation context identification experiment, 5-shot in-context learning with GPT-3.5-turbo achieved 0.89 F1, failing to improve over the citance-only baseline (0.94 F1). (flags: none)
- **F7** (secondary) [agreed by GPT-6.2 Sol] Average pairwise human inter-annotator agreement across the first 30 reference articles (phases 1 and 2) was high for citation context (Cohen's kappa = 0.96) but low-to-fair for evidence sentence annotation (kappa = 0.20 (flags: span_not_found)
- **F8** (secondary) [adjudicated: A] Oracle MultiVerS models given gold evidence sentences with the citance reached 0.73 micro-F1 and 0.75 macro-F1 (14 and 23 percentage points higher than top-20 automatic retrieval), and adding gold citation contexts furth (flags: multi_page, number_not_in_pdf_text)
- **F9** (secondary) [not flagged] In prediction error analysis, 63% of citation accuracy predictions were correct when the sentence retriever retrieved at least some gold evidence sentences, compared with 51% correct when no gold evidence sentence was re (flags: none)
- **F10** (secondary) [not flagged] Across 3,063 annotated citation instances to 100 highly-cited biomedical reference articles, 60.82% (1,863) were ACCURATE and 39.18% (1,200) contained citation errors, comprising 18.02% (552) major errors and 21.16% (648 (flags: none)
- **F11** (tertiary) [adjudicated: A] Per reference paper, there was a statistically significant difference between the occurrence of minor citation errors (21.16% overall) and major citation errors (18.02% overall) (Student's t-test, P = 0.0085). (flags: number_not_in_pdf_text, span_not_found)
- **F12** (tertiary) [agreed by GPT-6.2 Sol] On average, review articles had fewer citation errors per citation than original articles (0.37 vs 0.40), though this difference was not statistically significant (Student's t-test, P = 0.095), and average error types pe (flags: number_not_in_pdf_text)
