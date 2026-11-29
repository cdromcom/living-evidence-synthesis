---
dg_type: "Source"
status: "test, not validated"
aliases:
  - "bougieGenerativeAdversarialReviews2024a"
cssclasses:
  - "src-page"
displayTitle: "Bougie and Watanabe 2024 - Generative Adversarial Reviews"
keywords: "not available"
rating: "not rated"
tags:
  - "dg/source"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/not-justified"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
doi: "10.48550/arxiv.2412.10415"
license: "not available"
license_source: "not available"
oa_status: "not available"
citationCount: 22
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "Nicolas Bougie"
  - "Narimasa Watanabe"
authorTrackRecord: "OpenAlex lists no retracted research works for the 2 authors with an OpenAlex id."
pubType: "not available"
selfCitationRate: 0.000
selfCitationChecked: "0 of 56 references had author metadata sharing an author"
doajListed: true
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "Generative Adversarial Reviews: When LLMs Become the Critic"
apaContainer: "arXiv"
apaYear: 2024
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/10.48550/arxiv.2412.10415"
apaAuthors:
  - given: "Nicolas"
    family: "Bougie"
  - given: "Narimasa"
    family: "Watanabe"
peerReviewStatus: "not available"
peerReviewNote: "This is a preprint (arXiv) and no published version was found in OpenAlex or Crossref."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5"
curatedWithModelDate: "2026-11-28"
citekey: "bougieGenerativeAdversarialReviews2024a"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a224e5-b7e9-79bf-b2ff-2598d91ba764"
title: "Generative Adversarial Reviews: When LLMs Become the Critic"
venue: "arXiv"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-11-27_batch02"
checked_by: "write_src.py checks only; no human has read this page"
---

> [!note]- Test page, not validated
> 28 item(s) are flagged for a human to examine in `bougieGenerativeAdversarialReviews2024a.audit.json`.

> [!success] **Summary**
> The paper asks whether large language models can give useful peer feedback and predict conference decisions. It also asks how reviewer expertise affects feedback and whether human reviews are fair. The authors built simulated reviewers that group manuscript claims with their evidence, consult earlier reviews and related research, and revise their feedback before a final decision. The system ranked first in human and model preference tests and predicted past decisions better than the automated baselines. Expert personas improved balanced accuracy, though not every measure. The human preference lead was small, the human decision benchmark came from a different set of submissions, and the paper reports no direct fairness test.

### ❓ Question

- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q1 - How well can LLMs review research reports]]

- [[sysrev/dgraph/questions/QUE - How does reviewer expertise affect the quality of LLM-generated peer reviews|QUE Q-Q2 - How does reviewer expertise affect the quality of LLM-generated peer reviews]]

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]

- [[sysrev/dgraph/questions/QUE - How consistent is LLM-generated peer-review feedback compared with feedback from human reviewers|QUE Q-Q5 - How consistent is LLM-generated peer-review feedback compared with feedback from human reviewers]]

- [[sysrev/dgraph/questions/QUE - How fair are human peer reviews of research reports|QUE Q-Q6 - How fair are human peer reviews of research reports]]

### 🔬 Methods

- **Design.** The study compared anonymous reviews in pairs, compared model scores with human scores, and tested predictions against past conference decisions.

- **GAR.** Generative Agent Reviewers combines a manuscript graph, simulated reviewer profiles, a search for prior work, and a memory of past reviews.

- **GPT-4o-mini.** The main large language model (LLM) behind the review agents (Section 5, p. 9).

- **GPT-4o.** An alternative review model, a review judge, and a tool for describing results shown in figures (Section 4, p. 9; Section 5.1, p. 10; Table 9, p. 17).

- **Mistral-7b Instruct.** An alternative model for generating reviews (Table 8, p. 16).

- **Llama-3.1 (8b).** A smaller open-weight review model run through Ollama, a tool for running models locally (Section 5, p. 9).

- **Llama-3.1 (70b).** A larger open-weight review model also run through Ollama (Section 5, p. 9).

- **Nougat.** Converts manuscript PDFs to Markdown while preserving document structure.

- **Molmo-7b.** Identifies figures that show experimental results (Section 4, p. 9).

- **Leiden.** Groups connected claims, methods, and evidence in the manuscript graph.

- **mxbai-embed-large.** Encodes manuscript summaries so the system can retrieve similar summaries and their reviews.

- **AI-Scientist.** An automated research system whose reviewer served as a baseline.

- **OpenReviewer.** An automated review baseline.

- **ReviewerGPT.** A baseline for manuscript assessment.

- **AI-Review.** A language-model review baseline.

- **Sample.** The main OpenReview corpus contained 3,797 ICLR 2023 research reports, each with at least three reviewers (Section 5, p. 9). The authors held out 1,000 reports for testing and used reviews of the other 2,797 to build memory (Section 5.3, pp. 11–12).

- **Other samples.** The acceptance test used 1,000 reports per conference dataset, and the pairwise preference setup used 200 reports with two anonymous reviews each (Table 3, p. 12; Section 5.1, p. 10). The paper does not report exclusion counts.

- **Procedure.**
  1. Convert each report to Markdown, including captions for figures with experimental results.
  2. Build a graph linking ideas, claims, methods, and evidence.
  3. Summarize clusters of related material in the graph.
  4. Assign reviewer profiles using traits inferred from past reviews or set for the experiment.
  5. Compare the submission with retrieved prior work to assess novelty.
  6. Generate independent reviews using the graph summaries, reviewer profiles, and novelty assessment.
  7. Revise the reviews using comments retrieved from similar reports.
  8. Predict acceptance either by synthesizing the reviews or by applying a fixed cutoff to their scores.

**Table 8, p. 16.** Foundation models tested as GAR backends, with ratings for how closely their reviews resembled human reviews.

|  | NeurIPS | ICLR 22 | ICLR 23 |
| --- | --- | --- | --- |
| GPT-4o | 3.91 ± 0.10 | 4.08 ± 0.10 | 4.11 ± 0.10 |
| Mistral-7b Instruct | 3.59 ± 0.08 | 3.67 ± 0.10 | 3.68 ± 0.11 |
| Llama-3.1 (8b) | 3.33 ± 0.08 | 3.64 ± 0.11 | 3.64 ± 0.12 |
| Llama-3.1 (70b) | 3.66 ± 0.09 | 3.63 ± 0.10 | 3.73 ± 0.07 |
| GPT-4o-mini | 3.89 ± 0.11 | 4.02 ± 0.10 | 3.99 ± 0.09 |

> [!grounding]- 🪏 Grounding screenshot: Table 8, p. 16
> **Caption:** Human likeness with different types of foundation LLMs.
>
> **Cited by:** E-F17
>
> **Source:** Bougie and Watanabe 2024, Table 8, p. 16.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table8-p16.png]]

### 📊 Evidence

- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]

> [!grounding]- 🪏 Grounding screenshot: Table 1, p. 10
> **Caption:** Preference ranking of reviewers based on GPT-4 evaluators.
>
> **Cited by:** E-F1
>
> **Source:** Bougie and Watanabe 2024, Table 1, p. 10.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table1-p10.png]]

- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports beat human reviewers and four AI systems in GPT-4 pairwise judgments|EVD E-F2 · GAR led in head-to-head model judgments]]

