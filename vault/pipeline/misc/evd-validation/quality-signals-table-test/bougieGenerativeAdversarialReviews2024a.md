# Quality signals table test for bougieGenerativeAdversarialReviews2024a (regenerated 2026-11-28 with Pangram)

## Quality signals

> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row's value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.
> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.

| Group | Signal | Value | Where the answer comes from | Evidence |
| --- | --- | --- | --- | --- |
| Validity | **Construct Validity** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-01] |
| Validity | **Internal Validity** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-02] |
| Validity | **External Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-03] |
| Validity | **Statistical Conclusion Validity** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-04] |
| Validity | **Reproducibility** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🟡 Unresolved | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers. Lines 3-5 report results for different approaches to select reviewers’ persona. Line 6 highlights the ..."* `PDF p. 12` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟡 Partial | two raters | Partial. *"The results, shown in Table 8, demonstrate that GPT-4o achieves the highest overall scores across all datasets, with a mean score of 4.11 ± 0.10 on ICLR 2023."* `PDF p. 17` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🔴 Not addressed | two raters | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"We validate the framework through experiments comparing its performance to human reviewers, highlighting its potential to improve both feedback quality and consistency. We further explore ..."* `PDF p. 2` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Partly reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟡 Partial | two raters | Partial. *"Pearson correlation coefficients were calculated to measure the alignment of scores between human and LLM reviewers."* `PDF p. 14` [S-63] |
| Transparency | **Exact p-values** | 🔴 Not addressed | two raters | Not addressed. *"The improvement of GAR over baselines is statistically significant (measured by student’s t-test at p < 0.05)."* `PDF p. 12` [S-64] |
| Integrity | **Hype/spin** | 🟡 Partial | two raters, decided by Sol | Partial. *"Our experiments demonstrate that GAR performs comparably to human reviewers in providing detailed feedback and predicting paper outcomes. Beyond mere performance comparison, we conduct ..."* `PDF p. 1` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ❌ Not reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ❌ Not reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (6% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 6% AI, 0% AI-assisted, 94% human (18 AI and 86 human segments). Headline: Mostly Human Written. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ❌ Not reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ❌ Not reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | ➖ No link in the paper | script: link opened now | No code link was found in the main text (checked 2026-11-28). |
| Openness | **Dataset link live** | ➖ No link in the paper | script: link opened now | No data link was found in the main text (checked 2026-11-28). |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-28). |
| Openness | **Code Quality** | ➖ Not assessed | script (howfairis) | There is no code repository to assess. |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | There is no dataset link to assess. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 25 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 0 low, 5 medium, 6 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 38% (low) | script (counted from the TRIPOD-LLM table) | 4 fully, 21 partial, 13 not reported, 1 not applicable. |
