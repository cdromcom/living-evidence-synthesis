---
dg_type: "Source"
status: "test, not validated"
aliases:
  - "tyserAIDrivenReviewSystems2024"
cssclasses:
  - "src-page"
displayTitle: "Tyser et al. 2024 - AI-Driven Review Systems"
keywords: "not available"
rating: "not rated"
tags:
  - "dg/source"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/not-justified"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
doi: "10.48550/arxiv.2408.10365"
license: "not available"
license_source: "not available"
oa_status: "not available"
citationCount: 80
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "Keith Tyser"
  - "Ben Segev"
  - "Gaston Longhitano"
  - "Xin-Yu Zhang"
  - "Zachary Meeks"
  - "Jason Lee"
  - "Uday Garg"
  - "Nicholas Belsten"
  - "Avi Shporer"
  - "Madeleine Udell"
  - "Dov Te'eni"
  - "Iddo Drori"
authorTrackRecord: "OpenAlex matches 1 retracted work(s) to author(s) of this paper, but no ORCID could be compared (the retracted work has none for that author, or it is not in Crossref), so this is a possible name clash and needs a person to check: 'Exploring the MIT Mathematics and EECS Curriculum Using Large Language' (2023)."
pubType: "not available"
selfCitationRate: 0.000
selfCitationChecked: "0 of 35 references had author metadata sharing an author"
doajListed: true
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews"
apaContainer: "arXiv"
apaYear: 2024
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/10.48550/arxiv.2408.10365"
apaAuthors:
  - given: "Keith"
    family: "Tyser"
  - given: "Ben"
    family: "Segev"
  - given: "Gaston"
    family: "Longhitano"
  - given: "Xin-Yu"
    family: "Zhang"
  - given: "Zachary"
    family: "Meeks"
  - given: "Jason"
    family: "Lee"
  - given: "Uday"
    family: "Garg"
  - given: "Nicholas"
    family: "Belsten"
  - given: "Avi"
    family: "Shporer"
  - given: "Madeleine"
    family: "Udell"
  - given: "Dov"
    family: "Te'eni"
  - given: "Iddo"
    family: "Drori"
peerReviewStatus: "not available"
peerReviewNote: "This is a preprint (arXiv) and no published version was found in OpenAlex or Crossref."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5"
curatedWithModelDate: "2026-11-28"
citekey: "tyserAIDrivenReviewSystems2024"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a22515-af31-7879-b71b-5c8bf942bbbb"
title: "AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews"
venue: "arXiv"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-11-27_batch04"
checked_by: "write_src.py checks only; no human has read this page"
---

> [!note]- Test page, not validated
> 39 item(s) are flagged for a human to examine in `tyserAIDrivenReviewSystems2024.audit.json`.

> [!success] **Summary**
> This preprint asks whether large language models (LLMs) can write useful peer reviews, judge review quality, predict human preferences, and spot problems in research reports. The authors compared anonymous reviews, tested reports with deliberately added errors, varied the review instructions, and collected user ratings.
>
> The authors conclude that model reviews can provide useful feedback and that venue guidelines and past statistics can bring recommendation scores closer to human scores. The top-ranked model still lost to human reviews head-to-head. The model penalized overclaiming more consistently than technical errors and reported higher confidence than human reviewers. The paper does not report how accurately the fine-tuned models predict preferences for peer reviews or how many users submitted ratings.

### ❓ Question

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]

- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]

- [[sysrev/dgraph/questions/QUE - How well can LLMs predict which of two LLM-generated reviews people will prefer|QUE Q-Q3 - How well can LLMs predict which of two LLM-generated reviews people will prefer]]

- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q4 - How well can LLMs identify errors in research reports]]

- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]

- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]

- [[sysrev/dgraph/questions/QUE - How do users rate LLM-generated peer reviews|QUE Q-Q7 - How do users rate LLM-generated peer reviews]]

### 🔬 Methods

- [[sysrev/dgraph/evidence/EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command|EVD E-F1 - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command R+, Claude 3 Opus, and Gemini Pro (Bard) (Bradley-Terry scores 0.558 vs. 0.501, 0.277, 0.000, and -0.522).]] **Design.** The authors randomly matched anonymous reviews of the same report and compared the preferences of expert and model judges.

> [!grounding]- 🪏 Grounding screenshot: Table 1, p. None
> **Caption:** Human preference ranking of reviewers.
>
> **Cited by:** E-F1, E-F3
>
> **Source:** Tyser et al. 2024, Table 1, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-table1-p5.png]]

- **Tools.**
  - **Reviewer Arena.** Presents pairs of anonymous reviews and ranks reviewers from the votes.
  - **OpenReviewer.** Generates reviews and revision advice from reports and venue materials.
  - **Papers with Reviews.** Displays model reviews of public reports and collects user feedback.
  - **GPT-4 Turbo.** Wrote reviews and judged pairs of reviews (Tables 1 and 2, p. unnumbered).
  - **Command R+.** Wrote comparison reviews.
  - **Claude 3 Opus.** Wrote comparison reviews (Table 1, p. unnumbered).
  - **Gemini Pro (Bard).** Wrote comparison reviews.
  - **Chatbot Arena.** Supplied conversation preference data for fine-tuning, rather than peer-review preference data.

- **Sample.** Five experts received 150 reports with two anonymous reviews per report (Section 3, p. unnumbered). The paper does not give the initial pool size or exclusions for this comparison.

- **Procedure.**
  1. Collect human reviews from OpenReview.
  2. Generate model reviews of the same reports.
  3. Randomly assign a pair of anonymous reviews to each report.
  4. Ask experts and the model judge separately which review they prefer.
  5. Fit a Bradley-Terry model, which estimates each reviewer's relative strength from pairwise wins.
  6. Add venue documents in stages and compare model recommendation scores with human scores.
  7. Insert errors or remove material from reports and compare reviews of the originals and edits.
  8. Collect user ratings of model reviews.

- **Page locators.** The cited report pages have no printed page numbers.

**Table 3, p. unnumbered.** Conference reports collected with open reviews.