> [!grounding]- 🪏 Grounding screenshot: Figure 2, p. 10
> **Caption:** Win rates between six types of reviews (five LLM-generated and a human reviewer) based on GPT-4 preferences.
>
> **Cited by:** E-F2
>
> **Source:** Bougie and Watanabe 2024, Figure 2, p. 10.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure2-p10.png]]

- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]

> [!grounding]- 🪏 Grounding screenshot: Table 2, p. 11
> **Caption:** Human preference ranking of reviewers.
>
> **Cited by:** E-F3
>
> **Source:** Bougie and Watanabe 2024, Table 2, p. 11.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table2-p11.png]]

- [[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]

- [[sysrev/dgraph/evidence/EVD - GAR led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but|EVD E-F5 · The NeurIPS result depended on the metric]]

> [!grounding]- 🪏 Grounding screenshot: Table 3, p. 12
> **Caption:** Performance comparison of GAR and baselines on three datasets, each consisting of 1,000 papers.
>
> **Cited by:** E-F5, E-F6, E-F7
>
> **Source:** Bougie and Watanabe 2024, Table 3, p. 12.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table3-p12.png]]

- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2022 research reports beat GAR and a historical human benchmark (balanced|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]

- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2023 research reports beat GAR and a historical human benchmark (balanced|EVD E-F7 · The cutoff raised ICLR acceptance scores]]

- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for NeurIPS and ICLR research reports got higher balanced accuracy with expert than with|EVD E-F12 · Expert personas improved balanced accuracy, not every metric]]

> [!grounding]- 🪏 Grounding screenshot: Table 6, p. 14
> **Caption:** Performance for predicting the acceptance of manuscripts with varying levels of review expertise.
>
> **Cited by:** E-F12
>
> **Source:** Bougie and Watanabe 2024, Table 6, p. 14.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table6-p14.png]]

- [[sysrev/dgraph/evidence/EVD - GAR scoring 1,000 ICLR 2023 research reports correlated more closely with human scores than four other AI reviewers|EVD E-F13 · GAR matched presentation scores most closely]]

> [!grounding]- 🪏 Grounding screenshot: Figure 4, p. 15
> **Caption:** Alignment Between Human and LLM Reviewer Scores.
>
> **Cited by:** E-F13
>
> **Source:** Bougie and Watanabe 2024, Figure 4, p. 15.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure4-p15.png]]

- [[sysrev/dgraph/evidence/EVD - GAR reviewing NeurIPS and ICLR research reports scored higher for human-likeness than all four AI baselines in GPT-4o|EVD E-F14 · GAR sounded more human to the judge]]

> [!grounding]- 🪏 Grounding screenshot: Table 7, p. 15
> **Caption:** Human-Likeness Scores by Reviewer Agent and Dataset
>
> **Cited by:** E-F14
>
> **Source:** Bougie and Watanabe 2024, Table 7, p. 15.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table7-p15.png]]

- [[sysrev/dgraph/evidence/EVD - GAR reviews mentioned research implications and requests for more datasets more often than human reviews, but missing|EVD E-F15 · GAR discussed novelty less than humans did]]

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR predicted ICLR acceptance better with neural network personas than with historical or random ones under a|EVD E-F8 · Learned personas usually beat random selection]]

> [!grounding]- 🪏 Grounding screenshot: Table 4, p. 12
> **Caption:** Ablation study of GAR on three datasets, each consisting of 1,000 papers.
>
> **Cited by:** E-F8, E-F9
>
> **Source:** Bougie and Watanabe 2024, Table 4, p. 12.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table4-p12.png]]

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR predicted acceptance of 1,000 machine learning research reports per conference less accurately without|EVD E-F9 · Removing memory reduced acceptance prediction performance]]

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR predicted acceptance of NeurIPS, ICLR 22 and ICLR 23 reports best with community descriptors, ahead of|EVD E-F10 · Graph summaries beat both alternative inputs]]

> [!grounding]- 🪏 Grounding screenshot: Table 5, p. 13
> **Caption:** Effect of paper representation on the performance for predicting the acceptance of manuscripts.
>
> **Cited by:** E-F10
>
> **Source:** Bougie and Watanabe 2024, Table 5, p. 13.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table5-p13.png]]

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR used the full rating scale when reviewing ICLR 23 research reports, while AI-Scientist clustered near a|EVD E-F11 · GAR used more of the rating scale]]

> [!grounding]- 🪏 Grounding screenshot: Figure 3, p. 13
> **Caption:** Violin plots showing the distribution of scores generated by several AI-generated models for ICLR 23 papers.
>
> **Cited by:** E-F11
>
> **Source:** Bougie and Watanabe 2024, Figure 3, p. 13.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure3-p13.png]]

- [[sysrev/dgraph/evidence/EVD - OpenReviewer, ReviewerGPT and AI-Review mentioned novelty less than human reviewers in annotated peer reviews, though|EVD E-F16 · Other automated reviewers also underplayed novelty]]

> [!grounding]- 🪏 Grounding screenshot: Figure 5, p. 16
> **Caption:** Relative frequency of feedback aspects by LLM, human reviewers, Method A, and Method B.
>
> **Cited by:** E-F16
>
> **Source:** Bougie and Watanabe 2024, Figure 5, p. 16.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure5-p16.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any|EVD E-F17 · The judge favored its own model family]]

- [[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]

> [!grounding]- 🪏 Grounding screenshot: Table 9, p. 17
> **Caption:** Performance comparison of GAR and baselines on three datasets, each consisting of 1,000 papers.
>
> **Cited by:** E-F18
>
> **Source:** Bougie and Watanabe 2024, Table 9, p. 17.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table9-p17.png]]

- [[sysrev/dgraph/evidence/EVD - Llama-3.1 running GAR through Ollama on an NVIDIA A100 40 GB GPU took about 20 minutes per run, with no runtime|EVD E-F19 · Only one backend had reported timing]]

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR held out some OpenReview research reports from ICLR 2023 for testing and used reviews of the rest to|EVD E-F20 · The test reports stayed out of memory]]

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - LLM agents show promise for giving human-like feedback and predicting acceptance at major machine learning conferences|CLM C-C1 - LLM agents show promise for giving human-like feedback and predicting acceptance at major machine learning conferences.]]

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews can approach human review quality, with GPT-4o leading the tested models and sometimes scoring|CLM C-C2 - LLM-generated reviews can approach human review quality, with GPT-4o leading the tested models and sometimes scoring above human experts.]]

- [[sysrev/dgraph/claims/CLM - GAR can use proprietary models such as GPT-4o for higher performance or open-weight models such as Llama-3 for greater|CLM C-C3 - GAR can use proprietary models such as GPT-4o for higher performance or open-weight models such as Llama-3 for greater flexibility and transparency.]]

- [[sysrev/dgraph/claims/CLM - Generative reviewers show promise for matching human feedback quality and accurately predicting acceptance decisions|CLM C-C4 - Generative reviewers show promise for matching human feedback quality and accurately predicting acceptance decisions.]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the|CVT V-V1 - GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the wider research field.]]

- [[sysrev/dgraph/caveats/CVT - Training-data bias can skew GAR evaluations against some research fields or authors|CVT V-V2 - Training-data bias can skew GAR evaluations against some research fields or authors.]]

