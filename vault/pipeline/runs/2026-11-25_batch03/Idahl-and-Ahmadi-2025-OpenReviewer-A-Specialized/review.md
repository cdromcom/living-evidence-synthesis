# Review: Idahl-and-Ahmadi-2025-OpenReviewer-A-Specialized

PDF: Idahl and Ahmadi - 2025 - OpenReviewer A Specialized LLM.pdf (13 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [not flagged] On 400 held-out NeurIPS 2024 and ICLR 2025 papers, OpenReviewer's normalized recommendation score exactly matches at least one human reviewer in 55.5% of reviews, outperforming GPT-4o (23.8%), Claude-3.5-Sonnet (15.5%),  (flags: none)
- **F2** (primary) [not flagged] On the 400 held-out test papers, OpenReviewer achieves a lower average absolute recommendation error relative to mean human ratings (0.96 ± 0.85 on a 1–10 scale) than GPT-4o (2.34 ± 1.17), Claude-3.5-Sonnet (2.77 ± 1.27) (flags: none)
- **F3** (primary) [agreed by GPT-6.2 Sol] Across the 400 test papers on a normalized 1–10 scale, OpenReviewer's average recommendation (5.4 ± 1.1) matches the human reviewer average (5.4 ± 1.2), whereas general-purpose LLMs give overly positive average ratings r (flags: multi_page)
- **F4** (primary) [agreed by GPT-6.2 Sol] In pairwise LLM-as-a-judge preference evaluations using GPT-4o (2024-11-20) to judge alignment with human expert reviews on the 400 test papers, OpenReviewer wins 70% vs. Llama-3.1-8B-Instruct (20% tie, 10% loss), 76% vs (flags: span_not_found)
- **F5** (secondary) [agreed by GPT-6.2 Sol] From OpenReview, the authors collected 36K submitted papers and 141K reviews from ICLR and NeurIPS (2022 onwards) and retained approximately 79K high-confidence reviews after discarding appendices, removing the top and b (flags: multi_page)
- **F6** (secondary) [agreed by GPT-6.2 Sol] Full fine-tuning of Llama-3.1-8B-Instruct for 3 epochs (effective batch size 64, learning rate 2 × 10^-5, bfloat16, max sequence length 128k / 131,072 tokens) took approximately 34 hours using 64 NVIDIA A100 80GB GPUs. (flags: multi_page)