| Source | Number of Papers |
| --- | --- |
| ICLR 2024 | 7404 |
| ICLR 2023 | 4955 |
| NeurIPS 2023 | 12345 |
| NeurIPS 2022 | 10411 |

### 📊 Evidence

- [[sysrev/dgraph/evidence/EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win|EVD E-F2 · Experts preferred human reviews head-to-head]]

> [!grounding]- 🪏 Grounding screenshot: Figure 4, p. None
> **Caption:** Win rates between five reviewers (three closed LLMs, an open LLM, and a human reviewer) based on hu- man preferences.
>
> **Cited by:** E-F2
>
> **Source:** Tyser et al. 2024, Figure 4, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure4-p4.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro|EVD E-F3 · The model judge matched the top ranks]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its|EVD E-F4 · The model judge also preferred human reviews head-to-head]]

> [!grounding]- 🪏 Grounding screenshot: Figure 5, p. None
> **Caption:** Win rates between five reviewers (three closed LLMs, an open LLM, and a human reviewer) based on GPT 4 Turbo preferences.
>
> **Cited by:** E-F4
>
> **Source:** Tyser et al. 2024, Figure 5, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure5-p5.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after|EVD E-F5 · Venue documents moved scores toward human ratings]]

> [!grounding]- 🪏 Grounding screenshot: Figure 14, p. None
> **Caption:** Ablation of in-context LLM review scores: Average and standard deviation scores of the human reviewers and LLM review for paper correctness, technical novelty and significance, empirical novelty and significance ...
>
> **Cited by:** E-F5
>
> **Source:** Tyser et al. 2024, Figure 14, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure14-p13.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents gave slightly lower recommendations but higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]

> [!grounding]- 🪏 Grounding screenshot: Figure 31, p. None
> **Caption:** Comparison of score distributions of human reviews and GPT-4 with all documents (P5) for overall recommendation and confidence.
>
> **Cited by:** E-F7
>
> **Source:** Tyser et al. 2024, Figure 31, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure31-p36.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to|EVD E-F9 · Judges differed on which reviews explained scores better]]

> [!grounding]- 🪏 Grounding screenshot: Table 5, p. None
> **Caption:** The human review evaluator evaluates human and P5 written reviews of papers.
>
> **Cited by:** E-F9, E-F10, E-F11
>
> **Source:** Tyser et al. 2024, Table 5, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-table5-p14.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding|EVD E-F10 · Both judges rated model revision guidance higher]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific|EVD E-F11 · Judges differed on which reviews were more specific]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports made more false rejections than false acceptances against mean human|EVD E-F12 · Model scores disagreed more often toward rejection]]

- [[sysrev/dgraph/evidence/EVD - The model reviewing edited research reports penalized overclaiming most and technical errors least relative to the|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human|EVD E-F15 · The model found more shared points with humans]]

- [[sysrev/dgraph/evidence/EVD - OpenReviewer reviews scored at the high end of the user feedback scale on Papers with Reviews, with no human review|EVD E-F17 · Submitted user ratings were all high]]

> [!grounding]- 🪏 Grounding screenshot: Figure 10, p. None
> **Caption:** User feedback: Histogram of the scores for the overall quality of the reviews.
>
> **Cited by:** E-F17
>
> **Source:** Tyser et al. 2024, Figure 10, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure10-p11.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing research reports across P1-P5 scored correctness lower and confidence higher than humans, and scored|EVD E-F6 · Prompt changes did not remove higher model confidence]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than|EVD E-F8 · The fully prompted model rated novelty higher]]

> [!grounding]- 🪏 Grounding screenshot: Figure 30, p. None
> **Caption:** Comparison of score distributions of human reviews and GPT-4 with all documents (P5) for correctness, technical and empirical novelty, and significance.
>
> **Cited by:** E-F8
>
> **Source:** Tyser et al. 2024, Figure 30, p. None.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure30-p36.png]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for|EVD E-F14 · The model spotted a flipped inequality]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model|EVD E-F16 · Review overlap sets had limited similarity]]

- [[sysrev/dgraph/evidence/EVD - The open-review dataset contained more research reports per NeurIPS year than per ICLR year (NeurIPS 2023 12,345|EVD E-F18 · The NeurIPS collections were larger than ICLR's]]

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons|CLM C-C1 - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons.]]

- [[sysrev/dgraph/claims/CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human|CLM C-C2 - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers.]]

- [[sysrev/dgraph/claims/CLM - The LLM detected some problems, such as overclaiming, more reliably than failures to follow expected scientific norms|CLM C-C3 - The LLM detected some problems, such as overclaiming, more reliably than failures to follow expected scientific norms.]]

- [[sysrev/dgraph/claims/CLM - Users who gave feedback generally rated OpenReviewer reviews as very good to exceptional|CLM C-C4 - Users who gave feedback generally rated OpenReviewer reviews as very good to exceptional.]]

- [[sysrev/dgraph/claims/CLM - The authors report that GPT-4 simulated a multi-role editorial process in minutes rather than the months a human|CLM C-C5 - The authors report that GPT-4 simulated a multi-role editorial process in minutes rather than the months a human process takes.]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - The venue documents used to bring LLM review scores closer to human scores need yearly updates|CVT V-V1 - The venue documents used to bring LLM review scores closer to human scores need yearly updates.]]