- [[sysrev/dgraph/caveats/CVT - The LLMs may have seen the benchmark papers during training, which could skew their evaluations|CVT V-V3 - The LLMs may have seen the benchmark papers during training, which could skew their evaluations.]]

- [[sysrev/dgraph/caveats/CVT - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers|CVT V-V4 - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers can draw on.]]

- [[sysrev/dgraph/caveats/CVT - Historical human reviews can be superficial because reviewing is time-intensive and usually unpaid, limiting what GAR|CVT V-V5 - Historical human reviews can be superficial because reviewing is time-intensive and usually unpaid, limiting what GAR can learn from them.]]

- [[sysrev/dgraph/caveats/CVT - LLM-generated reviews can supplement human feedback but still need human oversight and should not replace reviewers|CVT V-V6 - LLM-generated reviews can supplement human feedback but still need human oversight and should not replace reviewers.]]

- [[sysrev/dgraph/caveats/CVT - The tested open-weight models produced slightly lower-quality reviews than proprietary models such as GPT-4o|CVT V-V7 - The tested open-weight models produced slightly lower-quality reviews than proprietary models such as GPT-4o.]]

### 📄 Not reported

- Monetary costs per report or review.

- Inference times for the other tested model backends.

- Exact prompts and implementation settings.

- Results of any direct fairness experiment.

- Total corpus sizes for the other conference datasets.

- Sample size and annotator agreement for the feedback-topic analysis.

- Human judges’ qualifications and agreement with one another.

- Experiment dates and exact model snapshots.

- Significance tests for preference rankings, persona and memory comparisons, expertise comparisons, and human-likeness comparisons across backends.

- Direct human acceptance-prediction benchmarks for the ICLR datasets.

- The meaning of the asterisk in the human-likeness baseline comparison.

---

## Quality signals

> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row's value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.
> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.

