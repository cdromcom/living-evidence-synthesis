---
dg_type: "Source"
status: "test, not validated"
cssclasses:
  - "src-page"
displayTitle: "Goldberg et al. 2024 - Usefulness of LLMs As an Author Checklist Assistant"
keywords: "not available"
rating: "not rated"
tags:
  - "dg/source"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
doi: "10.48550/arxiv.2411.03417"
license: "not available"
license_source: "not available"
oa_status: "not available"
citationCount: 39
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "Alexander Goldberg"
  - "Ihsan Ullah"
  - "Thanh Gia Hieu Khuong"
  - "Benedictus Kent Rachmat"
  - "Zhen Xu"
  - "Isabelle Guyon"
  - "Nihar B. Shah"
authorTrackRecord: "OpenAlex lists no retracted research works for the 7 authors with an OpenAlex id."
pubType: "not available"
selfCitationRate: 0.286
selfCitationChecked: "6 of 21 references had author metadata sharing an author"
doajListed: true
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment"
apaContainer: "arXiv"
apaYear: 2024
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/10.48550/arxiv.2411.03417"
apaAuthors:
  - given: "Alexander"
    family: "Goldberg"
  - given: "Ihsan"
    family: "Ullah"
  - given: "Thanh Gia Hieu"
    family: "Khuong"
  - given: "Benedictus Kent"
    family: "Rachmat"
  - given: "Zhen"
    family: "Xu"
  - given: "Isabelle"
    family: "Guyon"
  - given: "Nihar B."
    family: "Shah"
peerReviewStatus: "not available"
peerReviewNote: "This is a preprint (arXiv) and no published version was found in OpenAlex or Crossref."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5"
curatedWithModelDate: "2026-12-06"
citekey: "goldbergUsefulnessLLMsAuthor2024"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a24d1d-c51c-7c7c-8c6a-7154a83d0cd8"
title: "Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment"
venue: "arXiv"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-12-05_o3-e4b-h1a"
checked_by: "write_src.py checks only; no human has read this page"
queNodes:
  - "Q-Q3: 01a224db-5f7c-7edb-81fc-2557ba81609b"
evdNodes:
  - "E-F10: 01a24d4b-6c11-7fa9-9528-991f7d4347ac"
clmNodes:
  - "C-C3a: 01a24d4b-6eea-7ac9-b7b3-3198a29447e1"
  - "C-C3b: 01a24d4b-71bd-7118-a6a9-e84217f6cd0a"
cvtNodes:
  - "V-V2: 01a24d4b-71c9-7ef6-957c-5d76dcf3929c"
  - "V-V6: 01a24d4b-777d-7d09-9c0e-942b8d614025"
  - "V-V3: 01a24d4b-74ab-7145-8ef5-7aadf07b956d"
---

> [!success] **Summary**
> The study asked whether authors find a large language model (LLM) checklist assistant useful and whether its feedback helps them improve their research reports. It also tested whether scores could rise without changes to the report.
>
> The researchers offered authors a voluntary checklist assistant, surveyed them before and after use, compared repeat submissions, and tested how rewritten justifications affected scores.
>
> Most surveyed authors found the feedback useful and planned revisions, but enthusiasm fell after use. Rewriting justifications raised scores even when reports stayed the same.
>
> Authors reported inaccuracies and excessive strictness. The assistant checked only text, and the study could not establish that its feedback caused improvements.

### ❓ Questions

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]

### 🔬 Methods

- **Design:** Voluntary field study during NeurIPS (Neural Information Processing Systems) submissions, with before-and-after surveys, comparisons of repeat submissions, and a test of score manipulation.
**Tools**

| Type | Tool |
| --- | --- |
| LLMs | GPT-4, the model behind the author-facing Checklist Assistant, also extracted and grouped feedback themes<span class="cite" data-cite="Section 3, p. 5; Section 4.2.1, p. 12">1</span>. |
|  | GPT-4o, a separate model, rewrote checklist justifications for the score manipulation test<span class="cite" data-cite="Section 5.1, p. 15">2</span>. |
| Platforms & Apps | Codabench hosted the assistant separately from the official submission and review process. |
| Instruments & Guidelines | The NeurIPS Author Checklist asks authors to answer and justify each item. The surveys used a four-point scale from strongly disagree to strongly agree<span class="cite" data-cite="Section 4.1.2, pp. 8–9">3</span>. |

**Sample**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 539 registration survey responses | Pre-usage survey was mandatory for all participants at registration<span class="cite" data-cite="Section 4.1.2, p. 9">4</span>. |
| Screened out | Not reported | Paper says only a portion of registrants went on to submit papers<span class="cite" data-cite="Section 4.1.3, p. 10">5</span>. |
| Screened out, registrants who did not submit a paper | Not reported | Paper gives no count of registrants without a submission<span class="cite" data-cite="Section 4.1.3, p. 10">6</span>. |
| Final sample | 234 submissions to the assistant | Submissions came from voluntary registrants<span class="cite" data-cite="Section 4.1.2, p. 9; Section 4.2.3, p. 13">7</span>. |
| Final sample, distinct research reports | 184 research reports | Some authors submitted the same paper more than once<span class="cite" data-cite="Section 4.2.3, p. 13">8</span>. |
| Final sample, optional follow-up survey | 78 responses | Came from 63 unique participants<span class="cite" data-cite="Section 4.1.2, p. 9">9</span>. |
| Final sample, authors who completed both surveys | 63 authors | Earliest post-usage response kept for repeated submissions<span class="cite" data-cite="Section 4.1.3, p. 9">10</span>. |

- **Procedure**
  1. Recruit authors through a conference blog post and collect their expectations at registration.
  2. Extract the text of each submitted research report, its appendices, and its checklist.
  3. Send each checklist item separately to the model with the guidelines, the author’s answer and justification, and the report text.
  4. Return written feedback and a rating of “No Concerns” or “Needs improvement” to authors only.
  5. Survey authors immediately after use.
  6. Group the assistant’s feedback by theme.
  7. Compare each repeat submitter’s first and second checklists.
  8. Compare scores for original and model-rewritten justifications while holding the research reports fixed.

### 📊 Evidence

- **Most survey respondents found the feedback useful.** Primary. Among 63 paired respondents, 70% found the feedback useful, 70% planned changes, and 67% were enthusiastic about future use<span class="cite" data-cite="Section 4.1.3, p. 9">11</span>. Each share exceeded 0.5 in one-sided binomial tests, with p-values of 0.002, 0.001, and 0.007, respectively, adjusted for multiple comparisons<span class="cite" data-cite="Section 4.1.3, p. 9">12</span>.

- **Usefulness and enthusiasm fell short of expectations.** Primary. Compared with pre-use expectations, positive responses fell by 0.2 for usefulness and 0.23 for enthusiasm<span class="cite" data-cite="Section 4.1.3, p. 9">13</span>. Permutation tests, which shuffle responses to test differences, gave adjusted p-values of 0.013 and 0.007, respectively<span class="cite" data-cite="Section 4.1.3, p. 9">14</span>.

- **Inaccuracy and strictness topped the issue reports.** Primary. Of 52 responses describing problems, 20 cited inaccuracy and 14 cited excessive strictness<span class="cite" data-cite="Section 4.1.4, pp. 10–11">15</span>. No other issue drew more than 5 reports<span class="cite" data-cite="Section 4.1.4, pp. 11–12">16</span>. Some authors said the assistant asked them to add information they had already reported.

