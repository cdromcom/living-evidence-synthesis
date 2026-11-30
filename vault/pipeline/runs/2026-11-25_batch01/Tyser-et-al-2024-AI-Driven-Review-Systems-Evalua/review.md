# Review: Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua

PDF: Tyser et al. - 2024 - AI-Driven Review Systems Evaluating LLMs in Scalable and Bias-Aware Academic Reviews.pdf (42 pages, text layer: True)

## Spot check A (JP): read these first

- **F1** (primary) [adjudicated: B] Across 150 papers evaluated blindly in pairwise comparisons by five human experts, GPT-4 Turbo (April 9, 2024) achieved the highest Bradley-Terry preference score (0.558), followed by Human reviewers (0.501), Command R+  (flags: multi_page, number_not_in_pdf_text)
- **F2** (primary) [adjudicated: B] When GPT-4 Turbo replaced human experts as the pairwise evaluator across the five reviewers, it matched human preferences on the top two ranks—GPT-4 Turbo first (BT score 0.179) and Human second (0.119)—while reordering  (flags: number_not_in_pdf_text)
- **F3** (primary) [not flagged] On a 0–5 scale across a 5% randomized sample of ICLR 2023 papers, human evaluators rated GPT-4 (context P5) reviews similarly to human reviews on score explanation (4.76±0.51 vs 4.80±0.39) and slightly higher on revision (flags: none)
- **F4** (primary) [not flagged] Using GPT-4 to extract and match summary points from reviews, the average overlap between human reviewers and the LLM (3.67±1.58 points, up to 6 points) exceeded the average overlap among human reviewers themselves (3.05 (flags: none)
- **F5** (primary) [adjudicated: B] Across 10 categories of artificially injected errors and shortcomings, GPT-4 reduced review scores most strongly for overclaiming (average penalty approximately -3.4 points; positive score drops of 1 to 5 points across a (flags: multi_page, number_not_in_pdf_text)
- **F6** (primary) [NEEDS JP] Augmenting GPT-4 with venue-specific documents shifted its average recommendation score from inflated ratings under P1 (7.21±1.03), P2 (7.58), and P3 (7.62) to overly stringent under P4 with area chair guidelines (4.61), (flags: number_not_in_pdf_text)
- **F7** (secondary) [not flagged] Using average human ratings as ground truth, GPT-4 (P5) showed more false rejections than false acceptances: 1 paper scored ≥7 by GPT-4 received ≤3 from humans vs 4 papers scored ≤3 by GPT-4 that received ≥7 from humans, (flags: none)
- **F8** (secondary) [adjudicated: B] Voluntary user feedback submitted on Papers with Reviews rated all evaluated OpenReviewer reviews between 5 (Very good) and 7 (Exceptional) on a 1–7 overall quality scale (approximately 17% rated 5, 54% rated 6, and 29%  (flags: number_not_in_pdf_text)
- **F9** (secondary) [agreed by GPT-6.2 Sol] In a side-by-side case study of one paper originally given a review score of 7, GPT-4 lowered the score to 5 when related work was deleted, citations were removed, or equations were modified (explicitly identifying a fli (flags: multi_page)
- **F10** (tertiary) [agreed by GPT-6.2 Sol] The collected open-review dataset comprised 35,115 papers across ICLR 2024 (7,404), ICLR 2023 (4,955), NeurIPS 2023 (12,345), and NeurIPS 2022 (10,411) plus 15 open-access Nature journals, while the deployed Papers with  (flags: multi_page, number_not_in_pdf_text)