| Group | Signal | Value | Where the answer comes from | Evidence |
| --- | --- | --- | --- | --- |
| Validity | **Construct Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-01] |
| Validity | **Internal Validity** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-02] |
| Validity | **External Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-03] |
| Validity | **Statistical Conclusion Validity** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-04] |
| Validity | **Reproducibility** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🟡 Unresolved | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers. Lines 3-5 report results for different approaches to select reviewers’ persona. Line 6 highlights the ..."* `p. 12` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟡 Partial | two raters | Partial. *"The results, shown in Table 8, demonstrate that GPT-4o achieves the highest overall scores across all datasets, with a mean score of 4.11 ± 0.10 on ICLR 2023."* `p. 17` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🔴 Not addressed | two raters | Not addressed. *"Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66."* `p. 11` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"We validate the framework through experiments comparing its performance to human reviewers, highlighting its potential to improve both feedback quality and consistency. We further explore ..."* `p. 2` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Partly reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟡 Partial | two raters | Partial. *"Pearson correlation coefficients were calculated to measure the alignment of scores between human and LLM reviewers."* `p. 14` [S-63] |
| Transparency | **Exact p-values** | 🔴 Not addressed | two raters | Not addressed. *"While GPT-4o exhibits significantly higher F1-score scores (t-test p < 0.05), GPT-4o-mini achieves similar performance but with a lower inference time."* `p. 17` [S-64] |
| Integrity | **Hype/spin** | 🔴 Not addressed | two raters | Not addressed. *"Beyond mere performance comparison, we conduct insightful experiments, such as evaluating the impact of reviewer expertise and examining fairness in reviews."* `p. 1` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ❌ Not reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ❌ Not reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (6% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 6% AI, 0% AI-assisted, 94% human. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ❌ Not reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ⚠️ Partly reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | ➖ No link in the paper | script: link opened now | No code link was found in the main text (checked 2026-11-29). |
| Openness | **Dataset link live** | ➖ No link in the paper | script: link opened now | No data link was found in the main text (checked 2026-11-29). |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-29). |
| Openness | **Code Quality** | ➖ Not assessed | script (howfairis) | There is no code repository to assess. |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | There is no dataset link to assess. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 25 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 1 low, 5 medium, 5 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 47% (low) | script (counted from the TRIPOD-LLM table) | 10 fully, 17 partial, 12 not reported, 1 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"As LLM Evaluators Chiang & Lee (2023) achieve comparable performance with human evaluators, we use GPT-4o to evaluate the generated reviews."* `p. 10` [S-01] |
| **Internal validity**: could the comparison be biased? | 🔴 | High risk. *"Furthermore, we must question: Are we certain that these papers are not already part of the LLMs’ training corpus? If such overlap exists, it could inadvertently introduce bias, as the ..."* `p. 18` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview. Each paper was retrieved by at least three reviewers. In some ..."* `p. 9` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🔴 | High risk. *"The improvement of GAR over baselines is statistically significant (measured by student’s t-test at p < 0.05). (*) Human scores are based on the NeurIPS experiment Beygelzimer et al. (2021)."* `p. 12` [S-04] |
| **Reproducibility**: code, data, determinism? | 🔴 | High risk. *"The prompts and other implementation details can be found in the Appendix."* `p. 9` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🟡 | Unresolved. *"Furthermore, we must question: Are we certain that these papers are not already part of the LLMs’ training corpus? If such overlap exists, it could inadvertently introduce bias, as the ..."* `p. 18` [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟢 | Addressed. *"We compare our method with AI-Scientist Lu et al. (2024b), OpenReviewer Tyser et al. (2024), ReviewerGPT Liu & Shah (2023), and AI-Review Chiang & Lee (2023)."* `p. 9` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🟡 | Partial. *"To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 ..."* `p. 11` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🟡 | Partial. *"In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews."* `p. 10` [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🔴 | Not justified. No sentence in the paper justifies the sample size used (keyword scan and reading of the methods pages by one reader, Claude, 2026-11-28; the 27 Nov Neon ... [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🟡 | Partial. *"The results, shown in Table 8, demonstrate that GPT-4o achieves the highest overall scores across all datasets, with a mean score of 4.11 ± 0.10 on ICLR 2023."* `p. 17` [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🔴 | Not addressed. *"Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66."* `p. 11` [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🔴 | Not addressed. *"Beyond mere performance comparison, we conduct insightful experiments, such as evaluating the impact of reviewer expertise and examining fairness in reviews."* `p. 1` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟢 | Examined 25 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟢 | Addressed. *"Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers. Lines 3-5 report results for different approaches to select reviewers’ persona. Line 6 highlights the ..."* `p. 12` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | There is no code repository to assess. [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | There is no dataset link to assess. [S-18] |

</details>


## TRIPOD-LLM reporting

<details class="table-hidden">
<summary>Show the TRIPOD-LLM table</summary>

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| # | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ⚠️ | Partly reported. *"GENERATIVE ADVERSARIAL REVIEWS: WHEN LLMS BECOME THE CRITIC"* `p. 1` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"Assessing the quality of research is central to the advancement of scientific discovery. Peer review remains a cornerstone of scientific publication, ensuring that manuscripts meet ..."* `p. 1` [S-20] |
| **3b** | Background: target population | ✅ | Fully reported. *"GAR is designed to address two key challenges in the peer review process: (1) providing researchers with early-stage, high-quality feedback across several aspects, such as novelty ..."* `p. 2` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"We present Generative Agent Reviewers (GAR), a novel framework that simulates peer reviewers through LLM-based agents. GAR is designed to address two key challenges in the peer review ..."* `p. 2` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview. Each paper was retrieved by at least three reviewers. In some ..."* `p. 9` [S-23] |
| **5b** | Data points + distribution | ⚠️ | Partly reported. *"To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 ..."* `p. 11` [S-24] |
| **5c** | Date range of data | ⚠️ | Partly reported. *"We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview. Each paper was retrieved by at least three reviewers. In some ..."* `p. 9` [S-25] |
| **5d** | Pre-processing / quality checks | ⚠️ | Partly reported. *"Unlike prior work such as AI-Scientist Lu et al. (2024b), which converts PDFs to plain text and may compromise document formatting, we utilize Nougat Blecher et al. (2023) to extract the ..."* `p. 9` [S-26] |
| **5e** | Missing / imbalanced data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"All agents are powered by the GPT-4o-mini version of ChatGPT OpenAI et al. (2024). In some experiments, we also use the following state-of-the-art LLMs as the backend of reviewer agents ..."* `p. 9` [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"In this work, we use pre-trained LLMs without further finetuning them."* `p. 4` [S-29] |
| **6c** | Inference settings / prompting | ⚠️ | Partly reported. *"Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings. The prompts ..."* `p. 9` [S-30] |
| **6d** | Output | ✅ | Fully reported. *"The system generates numerical scores (soundness, presentation, contribution, overall, confidence), lists weaknesses and strengths, and predicts the acceptance outcome (accept or reject)."* `p. 4` [S-31] |
| **6e** | Classification thresholds | ✅ | Fully reported. *"In GAR, we set the decision threshold at a score of 6, aligned with the ”Weak Accept” category from ICLR’s review standards, and compare this threshold-based reviewers with vanilla GAR."* `p. 12` [S-32] |
| **7a** | Quality metrics | ✅ | Fully reported. *"Therefore, this experiment measures and ranks reviewers based on match outcomes, using a win matrix, coefficients from the Bradley-Terry (BT) model, and logistic regression."* `p. 10` [S-33] |
| **7b** | Relevance to downstream use | ⚠️ | Partly reported. *"This experiment examines the alignment between the LLM-based reviewer and human reviewers on key review criteria: soundness, presentation, and contribution. A subset of 1,000 papers from ..."* `p. 14` [S-34] |
| **7c** | Outcome definition | ✅ | Fully reported. *"To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 ..."* `p. 11` [S-35] |
| **7d** | Subjective interpretation | ⚠️ | Partly reported. *"In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews. As LLM Evaluators Chiang & Lee ..."* `p. 10` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"We compare our method with AI-Scientist Lu et al. (2024b), OpenReviewer Tyser et al. (2024), ReviewerGPT Liu & Shah (2023), and AI-Review Chiang & Lee (2023)."* `p. 9` [S-37] |
| **8a** | Annotation guidelines | ⚠️ | Partly reported. *"Human annotation was performed a randomly sampled subset of feedback, following established research in machine learning peer review Birhane et al. (2022); Smith et al. (2022)."* `p. 15` [S-38] |
| **8b** | Annotators + IAA | ⚠️ | Partly reported. *"In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews."* `p. 10` [S-39] |
| **8c** | Annotator background | ⚠️ | Partly reported. *"In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews."* `p. 10` [S-40] |
| **9a** | Prompt design | ⚠️ | Partly reported. *"We leverage a multipart LLM prompt that first identifies all entities in the text, including ideas, claims, technical details, and supporting evidences, before identifying all relationships ..."* `p. 5` [S-41] |
| **9b** | Prompt-development data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-42] |
| **10** | Summarization | ❌ | Not reported. *"It is tasked with synthesizing an overall assessment of the submission, generating a concise but structured summary that highlights both the strengths and weaknesses of the paper, with ..."* `p. 8` [S-43] |
| **11** | Instruction tuning / alignment | ➖ | Not applicable. *"In this work, we use pre-trained LLMs without further finetuning them."* `p. 4` [S-44] |
| **12** | Compute | ⚠️ | Partly reported. *"For each experimental run with Llama-3.1 (8b), we utilize a single NVIDIA A100 40G GPU. Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over ..."* `p. 9` [S-45] |
| **13** | Ethical approval | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-46] |
| **14a** | Funding | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-47] |
| **14b** | Conflicts of interest | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-50] |
| **14e** | Data availability | ⚠️ | Partly reported. *"We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview."* `p. 9` [S-51] |
| **14f** | Code availability | ❌ | Not reported. *"The prompts and other implementation details can be found in the Appendix."* `p. 9` [S-52] |
| **15** | Patient/public involvement | ❌ | Not reported. *"To evaluate the quality of GAR reviews against prior work, we follow the same experimental settings as in Section 5.1, but using human evaluators."* `p. 11` [S-53] |
| **16a** | Flow of data | ⚠️ | Partly reported. *"To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 ..."* `p. 11` [S-54] |
| **16b** | Characteristics | ⚠️ | Partly reported. *"Each paper was retrieved by at least three reviewers."* `p. 9` [S-55] |
| **16c** | Distribution comparison | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-56] |
| **16d** | N per analysis | ⚠️ | Partly reported. *"Human annotation was performed a randomly sampled subset of feedback, following established research in machine learning peer review Birhane et al. (2022); Smith et al. (2022)."* `p. 15` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.46 · Liquid d1.2-ultra 0.64 · Baseten bison-1 0.20 | Experiments, Section 5.1; PDF p. 10; Section 5.1 LLM vs Human Reviews; PDF p. 10 | "As LLM Evaluators Chiang & Lee (2023) achieve comparable performance with human evaluators, we use GPT-4o to evaluate the generated reviews." / "As LLM Evaluators Chiang & Lee (2023) achieve comparable performance with human evaluators, we use GPT-4o to evaluate the generated reviews." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/construct-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/construct-validity__opus.jpg|image]] |
| S-02 | Internal Validity | High risk | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.92 · Liquid d1.2-ultra 0.89 · Baseten bison-1 0.64 | Discussion; PDF p. 18; Section 6 Discussion; PDF p. 18 | "Furthermore, we must question: Are we certain that these papers are not already part of the LLMs’ training corpus? If such overlap exists, it could inadvertently introduce bias, as the model may demonstrate familiarity with the content, concepts, or style of certain papers, providing an unfair advantage or skewing evaluations." / "Are we certain that these papers are not already part of the LLMs’ training corpus?" | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/internal-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/internal-validity__opus.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.51 · Liquid d1.2-ultra 0.75 · Baseten bison-1 0.24 | Experiments; PDF p. 9; Section 5 Experiments, Datasets; PDF p. 9 | "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview. Each paper was retrieved by at least three reviewers. In some experiments, we also conducted experiments on the ICLR 2022, and NeurIPS 2023 Beygelzimer et al. (2021) datasets." / "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/external-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/external-validity__opus.jpg|image]] |
| S-04 | Statistical Conclusion Validity | High risk | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.05 · Liquid d1.2-ultra 0.26 · Baseten bison-1 0.13 | Experiments, Table 3; PDF p. 12; Section 5.3 Paper Reviewing; PDF p. 11 | "The improvement of GAR over baselines is statistically significant (measured by student’s t-test at p < 0.05). (*) Human scores are based on the NeurIPS experiment Beygelzimer et al. (2021)." / "This f1 score is significantly higher than the 0.49 achieved by human reviewers in the NeurIPS 2023 consistency study" | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/statistical-rigor__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/statistical-rigor__opus.jpg|image]] |
| S-05 | Reproducibility | High risk | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.13 · Liquid d1.2-ultra 0.24 · Baseten bison-1 0.10 | Experiments; PDF p. 9; Section 5 Experiments, Implementation; PDF p. 9; Section 5, Experiments, Implementation; PDF p. 9 | "The prompts and other implementation details can be found in the Appendix." / "The prompts and other implementation details can be found in the Appendix." / "The prompts and other implementation details can be found in the Appendix." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/reproducibility__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/reproducibility__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/reproducibility__sol.jpg|image]] |
| S-06 | Data Leakage | Unresolved | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.99 · Liquid d1.2-ultra 0.96 · Baseten bison-1 0.77 | Discussion; PDF p. 18; Section 6 Discussion; PDF p. 18 | "Furthermore, we must question: Are we certain that these papers are not already part of the LLMs’ training corpus? If such overlap exists, it could inadvertently introduce bias, as the model may demonstrate familiarity with the content, concepts, or style of certain papers, providing an unfair advantage or skewing evaluations." / "Are we certain that these papers are not already part of the LLMs’ training corpus?" | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/data-leakage__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/data-leakage__opus.jpg|image]] |
| S-07 | Baseline Adequacy | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.80 · Liquid d1.2-ultra 0.76 · Baseten bison-1 0.90 | Experiments; PDF p. 9; Section 5 Experiments, Baselines; Table 3; PDF p. 9 | "We compare our method with AI-Scientist Lu et al. (2024b), OpenReviewer Tyser et al. (2024), ReviewerGPT Liu & Shah (2023), and AI-Review Chiang & Lee (2023)." / "We compare our method with AI-Scientist Lu et al. (2024b), OpenReviewer Tyser et al. (2024), ReviewerGPT Liu & Shah (2023), and AI-Review Chiang & Lee (2023)." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/baseline-adequacy__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/baseline-adequacy__opus.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.79 · Liquid d1.2-ultra 0.75 · Baseten bison-1 0.52 | Experiments, Section 5.3; PDF p. 11; Section 5.3 Paper Reviewing; PDF p. 11 | "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions. The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." / "The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/train-dev-test__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/train-dev-test__opus.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Experiments, Table 3; Section 5 Experiments | Neon and Opus both rate this not-addressed. | none |
| S-10 | Human-Baseline Comparability | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.81 · Liquid d1.2-ultra 0.81 · Baseten bison-1 0.68 | Experiments, Section 5.1; PDF p. 10; Section 5.3, Table 3 caption; PDF p. 12 | "In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews." / "Human scores are based on the NeurIPS experiment Beygelzimer et al. (2021)." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/human-baseline__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/human-baseline__opus.jpg|image]] |
| S-11 | Sample Size Justification | Not justified | Claude (reader, one rater) (high); Claude (reader, one rater) (high) | n/a | Experiments, Section 5.3; Section 5 Experiments | No sentence in the paper justifies the sample size used (keyword scan and reading of the methods pages by one reader, Claude, 2026-11-28; the 27 Nov Neon rating asked about a power analysis). | none |
| S-12 | Uncertainty Intervals | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50 · Perplexity Decider 1.3 0.63 · Liquid d1.2-ultra 0.61 · Baseten bison-1 0.18 | Experiments, Section 5.11, Table 8; PDF p. 17; Section 5 Experiments, Implementation; PDF p. 9 | "The results, shown in Table 8, demonstrate that GPT-4o achieves the highest overall scores across all datasets, with a mean score of 4.11 ± 0.10 on ICLR 2023." / "and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/confidence-intervals__opus.jpg|image]] |
| S-13 | Chance-Corrected Metrics | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.64 · Liquid d1.2-ultra 0.64 · Baseten bison-1 0.89 | Experiments, Table 3; Section 5.3 Paper Reviewing, Table 3; PDF p. 11; Section 5.3, Paper Reviewing; Table 3 on PDF page 12; PDF p. 11 | "Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66." / "Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/chance-corrected-metrics__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/chance-corrected-metrics__sol.jpg|image]] |
| S-14 | Hype/spin | Not addressed | Gemini 4 Neon (low); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50 · Perplexity Decider 1.3 0.37 · Liquid d1.2-ultra 0.31 · Baseten bison-1 0.59 | Abstract; PDF p. 1; Section 5.2 Human Review Preferences; PDF p. 11 | "Beyond mere performance comparison, we conduct insightful experiments, such as evaluating the impact of reviewer expertise and examining fairness in reviews." / "These findings underscore GAR’s capability to produce high-quality, contextually informed reviews, positioning it above both conventional AI-based methods and human reviewers." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/spin__opus.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 25 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. Checks: Statistical accuracy (scripted) (ok, stat_checks.py and stat_checks_more.py, 2026-11-29) | none |
| S-16 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.98 · Baseten bison-1 0.99 | Experiments, Table 4; PDF p. 12; Section 5.4, Table 4; PDF p. 12 | "Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers. Lines 3-5 report results for different approaches to select reviewers’ persona. Line 6 highlights the performance without memory module." / "Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/ablation-experiments__opus.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | There is no code repository to assess. Checks: Code FAIR indicators (unavailable, GitHub API, Software Heritage, Zenodo, howfairis, 2026-11-29); Code repository (flag, GitHub API, Software Heritage, Zenodo, 2026-11-29) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | There is no dataset link to assess. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-11-29); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-11-29) | none |
| S-19 | 1: Title | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.76 · Liquid d1.2-ultra 0.70 · Baseten bison-1 0.63 | Title; PDF p. 1 | "GENERATIVE ADVERSARIAL REVIEWS: WHEN LLMS BECOME THE CRITIC" / "GENERATIVE ADVERSARIAL REVIEWS: WHEN LLMS BECOME THE CRITIC" / "GENERATIVE ADVERSARIAL REVIEWS: WHEN LLMS BECOME THE CRITIC" | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-1__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-1__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-1__sol.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.81 · Liquid d1.2-ultra 0.69 · Baseten bison-1 0.84 | 1 Introduction; PDF p. 1 | "Assessing the quality of research is central to the advancement of scientific discovery. Peer review remains a cornerstone of scientific publication, ensuring that manuscripts meet standards of novelty, rigor, and significance. Although essential, this process faces several challenges, including biases Stelmakh et al. (2021), inconsistencies among reviewers Kravitz et al. (2010), and an urgent need for scalable solutions Liu & Shah (2023)." / "Furthermore, access to high-quality feedback remains limited to a small fraction of researchers with established networks. Large language models (LLMs) hold considerable potential in relieving some of these issues in the scientific review process." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-3a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-3a__opus.jpg|image]] |
| S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.82 · Liquid d1.2-ultra 0.65 · Baseten bison-1 0.68 | 1 Introduction; PDF p. 2; 7 Conclusion; PDF p. 19 | "GAR is designed to address two key challenges in the peer review process: (1) providing researchers with early-stage, high-quality feedback across several aspects, such as novelty, significance, technical soundness, and clarity, and (2) predicting acceptance likelihood at major conferences." / "Our vision is not to replace human reviewers but to enhance the review process by supporting them with synthetic reviewers capable of managing the increasing volume of submissions and providing early, constructive feedback." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-3b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-3b__opus.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.96 · Liquid d1.2-ultra 0.78 · Baseten bison-1 0.95 | 1 Introduction; PDF p. 2 | "We present Generative Agent Reviewers (GAR), a novel framework that simulates peer reviewers through LLM-based agents. GAR is designed to address two key challenges in the peer review process: (1) providing researchers with early-stage, high-quality feedback across several aspects, such as novelty, significance, technical soundness, and clarity, and (2) predicting acceptance likelihood at major conferences." / "GAR is designed to address two key challenges in the peer review process: (1) providing researchers with early-stage, high-quality feedback across several aspects, such as novelty, significance, technical soundness, and clarity, and (2) predicting acceptance likelihood at major conferences." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-4__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-4__opus.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.97 · Liquid d1.2-ultra 0.90 · Baseten bison-1 0.99 | 5 Experiments, Datasets; PDF p. 9; 5 Experiments; PDF p. 9 | "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview. Each paper was retrieved by at least three reviewers. In some experiments, we also conducted experiments on the ICLR 2022, and NeurIPS 2023 Beygelzimer et al. (2021) datasets." / "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5a__opus.jpg|image]] |
| S-24 | 5b: Data points + distribution | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.87 · Liquid d1.2-ultra 0.82 · Baseten bison-1 0.61 | 5.3 Paper Reviewing; PDF p. 11 | "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions. The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." / "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions. The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5b__opus.jpg|image]] |
| S-25 | 5c: Date range of data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.60 · Liquid d1.2-ultra 0.65 · Baseten bison-1 0.61 | 5 Experiments, Datasets; PDF p. 9; 5 Experiments; PDF p. 9 | "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview. Each paper was retrieved by at least three reviewers. In some experiments, we also conducted experiments on the ICLR 2022, and NeurIPS 2023 Beygelzimer et al. (2021) datasets." / "In some experiments, we also conducted experiments on the ICLR 2022, and NeurIPS 2023 Beygelzimer et al. (2021) datasets." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5c__opus.jpg|image]] |
| S-26 | 5d: Pre-processing / quality checks | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.72 · Liquid d1.2-ultra 0.76 · Baseten bison-1 0.59 | 4 Environment Overview; PDF p. 9; 4 Environment overview; PDF p. 9 | "Unlike prior work such as AI-Scientist Lu et al. (2024b), which converts PDFs to plain text and may compromise document formatting, we utilize Nougat Blecher et al. (2023) to extract the Markdown (MMD) version of each manuscript, maintaining structural and formatting fidelity." / "Unlike prior work such as AI-Scientist Lu et al. (2024b), which converts PDFs to plain text and may compromise document formatting, we utilize Nougat Blecher et al. (2023) to extract the Markdown (MMD) version of each manuscript, maintaining structural and formatting fidelity." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-5d__opus.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | 5 Experiments; None | Neon and Opus both rate this not-reported. | none |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.25 · Liquid d1.2-ultra 0.42 · Baseten bison-1 0.74 | 5 Experiments, Implementation; PDF p. 9; 5 Experiments; PDF p. 9 | "All agents are powered by the GPT-4o-mini version of ChatGPT OpenAI et al. (2024). In some experiments, we also use the following state-of-the-art LLMs as the backend of reviewer agents: GPT-4o OpenAI et al. (2024) and Llama-3.1 (8b and 70b) Grattafiori et al. (2024)." / "All agents are powered by the GPT-4o-mini version of ChatGPT OpenAI et al. (2024)." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6a__opus.jpg|image]] |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.97 · Liquid d1.2-ultra 0.93 · Baseten bison-1 0.96 | 3 Methodology, Generative Large Language Models; PDF p. 4; 3 Methodology; PDF p. 4 | "In this work, we use pre-trained LLMs without further finetuning them." / "In this work, we use pre-trained LLMs without further finetuning them." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6b__opus.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.81 · Liquid d1.2-ultra 0.87 · Baseten bison-1 0.55 | 5 Experiments, Implementation; PDF p. 9; 5 Experiments; PDF p. 9 | "Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings. The prompts and other implementation details can be found in the Appendix." / "Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6c__opus.jpg|image]] |
| S-31 | 6d: Output | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.77 · Liquid d1.2-ultra 0.82 · Baseten bison-1 0.83 | 3 Methodology; PDF p. 4; Section 3.3, Review Module, following Equation 4; PDF p. 7 | "The system generates numerical scores (soundness, presentation, contribution, overall, confidence), lists weaknesses and strengths, and predicts the acceptance outcome (accept or reject)." / "The system generates numerical scores (soundness, presentation, contribution, overall, confidence), lists weaknesses and strengths, and predicts the acceptance outcome (accept or reject)." / "where the score, accompanied by a summary of supporting arguments, is formatted into plain text and passed on to subsequent review stages." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6d__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6d__sol.jpg|image]] |
| S-32 | 6e: Classification thresholds | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.94 · Baseten bison-1 0.99 | 5.3 Paper Reviewing; PDF p. 12 | "In GAR, we set the decision threshold at a score of 6, aligned with the ”Weak Accept” category from ICLR’s review standards, and compare this threshold-based reviewers with vanilla GAR." / "we set the decision threshold at a score of 6, aligned with the ”Weak Accept” category from ICLR’s review standards, and compare this threshold-based reviewers with vanilla GAR." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-6e__opus.jpg|image]] |
| S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.34 · Liquid d1.2-ultra 0.58 · Baseten bison-1 0.53 | 5.1 LLM vs Human Reviews; PDF p. 10 | "Therefore, this experiment measures and ranks reviewers based on match outcomes, using a win matrix, coefficients from the Bradley-Terry (BT) model, and logistic regression." / "Therefore, this experiment measures and ranks reviewers based on match outcomes, using a win matrix, coefficients from the Bradley-Terry (BT) model, and logistic regression." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7a__opus.jpg|image]] |
| S-34 | 7b: Relevance to downstream use | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.65 · Liquid d1.2-ultra 0.45 · Baseten bison-1 0.47 | 5.8 Review Scores Across Different LLMs; PDF p. 14 | "This experiment examines the alignment between the LLM-based reviewer and human reviewers on key review criteria: soundness, presentation, and contribution. A subset of 1,000 papers from ICLR 2023 was selected, with both human and LLM-based reviewers providing scores for each criterion on a scale from 1 (Poor) to 4 (Excellent). Pearson correlation coefficients were calculated to measure the alignment of scores between human and LLM reviewers." / "This experiment examines the alignment between the LLM-based reviewer and human reviewers on key review criteria: soundness, presentation, and contribution." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7b__opus.jpg|image]] |
| S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.74 · Liquid d1.2-ultra 0.62 · Baseten bison-1 0.74 | 5.3 Paper Reviewing; PDF p. 11; Section 5.3, Paper Reviewing; PDF p. 11 | "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions." / "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions." / "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7c__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7c__sol.jpg|image]] |
| S-36 | 7d: Subjective interpretation | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.68 · Liquid d1.2-ultra 0.66 · Baseten bison-1 0.71 | 5.1 LLM vs Human Reviews; PDF p. 10 | "In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews. As LLM Evaluators Chiang & Lee (2023) achieve comparable performance with human evaluators, we use GPT-4o to evaluate the generated reviews. For every paper, two reviewers were randomly assigned among the six possible reviewers: Human, GAR, AI-Scientist, OpenReviewer, ReviewerGPT, and AI-Review. The human reviews were obtained from OpenReview submissions. Evaluators were tasked with selecting their preferred review between the two provided for each paper." / "Evaluators were tasked with selecting their preferred review between the two provided for each paper." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7d__opus.jpg|image]] |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.78 · Liquid d1.2-ultra 0.77 · Baseten bison-1 0.99 | 5 Experiments, Baselines; PDF p. 9; 5 Experiments; PDF p. 9 | "We compare our method with AI-Scientist Lu et al. (2024b), OpenReviewer Tyser et al. (2024), ReviewerGPT Liu & Shah (2023), and AI-Review Chiang & Lee (2023)." / "We compare our method with AI-Scientist Lu et al. (2024b), OpenReviewer Tyser et al. (2024), ReviewerGPT Liu & Shah (2023), and AI-Review Chiang & Lee (2023)." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-7e__opus.jpg|image]] |
| S-38 | 8a: Annotation guidelines | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.73 · Liquid d1.2-ultra 0.74 · Baseten bison-1 0.38 | 5.10 Comparison of Feedback Between Synthetic Reviewers and Humans; PDF p. 15; 5.10 Comparison of Feedback; PDF p. 15; Section 5.9, Human Likeliness; PDF p. 15 | "Human annotation was performed a randomly sampled subset of feedback, following established research in machine learning peer review Birhane et al. (2022); Smith et al. (2022)." / "Human annotation was performed a randomly sampled subset of feedback, following established research in machine learning peer review Birhane et al. (2022); Smith et al. (2022)." / "A 5-point Likert scale was used, where higher scores indicate a stronger resemblance to human reviewers’ style and consistency." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8a__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8a__sol.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.99 · Liquid d1.2-ultra 0.96 · Baseten bison-1 0.18 | 5.1 LLM vs Human Reviews; PDF p. 10 | "In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews." / "In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8b__opus.jpg|image]] |
| S-40 | 8c: Annotator background | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.71 · Liquid d1.2-ultra 0.71 · Baseten bison-1 0.65 | 5.1 LLM vs Human Reviews; PDF p. 10 | "In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews." / "In order to assess the quality of reviews generated by large language models, five expert evaluators were given 200 papers, each with two anonymous reviews." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-8c__opus.jpg|image]] |
| S-41 | 9a: Prompt design | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.50 · Liquid d1.2-ultra 0.75 · Baseten bison-1 0.53 | 3.1 Graph-Paper Representation; PDF p. 5; 5 Experiments, Implementation; PDF p. 9 | "We leverage a multipart LLM prompt that first identifies all entities in the text, including ideas, claims, technical details, and supporting evidences, before identifying all relationships between clearly-related entities, including the source and target entities and a description of their relationship." / "The prompts and other implementation details can be found in the Appendix." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-9a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-9a__opus.jpg|image]] |
| S-42 | 9b: Prompt-development data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | 3 Methodology; None | Neon and Opus both rate this not-reported. | none |
| S-43 | 10: Summarization | Not reported | Gemini 4 Neon (low); Claude Opus 5.5 (low) | Perplexity Decider 1.3 0.86 · Liquid d1.2-ultra 0.74 · Baseten bison-1 0.56 | 3.1 Graph-Paper Representation; 3.4 Meta-Reviewer; PDF p. 8 | "It is tasked with synthesizing an overall assessment of the submission, generating a concise but structured summary that highlights both the strengths and weaknesses of the paper, with special attention to the methodological rigor, experimental validation, and impact of the work." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-10__neon.jpg|image]] |
| S-44 | 11: Instruction tuning / alignment | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.97 · Baseten bison-1 0.92 | 3 Methodology, Generative Large Language Models; PDF p. 4; 3 Methodology; PDF p. 4 | "In this work, we use pre-trained LLMs without further finetuning them." / "In this work, we use pre-trained LLMs without further finetuning them." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-11__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-11__opus.jpg|image]] |
| S-45 | 12: Compute | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.74 · Liquid d1.2-ultra 0.87 · Baseten bison-1 0.45 | 5 Experiments, Implementation; PDF p. 9; 5 Experiments; PDF p. 9 | "For each experimental run with Llama-3.1 (8b), we utilize a single NVIDIA A100 40G GPU. Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings." / "For each experimental run with Llama-3.1 (8b), we utilize a single NVIDIA A100 40G GPU. Each run on Llama-3.1 (8b) takes approximately 20 minutes, and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-12__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-12__opus.jpg|image]] |
| S-46 | 13: Ethical approval | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | None; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-47 | 14a: Funding | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | None; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-48 | 14b: Conflicts of interest | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | None; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | None; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | None; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-51 | 14e: Data availability | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.63 · Liquid d1.2-ultra 0.66 · Baseten bison-1 0.60 | 4 Environment overview; PDF p. 9; 5 Experiments; PDF p. 9 | "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview." / "The paper and review dataset for this simulation is sourced from OpenReview and includes submissions from conferences such as ICLR." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-14e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-14e__opus.jpg|image]] |
| S-52 | 14f: Code availability | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.50 · Perplexity Decider 1.3 0.26 · Liquid d1.2-ultra 0.62 · Baseten bison-1 0.19 | 5 Experiments, Implementation; PDF p. 9; None; Section 5, Experiments, Implementation; PDF p. 9 | "The prompts and other implementation details can be found in the Appendix." / "The prompts and other implementation details can be found in the Appendix." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-14f__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-14f__sol.jpg|image]] |
| S-53 | 15: Patient/public involvement | Not reported | Gemini 4 Neon (low); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.95 · Liquid d1.2-ultra 0.84 · Baseten bison-1 0.71 | None; Section 5.2, Human Review Preferences; PDF p. 11; Whole paper | "To evaluate the quality of GAR reviews against prior work, we follow the same experimental settings as in Section 5.1, but using human evaluators." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-15__sol.jpg|image]] |
| S-54 | 16a: Flow of data | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.81 · Liquid d1.2-ultra 0.65 · Baseten bison-1 0.59 | 5.3 Paper Reviewing; PDF p. 11 | "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions. The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." / "To evaluate the effectiveness of our LLM-powered review system, we compared its decisions against a ground truth dataset comprised of 1,000 papers from the NeurIPS 23, ICLR 22, and ICLR 23 submissions. The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-16a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-16a__opus.jpg|image]] |
| S-55 | 16b: Characteristics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.55 · Liquid d1.2-ultra 0.48 · Baseten bison-1 0.49 | 5 Experiments, Datasets; PDF p. 9; None; Section 5, Experiments, Datasets; PDF p. 9 | "Each paper was retrieved by at least three reviewers." / "We primary conduct the experiments on the ICLR 2023 dataset, which consists of 3,797 papers obtained from Openreview." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-16b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-16b__sol.jpg|image]] |
| S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | 5 Experiments; None | Neon and Opus both rate this not-reported. | none |
| S-57 | 16d: N per analysis | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.27 · Liquid d1.2-ultra 0.50 · Baseten bison-1 0.53 | 5.10 Comparison of Feedback Between Synthetic Reviewers and Humans; PDF p. 15; 5.3 Paper Reviewing, Table 3; PDF p. 12 | "Human annotation was performed a randomly sampled subset of feedback, following established research in machine learning peer review Birhane et al. (2022); Smith et al. (2022)." / "Table 3: Performance comparison of GAR and baselines on three datasets, each consisting of 1,000 papers." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-16d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/tripod-16d__opus.jpg|image]] |
| S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | None; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-59 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.98 · Baseten bison-1 0.99 | Experiments, Table 4; PDF p. 12; Section 5.4, Table 4; PDF p. 12 | "Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers. Lines 3-5 report results for different approaches to select reviewers’ persona. Line 6 highlights the performance without memory module." / "Table 4: Ablation study of GAR on three datasets, each consisting of 1,000 papers." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/ablation-experiments__opus.jpg|image]] |
| S-60 | Uncertainty Intervals | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50 · Perplexity Decider 1.3 0.63 · Liquid d1.2-ultra 0.61 · Baseten bison-1 0.18 | Experiments, Section 5.11, Table 8; PDF p. 17; Section 5 Experiments, Implementation; PDF p. 9 | "The results, shown in Table 8, demonstrate that GPT-4o achieves the highest overall scores across all datasets, with a mean score of 4.11 ± 0.10 on ICLR 2023." / "and all results reported are averaged over 20 independent runs to ensure reliability and robustness of the findings." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/confidence-intervals__opus.jpg|image]] |
| S-61 | Chance-Corrected Metrics | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.64 · Liquid d1.2-ultra 0.64 · Baseten bison-1 0.89 | Experiments, Table 3; Section 5.3 Paper Reviewing, Table 3; PDF p. 11; Section 5.3, Paper Reviewing; Table 3 on PDF page 12; PDF p. 11 | "Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66." / "Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/chance-corrected-metrics__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/chance-corrected-metrics__sol.jpg|image]] |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.50 · Perplexity Decider 1.3 0.48 · Liquid d1.2-ultra 0.59 · Baseten bison-1 0.47 | Introduction; PDF p. 2; Section 5 Experiments | "We validate the framework through experiments comparing its performance to human reviewers, highlighting its potential to improve both feedback quality and consistency. We further explore insightful experiments, such as evaluating the impact of reviewer expertise levels and examining fairness in human reviews." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/study-type__neon.jpg|image]] |
| S-63 | Effect size | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.41 · Liquid d1.2-ultra 0.54 · Baseten bison-1 0.20 | Experiments, Section 5.8, Figure 4; PDF p. 14; Section 5.1, Table 1; PDF p. 11 | "Pearson correlation coefficients were calculated to measure the alignment of scores between human and LLM reviewers." / "GAR leads with a score of 0.684, outperforming the human reviewer at 0.523." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/effect-size__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/effect-size__opus.jpg|image]] |
| S-64 | Exact p-values | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.28 · Liquid d1.2-ultra 0.60 · Baseten bison-1 0.91 | Experiments, Section 5.12; PDF p. 17; Section 5.3, Table 3 caption; PDF p. 12 | "While GPT-4o exhibits significantly higher F1-score scores (t-test p < 0.05), GPT-4o-mini achieves similar performance but with a lower inference time." / "The improvement of GAR over baselines is statistically significant (measured by student’s t-test at p < 0.05)." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/exact-p-values__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/exact-p-values__opus.jpg|image]] |
| S-65 | Hype/spin | Not addressed | Gemini 4 Neon (low); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50 · Perplexity Decider 1.3 0.37 · Liquid d1.2-ultra 0.31 · Baseten bison-1 0.59 | Abstract; PDF p. 1; Section 5.2 Human Review Preferences; PDF p. 11 | "Beyond mere performance comparison, we conduct insightful experiments, such as evaluating the impact of reviewer expertise and examining fairness in reviews." / "These findings underscore GAR’s capability to produce high-quality, contextually informed reviews, positioning it above both conventional AI-based methods and human reviewers." | [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/bougieGenerativeAdversarialReviews2024a/spin__opus.jpg|image]] |

