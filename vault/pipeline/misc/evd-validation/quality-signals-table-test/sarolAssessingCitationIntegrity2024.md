# Quality signals table test for sarolAssessingCitationIntegrity2024 (regenerated 2026-11-28 with Pangram)

## Quality signals

> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row's value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.
> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.

| Group | Signal | Value | Where the answer comes from | Evidence |
| --- | --- | --- | --- | --- |
| Validity | **Construct Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-01] |
| Validity | **Internal Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-02] |
| Validity | **External Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-03] |
| Validity | **Statistical Conclusion Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-04] |
| Validity | **Reproducibility** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4."* `PDF p. 5` [S-59] |
| Rigor | **Uncertainty Intervals** | 🔴 Not addressed | two raters | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🟡 Partial | two raters | Partial. *"Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated."* `PDF p. 4` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"In this article, we pose the question of whether natural language processing (NLP) techniques can help address the problem of inaccurate citations in a scalable manner."* `PDF p. 2` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Fully reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟡 Partial | two raters | Partial. *"Using gold evidence sentences (oracle in Table 4) yields 14% and 23% points higher microand macro-F, respectively."* `PDF p. 7` [S-63] |
| Transparency | **Exact p-values** | 🟡 Partial | two raters | Partial. *"The performance differences between GPT-4 and the baseline MultiVerS and the best MultiVers model (top-20) were statistically significant (McNemar’s test: P≤:001 and P≤:05, respectively) ..."* `PDF p. 6` [S-64] |
| Integrity | **Hype/spin** | 🟢 Addressed | two raters | Addressed. *"While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in ..."* `PDF p. 7` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ✅ Fully reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ✅ Fully reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (0% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 0% AI, 0% AI-assisted, 100% human (0 AI and 3 human segments). Headline: Human Written. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟢 Live | script: link opened now | https://github.com/ScienceNLP-Lab/Citation-Integrity live (HTTP 200) (checked 2026-11-28) |
| Openness | **Dataset link live** | 🟢 Live | script: link opened now | https://github.com/ScienceNLP-Lab/Citation-Integrity/ live (HTTP 200) (checked 2026-11-28) |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-28). |
| Openness | **Code Quality** | 2 of 5 (howfairis) | script (howfairis) | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions ... |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 0 low, 9 medium, 2 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 69% (moderate) | script (counted from the TRIPOD-LLM table) | 21 fully, 8 partial, 7 not reported, 3 not applicable. |
