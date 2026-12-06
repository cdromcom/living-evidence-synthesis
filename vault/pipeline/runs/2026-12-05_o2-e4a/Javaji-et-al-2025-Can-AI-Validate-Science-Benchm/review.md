# Review: Javaji-et-al-2025-Can-AI-Validate-Science-Benchm

PDF: Javaji et al. - 2025 - Can AI Validate Science Benchmarking LLMs on Claim Evidence Reasoning in AI Papers.pdf (25 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [agreed by GPT-6.2 Sol] Across all prompting strategies on 100 AI papers, peak claim extraction F1 ranges from 0.48 (Ministral-8B) to 0.59 (Claude 3.5), with GPT-4-Turbo achieving the highest precision (0.66) and Phi-3.5-MoE the highest recall  (flags: multi_page)
- **F2** (primary) [not flagged] Evidence extraction is consistently harder than claim extraction across all six LLMs, with peak evidence F1 ranging from 0.35 (Phi-3.5-MoE) to 0.47 (GPT-4-Turbo), precision from 0.25 to 0.42 (highest for LLaMA-70B), and  (flags: none)
- **F3** (primary) [agreed by GPT-6.2 Sol] Across all six models and three prompting strategies, claim and evidence identification exhibit a precision-recall trade-off with most results below F1 = 0.7, and closed-source models balance precision and recall more co (flags: multi_page)
- **F4** (primary) [agreed by GPT-6.2 Sol] Human annotations have a median claim–evidence distance of 82.0 sentences (IQR 40.0–130.0), whereas LLMs link over longer and more variable distances—especially Claude (mean 90.7–122.2, max 2222–2230), LLaMA (mean 95.1–1 (flags: multi_page, number_not_in_pdf_text)
- **F5** (primary) [NEEDS JP] Compared to Single-Pass, One-by-One prompting boosts retrieved claim–evidence pairs across all executed models—reaching 659 vs 145 for LLaMA (over 4x), 639 vs 250 for Claude, 396 vs 152 for GPT, and 347 vs 294 for Phi—wh (flags: multi_page, number_not_in_pdf_text)
- **F6** (primary) [not flagged] Across document-length buckets (<15k, 15–20k, and >=20k tokens), Single-Pass recall declines steeply with length (e.g., LLaMA drops from ~0.60 to ~0.40), whereas iterative prompting neutralizes or reverses length drops f (flags: none)
- **F7** (primary) [not flagged] Humans prioritize methodological claims (42.1%), followed by empirical (24.2%), comparative (23.6%), theoretical (7.5%), and causal (2.5%), whereas Claude favors comparative (34.2%–37.3%) and empirical (33.8%–37.5%) clai (flags: none)
- **F8** (primary) [not flagged] Humans annotate statistical (25.3%), experimental (23.7%), comparative (20.8%), observational (16.3%), and expert (13.9%) evidence, whereas all six LLMs across all prompting strategies under-represent expert evidence (1. (flags: none)
- **F9** (secondary) [not flagged] CLAIM-BENCH comprises 346 annotations across 100 AI/ML papers under 20 pages curated by 4 PhD students, with 331 unique claims (15 duplicates; mean 3.33, median 3, range 1–8 per paper; mean length 22 words) and 335 uniqu (flags: none)
- **F10** (secondary) [not flagged] On a 30-paper re-annotated validation subset, automated Cohen's kappa (manually validated on 10 papers) reached 0.66 for claims (substantial agreement) and 0.30 for evidence (fair agreement), where evidence sentences mak (flags: none)
- **F11** (secondary) [agreed by GPT-6.2 Sol] Across all models and strategies (overall mean 548.5s after filtering 117 extreme outliers above 1600s), Single-Pass is generally fastest (31s for Claude to 682s for Gemini) and One-by-One is slowest (300s for Ministral  (flags: number_not_in_numbers_list, quote_differs_from_print)
