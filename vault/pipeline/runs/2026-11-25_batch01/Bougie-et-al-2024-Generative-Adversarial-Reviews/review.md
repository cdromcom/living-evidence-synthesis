# Review: Bougie-et-al-2024-Generative-Adversarial-Reviews

PDF: Bougie et al. - 2024 - Generative Adversarial Reviews.pdf (25 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [not flagged] In blind pairwise comparisons by five human expert evaluators across 200 papers, GAR achieved the highest Bradley-Terry preference score (0.143), outperforming human OpenReview reviewers (0.112) and all four LLM baseline (flags: none)
- **F2** (primary) [adjudicated: A] Under GPT-4o pairwise evaluation across 200 papers, GAR ranked first with a Bradley-Terry score of 0.684 (win rates of 0.56 vs Human and 0.62 to 0.80 vs LLM baselines), ahead of Human reviewers (0.523), AI-Scientist (0.2 (flags: multi_page, number_not_in_pdf_text)
- **F3** (primary) [adjudicated: A] Across 1,000-paper test sets from NeurIPS 23, ICLR 22, and ICLR 23, threshold-based GAR> achieved the highest Balanced Accuracy (0.68, 0.71, 0.70) and F1 scores (0.62, 0.67, 0.69; average F1 0.66), significantly outperfo (flags: multi_page, number_not_in_pdf_text)
- **F4** (primary) [not flagged] Across NeurIPS, ICLR 22, and ICLR 23, higher fixed simulated reviewer expertise levels consistently improved acceptance prediction (e.g., ICLR 23 thresholded Balanced Accuracy/F1 increased from 0.61/0.58 for Novice to 0. (flags: none)
- **F5** (primary) [not flagged] Rated by GPT-4o on a 5-point human-likeness Likert scale, GAR scored significantly higher across NeurIPS (3.89±0.11), ICLR 22 (4.02±0.10), and ICLR 23 (3.99±0.09) than AI-Scientist (3.34-3.39), AI-Review (3.30-3.42), Rev (flags: none)
- **F6** (primary) [NEEDS JP] On 1,000 ICLR 2023 papers scored on a 1-to-4 scale, GAR achieved Pearson correlations with human reviewers of 0.72 for soundness, 0.78 for presentation, and 0.62 for contribution, exceeding AI-Scientist, OpenReviewer, Re (flags: multi_page, number_not_in_pdf_text)
- **F7** (secondary) [not flagged] Removing the memory module substantially reduced GAR> acceptance prediction (e.g., ICLR 23 Balanced Accuracy dropped from 0.70±0.05 to 0.64±0.05 and F1 from 0.69±0.05 to 0.54±0.05), while persona selection also mattered: (flags: none)
- **F8** (secondary) [adjudicated: A] Community-based graph descriptors yielded the highest acceptance prediction performance across all three datasets (GAR> Balanced Acc 0.68-0.71, F1 0.62-0.69) compared to node-edge graphs (GAR> Balanced Acc 0.63-0.67, F1  (flags: number_not_in_pdf_text)
- **F9** (secondary) [not flagged] Across five foundation LLM backbones, vanilla GAR with GPT-4o achieved the highest acceptance prediction performance across all datasets (Balanced Acc 0.73-0.75, F1 0.71-0.73; significantly higher F1, t-test p < 0.05), o (flags: none)
- **F10** (secondary) [not flagged] Across 11 human-annotated feedback aspects, GAR aligned more closely with human reviewers than baseline LLM frameworks, slightly overrepresenting Implications of the Research (log frequency ratio 0.3) and Add experiments (flags: none)
- **F11** (tertiary) [adjudicated: A] Across five foundation LLMs used inside GAR, GPT-4o achieved the highest GPT-4o-judged human-likeness scores (NeurIPS 3.91±0.10, ICLR 22 4.08±0.10, ICLR 23 4.11±0.10), closely followed by GPT-4o-mini (3.89-4.02), while o (flags: multi_page)
- **F12** (tertiary) [agreed by GPT-6.2 Sol] On ICLR 23 papers, violin plots show that GAR produced a broad distribution of scores from 1 to 10 (assigning >7 to high-quality papers and <=3 to strongly rejected papers), whereas AI-Scientist concentrated around 4 and (flags: multi_page)