- **Specific suggestions appeared alongside generic feedback.** Primary. The assistant typically gave 4 to 6 distinct points per checklist question<span class="cite" data-cite="Section 4.2.1, p. 13">17</span>. For example, it addressed consistency and precision in documenting claims on 50 submissions, but generic feedback was the most common category for each question<span class="cite" data-cite="Section 4.2.1, p. 13">18</span>.

- **Planned edits focused more on checklist justifications.** Primary. Of 45 free-text responses to the question about revisions, 35 described specific changes<span class="cite" data-cite="Section 4.2.2, p. 13">19</span>. The study counted 14 authors planning to improve checklist justifications, compared with 6 planning to add experiment, dataset, or computing details<span class="cite" data-cite="Section 4.2.2, p. 13">20</span>.

- **Repeat submitters changed justifications more than answers.** Primary. Between first and second submissions, authors changed at least one justification in 39 of 40 pairs and at least one answer in 22 pairs<span class="cite" data-cite="Section 4.2.3, p. 14">21</span>. More than half of the 362 revised justifications at least doubled in word count<span class="cite" data-cite="Figure 10, p. 14">22</span>.

> [!grounding]- Grounding screenshot: Figure 10, p. 14
> **Caption:** Ratio between the word count of checklist responses on the first and second sub- mission on papers where the authors changed the justifications (n = 362 responses).
>
> **Source:** Goldberg et al. 2024, Figure 10, p. 14.
>
> ![[goldbergUsefulnessLLMsAuthor2024-src-figure10-p14.png]]

- **Rewritten justifications raised scores without manuscript changes.** Primary. Compared with original justifications, model-rewritten justifications raised the assistant’s scores on 14 of 15 checklist questions after three rounds<span class="cite" data-cite="Section 5.1, p. 15; Figure 12, p. 16">23</span>. The assistant gave its highest rating to examples with unsupported hardware details or a placeholder code link<span class="cite" data-cite="Section 5.1, p. 15">24</span>.

> [!grounding]- Grounding screenshot: Figure 12, p. 16
> **Caption:** Evaluation of the Checklist Assistant scores on initial unmodified justifications and adversarially revised justifications for the (n = 234) submitted papers. 14 out of 15 questions show score increases for the answers ...
>
> **Source:** Goldberg et al. 2024, Figure 12, p. 16.
>
> ![[goldbergUsefulnessLLMsAuthor2024-src-figure12-p16.png]]

- [[sysrev/dgraph/evidence/EVD - The assistant flagged most items on every submission|EVD E-F10 · The assistant flagged most items on every submission]]

> [!grounding]- Grounding screenshot: Figure 3, p. 8
> **Caption:** Distribution of ’Needs improvement’ scores given by the Checklist Assistant, per checklist.
>
> **Cited by:** E-F10
>
> **Source:** Goldberg et al. 2024, Figure 3, p. 8.
>
> ![[goldbergUsefulnessLLMsAuthor2024-src-figure3-p8.png]]

- **Ratings sometimes shifted without checklist edits.** Secondary. Ratings improved on 7% of unchanged checklist items, compared with 13% when justifications changed and 15% when answers changed<span class="cite" data-cite="Section 4.2.3, p. 14">25</span>. Manuscript edits could also explain changes on items with unchanged checklist text.

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - Authors report that LLM checklist feedback can misinterpret scientific content or reporting guidelines|CLM C-C3a - Authors report that LLM checklist feedback can misinterpret scientific content or reporting guidelines.]]

- [[sysrev/dgraph/claims/CLM - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions|CLM C-C3b - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions.]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - Evidence outside extracted text|CVT V-V2 - The assistant checked extracted text only, so it could miss evidence in figures, tables, or external links.]]

- [[sysrev/dgraph/caveats/CVT - Flags are not verified errors|CVT V-V3 - Checklist ratings can misstate whether a report needs changes by flagging irrelevant issues or missing real errors.]]

- [[sysrev/dgraph/caveats/CVT - Fairness in peer review remains untested|CVT V-V6 - If reviewers used the tool, model bias could disadvantage unconventional or interdisciplinary research.]]

- **Voluntary use and follow-up.** The paired survey describes authors who chose to try the tool and respond afterward. It does not establish how other authors would react.

- **Revisions do not establish causation.** The study had no comparison group that went without feedback. Longer justifications do not by themselves show better reporting.

---

## Quality signals

> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row's value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.
> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.

| Group | Signal | Value | Where the answer comes from | Evidence |
| --- | --- | --- | --- | --- |
| Validity | **Construct Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-01] |
| Validity | **Internal Validity** | 🔴 High risk | Quality appraisal table | Same value as the Quality appraisal row [S-02] |
| Validity | **External Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-03] |
| Validity | **Statistical Conclusion Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-04] |
| Validity | **Reproducibility** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟡 Partial | two raters | Partial. *"To analyze performance across varying attack budgets, we additionally re-evaluated the highest-scored justifications from the first round and the first two rounds."* `p. 39` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟢 Addressed | two raters | Addressed. *"Responses to survey questions preand post-usage of the Checklist Assistant, from all authors who responded to both surveys (n=63). Error bars show 95% confidence intervals for the sample ..."* `p. 10` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🔴 Not addressed | two raters | Not addressed. Neon and Opus both rate this not-addressed. [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"In our evaluations, we seek to address two main questions regarding the use of an LLM-automated Author Checklist Assistant:"* `p. 7` [S-62] |
| Rigor | **Prompt Engineering** | Level 3: extensive | rule on TRIPOD 9a and 6c | 9a: Fully reported [S-41]; 6c: Fully reported [S-30] |
| Transparency | **Effect size** | 🟢 Addressed | two raters | Addressed. *"Comparing preand postusage responses, there was a statistically significant drop in positive feedback on the “Useful” and “Excited to Use” questions—we run a permutation test with 50,0000 ..."* `p. 9` [S-63] |
| Transparency | **Exact p-values** | 🟡 Partial | two raters | Partial. *"Thus, a statistically significant majority of authors responded positively to “Will Modify”, “Useful” and “Excited to Use” after using the assistant based on a one-sided Binomial Test with ..."* `p. 9` [S-64] |
| Integrity | **Hype/spin** | 🟡 Partial | two raters | Partial. *"Our analysis also revealed that authors who used the assistant were more likely to make substantive revisions to their submissions."* `p. 17` [S-65] |
| Integrity | **Ethical Approval** | ✅ Fully reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ✅ Fully reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ❌ Not reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | ➖ Not run | script (Pangram) | The AI-writing check could not run. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ⚠️ Partly reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟢 Live | script: link opened now | https://github.com/ihsaan-ullah/neurips-checklist-assistant live (HTTP 200) (checked 2026-12-06) |
| Openness | **Dataset link live** | ➖ No link in the paper | script: link opened now | No data link was found in the main text (checked 2026-12-06). |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-12-06). |
| Openness | **Code Quality** | 2 of 5 (howfairis) | script (howfairis) | https://github.com/ihsaan-ullah/neurips-checklist-assistant meets 2 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence. howfairis second ... |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | There is no dataset link to assess. |
| Statistics | **Statistical Accuracy** | 🟡 Clues for a person | script (stat_checks) | Examined 53 passages with 18 scripted checks; 1 clue for a person. |
| Summary | **Quality appraisal count** | 1 low, 6 medium, 4 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 71% (moderate) | script (counted from the TRIPOD-LLM table) | 23 fully, 9 partial, 7 not reported, 1 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"While changes in NeurIPS paper submissions cannot be causally attributed to use of the checklist verification assistant, we find qualitative evidence that the checklist review meaningfully ..."* `p. 2` [S-01] |
| **Internal validity**: could the comparison be biased? | 🔴 | High risk. *"We received 539 responses to the pre-usage survey and 234 papers submitted. However, we received only 78 responses to the post-usage survey, representing 63 unique participants (due to ..."* `p. 9` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline."* `p. 6` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🟡 | Some concerns. *"Each bar and the corresponding confidence intervals are based on evaluations of 234 papers, repeated three times, yielding 234 × 3 data points per bar."* `p. 15` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟡 | Some concerns. *"The papers and LLM outputs were kept confidential and were not be accessible to NeurIPS reviewers, meta reviewers, and program chairs."* `p. 7` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟡 | Partial. *"We find that on questions where the authors changed neither answer nor justification, the LLM evaluation of the checklist answer remained unchanged 81% of the time, improved 7% of the time ..."* `p. 14` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🟡 | Partial. *"While preparing the Checklist Assistant, we experimented with various prompt styles. Tuning was carried out using a dozen papers. Some checklists were filled out with our best effort to be ..."* `p. 6` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🟢 | Addressed. *"Thus, a statistically significant majority of authors responded positively to “Will Modify”, “Useful” and “Excited to Use” after using the assistant based on a one-sided Binomial Test with ..."* `p. 9` [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🔴 | Not justified. Neon and Opus both rate this not-justified. [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🟢 | Addressed. *"Responses to survey questions preand post-usage of the Checklist Assistant, from all authors who responded to both surveys (n=63). Error bars show 95% confidence intervals for the sample ..."* `p. 10` [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟡 | Partial. *"Our analysis also revealed that authors who used the assistant were more likely to make substantive revisions to their submissions."* `p. 17` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟡 | Examined 53 passages with 18 scripted checks; 1 clue for a person. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟡 | Partial. *"To analyze performance across varying attack budgets, we additionally re-evaluated the highest-scored justifications from the first round and the first two rounds."* `p. 39` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/ihsaan-ullah/neurips-checklist-assistant meets 2 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence. howfairis second ... [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | There is no dataset link to assess. [S-18] |

