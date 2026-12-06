# Quality signals table test for woelfleBenchmarkingHumanAICollaboration2024 (regenerated 2026-11-28 with Pangram)

## Quality signals

> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row's value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.
> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.

| Group | Signal | Value | Where the answer comes from | Evidence |
| --- | --- | --- | --- | --- |
| Validity | **Construct Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-01] |
| Validity | **Internal Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-02] |
| Validity | **External Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-03] |
| Validity | **Statistical Conclusion Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-04] |
| Validity | **Reproducibility** | 🟢 Low risk | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🟡 Unresolved | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟡 Partial | two raters | Partial. *"By consecutively increasing the consistency threshold from 5/9 to finally 9/9, accuracies and deferring fractions increased gradually (Fig 3)."* `PDF p. 7` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟢 Addressed | two raters | Addressed. *"Bootstrapping with 1000 resamples on the publicationlevel was performed to derive 95% CIs."* `PDF p. 3` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🟢 Addressed | two raters | Addressed. *"Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa."* `PDF p. 3` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"To validate the utility of LLMs for assessing PRISMA and AMSTAR in the humaneAI collaboration approach that we propose, they should be evaluated prospectively against a traditional ..."* `PDF p. 10` [S-62] |
| Rigor | **Prompt Engineering** | Level 3: extensive | rule on TRIPOD 9a and 6c | 9a: Fully reported [S-41]; 6c: Fully reported [S-30] |
| Transparency | **Effect size** | 🟢 Addressed | two raters | Addressed. *"Our main outcome was agreement with human consensus measured by accuracy (agreement fraction, i.e., the proportion of identical ratings between rater and human consensus) and Cohen’s kappa."* `PDF p. 3` [S-63] |
| Transparency | **Exact p-values** | 🔴 Not addressed | two raters | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-64] |
| Integrity | **Hype/spin** | 🟢 Addressed | two raters | Addressed. *"Current LLMs alone appraised evidence substantially worse than humans. Pairing a first human rater with an LLM as humaneAI collaboration may reduce workload for the second human rater for ..."* `PDF p. 10` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ✅ Fully reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ✅ Fully reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (2% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 2% AI, 0% AI-assisted, 98% human (7 AI and 22 human segments). Headline: Mostly Human Written. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟢 Live | script: link opened now | https://github.com/timwoelfle/Evidence-Appraisal-AI live (HTTP 200) (checked 2026-11-28) |
| Openness | **Dataset link live** | 🟢 Live | script: link opened now | https://github.com/timwoelfle/Evidence-Appraisal-AI live (HTTP 200) (checked 2026-11-28) |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-28). |
| Openness | **Code Quality** | 1 of 5 (howfairis) | script (howfairis) | https://github.com/timwoelfle/Evidence-Appraisal-AI meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier ... |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 148 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 3 low, 5 medium, 3 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 76% (high) | script (counted from the TRIPOD-LLM table) | 25 fully, 6 partial, 6 not reported, 3 not applicable. |
