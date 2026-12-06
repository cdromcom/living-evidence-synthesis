# Review: Chen-et-al-2025-AutoReporter-Development-and-val

PDF: Chen et al. - 2025 - AutoReporter Development and validation of an LLM-based tool for automated research reporting.pdf (17 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (secondary) [not flagged] On the CONSORT Validate split (n=20) across 8 prompt and RAG combinations, no retrieval outperformed BM25S and hybrid retrieval and matched contextual retrieval for gpt-o3-mini, while gpt-4o-mini showed no accuracy diffe (flags: none)
- **F2** (secondary) [not flagged] On the CONSORT Validate split (n=20), no retrieval had the highest cost but the lowest run-time for gpt-o3-mini, whereas contextual and hybrid retrieval were more resource-intensive than no retrieval or BM25S for gpt-4o- (flags: none)
- **F3** (secondary) [agreed by GPT-6.2 Sol] Evaluation on CONSORT Validate (n=20) and CONSORT Test (n=20) showed no differences in accuracy, precision, or recall between splits, and zero-shot remained non-inferior to few-shot on both CONSORT Test (n=20) and SPIRIT (flags: multi_page, span_not_found)
- **F4** (primary) [agreed by GPT-6.2 Sol] On CONSORT Test (n=20) with zero-shot, no-retrieval prompting, o3-mini achieved 90.090% accuracy, 91.211% macro precision, 86.156% macro recall, and 87.342% macro F1, comparable to o1 (91.650% accuracy, 92.742% macro pre (flags: multi_page)
- **F5** (secondary) [agreed by GPT-6.2 Sol] On CONSORT Test (n=20) with zero-shot, no-retrieval prompting, o3-mini averaged 617.259 seconds and 0.676 USD per article, compared with 868.741 seconds and 5.721 USD for o1, 405.529 seconds and 1.217 USD for GPT-4o, and (flags: multi_page)
- **F6** (primary) [agreed by GPT-6.2 Sol] On SPIRIT Test (n=20) with zero-shot, no-retrieval prompting, o3-mini achieved 92.071% accuracy, 92.853% macro precision, 90.839% macro recall, and 91.077% macro F1, outperforming o1 (90.336% accuracy, 89.155% macro F1), (flags: multi_page)
- **F7** (secondary) [agreed by GPT-6.2 Sol] On SPIRIT Test (n=20) with zero-shot, no-retrieval prompting, o3-mini averaged 544.512 seconds and 0.653 USD per article, compared with 884.151 seconds and 5.710 USD for o1, 391.346 seconds and 1.164 USD for GPT-4o, and  (flags: multi_page)
- **F8** (primary) [not flagged] On the BenchReport benchmark (10 systematic reviews, 506 articles, 10,710 human ratings across 10 reporting guidelines), AutoReporter achieved an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and mac (flags: none)
- **F9** (primary) [not flagged] Across the 10 individual systematic reviews in BenchReport, AutoReporter's accuracy ranged from 0.821 (McCord 2021) to 0.979 (Sucha 2020), macro F1 ranged from 0.791 (McCord 2021) to 0.978 (Sucha 2020), and Cohen's kappa (flags: none)
- **F10** (secondary) [not flagged] Across the 10 BenchReport systematic reviews, AutoReporter's mean run-time per article ranged from 62.785 seconds (Martin 2021) to 596.373 seconds (Chen 2025a), and mean cost per article ranged from 0.020 USD (Martin 202 (flags: none)
- **F11** (primary) [not flagged] In a pilot case study of 10 systematic reviews (H.C.Y.W. n=5, M.S.F.L n=5), AutoReporter assessed initial mean PRISMA adherence at 73.10% (95% CI 62.72–83.47%) and assessed all 10 manuscripts as having 100% PRISMA adhere (flags: none)