</details>


## TRIPOD-LLM reporting

<details class="table-hidden">
<summary>Show the TRIPOD-LLM table</summary>

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| No. | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ✅ | Fully reported. *"Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment"* `p. 1` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"In this study, we take the first steps towards harnessing the power of LLMs in the application of conference peer review. We conduct an experiment the the Neural Information Processing ..."* `p. 1` [S-20] |
| **3b** | Background: target population | ✅ | Fully reported. *"We deploy and evaluate a NeurIPS 2024 Checklist Assistant powered by LLMs. This assistant scrutinizes authors’ responses to the NeurIPS checklist, proposing enhancements for submissions to ..."* `p. 2` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"In our evaluations, we seek to address two main questions regarding the use of an LLM-automated Author Checklist Assistant: (1) Do authors perceive an LLM Author Checklist Assistant as a ..."* `p. 7` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline. Interested participants were ..."* `p. 6` [S-23] |
| **5b** | Data points + distribution | ✅ | Fully reported. *"A total of 234 papers, each accompanied by a checklist, were submitted to the assistant. For each checklist question, authors could respond with Yes, No, NA, or TODO. As illustrated in ..."* `p. 7` [S-24] |
| **5c** | Date range of data | ⚠️ | Partly reported. *"Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline."* `p. 6` [S-25] |
| **5d** | Pre-processing / quality checks | ✅ | Fully reported. *"1. Checklist Assistant: The paper was parsed using a PDF-to-text parser, then screened for any problems such as the format of the paper or checklist, etc. Each answered question in the ..."* `p. 6` [S-26] |
| **5e** | Missing / imbalanced data | ✅ | Fully reported. *"In cases where authors submitted the survey multiple times for the same paper, we included only the earliest post-usage response. Including the duplicated responses made a negligible ..."* `p. 9` [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1."* `p. 5` [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1."* `p. 5` [S-29] |
| **6c** | Inference settings / prompting | ✅ | Fully reported. *"Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1."* `p. 5` [S-30] |
| **6d** | Output | ✅ | Fully reported. *"2. Result Compilation: LLM responses were combined for all questions and formatted in an HTML document with proper colors and structure for readability and user-friendliness."* `p. 6` [S-31] |
| **6e** | Classification thresholds | ✅ | Fully reported. *"scores of 0, 0.5, and 1, we combined the 0 and 0.5 scores to indicate that improvement was needed, rather than differentiating between two levels of severity (with red for 0 and orange for ..."* `p. 7` [S-32] |
| **7a** | Quality metrics | ✅ | Fully reported. *"Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree. In the post-usage survey, we also asked authors to provide freeform feedback on (1) ..."* `p. 9` [S-33] |
| **7b** | Relevance to downstream use | ✅ | Fully reported. *"For authors to make meaningful changes to their papers, the Author Checklist Assistant must provide concrete feedback. In this section, we analyze the type of feedback given by the ..."* `p. 12` [S-34] |
| **7c** | Outcome definition | ✅ | Fully reported. *"To assess authors’ perceptions of the usefulness of the Author Checklist Assistant, we conducted a survey with all participants both at registration (pre-usage) and immediately after using ..."* `p. 8` [S-35] |
| **7d** | Subjective interpretation | ⚠️ | Partly reported. *"We manually categorized the reported issues from these responses and identified the following primary concerns, listed in order of decreasing frequency (summarized in Figure 8):"* `p. 10` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"The blue bars show the average score and variability across multiple evaluations of the revised justifications, while the red bars represent the average and variability for the original ..."* `p. 15` [S-37] |
| **8a** | Annotation guidelines | ⚠️ | Partly reported. *"Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree. In the post-usage survey, we also asked authors to provide freeform feedback on (1) ..."* `p. 9` [S-38] |
| **8b** | Annotators + IAA | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-39] |
| **8c** | Annotator background | ❌ | Not reported. *"Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline."* `p. 6` [S-40] |
| **9a** | Prompt design | ✅ | Fully reported. *"In this section we discuss design of a prompt given to the LLM, tasked to behave as Checklist Assistant. We provide the full prompt in Appendix B."* `p. 6` [S-41] |
| **9b** | Prompt-development data | ⚠️ | Partly reported. *"While preparing the Checklist Assistant, we experimented with various prompt styles. Tuning was carried out using a dozen papers. Some checklists were filled out with our best effort to be ..."* `p. 6` [S-42] |
| **10** | Summarization | ⚠️ | Partly reported. *"We manually inspected that the main points extracted by GPT-4 matched the long-form feedback on 10 randomly selected submitted paper checklists and found that GPT-4 was highly accurate in ..."* `p. 12` [S-43] |
| **11** | Instruction tuning / alignment | ➖ | Not applicable. *"Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1."* `p. 5` [S-44] |
| **12** | Compute | ⚠️ | Partly reported. *"We configured 15 Google Cloud CPU workers, integrated with Codabench, to handle multiple paper submissions concurrently. The bulk of the computations were carried out by the LLM third-party ..."* `p. 6` [S-45] |
| **13** | Ethical approval | ✅ | Fully reported. *"This study was approved by the Carnegie Mellon University Institutional Review Board (IRB). The participants gave written documentation of informed consent to participate."* `p. 7` [S-46] |
| **14a** | Funding | ✅ | Fully reported. *"We acknowledge the support of ChaLearn, the ANR Chair of Artificial Intelligence HUMANIA ANR-19-CHIA-0022, NSF 1942124, and 2200410."* `p. 18` [S-47] |
| **14b** | Conflicts of interest | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-50] |
| **14e** | Data availability | ⚠️ | Partly reported. *"Our code, LLM prompts, and sample papers used for testing are available at: https://github.com/ihsaan-ullah/neurips-checklist-assistant"* `p. 3` [S-51] |
| **14f** | Code availability | ✅ | Fully reported. *"Our code, LLM prompts, and sample papers used for testing are available at: https://github.com/ihsaan-ullah/neurips-checklist-assistant"* `p. 3` [S-52] |
| **15** | Patient/public involvement | ✅ | Fully reported. *"We are particularly grateful to the NeurIPS’24 organizers, including General Chair Amir Globerson, Program Chairs Danielle Belgrave, Cheng Zhang, Angela Fan, Jakub Tomczak, Ulrich Paquet ..."* `p. 17` [S-53] |
| **16a** | Flow of data | ✅ | Fully reported. *"We received 539 responses to the pre-usage survey and 234 papers submitted. However, we received only 78 responses to the post-usage survey, representing 63 unique participants (due to ..."* `p. 9` [S-54] |
| **16b** | Characteristics | ⚠️ | Partly reported. *"A total of 234 papers, each accompanied by a checklist, were submitted to the assistant. For each checklist question, authors could respond with Yes, No, NA, or TODO. As illustrated in ..."* `p. 7` [S-55] |
| **16c** | Distribution comparison | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-56] |
| **16d** | N per analysis | ✅ | Fully reported. *"Figure 5 presents the survey responses collected before and after using the checklist verification tool. We include responses from authors who completed both surveys (n=63)."* `p. 9` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.35; Liquid d1.3-ultra 0.50; Baseten bison-1 0.29 | Introduction; PDF p. 2; Section 4.1.2 Survey Methodology; PDF p. 9 | "While changes in NeurIPS paper submissions cannot be causally attributed to use of the checklist verification assistant, we find qualitative evidence that the checklist review meaningfully helped some authors to improve their submissions." / "Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/construct-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/construct-validity__opus.jpg|image]] |
| S-02 | Internal Validity | High risk | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.79; Liquid d1.3-ultra 0.77; Baseten bison-1 0.47 | Section 4.1.2; PDF p. 9; Section 6 Conclusion and future work; PDF p. 17; Section 6, Conclusion and future work; PDF p. 17 | "We received 539 responses to the pre-usage survey and 234 papers submitted. However, we received only 78 responses to the post-usage survey, representing 63 unique participants (due to multiple submissions for the same paper)." / "However, the inability to establish a definitive causal link between the assistant’s feedback and improvements in the submissions points to the need for more controlled studies to assess the true impact of LLM interventions." / "However, the inability to establish a definitive causal link between the assistant’s feedback and improvements in the submissions points to the need for more controlled studies to assess the true impact of LLM interventions." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/internal-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/internal-validity__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/internal-validity__sol.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.45; Liquid d1.3-ultra 0.74; Baseten bison-1 0.71 | Section 3.1 Deployment; PDF p. 6; Section 3.1; PDF p. 6 | "Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline." / "Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/external-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/external-validity__opus.jpg|image]] |
| S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.09; Liquid d1.3-ultra 0.31; Baseten bison-1 0.18 | Section 4.1.3 Survey Responses; PDF p. 9; Section 5.1; PDF p. 15 | "Each bar and the corresponding confidence intervals are based on evaluations of 234 papers, repeated three times, yielding 234 × 3 data points per bar." / "Thus, a statistically significant majority of authors responded positively to “Will Modify”, “Useful” and “Excited to Use” after using the assistant based on a one-sided Binomial Test with Benjamini–Hochberg Correction comparing the sample proportion to 0.5 (adjusted p-values of 0.001, 0.002, and 0.007 respectively)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/statistical-rigor__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/statistical-rigor__opus.jpg|image]] |
| S-05 | Reproducibility | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.11; Liquid d1.3-ultra 0.13; Baseten bison-1 0.28 | Section 1 Introduction; PDF p. 3; Section 3.3; PDF p. 7 | "The papers and LLM outputs were kept confidential and were not be accessible to NeurIPS reviewers, meta reviewers, and program chairs." / "Our code, LLM prompts, and sample papers used for testing are available at:" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/reproducibility__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/reproducibility__opus.jpg|image]] |
| S-06 | Data Leakage | Not addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Section 3.2 Prompt engineering | Neon and Opus both rate this not-addressed. | none |
| S-07 | Baseline Adequacy | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.21; Liquid d1.3-ultra 0.32; Baseten bison-1 0.45 | Section 4.2.3 Analysis of Re-submissions, Figure 11; PDF p. 14; Section 4.2.3, Analysis of Re-submissions; Figure 11; PDF p. 14 | "We find that on questions where the authors changed neither answer nor justification, the LLM evaluation of the checklist answer remained unchanged 81% of the time, improved 7% of the time and was worse 12% of the time." / "We find that on questions where the authors changed neither answer nor justification, the LLM evaluation of the checklist answer remained unchanged 81% of the time, improved 7% of the time and was worse 12%" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/baseline-adequacy__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/baseline-adequacy__sol.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.52; Liquid d1.3-ultra 0.79; Baseten bison-1 0.30 | Section 3.2 Prompt engineering; PDF p. 6; Section 3.2; PDF p. 6 | "While preparing the Checklist Assistant, we experimented with various prompt styles. Tuning was carried out using a dozen papers. Some checklists were filled out with our best effort to be correct, and others included deliberately planted errors to verify robustness and calibrate the scores." / "Tuning was carried out using a dozen papers." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/train-dev-test__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/train-dev-test__opus.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.98; Baseten bison-1 0.98 | Section 3.2 Prompt engineering; PDF p. 7; Section 4.1.3; PDF p. 9 | "Thus, a statistically significant majority of authors responded positively to “Will Modify”, “Useful” and “Excited to Use” after using the assistant based on a one-sided Binomial Test with Benjamini–Hochberg Correction comparing the sample proportion to 0.5 (adjusted p-values of 0.001, 0.002, and 0.007 respectively)." / "We find that the variation in scores for multiple runs on the same paper is significantly lower than variation across papers (p < 0.05; based on a one sided permutation test after BH correction) for all but one question." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/multiple-comparisons__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/multiple-comparisons__opus.jpg|image]] |
| S-10 | Human-Baseline Comparability | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Section 4 Evaluation | Neon and Opus both rate this not-addressed. | none |
| S-11 | Sample Size Justification | Not justified | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Section 4.1.2 Survey Methodology | Neon and Opus both rate this not-justified. | none |
| S-12 | Uncertainty Intervals | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.96; Baseten bison-1 0.98 | Section 4.1.3, Figure 5; PDF p. 10 | "Responses to survey questions preand post-usage of the Checklist Assistant, from all authors who responded to both surveys (n=63). Error bars show 95% confidence intervals for the sample proportion." / "Error bars show 95% confidence intervals for the sample proportion." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/confidence-intervals__opus.jpg|image]] |
| S-13 | Chance-Corrected Metrics | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Section 4.1.4 Challenges in Usage | Neon and Opus both rate this not-addressed. | none |
| S-14 | Hype/spin | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.32; Liquid d1.3-ultra 0.22; Baseten bison-1 0.32 | Section 6 Conclusion and future work; PDF p. 17; Section 6; PDF p. 17 | "Our analysis also revealed that authors who used the assistant were more likely to make substantive revisions to their submissions." / "Our analysis also revealed that authors who used the assistant were more likely to make substantive revisions to their submissions." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/spin__opus.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 53 passages with 18 scripted checks; 1 clue for a person. Checks: Statistical accuracy (scripted) (flag, stat_checks.py and stat_checks_more.py, 2026-12-06) | none |
| S-16 | Ablation Experiment(s) | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.81; Liquid d1.3-ultra 0.59; Baseten bison-1 0.18 | Appendix E, Figure 13; PDF p. 39; Section 4.1.3 Survey Responses; PDF p. 9 | "To analyze performance across varying attack budgets, we additionally re-evaluated the highest-scored justifications from the first round and the first two rounds." / "Including the duplicated responses made a negligible difference, with the proportion of positive responses changing by less than 0.02 across all questions." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/ablation-experiments__opus.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | https://github.com/ihsaan-ullah/neurips-checklist-assistant meets 2 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence. howfairis second opinion: 2 of 5. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-12-06); Code repository (ok, GitHub API, Software Heritage, Zenodo, 2026-12-06) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | There is no dataset link to assess. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-12-06); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-12-06) | none |
| S-19 | 1: Title | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.96; Liquid d1.3-ultra 0.85; Baseten bison-1 0.92 | Title; PDF p. 1 | "Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment" / "Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-1__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-1__opus.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.81; Liquid d1.3-ultra 0.54; Baseten bison-1 0.91 | Introduction; PDF p. 1; Section 1 Introduction; PDF p. 1 | "In this study, we take the first steps towards harnessing the power of LLMs in the application of conference peer review. We conduct an experiment the the Neural Information Processing Systems (NeurIPS) 2024 conference, a premier conference in the field of machine learning.While the wider ethical implications and appropriate use cases of LLMs remain unclear and must be a larger community discussion, here, we evaluate a relatively clear-cut and low-risk use case: vetting paper submissions against submission standards, with results shown only to the authors." / "learning.While the wider ethical implications and appropriate use cases of LLMs remain unclear and must be a larger community discussion, here, we evaluate a relatively clear-cut and low-risk use case: vetting paper submissions against submission standards, with results shown only to the authors." | none |
| S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.97; Liquid d1.3-ultra 0.87; Baseten bison-1 0.96 | Introduction; PDF p. 2; Section 1 Introduction; PDF p. 2 | "We deploy and evaluate a NeurIPS 2024 Checklist Assistant powered by LLMs. This assistant scrutinizes authors’ responses to the NeurIPS checklist, proposing enhancements for submissions to meet the conference’s requirements. To prevent any potential bias in the review process, we confine its usage exclusively to the authors of papers, so the checklist assistant is not accessible to reviewers." / "To prevent any potential bias in the review process, we confine its usage exclusively to the authors of papers, so the checklist assistant is not accessible to reviewers." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-3b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-3b__opus.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.79; Liquid d1.3-ultra 0.87; Baseten bison-1 1.00 | Section 4 Evaluation; PDF p. 7 | "In our evaluations, we seek to address two main questions regarding the use of an LLM-automated Author Checklist Assistant: (1) Do authors perceive an LLM Author Checklist Assistant as a valuable enhancement to the paper submission process? (2) Does the use of an Author Checklist Assistant meaningfully help authors to improve their paper submissions?" / "In our evaluations, we seek to address two main questions regarding the use of an LLM-automated Author Checklist Assistant:" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-4__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-4__opus.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.41; Liquid d1.3-ultra 0.53; Baseten bison-1 0.86 | Section 3.1 Deployment; PDF p. 6 | "Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline. Interested participants were asked to register though a Google form. Participants who submitted registration requests through the Google form were then given access to the Assistant on the Codabench platform." / "Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5a__opus.jpg|image]] |
| S-24 | 5b: Data points + distribution | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.32; Liquid d1.3-ultra 0.56; Baseten bison-1 0.58 | Section 4.1.1, Figure 2; PDF p. 7; Section 4.1.2 Survey Methodology; PDF p. 9 | "A total of 234 papers, each accompanied by a checklist, were submitted to the assistant. For each checklist question, authors could respond with Yes, No, NA, or TODO. As illustrated in Figure 2a, most questions received a Yes response, indicating that the authors confirmed their paper met the corresponding checklist criteria." / "We received 539 responses to the pre-usage survey and 234 papers submitted. However, we received only 78 responses to the post-usage survey, representing 63 unique participants (due to multiple submissions for the same paper)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5b__opus.jpg|image]] |
| S-25 | 5c: Date range of data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.61; Liquid d1.3-ultra 0.25; Baseten bison-1 0.44 | Section 3.1 Deployment; PDF p. 6 | "Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline." / "participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5c__opus.jpg|image]] |
| S-26 | 5d: Pre-processing / quality checks | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.85; Liquid d1.3-ultra 0.71; Baseten bison-1 0.96 | Section 3.1 Deployment; PDF p. 6 | "1. Checklist Assistant: The paper was parsed using a PDF-to-text parser, then screened for any problems such as the format of the paper or checklist, etc. Each answered question in the checklist was processed by an LLM using an API." / "The paper was parsed using a PDF-to-text parser, then screened for any problems such as the format of the paper or checklist, etc." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5d__opus.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.44; Liquid d1.3-ultra 0.72; Baseten bison-1 0.62 | Section 4.1.3 Survey Responses, Figure 7; PDF p. 10; Section 4.1.3 Survey Responses; PDF p. 9 | "In cases where authors submitted the survey multiple times for the same paper, we included only the earliest post-usage response. Including the duplicated responses made a negligible difference, with the proportion of positive responses changing by less than 0.02 across all questions." / "Finally, we examined potential selection bias due to the drop-off in participation in the post-usage survey by analyzing the pre-usage survey responses across different groups." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-5e__opus.jpg|image]] |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.78; Liquid d1.3-ultra 0.86; Baseten bison-1 0.78 | Section 3 Design and deployment; PDF p. 5 | "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." / "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6a__opus.jpg|image]] |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.87; Liquid d1.3-ultra 0.70; Baseten bison-1 0.89 | Section 3 Design and deployment; PDF p. 5 | "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." / "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6b__opus.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.94; Liquid d1.3-ultra 0.90; Baseten bison-1 1.00 | Section 3 Design and deployment; PDF p. 5 | "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." / "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6c__opus.jpg|image]] |
| S-31 | 6d: Output | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.51; Liquid d1.3-ultra 0.64; Baseten bison-1 0.85 | Section 3 Design and deployment, Figure 1; PDF p. 5; Section 3.1 Deployment; PDF p. 6 | "2. Result Compilation: LLM responses were combined for all questions and formatted in an HTML document with proper colors and structure for readability and user-friendliness." / "The API call returns a review and score for the submitted question." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6d__opus.jpg|image]] |
| S-32 | 6e: Classification thresholds | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.65; Liquid d1.3-ultra 0.77; Baseten bison-1 0.85 | Section 3.2 Prompt engineering; PDF p. 7 | "scores of 0, 0.5, and 1, we combined the 0 and 0.5 scores to indicate that improvement was needed, rather than differentiating between two levels of severity (with red for 0 and orange for 0.5)." / "scores of 0, 0.5, and 1, we combined the 0 and 0.5 scores to indicate that improvement was needed, rather than differentiating between two levels of severity (with red for 0 and orange for 0.5)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-6e__opus.jpg|image]] |
| S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.25; Liquid d1.3-ultra 0.54; Baseten bison-1 0.32 | Section 4.1.2 Survey Methodology, Figure 4; PDF p. 9; Section 4.1.2 Survey Methodology; PDF p. 9 | "Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree. In the post-usage survey, we also asked authors to provide freeform feedback on (1) any changes they planned to make to their paper, and (2) any issues they encountered while using the Checklist Assistant." / "Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7a__opus.jpg|image]] |
| S-34 | 7b: Relevance to downstream use | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.67; Perplexity Decider 1.3 0.40; Liquid d1.3-ultra 0.69; Baseten bison-1 0.29 | Section 4.2.1 Characterization of LLM Feedback by Question; PDF p. 12; Section 4.2.1, Characterization of LLM Feedback by Question; PDF p. 12; Section 4.2.1; PDF p. 12 | "For authors to make meaningful changes to their papers, the Author Checklist Assistant must provide concrete feedback. In this section, we analyze the type of feedback given by the Checklist Assistant to determine whether it is specific to the checklist answers or more generic." / "For authors to make meaningful changes to their papers, the Author Checklist Assistant must provide concrete feedback." / "For authors to make meaningful changes to their papers, the Author Checklist Assistant must provide concrete feedback. In this section, we analyze the type of feedback given by the Checklist Assistant to determine whether it is specific to the checklist answers or more generic." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7b__sol.jpg|image]] |
| S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.44; Liquid d1.3-ultra 0.56; Baseten bison-1 0.52 | Section 4.1.2 Survey Methodology, Figure 4; PDF p. 8; Section 4.1.2 Survey Methodology; PDF p. 8; Section 4.1.2, Survey Methodology; Figure 4; PDF p. 9 | "To assess authors’ perceptions of the usefulness of the Author Checklist Assistant, we conducted a survey with all participants both at registration (pre-usage) and immediately after using the Author Checklist Assistant (post-usage). We provide the content of the surveys in Figure 4." / "To assess authors’ perceptions of the usefulness of the Author Checklist Assistant, we conducted a survey with all participants both at registration (pre-usage) and immediately after using the Author Checklist Assistant (post-usage)." / "Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7c__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7c__sol.jpg|image]] |
| S-36 | 7d: Subjective interpretation | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.75; Liquid d1.3-ultra 0.64; Baseten bison-1 0.71 | Section 4.1.4 Challenges in Usage; PDF p. 10 | "We manually categorized the reported issues from these responses and identified the following primary concerns, listed in order of decreasing frequency (summarized in Figure 8):" / "We manually categorized the reported issues from these responses and identified the following primary concerns, listed in order of decreasing frequency (summarized in Figure 8):" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7d__opus.jpg|image]] |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.60; Liquid d1.3-ultra 0.54; Baseten bison-1 0.65 | Section 5.1 Gaming the review system, Figure 12; PDF p. 15; Section 5.1, Gaming the review system; Figure 12; PDF p. 15 | "The blue bars show the average score and variability across multiple evaluations of the revised justifications, while the red bars represent the average and variability for the original, unmodified justifications submitted by authors." / "The blue bars show the average score and variability across multiple evaluations of the revised justifications, while the red bars represent the average and variability for the original, unmodified justifications submitted by authors." / "The blue bars show the average score and variability across multiple evaluations of the revised justifications, while the red bars represent the average and variability for the original, unmodified justifications submitted by authors." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7e__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-7e__sol.jpg|image]] |
| S-38 | 8a: Annotation guidelines | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.48; Liquid d1.3-ultra 0.63; Baseten bison-1 0.56 | Appendix B, Prompt; PDF p. 26; Section 4.1.2 Survey Methodology, Figure 4; PDF p. 9; Sections 4.1.4 and 4.2.2 | "Responses were recorded on a four-point Likert scale, ranging from strongly disagree to strongly agree. In the post-usage survey, we also asked authors to provide freeform feedback on (1) any changes they planned to make to their paper, and (2) any issues they encountered while using the Checklist Assistant." / "Finally, after performing all previous steps, conclude your review with a score for this specific “Question”, in a separate line (1: Everything OK or mild issues; 0.5: Needs improvements. Use this score sparingly; 0: Critical issues)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-8a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-8a__sol.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Section 4.1.4 Challenges in Usage; Sections 4.1.4 and 4.2.2 | Neon and Opus both rate this not-reported. | none |
| S-40 | 8c: Annotator background | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.55; Liquid d1.3-ultra 0.64; Baseten bison-1 0.54 | Section 3.1 Deployment; PDF p. 6; Section 4.1.4, Challenges in Usage; PDF p. 10; Sections 4.1.4 and 4.2.2 | "Participation was fully voluntary, and participants were recruited through a NeurIPS blog post that was released 8 days before the abstract submission deadline." / "We manually categorized the reported issues from these responses and identified the following primary concerns, listed in order of decreasing frequency (summarized in Figure 8):" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-8c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-8c__sol.jpg|image]] |
| S-41 | 9a: Prompt design | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.90; Liquid d1.3-ultra 0.92; Baseten bison-1 0.99 | Section 3.2 Prompt engineering, Appendix B; PDF p. 6 | "In this section we discuss design of a prompt given to the LLM, tasked to behave as Checklist Assistant. We provide the full prompt in Appendix B." / "In this section we discuss design of a prompt given to the LLM, tasked to behave as Checklist Assistant. We provide the full prompt in Appendix B." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-9a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-9a__opus.jpg|image]] |
| S-42 | 9b: Prompt-development data | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.71; Liquid d1.3-ultra 0.63; Baseten bison-1 0.56 | Section 3.2 Prompt engineering; PDF p. 6; Section 3.2, Prompt engineering; PDF p. 6 | "While preparing the Checklist Assistant, we experimented with various prompt styles. Tuning was carried out using a dozen papers. Some checklists were filled out with our best effort to be correct, and others included deliberately planted errors to verify robustness and calibrate the scores." / "Tuning was carried out using a dozen papers. Some checklists were filled out with our best effort to be correct, and others included deliberately planted errors to verify robustness and calibrate the scores." / "Tuning was carried out using a dozen papers. Some checklists were filled out with our best effort to be correct, and others included deliberately planted errors to verify robustness and calibrate the scores." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-9b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-9b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-9b__sol.jpg|image]] |
| S-43 | 10: Summarization | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (low) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.76; Liquid d1.3-ultra 0.62; Baseten bison-1 0.47 | Section 4.2.1 Characterization of LLM Feedback by Question; PDF p. 12; Section 4.2.1; PDF p. 12 | "We manually inspected that the main points extracted by GPT-4 matched the long-form feedback on 10 randomly selected submitted paper checklists and found that GPT-4 was highly accurate in extracting these key feedback points." / "We manually inspected that the main points extracted by GPT-4 matched the long-form feedback on 10 randomly selected submitted paper checklists and found that GPT-4 was highly accurate in extracting these key feedback points." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-10__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-10__opus.jpg|image]] |
| S-44 | 11: Instruction tuning / alignment | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.97; Liquid d1.3-ultra 0.96; Baseten bison-1 0.92 | Section 3 Design and deployment; PDF p. 5 | "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." / "Our platform interfaced with a third-party LLM (GPT-4 from OpenAI), using simple prompt engineering with these hyper-parameters: temperature = 1, topp = 1, and n = 1." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-11__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-11__opus.jpg|image]] |
| S-45 | 12: Compute | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.93; Liquid d1.3-ultra 0.90; Baseten bison-1 0.71 | Section 3.1 Deployment; PDF p. 6 | "We configured 15 Google Cloud CPU workers, integrated with Codabench, to handle multiple paper submissions concurrently. The bulk of the computations were carried out by the LLM third-party software (GPT-4 from OpenAI) via API calls (one call per question, and additional calls in case of failure)." / "We configured 15 Google Cloud CPU workers, integrated with Codabench, to handle multiple paper submissions concurrently." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-12__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-12__opus.jpg|image]] |
| S-46 | 13: Ethical approval | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.98; Baseten bison-1 1.00 | Section 3.3 Anonymity, confidentiality, and consent; PDF p. 7 | "This study was approved by the Carnegie Mellon University Institutional Review Board (IRB). The participants gave written documentation of informed consent to participate." / "This study was approved by the Carnegie Mellon University Institutional Review Board (IRB)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-13__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-13__opus.jpg|image]] |
| S-47 | 14a: Funding | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.89; Baseten bison-1 1.00 | Acknowledgements; PDF p. 18 | "We acknowledge the support of ChaLearn, the ANR Chair of Artificial Intelligence HUMANIA ANR-19-CHIA-0022, NSF 1942124, and 2200410." / "We acknowledge the support of ChaLearn, the ANR Chair of Artificial Intelligence HUMANIA ANR-19-CHIA-0022, NSF 1942124, and 2200410." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-14a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-14a__opus.jpg|image]] |
| S-48 | 14b: Conflicts of interest | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Acknowledgements; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Section 3 Design and deployment; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Section 3 Design and deployment; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-51 | 14e: Data availability | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.45; Liquid d1.3-ultra 0.40; Baseten bison-1 0.32 | Introduction; PDF p. 3; Section 1 Introduction; PDF p. 3 | "Our code, LLM prompts, and sample papers used for testing are available at: https://github.com/ihsaan-ullah/neurips-checklist-assistant" / "Our code, LLM prompts, and sample papers used for testing are available at: https://github.com/ihsaan-ullah/neurips-checklist-assistant" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-14e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-14e__opus.jpg|image]] |
| S-52 | 14f: Code availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.99; Baseten bison-1 1.00 | Introduction; PDF p. 3; Section 1 Introduction; PDF p. 3 | "Our code, LLM prompts, and sample papers used for testing are available at: https://github.com/ihsaan-ullah/neurips-checklist-assistant" / "Our code, LLM prompts, and sample papers used for testing are available at: https://github.com/ihsaan-ullah/neurips-checklist-assistant" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-14f__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-14f__opus.jpg|image]] |
| S-53 | 15: Patient/public involvement | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (low); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.40; Liquid d1.3-ultra 0.52; Baseten bison-1 0.50 | Acknowledgements; PDF p. 17; Introduction; PDF p. 2; Section 4.1.2, Survey Methodology; PDF p. 8 | "We are particularly grateful to the NeurIPS’24 organizers, including General Chair Amir Globerson, Program Chairs Danielle Belgrave, Cheng Zhang, Angela Fan, Jakub Tomczak, Ulrich Paquet, and workflow team member Babak Rahmani, for participating in brainstorming discussions and contributing to the design." / "Specifically, we administered surveys both before and after use of the Checklist Assistant asking authors about their expectations for and perceptions of the tool." / "To assess authors’ perceptions of the usefulness of the Author Checklist Assistant, we conducted a survey with all participants both at registration (pre-usage) and immediately after using the Author Checklist Assistant (post-usage)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-15__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-15__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-15__sol.jpg|image]] |
| S-54 | 16a: Flow of data | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.63; Liquid d1.3-ultra 0.82; Baseten bison-1 0.99 | Section 4.1.2 Survey Methodology; PDF p. 9; Section 4.1.3 Survey Responses; PDF p. 10 | "We received 539 responses to the pre-usage survey and 234 papers submitted. However, we received only 78 responses to the post-usage survey, representing 63 unique participants (due to multiple submissions for the same paper)." / "As noted earlier, only a portion of the 539 participants who completed the pre-usage survey went on to submit papers (234 Submitters), and an even smaller group responded to the post-usage survey (78 Post-Usage Respondents)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-16a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-16a__opus.jpg|image]] |
| S-55 | 16b: Characteristics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.36; Liquid d1.3-ultra 0.26; Baseten bison-1 0.34 | Section 4.1.1, Figure 2a; PDF p. 7 | "A total of 234 papers, each accompanied by a checklist, were submitted to the assistant. For each checklist question, authors could respond with Yes, No, NA, or TODO. As illustrated in Figure 2a, most questions received a Yes response, indicating that the authors confirmed their paper met the corresponding checklist criteria." / "As illustrated in Figure 2a, most questions received a Yes response, indicating that the authors confirmed their paper met the corresponding checklist criteria." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-16b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-16b__opus.jpg|image]] |
| S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Section 3.2 Prompt engineering; Section 3.2 and Section 4 | Neon and Opus both rate this not-reported. | none |
| S-57 | 16d: N per analysis | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.76; Liquid d1.3-ultra 0.79; Baseten bison-1 0.83 | Section 4.1.3 Survey Responses, Figure 5; PDF p. 9; Section 4.1.3 Survey Responses; PDF p. 9 | "Figure 5 presents the survey responses collected before and after using the checklist verification tool. We include responses from authors who completed both surveys (n=63)." / "We include responses from authors who completed both surveys (n=63)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-16d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/tripod-16d__opus.jpg|image]] |
| S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Section 3 Design and deployment; Whole paper | Neon and Opus both rate this not-reported. | none |
| S-59 | Ablation Experiment(s) | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.81; Liquid d1.3-ultra 0.59; Baseten bison-1 0.18 | Appendix E, Figure 13; PDF p. 39; Section 4.1.3 Survey Responses; PDF p. 9 | "To analyze performance across varying attack budgets, we additionally re-evaluated the highest-scored justifications from the first round and the first two rounds." / "Including the duplicated responses made a negligible difference, with the proportion of positive responses changing by less than 0.02 across all questions." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/ablation-experiments__opus.jpg|image]] |
| S-60 | Uncertainty Intervals | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.96; Baseten bison-1 0.98 | Section 4.1.3, Figure 5; PDF p. 10 | "Responses to survey questions preand post-usage of the Checklist Assistant, from all authors who responded to both surveys (n=63). Error bars show 95% confidence intervals for the sample proportion." / "Error bars show 95% confidence intervals for the sample proportion." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/confidence-intervals__opus.jpg|image]] |
| S-61 | Chance-Corrected Metrics | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Section 4.1.4 Challenges in Usage | Neon and Opus both rate this not-addressed. | none |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.53; Liquid d1.3-ultra 0.72; Baseten bison-1 0.47 | Section 4 Evaluation; PDF p. 7; Section 4; PDF p. 7 | "In our evaluations, we seek to address two main questions regarding the use of an LLM-automated Author Checklist Assistant:" / "In our evaluations, we seek to address two main questions regarding the use of an LLM-automated Author Checklist Assistant:" | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/study-type__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/study-type__opus.jpg|image]] |
| S-63 | Effect size | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 1.00; Liquid d1.3-ultra 0.99; Baseten bison-1 0.98 | Section 4.1.3 Survey Responses; PDF p. 9; Section 4.1.3; PDF p. 9 | "Comparing preand postusage responses, there was a statistically significant drop in positive feedback on the “Useful” and “Excited to Use” questions—we run a permutation test with 50,0000 permutations to test whether the difference between proportion of positive responses pre and post-usage is non-zero, which gives Benjamini-Hochberg adjusted p-values of 0.007 and 0.013 for“Excited to Use” and “Useful” respectively with effect sizes of −0.23 and −0.2." / "Comparing preand postusage responses, there was a statistically significant drop in positive feedback on the “Useful” and “Excited to Use” questions—we run a permutation test with 50,0000 permutations to test whether the difference between proportion of positive responses pre and post-usage is non-zero, which gives Benjamini-Hochberg adjusted p-values of 0.007 and 0.013 for“Excited to Use” and “Useful” respectively with effect sizes of −0.23 and −0.2." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/effect-size__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/effect-size__opus.jpg|image]] |
| S-64 | Exact p-values | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.48; Liquid d1.3-ultra 0.61; Baseten bison-1 0.52 | Section 3.2, Prompt engineering; PDF p. 7; Section 4.1.3 Survey Responses; PDF p. 9; Section 4.1.3; PDF p. 9 | "Thus, a statistically significant majority of authors responded positively to “Will Modify”, “Useful” and “Excited to Use” after using the assistant based on a one-sided Binomial Test with Benjamini–Hochberg Correction comparing the sample proportion to 0.5 (adjusted p-values of 0.001, 0.002, and 0.007 respectively)." / "Thus, a statistically significant majority of authors responded positively to “Will Modify”, “Useful” and “Excited to Use” after using the assistant based on a one-sided Binomial Test with Benjamini–Hochberg Correction comparing the sample proportion to 0.5 (adjusted p-values of 0.001, 0.002, and 0.007 respectively)." / "The only question that had a comparable variance within and across papers was the question on ethics (Q9; p > 0.4)." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/exact-p-values__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/exact-p-values__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/exact-p-values__sol.jpg|image]] |
| S-65 | Hype/spin | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.32; Liquid d1.3-ultra 0.22; Baseten bison-1 0.32 | Section 6 Conclusion and future work; PDF p. 17; Section 6; PDF p. 17 | "Our analysis also revealed that authors who used the assistant were more likely to make substantive revisions to their submissions." / "Our analysis also revealed that authors who used the assistant were more likely to make substantive revisions to their submissions." | [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/goldbergUsefulnessLLMsAuthor2024/spin__opus.jpg|image]] |