</details>


<details class="provenance-quiet">
<summary>Property sources (where each value in the Properties above came from)</summary>

| Property | Source |
| --- | --- |
| `dg_type` | template |
| `status` | write_src.py |
| `keywords` | not extracted by the pipeline yet |
| `rating` | set by JP after review |
| `tags` | quality-signals export (signal tag plus rating) |
| `doi` | citekey_resolver.py (vault-pattern) |
| `license` | link check in the provenance store |
| `license_source` | n/a |
| `oa_status` | needs the open-access lookup (oa_lookup.py) |
| `citationCount` | OpenAlex, provenance store |
| `citationCountSource` | n/a |
| `predatoryPublisherFlag` | not checked |
| `critiqueStatus` | not checked |
| `authors` | extraction (picost) |
| `authorTrackRecord` | OpenAlex, provenance store |
| `pubType` | provenance store |
| `selfCitationRate` | provenance store |
| `selfCitationChecked` | provenance store |
| `doajListed` | DOAJ, provenance store |
| `pubpeerCommentCount` | PubPeer, provenance store |
| `crossNodeChecked` | needs the cross-node check |
| `crossNodeCorroborated` | needs the cross-node check |
| `nameConsistency` | not checked |
| `nameConsistencyNote` | n/a |
| `apaTitle` | extraction (picost) |
| `apaContainer` | extraction (picost) |
| `apaYear` | extraction (picost) |
| `apaVolume` | needs the Crossref record |
| `apaArticleNumber` | needs the Crossref record |
| `apaLandingUrl` | built from the DOI |
| `apaAuthors` | extraction (picost) |
| `peerReviewStatus` | provenance store |
| `peerReviewNote` | provenance store |
| `curatedWithModel` | call log of the run |
| `curatedWithModelDate` | call log of the run |
| `citekey` | vault |
| `nodeTypeId` | Discourse Graph node type of Source pages |
| `nodeInstanceId` | new time-ordered id (UUID 7) on first write, kept on every rewrite |

</details>


<details class="provenance-quiet">
<summary>AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 · 2026-11-28 · not yet human-checked</summary>

| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon | judged the Evidence bullets; rated the two tables | extracted findings from the PDF, checked node details, judged Evidence bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4<br>picost-v7<br>rate-signals-v3<br>src-judge-v1 | high, low, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4<br>quote-check-v1<br>recheck-v2<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets |
| Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 | adjudicate-v2<br>draft-nodes-v4 | high, medium | not yet human-checked | person spot-checks |
| Claude Opus 5.5 | rated the two tables | rated quality signals and TRIPOD items | `claude-opus-5-5`, 2026-11-28 | rate-signals-v3 | medium | not yet human-checked | quote found in PDF by script; verifier models score it |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