- [[sysrev/dgraph/caveats/CVT - Predictions of which review people will prefer may not generalize because different people can prefer different|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]

- [[sysrev/dgraph/caveats/CVT - LLM evaluators can favor the first option or a longer review regardless of quality|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]

- [[sysrev/dgraph/caveats/CVT - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical|CVT V-V4 - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors.]]

- [[sysrev/dgraph/caveats/CVT - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did|CVT V-V5 - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did.]]

- [[sysrev/dgraph/caveats/CVT - Some users wanted more detailed explanations in review sections such as correctness|CVT V-V6 - Some users wanted more detailed explanations in review sections such as correctness.]]

- [[sysrev/dgraph/caveats/CVT - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]

- [[sysrev/dgraph/caveats/CVT - GPT-4 struggled to identify when authors had not followed expected scientific norms|CVT V-V8 - GPT-4 struggled to identify when authors had not followed expected scientific norms.]]

### 📄 Not reported

- Digital object identifier.

- Agreement among the expert judges in Reviewer Arena.

- Exact sample sizes for the prompt tests, blind evaluations, score disagreement analysis, error tests, summary comparisons, and score distribution comparisons.

- Number of user feedback submissions.

- Statistical significance tests or confidence intervals for rankings, win rates, blind ratings, prompt tests, and summary overlap.

- Quantitative performance of the fine-tuned preference predictors, such as accuracy, log loss, or competition rank.

- Empirical evaluation of figure analysis, adaptive review questions, or the simulated editorial dialogue.

- Exact time and cost per automated review.

- Dates of experiments, human evaluations, and user feedback collection.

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
| Validity | **Reproducibility** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt."* `PDF p. 13` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟡 Partial | two raters | Partial. *"Figure 14 shows the average and standard deviation scores of the human reviewers and LLM review for paper correctness, technical novelty and significance, empirical novelty and ..."* `PDF p. 13` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🔴 Not addressed | two raters | Not addressed. Neon and Opus both rate this not-addressed. [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"This work develops proof-of-concept LLM reviewing systems that quickly deliver consistent, high-quality reviews and evaluate their quality."* `PDF p. 1` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Partly reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟢 Addressed | two raters | Addressed. *"This work quantifies and ranks reviewers based on observed match outcomes using a win matrix, Bradley-Terry (BT) model coefficients, and logistic regression."* `PDF p. 4` [S-63] |
| Transparency | **Exact p-values** | 🔴 Not addressed | two raters | Not addressed. Neon and Opus both rate this not-addressed. [S-64] |
| Integrity | **Hype/spin** | 🔴 Not addressed | two raters | Not addressed. *"We mitigate the risks of misuse, inflated review scores, overconfident ratings, and skewed score distributions by augmenting the LLM with multiple documents, including the review form ..."* `PDF p. 1` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ❌ Not reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ❌ Not reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (8% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 8% AI, 0% AI-assisted, 92% human. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ⚠️ Partly reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ⚠️ Partly reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | ➖ No link in the paper | script: link opened now | No code link was found in the main text (checked 2026-11-29). |
| Openness | **Dataset link live** | ➖ No link in the paper | script: link opened now | No data link was found in the main text (checked 2026-11-29). |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-29). |
| Openness | **Code Quality** | ➖ Not assessed | script (howfairis) | There is no code repository to assess. |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | There is no dataset link to assess. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 74 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 1 low, 4 medium, 6 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 49% (low) | script (counted from the TRIPOD-LLM table) | 11 fully, 17 partial, 12 not reported, 0 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"The evaluators were asked which of the two reviews for each paper they preferred. Therefore, this methodology evaluates the relative quality of each reviewer as determined by human ..."* `PDF p. 4` [S-01] |
| **Internal validity**: could the comparison be biased? | 🔴 | High risk. *"Inspired by autoevaluation we repeat our evaluation using GPT-4 for providing preferences. Figure 5 and in Table 2. Using GPT-4 instead of a human evaluator to choose between two reviews ..."* `PDF p. 5` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper. Each paper was randomly ..."* `PDF p. 4` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🔴 | High risk. *"Once the BT coefficients ξ are estimated, competitors are ranked from strongest to weakest based on these coefficients. The competitors are ranked by sorting the ξ values in descending ..."* `PDF p. 5` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟡 | Some concerns. *"The supplementary materials consist of 20 Appendices including dataset details, user interface and feedback, prompts, example papers, review questions and scores, evaluation results, and ..."* `PDF p. 2` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟢 | Addressed. *"Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human ..."* `PDF p. 4` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🔴 | Not addressed. *"We generate three datasets by data augmentation applied to the original competition training dataset:"* `PDF p. 38` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🟡 | Partial. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper."* `PDF p. 4` [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🔴 | Not justified. No sentence in the paper justifies the sample size used (keyword scan and reading of the methods pages by one reader, Claude, 2026-11-28; the 27 Nov Neon ... [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🟡 | Partial. *"Figure 14 shows the average and standard deviation scores of the human reviewers and LLM review for paper correctness, technical novelty and significance, empirical novelty and ..."* `PDF p. 13` [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🔴 | Not addressed. *"We mitigate the risks of misuse, inflated review scores, overconfident ratings, and skewed score distributions by augmenting the LLM with multiple documents, including the review form ..."* `PDF p. 1` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟢 | Examined 74 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟢 | Addressed. *"P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt."* `PDF p. 13` [S-16] |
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
| **1** | Title | ✅ | Fully reported. *"AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews"* `PDF p. 1` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"Why do the Artificial Intelligence, Machine Learning, and Computer Vision communities need AI-based reviews of papers? (i) AI-based reviews provide early feedback to authors for their work ..."* `PDF p. 1` [S-20] |
| **3b** | Background: target population | ✅ | Fully reported. *"We provide the value of reviews made available to a larger audience using OpenReviewer as an AI reviewing tool to power Papers with Reviews. In particular, we envision the following use ..."* `PDF p. 2` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"Our key contributions are: 1. Three AI review systems: (i) OpenReviewer for automatic peer review with LLMs; (ii) Papers with Reviews an online paper review platform; and (iii) Reviewer ..."* `PDF p. 2` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper. Each paper was randomly ..."* `PDF p. 4` [S-23] |
| **5b** | Data points + distribution | ⚠️ | Partly reported. *"Table 3: Number of papers collected by venue, with open reviews. Source Number of Papers ICLR 2024 7404 ICLR 2023 4955 NeurIPS 2023 12345 NeurIPS 2022 10411"* `PDF p. 10` [S-24] |
| **5c** | Date range of data | ⚠️ | Partly reported. *"Table 3: Number of papers collected by venue, with open reviews. Source Number of Papers ICLR 2024 7404 ICLR 2023 4955 NeurIPS 2023 12345 NeurIPS 2022 10411"* `PDF p. 10` [S-25] |
| **5d** | Pre-processing / quality checks | ⚠️ | Partly reported. *"We generate three datasets by data augmentation applied to the original competition training dataset: (i) The first augmented dataset is created by paraphrasing the original prompts while ..."* `PDF p. 38` [S-26] |
| **5e** | Missing / imbalanced data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+."* `PDF p. 4` [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"We experimented with three open weight LLMs: Gemma-2-9b-it, Llama-3.1-8b, and Mistral-Nemo-Instruct-2407. We quantize these models into 4 bits. We perform data augmentation, hyperparameter ..."* `PDF p. 38` [S-29] |
| **6c** | Inference settings / prompting | ⚠️ | Partly reported. *"Inference. We optimize sequence lengths between 512 to 8192, with increments of 512, and batch size between values of 2, 4, and 8. These are applied to all three quantized models for a ..."* `PDF p. 38` [S-30] |
| **6d** | Output | ⚠️ | Partly reported. *"We use GPT-4 function calling to get structured responses of points and avoid spurious text. Next, GPT-4 compares sets of summary points: human-human and human-LLM reviews. Finally, GPT-4 ..."* `PDF p. 6` [S-31] |
| **6e** | Classification thresholds | ✅ | Fully reported. *"One paper that the LLM accepted with a score of at least 7 was rejected by the average of the human reviewers with a score of at most 3."* `PDF p. 14` [S-32] |
| **7a** | Quality metrics | ✅ | Fully reported. *"This work quantifies and ranks reviewers based on observed match outcomes using a win matrix, Bradley-Terry (BT) model coefficients, and logistic regression."* `PDF p. 4` [S-33] |
| **7b** | Relevance to downstream use | ✅ | Fully reported. *"Our work introduces a live, dynamic source of review evaluation and utilizes human preferences as a direct metric, aiming to reflect real-world academic review evaluation more accurately."* `PDF p. 4` [S-34] |
| **7c** | Outcome definition | ✅ | Fully reported. *"Considering the average human review rating as ground truth, we analyze false positives and negatives."* `PDF p. 14` [S-35] |
| **7d** | Subjective interpretation | ⚠️ | Partly reported. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper."* `PDF p. 4` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human ..."* `PDF p. 4` [S-37] |
| **8a** | Annotation guidelines | ⚠️ | Partly reported. *"The evaluation is on a scale of 0-5 (0 being the worst, five the best). For the third question, a score of 0 indicates a content-free review."* `PDF p. 14` [S-38] |
| **8b** | Annotators + IAA | ⚠️ | Partly reported. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper."* `PDF p. 4` [S-39] |
| **8c** | Annotator background | ⚠️ | Partly reported. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper."* `PDF p. 4` [S-40] |
| **9a** | Prompt design | ⚠️ | Partly reported. *"The LLM is set to play different roles: program chair (PC), senior area chair (SAC), area chair (AC), and reviewers (R). The human editorial process is simulated given corresponding prompts ..."* `PDF p. 30` [S-41] |
| **9b** | Prompt-development data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-42] |
| **10** | Summarization | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-43] |
| **11** | Instruction tuning / alignment | ⚠️ | Partly reported. *"Our fine-tuned model is adapted to address these biases by training on a curated dataset and incorporating a series of alignment techniques."* `PDF p. 5` [S-44] |
| **12** | Compute | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-45] |
| **13** | Ethical approval | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-46] |
| **14a** | Funding | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-47] |
| **14b** | Conflicts of interest | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-50] |
| **14e** | Data availability | ⚠️ | Partly reported. *"We review arXiv papers and make the reviews and scores publicly available online."* `PDF p. 2` [S-51] |
| **14f** | Code availability | ⚠️ | Partly reported. *"P Code of Key Functions in Reviewer Arena Listing 1: Compute win rate matrix from preferences."* `p. 12` [S-52] |
| **15** | Patient/public involvement | ⚠️ | Partly reported. *"User feedback is used to assess the quality and trustworthiness of the automated feedback and to continually improve the system design. We collect feedback from users in Papers with Reviews."* `PDF p. 7` [S-53] |
| **16a** | Flow of data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-54] |
| **16b** | Characteristics | ⚠️ | Partly reported. *"Table 4: Nature journal IDs and their corresponding names. Journal ID Journal Name Journal ID Journal Name 41467 Nature Communications 41594 Nature Structural & Molecular Biology 41551 ..."* `PDF p. 10` [S-55] |
| **16c** | Distribution comparison | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-56] |
| **16d** | N per analysis | ⚠️ | Partly reported. *"To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper."* `PDF p. 4` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.45 · Liquid d1.2-ultra 0.54 · Baseten bison-1 0.22 | Section 2, Reviewer Arena; PDF p. 4; Section 3; PDF p. 4 | "The evaluators were asked which of the two reviews for each paper they preferred. Therefore, this methodology evaluates the relative quality of each reviewer as determined by human evaluators through a series of one-on-one comparisons." / "Different reviews of the same paper are presented anonymously to a set of judges: human experts or LLM, who then vote on which review they find more insightful and valuable." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/construct-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/construct-validity__opus.jpg|image]] |
| S-02 | Internal Validity | High risk | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.06 · Liquid d1.2-ultra 0.28 · Baseten bison-1 0.29 | Section 3, Anonymous Human and LLM Evaluation; PDF p. 5; Section 3; PDF p. 5 | "Inspired by autoevaluation we repeat our evaluation using GPT-4 for providing preferences. Figure 5 and in Table 2. Using GPT-4 instead of a human evaluator to choose between two reviews allows to use the PPI++ estimate (Angelopoulos, Duchi, and Zrnic 2023) of the BT coefficients." / "Inspired by autoevaluation we repeat our evaluation using GPT-4 for providing preferences." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/internal-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/internal-validity__opus.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.23 · Liquid d1.2-ultra 0.39 · Baseten bison-1 0.22 | Appendix E, Table 5; PDF p. 14; Section 3; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper. Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human reviews were obtained from OpenReview submissions." / "The human review writer is an ICLR 2023 reviewer." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/external-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/external-validity__opus.jpg|image]] |
| S-04 | Statistical Conclusion Validity | High risk | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.11 · Liquid d1.2-ultra 0.29 · Baseten bison-1 0.23 | Section 3, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3, Table 1; PDF p. 5 | "Once the BT coefficients ξ are estimated, competitors are ranked from strongest to weakest based on these coefficients. The competitors are ranked by sorting the ξ values in descending order, expressed as Ranked Competitors = sort(ξ, descending) (Appendix P). The resulting Bradley Terry coefficients and ranking of reviewer for our results are shown in Table 1." / "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/statistical-rigor__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/statistical-rigor__opus.jpg|image]] |
| S-05 | Reproducibility | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.05 · Liquid d1.2-ultra 0.12 · Baseten bison-1 0.05 | Section 1, Introduction; PDF p. 2; Section 1; PDF p. 2 | "The supplementary materials consist of 20 Appendices including dataset details, user interface and feedback, prompts, example papers, review questions and scores, evaluation results, and code." / "The supplementary materials consist of 20 Appendices including dataset details, user interface and feedback, prompts, example papers, review questions and scores, evaluation results, and code." / "The supplementary materials consist of 20 Appendices including dataset details, user interface and feedback, prompts, example papers, review questions and scores, evaluation results, and code." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/reproducibility__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/reproducibility__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/reproducibility__sol.jpg|image]] |
| S-06 | Data Leakage | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Section 3 | Neon and Opus both rate this not-addressed. | none |
| S-07 | Baseline Adequacy | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.77 · Liquid d1.2-ultra 0.73 · Baseten bison-1 0.55 | Section 3, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3; PDF p. 4 | "Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human reviews were obtained from OpenReview submissions." / "Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+." / "Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human reviews were obtained from OpenReview submissions." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/baseline-adequacy__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/baseline-adequacy__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/baseline-adequacy__sol.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.86 · Baseten bison-1 0.53 | Appendix N; Appendix N, Data Augmentation for Fine-Tuning; PDF p. 38 | "We generate three datasets by data augmentation applied to the original competition training dataset:" | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/train-dev-test__opus.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Section 3 | Neon and Opus both rate this not-addressed. | none |
| S-10 | Human-Baseline Comparability | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.83 · Liquid d1.2-ultra 0.80 · Baseten bison-1 0.79 | Section 3, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." / "The human reviews were obtained from OpenReview submissions." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/human-baseline__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/human-baseline__opus.jpg|image]] |
| S-11 | Sample Size Justification | Not justified | Claude (reader, one rater) (high); Claude (reader, one rater) (high) | n/a | Section 3 | No sentence in the paper justifies the sample size used (keyword scan and reading of the methods pages by one reader, Claude, 2026-11-28; the 27 Nov Neon rating asked about a power analysis). | none |
| S-12 | Uncertainty Intervals | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.75 · Liquid d1.2-ultra 0.75 · Baseten bison-1 0.55 | Appendix D, Figure 14; PDF p. 13; Appendix D; PDF p. 13 | "Figure 14 shows the average and standard deviation scores of the human reviewers and LLM review for paper correctness, technical novelty and significance, empirical novelty and significance, overall recommendation score, and confidence." / "The human reviewers have an average recommendation score of 5.88, with a standard deviation 1.61." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/confidence-intervals__opus.jpg|image]] |
| S-13 | Chance-Corrected Metrics | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Appendix E | Neon and Opus both rate this not-addressed. | none |
| S-14 | Hype/spin | Not addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (low) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.51 · Liquid d1.2-ultra 0.46 · Baseten bison-1 0.68 | Abstract; PDF p. 1; Section 6, Conclusions; PDF p. 7 | "We mitigate the risks of misuse, inflated review scores, overconfident ratings, and skewed score distributions by augmenting the LLM with multiple documents, including the review form, reviewer guide, code of ethics and conduct, area chair guidelines, and previous year statistics, by finding which errors and shortcomings of the paper may be detected by automated reviews, and evaluating pairwise reviewer preferences." / "Our analysis reveals that the system facilitates a more efficient review process and enhances the accessibility and quality of academic literature for both authors and the broader scholarly community." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/spin__opus.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 74 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. Checks: Statistical accuracy (scripted) (ok, stat_checks.py and stat_checks_more.py, 2026-11-29) | none |
| S-16 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.95 · Liquid d1.2-ultra 0.96 · Baseten bison-1 0.90 | Appendix D, Figure 14; PDF p. 13 | "P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt." / "P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/ablation-experiments__opus.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | There is no code repository to assess. Checks: Code FAIR indicators (unavailable, GitHub API, Software Heritage, Zenodo, howfairis, 2026-11-29); Code repository (flag, GitHub API, Software Heritage, Zenodo, 2026-11-29) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | There is no dataset link to assess. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-11-29); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-11-29) | none |
| S-19 | 1: Title | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.94 · Baseten bison-1 0.95 | Title; PDF p. 1 | "AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews" / "AI-Driven Review Systems: Evaluating LLMs in Scalable and Bias-Aware Academic Reviews" | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-1__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-1__opus.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.59 · Liquid d1.2-ultra 0.64 · Baseten bison-1 0.81 | 1 Introduction; PDF p. 1; Section 1 Introduction; PDF p. 1 | "Why do the Artificial Intelligence, Machine Learning, and Computer Vision communities need AI-based reviews of papers? (i) AI-based reviews provide early feedback to authors for their work in progress, allowing authors to learn and improve their work; (ii) AI-based reviews would help conferences maintain high-quality and timely reviews for the increasing number of papers in these fields, as shown in Figure 9 in Appendix A." / "Why do the Artificial Intelligence, Machine Learning, and Computer Vision communities need AI-based reviews of papers?" | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-3a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-3a__opus.jpg|image]] |
| S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.94 · Liquid d1.2-ultra 0.82 · Baseten bison-1 0.90 | 2 Review Systems, Papers with Reviews; PDF p. 3; Section 1 Introduction; PDF p. 2 | "We provide the value of reviews made available to a larger audience using OpenReviewer as an AI reviewing tool to power Papers with Reviews. In particular, we envision the following use cases: • For authors to improve their papers: adequately citing related work, clarity, soundness etc." / "The site targets a broad audience, including researchers, students, and policymakers, offering them valuable insights into the quality and relevance of research paper database review rank & search www.paperswitheviews.com review user feedback automated review OpenReviewer paper info paper link Figure 2: Papers with Reviews: Our system collects papers from arXiv and open-access Nature journals, reviews, ranks, and displays their title, authors, abstract, review, and review score, linking back to the papers on arXiv and Nature." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-3b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-3b__opus.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.57 · Liquid d1.2-ultra 0.50 · Baseten bison-1 0.63 | Abstract; PDF p. 1; Section 1 Introduction; PDF p. 2 | "Our key contributions are: 1. Three AI review systems: (i) OpenReviewer for automatic peer review with LLMs; (ii) Papers with Reviews an online paper review platform; and (iii) Reviewer Arena for evaluating reviewers by preferences." / "We evaluate the alignment of automatic paper reviews with human reviews using an arena of human preferences by pairwise comparisons." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-4__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-4__opus.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.66 · Liquid d1.2-ultra 0.76 · Baseten bison-1 0.78 | 3 Review Evaluation Methods, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3 Review Evaluation Methods; PDF p. 4; Section 3, Anonymous Human and LLM Evaluation; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper. Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human reviews were obtained from OpenReview submissions." / "The human reviews were obtained from OpenReview submissions." / "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper. Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human reviews were obtained from OpenReview submissions." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5a__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5a__sol.jpg|image]] |
| S-24 | 5b: Data points + distribution | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.67 · Liquid d1.2-ultra 0.74 · Baseten bison-1 0.55 | 3 Review Evaluation Methods, Anonymous Human and LLM Evaluation; PDF p. 4; Appendix B, Table 3; PDF p. 10 | "Table 3: Number of papers collected by venue, with open reviews. Source Number of Papers ICLR 2024 7404 ICLR 2023 4955 NeurIPS 2023 12345 NeurIPS 2022 10411" / "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5b__opus.jpg|image]] |
| S-25 | 5c: Date range of data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.30 · Liquid d1.2-ultra 0.48 · Baseten bison-1 0.38 | Appendix B, Table 3; PDF p. 10 | "Table 3: Number of papers collected by venue, with open reviews. Source Number of Papers ICLR 2024 7404 ICLR 2023 4955 NeurIPS 2023 12345 NeurIPS 2022 10411" / "Table 3: Number of papers collected by venue, with open reviews." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5c__opus.jpg|image]] |
| S-26 | 5d: Pre-processing / quality checks | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.62 · Liquid d1.2-ultra 0.72 · Baseten bison-1 0.45 | Appendix N, Data Augmentation for Fine-Tuning; PDF p. 38; Appendix N; PDF p. 38 | "We generate three datasets by data augmentation applied to the original competition training dataset: (i) The first augmented dataset is created by paraphrasing the original prompts while keeping the associated responses unchanged." / "We generate three datasets by data augmentation applied to the original competition training dataset: (i) The first augmented dataset is created by paraphrasing the original prompts while keeping the associated responses unchanged." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-5d__sol.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.93 · Liquid d1.2-ultra 0.80 · Baseten bison-1 0.65 | 3 Review Evaluation Methods, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3 Review Evaluation Methods; PDF p. 4 | "Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+." / "Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6a__opus.jpg|image]] |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.62 · Liquid d1.2-ultra 0.67 · Baseten bison-1 0.84 | Appendix N, Fine Tuning; PDF p. 38; Appendix N; PDF p. 38 | "We experimented with three open weight LLMs: Gemma-2-9b-it, Llama-3.1-8b, and Mistral-Nemo-Instruct-2407. We quantize these models into 4 bits. We perform data augmentation, hyperparameter tuning, and bias correction." / "We experimented with three open weight LLMs: Gemma-2-9b-it, Llama-3.1-8b, and Mistral-Nemo-Instruct-2407." / "We experimented with three open weight LLMs: Gemma-2-9b-it, Llama-3.1-8b, and Mistral-Nemo-Instruct-2407. We quantize these models into 4 bits. We perform data augmentation, hyperparameter tuning, and bias correction." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6b__sol.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.80 · Liquid d1.2-ultra 0.80 · Baseten bison-1 0.68 | Appendix D, Figure 14; PDF p. 13; Appendix N; PDF p. 38 | "Inference. We optimize sequence lengths between 512 to 8192, with increments of 512, and batch size between values of 2, 4, and 8. These are applied to all three quantized models for a total of 100 trials conducted for each model to explore the hyperparameter space." / "P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6c__opus.jpg|image]] |
| S-31 | 6d: Output | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.60 · Liquid d1.2-ultra 0.83 · Baseten bison-1 0.74 | 4 Review Generation Methods, Automatic Summary Comparisons; PDF p. 6; Section 4 Review Generation Methods; PDF p. 6 | "We use GPT-4 function calling to get structured responses of points and avoid spurious text. Next, GPT-4 compares sets of summary points: human-human and human-LLM reviews. Finally, GPT-4 finds overlapping points and assigns them a similarity score based on how close they are (0-no similarity, 5-identical), providing a measure for comparison (Appendix I)." / "We use GPT-4 function calling to get structured responses of points and avoid spurious text." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6d__opus.jpg|image]] |
| S-32 | 6e: Classification thresholds | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.53 · Liquid d1.2-ultra 0.65 · Baseten bison-1 0.35 | Appendix E, Confusion matrix; PDF p. 14; Appendix E; PDF p. 14 | "One paper that the LLM accepted with a score of at least 7 was rejected by the average of the human reviewers with a score of at most 3." / "One paper that the LLM accepted with a score of at least 7 was rejected by the average of the human reviewers with a score of at most 3." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-6e__opus.jpg|image]] |
| S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.23 · Liquid d1.2-ultra 0.44 · Baseten bison-1 0.47 | 3 Review Evaluation Methods; PDF p. 4; Section 3 Review Evaluation Methods; PDF p. 4 | "This work quantifies and ranks reviewers based on observed match outcomes using a win matrix, Bradley-Terry (BT) model coefficients, and logistic regression." / "This work quantifies and ranks reviewers based on observed match outcomes using a win matrix, Bradley-Terry (BT) model coefficients, and logistic regression." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7a__opus.jpg|image]] |
| S-34 | 7b: Relevance to downstream use | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.46 · Liquid d1.2-ultra 0.59 · Baseten bison-1 0.59 | 2 Review Systems, Reviewer Arena; PDF p. 4; Section 2 Review Systems; PDF p. 4; Section 2, Papers with Reviews; PDF p. 3 | "Our work introduces a live, dynamic source of review evaluation and utilizes human preferences as a direct metric, aiming to reflect real-world academic review evaluation more accurately." / "Our work introduces a live, dynamic source of review evaluation and utilizes human preferences as a direct metric, aiming to reflect real-world academic review evaluation more accurately." / "For the scientific community, the system provides access to high-quality papers of interest based on the paper review scores and enables an analysis of trends and attributes of the growing body of knowledge represented in arXiv and open-access Nature journals." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7b__sol.jpg|image]] |
| S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.69 · Liquid d1.2-ultra 0.73 · Baseten bison-1 0.68 | 3 Review Evaluation Methods, Anonymous Human and LLM Evaluation; PDF p. 4; Appendix E, Confusion matrix; PDF p. 14; Appendix E; PDF p. 14 | "Considering the average human review rating as ground truth, we analyze false positives and negatives." / "The evaluators were asked which of the two reviews for each paper they preferred." / "Considering the average human review rating as ground truth, we analyze false positives and negatives." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7c__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7c__sol.jpg|image]] |
| S-36 | 7d: Subjective interpretation | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.71 · Liquid d1.2-ultra 0.70 · Baseten bison-1 0.64 | Appendix E, Table 5; PDF p. 14; Section 3 Review Evaluation Methods; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." / "The evaluation is on a scale of 0-5 (0 being the worst, five the best)." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7d__opus.jpg|image]] |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.89 · Liquid d1.2-ultra 0.75 · Baseten bison-1 0.93 | 6 Conclusions; PDF p. 7; Section 3 Review Evaluation Methods; PDF p. 4 | "Each paper was randomly assigned two reviewers from the list of five potential reviewers: Human, GPT-4 (Turbo-2024-04-09), Claude 3 Opus, Gemini Pro (Bard), and Command R+. The human reviews were obtained from OpenReview submissions." / "Using human reviews as a baseline, we evaluated value alignment and the process alignment of LLM reviews, i.e., we compared the quality of reviews and the adherence of the reviewing process to conference guidelines and scientific norms of practice." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-7e__opus.jpg|image]] |
| S-38 | 8a: Annotation guidelines | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.64 · Liquid d1.2-ultra 0.55 · Baseten bison-1 0.47 | 2 Review Systems, Reviewer Arena; PDF p. 4; Appendix E, Table 5; PDF p. 14 | "The evaluation is on a scale of 0-5 (0 being the worst, five the best). For the third question, a score of 0 indicates a content-free review." / "Different reviews of the same paper are presented anonymously to a set of judges: human experts or LLM, who then vote on which review they find more insightful and valuable." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-8a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-8a__opus.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.97 · Baseten bison-1 0.35 | 3 Review Evaluation Methods, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3 Review Evaluation Methods; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." / "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-8b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-8b__opus.jpg|image]] |
| S-40 | 8c: Annotator background | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.69 · Liquid d1.2-ultra 0.67 · Baseten bison-1 0.59 | 3 Review Evaluation Methods, Anonymous Human and LLM Evaluation; PDF p. 4; Section 3 Review Evaluation Methods; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." / "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-8c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-8c__opus.jpg|image]] |
| S-41 | 9a: Prompt design | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.52 · Liquid d1.2-ultra 0.55 · Baseten bison-1 0.59 | Appendix D, Review Scores; PDF p. 13; Appendix J, Figure 29; PDF p. 32; Appendix J; PDF p. 30 | "The LLM is set to play different roles: program chair (PC), senior area chair (SAC), area chair (AC), and reviewers (R). The human editorial process is simulated given corresponding prompts described in Table 9 in the Appendix, reducing the editorial process time from human months to machine minutes." / "Figure 29: Meta prompt for editorial review process." / "P1 includes the full paper text (P) and conference review form (RF). P2 adds the reviewer guide (RG). P3 adds the code of ethics (CE) and code of conduct (CC)." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-9a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-9a__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-9a__sol.jpg|image]] |
| S-42 | 9b: Prompt-development data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-43 | 10: Summarization | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-44 | 11: Instruction tuning / alignment | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.86 · Liquid d1.2-ultra 0.91 · Baseten bison-1 0.50 | 3 Review Evaluation Methods, Automatic LLM Prediction of Human Preference; PDF p. 5; Section 3 Review Evaluation Methods; PDF p. 5 | "Our fine-tuned model is adapted to address these biases by training on a curated dataset and incorporating a series of alignment techniques." / "Our fine-tuned model is adapted to address these biases by training on a curated dataset and incorporating a series of alignment techniques." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-11__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-11__opus.jpg|image]] |
| S-45 | 12: Compute | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-46 | 13: Ethical approval | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-47 | 14a: Funding | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-48 | 14b: Conflicts of interest | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-51 | 14e: Data availability | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.48 · Liquid d1.2-ultra 0.48 · Baseten bison-1 0.45 | Abstract; PDF p. 1; Section 1 Introduction; PDF p. 2 | "We review arXiv papers and make the reviews and scores publicly available online." / "We make the reviews of publicly available arXiv and open-access Nature journal papers available online, along with a free service which helps authors review and revise their research papers and improve their quality." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-14e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-14e__opus.jpg|image]] |
| S-52 | 14f: Code availability | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.13 · Liquid d1.2-ultra 0.39 · Baseten bison-1 0.45 | Appendix P, Listings 1-4; PDF p. 40 (printed p. 12); Appendix P; PDF p. 40 (printed p. 12) | "P Code of Key Functions in Reviewer Arena Listing 1: Compute win rate matrix from preferences." / "P Code of Key Functions in Reviewer Arena" | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-14f__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-14f__opus.jpg|image]] |
| S-53 | 15: Patient/public involvement | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.71 · Liquid d1.2-ultra 0.79 · Baseten bison-1 0.67 | 5 User Feedback and Limitations; PDF p. 7; Section 5 User Feedback and Limitations; PDF p. 7 | "User feedback is used to assess the quality and trustworthiness of the automated feedback and to continually improve the system design. We collect feedback from users in Papers with Reviews." / "User feedback is used to assess the quality and trustworthiness of the automated feedback and to continually improve the system design." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-15__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-15__opus.jpg|image]] |
| S-54 | 16a: Flow of data | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-55 | 16b: Characteristics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.51 · Liquid d1.2-ultra 0.47 · Baseten bison-1 0.36 | Appendix B, Table 3; PDF p. 10; Appendix B, Table 4; PDF p. 10 | "Table 4: Nature journal IDs and their corresponding names. Journal ID Journal Name Journal ID Journal Name 41467 Nature Communications 41594 Nature Structural & Molecular Biology 41551 Nature Biomedical Engineering 42003 Communications Biology 41556 Nature Cell Biology 42004 Communications Chemistry 41559 Nature Ecology & Evolution 42005 Communications Physics 41562 Nature Human Behaviour 43246 Communications Materials 41564 Nature Microbiology 43247 Communications Earth & Environment 41586 Nature 43856 Communications Medicine" / "Table 3: Number of papers collected by venue, with open reviews." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-16b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-16b__opus.jpg|image]] |
| S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-57 | 16d: N per analysis | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.61 · Liquid d1.2-ultra 0.65 · Baseten bison-1 0.42 | Appendix E; PDF p. 14; Section 3 Review Evaluation Methods; PDF p. 4 | "To evaluate the quality of the LLM-generated reviews, five expert evaluators were provided with 150 papers together with two anonymous reviews for each paper." / "Table 5 shows the average evaluation results on a randomized sample of 5% of the papers evaluated by human experts." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-16d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/tripod-16d__opus.jpg|image]] |
| S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Not reported | Neon and Opus both rate this not-reported. | none |
| S-59 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.95 · Liquid d1.2-ultra 0.96 · Baseten bison-1 0.90 | Appendix D, Figure 14; PDF p. 13 | "P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt." / "P1, P2, P3, P4, P5 ablate the increasing documents used in the GPT-4 context prompt." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/ablation-experiments__opus.jpg|image]] |
| S-60 | Uncertainty Intervals | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.75 · Liquid d1.2-ultra 0.75 · Baseten bison-1 0.55 | Appendix D, Figure 14; PDF p. 13; Appendix D; PDF p. 13 | "Figure 14 shows the average and standard deviation scores of the human reviewers and LLM review for paper correctness, technical novelty and significance, empirical novelty and significance, overall recommendation score, and confidence." / "The human reviewers have an average recommendation score of 5.88, with a standard deviation 1.61." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/confidence-intervals__opus.jpg|image]] |
| S-61 | Chance-Corrected Metrics | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Appendix E | Neon and Opus both rate this not-addressed. | none |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.71 · Liquid d1.2-ultra 0.85 · Baseten bison-1 0.71 | Abstract; PDF p. 1; Section 6, Conclusions; PDF p. 7 | "This work develops proof-of-concept LLM reviewing systems that quickly deliver consistent, high-quality reviews and evaluate their quality." / "This work leverages LLMs in the review process, addressing challenges and offering proof-of-concept LLM review tools." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/study-type__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/study-type__opus.jpg|image]] |
| S-63 | Effect size | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.10 · Liquid d1.2-ultra 0.28 · Baseten bison-1 0.26 | Section 3, Table 1; PDF p. 5; Section 3, paragraph introducing the Table 1 ranking; PDF p. 5; Section 3; PDF p. 4 | "This work quantifies and ranks reviewers based on observed match outcomes using a win matrix, Bradley-Terry (BT) model coefficients, and logistic regression." / "The resulting Bradley Terry coefficients and ranking of reviewer for our results are shown in Table 1." / "The resulting Bradley Terry coefficients and ranking of reviewer for our results are shown in Table 1." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/effect-size__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/effect-size__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/effect-size__sol.jpg|image]] |
| S-64 | Exact p-values | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Section 3 | Neon and Opus both rate this not-addressed. | none |
| S-65 | Hype/spin | Not addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (low) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.51 · Liquid d1.2-ultra 0.46 · Baseten bison-1 0.68 | Abstract; PDF p. 1; Section 6, Conclusions; PDF p. 7 | "We mitigate the risks of misuse, inflated review scores, overconfident ratings, and skewed score distributions by augmenting the LLM with multiple documents, including the review form, reviewer guide, code of ethics and conduct, area chair guidelines, and previous year statistics, by finding which errors and shortcomings of the paper may be detected by automated reviews, and evaluating pairwise reviewer preferences." / "Our analysis reveals that the system facilitates a more efficient review process and enhances the accessibility and quality of academic literature for both authors and the broader scholarly community." | [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/tyserAIDrivenReviewSystems2024/spin__opus.jpg|image]] |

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
| Gemini 4 Neon | judged the Evidence bullets; rated the two tables | extracted findings from the PDF, checked node details, fixed low-scoring EVDs, judged Evidence bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4<br>evd-fix-v1<br>picost-v7<br>rate-signals-v3<br>src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; decision models rescore; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4<br>quote-check-v1<br>recheck-v2<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets |
| Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 | adjudicate-v2<br>draft-nodes-v4 | high, medium | not yet human-checked | person spot-checks |
| Claude Opus 5.5 | rated the two tables | rated quality signals and TRIPOD items | `claude-opus-5-5`, 2026-11-28 | rate-signals-v3 | medium | not yet human-checked | quote found in PDF by script; verifier models score it |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