</details>


<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value | Source |
| --- | --- | --- |
| `dg_type` | Source | template |
| `status` | test, not validated | write_src.py |
| `cssclasses` | src-page |  |
| `displayTitle` | Goldberg et al. 2024 - Usefulness of LLMs As an Author Checklist Assistant |  |
| `keywords` | not available | not extracted by the pipeline yet |
| `rating` | not rated | set by JP after review |
| `tags` | dg/source; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial | quality-signals export (signal tag plus rating) |
| `doi` | 10.48550/arxiv.2411.03417 | citekey_resolver.py (generated) |
| `license` | not available | link check in the provenance store |
| `license_source` | not available | n/a |
| `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
| `citationCount` | 39 | OpenAlex, provenance store |
| `citationCountSource` | OpenAlex | n/a |
| `predatoryPublisherFlag` | not available | not checked |
| `critiqueStatus` | not available | not checked |
| `authors` | Alexander Goldberg; Ihsan Ullah; Thanh Gia Hieu Khuong; Benedictus Kent Rachmat; Zhen Xu; Isabelle Guyon; Nihar B. Shah | extraction (picost) |
| `authorTrackRecord` | OpenAlex lists no retracted research works for the 7 authors with an OpenAlex id. | OpenAlex, provenance store |
| `pubType` | not available | provenance store |
| `selfCitationRate` | 0.286 | provenance store |
| `selfCitationChecked` | 6 of 21 references had author metadata sharing an author | provenance store |
| `doajListed` | True | DOAJ, provenance store |
| `pubpeerCommentCount` | 0 | PubPeer, provenance store |
| `crossNodeChecked` | not available | needs the cross-node check |
| `crossNodeCorroborated` | not available | needs the cross-node check |
| `nameConsistency` | not available | not checked |
| `nameConsistencyNote` | not available | n/a |
| `apaTitle` | Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment | extraction (picost) |
| `apaContainer` | arXiv | extraction (picost) |
| `apaYear` | 2024 | extraction (picost) |
| `apaVolume` | not available | needs the Crossref record |
| `apaArticleNumber` | not available | needs the Crossref record |
| `apaLandingUrl` | https://doi.org/10.48550/arxiv.2411.03417 | built from the DOI |
| `apaAuthors` | Alexander Goldberg; Ihsan Ullah; Thanh Gia Hieu Khuong; Benedictus Kent Rachmat; Zhen Xu; Isabelle Guyon; Nihar B. Shah | extraction (picost) |
| `peerReviewStatus` | not available | provenance store |
| `peerReviewNote` | This is a preprint (arXiv) and no published version was found in OpenAlex or Crossref. | provenance store |
| `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 | call log of the run |
| `curatedWithModelDate` | 2026-12-06 | call log of the run |
| `citekey` | goldbergUsefulnessLLMsAuthor2024 | vault |
| `nodeTypeId` | node_WloBZlAOaEodMKQ82S_Dn | Discourse Graph node type of Source pages |
| `nodeInstanceId` | 01a24d1d-c51c-7c7c-8c6a-7154a83d0cd8 | new time-ordered id (UUID 7) on first write, kept on every rewrite |
| `title` | Usefulness of LLMs as an Author Checklist Assistant for Scientific Papers: NeurIPS’24 Experiment |  |
| `venue` | arXiv |  |
| `written_by` | GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch) |  |
| `prompt` | src-write-v3 |  |
| `judged_by` | Gemini 4 Neon (gemini-4-neon, medium effort, batch) |  |
| `run_id` | 2026-12-05_o3-e4b-h1a |  |
| `checked_by` | write_src.py checks only; no human has read this page |  |
| `queNodes` | Q-Q3: 01a224db-5f7c-7edb-81fc-2557ba81609b |  |
| `evdNodes` | E-F10: 01a24d4b-6c11-7fa9-9528-991f7d4347ac |  |
| `clmNodes` | C-C3a: 01a24d4b-6eea-7ac9-b7b3-3198a29447e1; C-C3b: 01a24d4b-71bd-7118-a6a9-e84217f6cd0a |  |
| `cvtNodes` | V-V2: 01a24d4b-71c9-7ef6-957c-5d76dcf3929c; V-V6: 01a24d4b-777d-7d09-9c0e-942b8d614025; V-V3: 01a24d4b-74ab-7145-8ef5-7aadf07b956d |  |

</details>


<details class="provenance-quiet">
<summary>AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 · 2026-12-06 · not yet human-checked</summary>

| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon | judged the Evidence bullets; rated the two tables | extracted findings from the PDF, checked node details, fixed low-scoring EVDs, judged Evidence bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-12-06 | draft-nodes-v6<br>evd-fix-v1<br>pirdot-v1<br>rate-signals-v3<br>src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; decision models rescore; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-12-06 | draft-nodes-v6<br>quote-check-v1<br>recheck-v3<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets |
| Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-12-06 | adjudicate-v2<br>caption-verify-v1<br>draft-nodes-v6<br>link-reasons-v1<br>link-stance-v2<br>que-tier-v2<br>src-pirdot-v1<br>src-sample-v1<br>src-tools-v1 | high, low, medium | not yet human-checked | person spot-checks |
| Claude Opus 5.5 | rated the two tables | rated quality signals and TRIPOD items | `claude-opus-5-5`, 2026-12-06 | link-check-new-v1<br>link-check-v1<br>rate-signals-v3 | high, medium | not yet human-checked | quote found in PDF by script; verifier models score it |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
