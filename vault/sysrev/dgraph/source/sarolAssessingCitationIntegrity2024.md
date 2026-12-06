---
dg_type: "Source"
status: "test, not validated"
cssclasses:
  - "src-page"
displayTitle: "Sarol et al. 2024 - Assessing Citation Integrity"
keywords: "not available"
rating: "not rated"
tags:
  - "dg/source"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/prompt-engineering/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
doi: "10.1093/bioinformatics/btae420"
license: "https://creativecommons.org/licenses/by/4.0/"
license_source: "provenance link check"
oa_status: "not available"
citationCount: 40
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "Maria Janina Sarol"
  - "Shufan Ming"
  - "Shruthan Radhakrishna"
  - "Jodi Schneider"
  - "Halil Kilicoglu"
authorTrackRecord: "OpenAlex lists no retracted research works for the 5 authors with an OpenAlex id."
pubType: "journal-article"
selfCitationRate: 0.089
selfCitationChecked: "4 of 45 references had author metadata sharing an author"
doajListed: true
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "Assessing citation integrity in biomedical publications: corpus annotation and NLP models"
apaContainer: "Bioinformatics"
apaYear: 2024
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/10.1093/bioinformatics/btae420"
apaAuthors:
  - given: "Maria Janina"
    family: "Sarol"
  - given: "Shufan"
    family: "Ming"
  - given: "Shruthan"
    family: "Radhakrishna"
  - given: "Jodi"
    family: "Schneider"
  - given: "Halil"
    family: "Kilicoglu"
peerReviewStatus: "peer-reviewed"
peerReviewNote: "Published as journal-article in Bioinformatics (2024), a venue of type journal in OpenAlex."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5"
curatedWithModelDate: "2026-11-28"
citekey: "sarolAssessingCitationIntegrity2024"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a22514-a7c8-72a9-85b6-11e97ecf2eff"
title: "Assessing citation integrity in biomedical publications: corpus annotation and NLP models"
venue: "Bioinformatics"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-11-27_batch02"
checked_by: "write_src.py checks only; no human has read this page"
queNodes:
  - "Q-Q2: 01a22514-b187-7612-a178-294f1f0b855d"
evdNodes:
  - "E-F11: 01a22514-adb1-7c1a-8497-92ac8ee19380"
  - "E-F10: 01a22514-acfa-7d8e-aa90-cdf36db2231f"
  - "E-F9: 01a22514-ac43-7c81-ae37-232abd814e19"
  - "E-F6: 01a22514-aab9-737a-8253-e28ed13a2753"
  - "E-F8: 01a22514-ab90-77f5-8361-7a2654635de3"
  - "E-F3: 01a22514-a933-7237-a0f4-32d5dc0ed6a7"
  - "E-F5: 01a22514-aa05-785f-9db8-54bbc51c26db"
  - "E-F2: 01a22514-a920-7e03-8fe9-d39fe5db195b"
  - "E-F4: 01a22514-a9f2-7550-995d-6f49a66c1b8c"
  - "E-F1: 01a22514-a85b-7474-be5b-608741270f06"
  - "E-F7: 01a22514-aaca-7a20-a5a9-16591c591d92"
clmNodes:
  - "C-C4: 01a22608-3f7d-70df-91fb-9e8df6fac96d"
  - "C-C3: 01a22608-3ec7-7f58-a48e-d9dde34c9252"
cvtNodes:
  - "V-V2: 01a22514-b60c-70e6-8f22-034d53bebd7e"
  - "V-V1: 01a22514-b553-7582-90fa-ce81d655056c"
  - "V-V3: 01a22514-b6c5-7a86-af42-2829352c82c0"
  - "V-V4: 01a22514-b77c-7edf-bdf7-2ecb9d604c39"
  - "V-V5: 01a22514-b836-7994-a4b5-2901ef258e0b"
  - "V-V6: 01a22514-b8f1-7656-ad13-9a60bb8cc97e"
---

> [!success] **Summary**
> **Question:** Can language models detect when citing articles misrepresent the biomedical papers they cite, and could this work at scale?
>
> **Method:** The authors had life science student annotators label citations to highly cited biomedical articles, then compared trained models and prompted GPT-3.5-turbo and GPT-4 against those human labels.
>
> **Results:** Using the citation sentence alone as context worked best, and a trained claim verifier with retrieved evidence found errors best. GPT-4 did better on accurate citations but found few erroneous ones.
>
> **Claims:** Citation errors are subtle and hard for current models to find, but improved models could aid authors and journals alongside human judgment.
>
> **Caveats:** Annotators agreed only fairly on evidence and accuracy, error detection stayed weak, and evidence in tables, figures or supplements was excluded.

### ❓ Questions

- [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]

### 🔬 Methods

- **Design:** The authors built a human-annotated corpus and benchmarked trained and prompted models against human judgments.
  - Annotators labeled citation context, evidence segments and accuracy labels for citations to highly cited biomedical articles<span class="cite" data-cite="Section 2.3, p. 3">1</span>.
  - The task has three parts: citation context identification, evidence sentence retrieval and citation accuracy classification<span class="cite" data-cite="Section 2.2, p. 2">2</span>.
  - Annotation ran in three phases, with reconciliation between annotators and a double check of each citation in the last phase<span class="cite" data-cite="Section 2.3, p. 3">3</span>.
  - Model labels were compared with the human labels grouped into accurate, not accurate and irrelevant<span class="cite" data-cite="Section 2.5.3, p. 4">4</span>.

- **Population (P):** Citations to highly cited biomedical articles from the PubMed Central Open Access Subset; see the Sample table.
  - Reference articles were highly cited articles found by searching PubMed for diseases such as diabetes and COVID-19<span class="cite" data-cite="Section 2.1, p. 2">5</span>.
  - Annotated citations came from citing articles that cite the same reference article more than once<span class="cite" data-cite="Section 2.1, p. 2">6</span>.
  - The authors excluded cases where the evidence was in tables, figures or supplementary material<span class="cite" data-cite="Section 4.3, p. 7">7</span>.

**Sample**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 100 reference articles | Highly cited articles from the PubMed Central Open Access Subset<span class="cite" data-cite="Section 2.1, p. 2">8</span>. |
| Screened out | Not reported | The paper gives no count of removed citations<span class="cite" data-cite="Section 4.3, p. 7">9</span>. |
| Screened out, evidence in tables, figures or supplementary material | Not reported | The authors excluded these cases and report no count<span class="cite" data-cite="Section 4.3, p. 7">10</span>. |
| Final sample | 3,063 citation instances | Annotated citations to the 100 reference articles<span class="cite" data-cite="Table 1, p. 5">11</span>. |
| Final sample, accurate citations | 1,863 citations |<span class="cite" data-cite="Table 1, p. 5">12</span>. |
| Final sample, major errors | 552 citations |<span class="cite" data-cite="Table 1, p. 5">13</span>. |
| Final sample, minor errors | 648 citations |<span class="cite" data-cite="Table 1, p. 5">14</span>. |


- **Index test (I):** Trained models for context, evidence retrieval and verification, plus two prompted language models; see the Tools table.
  - A fine-tuned PubMedBERT classified each sentence as citation context or not<span class="cite" data-cite="Section 2.5.1, p. 4">15</span>.
  - BM25 with a MonoT5 reranker retrieved evidence sentences from the cited article<span class="cite" data-cite="Section 2.5.2, p. 4">16</span>.
  - A MultiVerS model, fine-tuned from a version trained on HealthVER, classified citation accuracy<span class="cite" data-cite="Section 2.5.3, p. 4">17</span>.
  - GPT-3.5-turbo-0613 and GPT-4 classified accuracy from a prompt with four demonstrations and returned their reasoning<span class="cite" data-cite="Section 2.5.4, pp. 4-5">18</span>.

**Tools**

| Type | Tool |
| --- | --- |
| LLMs | **GPT-3.5-turbo-0613:** A large language model (LLM) prompted with examples to classify citation accuracy<span class="cite" data-cite="Section 2.5.4, p. 4">19</span>. |
|  | **GPT-4:** An LLM tested with the same example-based approach to citation accuracy<span class="cite" data-cite="Section 2.5.4, p. 4">20</span>. |
| PLMs | **PubMedBERT:** A model trained on biomedical text and fine-tuned to identify citation context. |
|  | **MonoT5:** A model that reorders candidate sentences by relevance<span class="cite" data-cite="Section 2.5.2, p. 4">21</span>. |
|  | **MultiVerS:** A claim verification model fine-tuned from a version trained on HealthVER, a health claim dataset. |
| Datasets | **OpCitance:** A dataset for counting and locating citations. |
| Scripts & Packages | **BM25:** A keyword-based method for ranking candidate evidence sentences<span class="cite" data-cite="Section 2.5.2, p. 4">22</span>. |
| Platforms & Apps | **brat:** A tool for marking citation context and evidence in text. |

- **Reference test (R):** Life science student annotators labeled context, evidence and accuracy, and their labels served as the standard.
  - Five graduate and undergraduate life science students annotated in the brat tool<span class="cite" data-cite="Section 2.3, p. 3">23</span>.
  - Annotations were reconciled between annotators or double-checked, and one annotator did a final review<span class="cite" data-cite="Section 2.3, p. 3">24</span>.
  - For model evaluation, labels were grouped into accurate, not accurate and irrelevant, with indirect citations counted as accurate<span class="cite" data-cite="Section 2.5.3, p. 4">25</span>.

- **Diagnosis of interest (D):** Whether the cited article supports the statement in the citing text.
  - Accurate means the citation context is supported by evidence in the cited article<span class="cite" data-cite="Section 2.2, pp. 2-3">26</span>.
  - Not accurate means the citation context is inconsistent with the cited article<span class="cite" data-cite="Section 2.5.3, p. 4">27</span>.
  - Irrelevant means the cited article has no relevant evidence for the citation<span class="cite" data-cite="Section 2.5.3, p. 4">28</span>.

- **Outcome (O):** Classification and retrieval performance of the models, plus agreement between annotators.
  - Precision, recall and F1 were reported for context identification and accuracy classification, with micro and macro averages for accuracy<span class="cite" data-cite="Section 2.6, p. 5">29</span>.
  - Evidence retrieval was measured by recall@k and mean reciprocal rank, which shows how far down the ranking the first relevant result appears<span class="cite" data-cite="Section 2.6, p. 5">30</span>.
  - Annotator agreement used average pairwise Cohen's kappa for context, evidence and accuracy labels<span class="cite" data-cite="Section 2.4, p. 4">31</span>.
  - McNemar's test checked whether model differences from the baseline MultiVerS model were significant<span class="cite" data-cite="Section 2.6, p. 5">32</span>.

- **Timeframe (T):** The prompted models were evaluated in February 2024; the article period is not reported.
  - GPT-3.5-turbo-0613 and GPT-4 were evaluated in February 2024<span class="cite" data-cite="Section 2.5.4, p. 5">33</span>.
  - The paper does not report the period of the cited and citing articles.

- **Procedure**
  1. Sample citing reports that reference a selected article more than once.
  2. Extract the paragraph containing the target citation marker.
  3. Ask annotators to mark the citation context, locate evidence in the cited article, and assign an accuracy label.
  4. Reconcile or double-check the annotations.
  5. Compare automatic context selection with a rule that keeps only the sentence containing the citation, called the citance.
  6. Retrieve candidate evidence from the cited article and rerank it by relevance.
  7. Group the human labels into accurate, not accurate, and irrelevant for model evaluation. Count indirect citations as accurate in this evaluation.
  8. Compare the trained verifier and prompted models against the grouped human labels.


### 📊 Evidence

- [[sysrev/dgraph/evidence/EVD - The citation sentence beat the trained selector|EVD E-F1 · The citation sentence beat the trained selector]]

> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Model performance for citation context classification.
>
> **Cited by:** E-F1, E-F2
>
> **Source:** Sarol et al. 2024, Table 2, p. 5.
>
> ![[sarolAssessingCitationIntegrity2024-src-table2-p5.png]]

- [[sysrev/dgraph/evidence/EVD - Prompting did not improve context selection|EVD E-F2 · Prompting did not improve context selection]]

- [[sysrev/dgraph/evidence/EVD - Longer queries retrieved slightly more evidence|EVD E-F3 · Longer queries retrieved slightly more evidence]]

> [!grounding]- Grounding screenshot: Table 3, p. 6
> **Caption:** Recall@k and MRR for evidence sentence retrieval using BM25 þ MonoT5 reranker.
>
> **Cited by:** E-F3, V-V6
>
> **Source:** Sarol et al. 2024, Table 3, p. 6.
>
> ![[sarolAssessingCitationIntegrity2024-src-table3-p6.png]]

- [[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]

> [!grounding]- Grounding screenshot: Table 4, p. 6
> **Caption:** Citation accuracy classification with citance as context and various evidence sentence retrieval strategies.
>
> **Cited by:** E-F4, E-F5, E-F6, E-F7, E-F8
>
> **Source:** Sarol et al. 2024, Table 4, p. 6.
>
> ![[sarolAssessingCitationIntegrity2024-src-table4-p6.png]]

- [[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS|EVD E-F5 · Other evidence setups did not improve MultiVerS]]

- [[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors|EVD E-F6 · GPT-4 scored higher overall but missed errors]]

- [[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors|EVD E-F7 · The smaller prompted model rarely detected errors]]

- [[sysrev/dgraph/evidence/EVD - Human-selected evidence improved classification more than context|EVD E-F8 · Human-selected evidence improved classification more than context]]

- [[sysrev/dgraph/evidence/EVD - Finding annotated evidence went with more correct predictions|EVD E-F9 · Finding annotated evidence went with more correct predictions]]

- [[sysrev/dgraph/evidence/EVD - Annotators agreed more on context than accuracy|EVD E-F10 · Annotators agreed more on context than accuracy]]

- [[sysrev/dgraph/evidence/EVD - Accurate citations outnumbered errors in the sample|EVD E-F11 · Accurate citations outnumbered errors in the sample]]

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - Giving NLP models precisely selected citation context improves citation accuracy classification|CLM C-C3 - Giving NLP models precisely selected citation context improves citation accuracy classification.]]

- [[sysrev/dgraph/claims/CLM - Current NLP models are not accurate enough for routine citation screening|CLM C-C4 - Current NLP models are not accurate enough for routine citation screening.]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - Limited agreement on the benchmark|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]

- [[sysrev/dgraph/caveats/CVT - Citation importance was not assessed|CVT V-V2 - The study did not distinguish citations that mattered to the citing report from those included in passing.]]

- [[sysrev/dgraph/caveats/CVT - Some evidence sources were excluded|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]]

- [[sysrev/dgraph/caveats/CVT - The model labels were broad|CVT V-V4 - The model evaluation used only three broad classes rather than testing whether models could distinguish specific citation errors.]]

- [[sysrev/dgraph/caveats/CVT - The prompting comparison was narrow|CVT V-V5 - GPT-3.5-turbo and GPT-4 were tested with only the top five retrieved sentences and slight variations on one hand-written prompt.]]

- [[sysrev/dgraph/caveats/CVT - The retriever missed annotated evidence|CVT V-V6 - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results.]]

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
| Rigor | **Sample Size Justification** | 🔴 Not justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4."* `p. 5` [S-59] |
| Rigor | **Uncertainty Intervals** | 🔴 Not addressed | two raters | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🟡 Partial | two raters | Partial. *"Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated."* `p. 4` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"In this article, we pose the question of whether natural language processing (NLP) techniques can help address the problem of inaccurate citations in a scalable manner."* `p. 2` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Fully reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟡 Partial | two raters | Partial. *"Using gold evidence sentences (oracle in Table 4) yields 14% and 23% points higher microand macro-F, respectively."* `p. 7` [S-63] |
| Transparency | **Exact p-values** | 🟡 Partial | two raters | Partial. *"The performance differences between GPT-4 and the baseline MultiVerS and the best MultiVers model (top-20) were statistically significant (McNemar’s test: P≤:001 and P≤:05, respectively) ..."* `p. 6` [S-64] |
| Integrity | **Hype/spin** | 🟢 Addressed | two raters | Addressed. *"While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in ..."* `p. 7` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ✅ Fully reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ✅ Fully reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (0% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 0% AI, 0% AI-assisted, 100% human. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟢 Live | script: link opened now | https://github.com/ScienceNLP-Lab/Citation-Integrity live (HTTP 200) (checked 2026-11-29) |
| Openness | **Dataset link live** | 🟢 Live | script: link opened now | https://github.com/ScienceNLP-Lab/Citation-Integrity/ live (HTTP 200) (checked 2026-11-29) |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-29). |
| Openness | **Code Quality** | 2 of 5 (howfairis) | script (howfairis) | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions ... |
| Openness | **Data Quality** | 3 of 5 (repository data check) | script (repository data check) | https://github.com/ScienceNLP-Lab/Citation-Integrity scores 3 of 5 on the repository data check: (1) open-format data files: yes (8 data files, 7 open format); (2) data description: yes; (3) licence: MIT; (4) release or tag: no; (5) archived with a DOI: no; (6) 8 data files, 22,671,652 bytes in total. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 0 low, 9 medium, 2 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 69% (moderate) | script (counted from the TRIPOD-LLM table) | 21 fully, 8 partial, 7 not reported, 3 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"Agreement was lower on evidence sentence and accuracy la bel annotations, although the agreement improved in the sec ond phase to fair agreement levels (evidence sentence: 0.20 in the first ..."* `p. 5` [S-01] |
| **Internal validity**: could the comparison be biased? | 🟡 | Some concerns. *"GPT models use the top five sentences only, due to computational costs of longer evidence segments."* `p. 5` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common."* `p. 7` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🟡 | Some concerns. *"We report standard evaluation metrics, precision, recall, and their harmonic mean, Fscore, for citation context identifica tion and accuracy classification tasks. For citation accuracy ..."* `p. 5` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟡 | Some concerns. *"The prompt template and an example are provided in the Supplementary Material. The models were evaluated in February, 2024."* `p. 5` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🟡 | Partial. *"In experiments using the top 20 sentences along with an notated evidence, annotated sentences are only used in training."* `p. 5` [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟡 | Partial. *"Using title and abstract as the evidence is considered the base line. In experiments using the top 20 sentences along with an notated evidence, annotated sentences are only used in ..."* `p. 5` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🟡 | Partial. *"The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE ..."* `p. 5` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🔴 | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🟡 | Partial. *"We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation ..."* `p. 5` [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🔴 | Not justified. No sentence in the paper justifies the sample size used (keyword scan and reading of the methods pages by one reader, Claude, 2026-11-28; the 27 Nov Neon ... [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🔴 | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🟡 | Partial. *"Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated."* `p. 4` [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟢 | Addressed. *"While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in ..."* `p. 7` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟢 | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟢 | Addressed. *"The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4."* `p. 5` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions ... [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. [S-18] |

</details>


## TRIPOD-LLM reporting

<details class="table-hidden">
<summary>Show the TRIPOD-LLM table</summary>

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| No. | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ⚠️ | Partly reported. *"Assessing citation integrity in biomedical publications: corpus annotation and NLP models"* `p. 1` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"Citation integrity errors are difficult to detect, because they require the reader, editor, or peer reviewer to be very familiar with the cited article and be able to judge whether the ..."* `p. 2` [S-20] |
| **3b** | Background: target population | ✅ | Fully reported. *"While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in ..."* `p. 7` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"In this study, we aim to address this gap by developing an annotated corpus and NLP models toward automating cita tion integrity screening."* `p. 2` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"We collected 100 highly-cited research articles available in full text from the PubMed Central Open Access Subset (PMC-OA) to form our reference article set. To ensure a di verse set of ..."* `p. 2` [S-23] |
| **5b** | Data points + distribution | ✅ | Fully reported. *"A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation)."* `p. 5` [S-24] |
| **5c** | Date range of data | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-25] |
| **5d** | Pre-processing / quality checks | ✅ | Fully reported. *"After full texts of the citing articles were retrieved from the PMC-OA subset, we employed the process used in OpCitance to locate the citation marker in the citing article. For annotation ..."* `p. 2` [S-26] |
| **5e** | Missing / imbalanced data | ⚠️ | Partly reported. *"We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common."* `p. 7` [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification."* `p. 4` [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"Generative large language models (LLMs) have been shown to be competitive for various NLP tasks when the task is specified by a natural language instruction (i.e. prompt) along with a few ..."* `p. 4` [S-29] |
| **6c** | Inference settings / prompting | ⚠️ | Partly reported. *"The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE ..."* `p. 5` [S-30] |
| **6d** | Output | ⚠️ | Partly reported. *"to return a prediction (ACCURATE, NOT_ACCURATE, or IRRELEVANT) along with their reasoning for the prediction."* `p. 5` [S-31] |
| **6e** | Classification thresholds | ➖ | Not applicable. *"The representation of the entire citation context and evidence sentences were then fed into a threeway classification head for citation accuracy classification."* `p. 4` [S-32] |
| **7a** | Quality metrics | ✅ | Fully reported. *"We report standard evaluation metrics, precision, recall, and their harmonic mean, Fscore, for citation context identifica tion and accuracy classification tasks. For citation accuracy ..."* `p. 5` [S-33] |
| **7b** | Relevance to downstream use | ✅ | Fully reported. *"On the other hand, its performance on NOT_ACCURATE class is quite poor, which makes it unsuitable for practical use as this is arguably the most im portant label."* `p. 7` [S-34] |
| **7c** | Outcome definition | ✅ | Fully reported. *"We consolidated our labels into the three categories used by MultiVerS. Specifically, we mapped the ACCURATE and INDIRECT labels to Support; CONTRADICT, NOT_SUBSTANTIATE, OVERSIMPLIFY ..."* `p. 4` [S-35] |
| **7d** | Subjective interpretation | ✅ | Fully reported. *"Citation er ror categories presented further challenges. For example, OVERSIMPLIFY and NOT_SUBSTANTIATE can be viewed as related categories differing in severity, but some subjectiv ity is ..."* `p. 6` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4. Using title ..."* `p. 5` [S-37] |
| **8a** | Annotation guidelines | ✅ | Fully reported. *"Initial annota tion guidelines were developed by the investigators, and they were extended and refined throughout the annotation pro cess. The guidelines, including screenshots from brat ..."* `p. 3` [S-38] |
| **8b** | Annotators + IAA | ✅ | Fully reported. *"We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation ..."* `p. 5` [S-39] |
| **8c** | Annotator background | ✅ | Fully reported. *"Annotators were graduate and undergraduate students in life sciences with experience in reading life sciences papers."* `p. 3` [S-40] |
| **9a** | Prompt design | ✅ | Fully reported. *"XML-like tags and markdown elements are used to dif ferentiate between the different parts of the prompt. The prompt template and an example are provided in the Supplementary Material."* `p. 5` [S-41] |
| **9b** | Prompt-development data | ⚠️ | Partly reported. *"The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE ..."* `p. 5` [S-42] |
| **10** | Summarization | ➖ | Not applicable. *"We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification."* `p. 4` [S-43] |
| **11** | Instruction tuning / alignment | ➖ | Needs_human. *"We performed additional experiments (fine-tuning, binary task formulation) with GPT-3.5-turbo, which showed mixed results (the results in Supplementary Material)."* `p. 7` [S-44] |
| **12** | Compute | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-45] |
| **13** | Ethical approval | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-46] |
| **14a** | Funding | ✅ | Fully reported. *"This study was supported by the Office of Research Integrity (ORI) of the US Department of Health and Human Services (HHS) (grant number: ORIIR220073)."* `p. 8` [S-47] |
| **14b** | Conflicts of interest | ✅ | Fully reported. *"No competing interest is declared."* `p. 7` [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-50] |
| **14e** | Data availability | ✅ | Fully reported. *"We make the corpus and the best-performing NLP model publicly available at https://github.com/ ScienceNLP-Lab/Citation-Integrity/."* `p. 1` [S-51] |
| **14f** | Code availability | ✅ | Fully reported. *"We make the corpus and the best-performing NLP model publicly available at https://github.com/ ScienceNLP-Lab/Citation-Integrity/."* `p. 1` [S-52] |
| **15** | Patient/public involvement | ➖ | Not applicable. Neon rates this not-applicable with medium confidence (one rater). [S-53] |
| **16a** | Flow of data | ⚠️ | Partly reported. *"A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation). The ..."* `p. 5` [S-54] |
| **16b** | Characteristics | ✅ | Fully reported. *"A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation). The ..."* `p. 5` [S-55] |
| **16c** | Distribution comparison | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-56] |
| **16d** | N per analysis | ⚠️ | Partly reported. *"We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation ..."* `p. 5` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ❌ | Not reported. Neon rates this not-reported with high confidence (one rater). [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.22; Liquid d1.2-ultra 0.54 | Results, Section 3.2; PDF p. 5 | "Agreement was lower on evidence sentence and accuracy la bel annotations, although the agreement improved in the sec ond phase to fair agreement levels (evidence sentence: 0.20 in the first phase to 0.37 in the second; accuracy labels: 0.18–0.31)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/construct-validity__neon.jpg|image]] |
| S-02 | Internal Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.19; Liquid d1.2-ultra 0.41 | Results, Section 3.3.3; PDF p. 5 | "GPT models use the top five sentences only, due to computational costs of longer evidence segments." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/internal-validity__neon.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.30; Liquid d1.2-ultra 0.27 | Discussion, Section 4.3; PDF p. 7 | "We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/external-validity__neon.jpg|image]] |
| S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.11; Liquid d1.2-ultra 0.46 | Materials and Methods, Section 2.6; PDF p. 5 | "We report standard evaluation metrics, precision, recall, and their harmonic mean, Fscore, for citation context identifica tion and accuracy classification tasks. For citation accuracy classification, we report both microand macro-averaged results. We assess whether the performance differences be tween the baseline MultiVerS model and the other models are statistically significant using McNemar’s test." | none |
| S-05 | Reproducibility | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.63; Liquid d1.2-ultra 0.56 | Materials and Methods, Section 2.5.4; PDF p. 5 | "The prompt template and an example are provided in the Supplementary Material. The models were evaluated in February, 2024." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/reproducibility__neon.jpg|image]] |
| S-06 | Data Leakage | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.61; Liquid d1.2-ultra 0.66 | Results, Section 3.3.3; PDF p. 5 | "In experiments using the top 20 sentences along with an notated evidence, annotated sentences are only used in training." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/data-leakage__neon.jpg|image]] |
| S-07 | Baseline Adequacy | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.72; Liquid d1.2-ultra 0.82 | Results, Section 3.3.3, Table 4; PDF p. 5 | "Using title and abstract as the evidence is considered the base line. In experiments using the top 20 sentences along with an notated evidence, annotated sentences are only used in training. GPT models use the top five sentences only, due to computational costs of longer evidence segments." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/baseline-adequacy__neon.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.80; Liquid d1.2-ultra 0.63 | Materials and Methods, Section 2.5.4; PDF p. 5 | "The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE and IRRELEVANT, and two for NOT_ACCURATE). The test case follows the demonstra tions." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/train-dev-test__neon.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Not addressed | Gemini 4 Neon (high) | n/a | Materials and Methods, Section 2.6; Results, Section 3.3.3 | Neon rates this not-addressed with high confidence (one rater). | none |
| S-10 | Human-Baseline Comparability | Partial | Gemini 4 Neon (low); GPT-6.2 Sol (medium) | Perplexity Decider 1.3 0.71; Liquid d1.2-ultra 0.75 | Results, 3.2 Inter-annotator agreement; PDF p. 5; Results, Section 3.3, Tables 2–4 | "We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation (30 reference articles)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/human-baseline__sol.jpg|image]] |
| S-11 | Sample Size Justification | Not justified | Claude (reader, one rater) (high) | n/a | Materials and Methods | No sentence in the paper justifies the sample size used (keyword scan and reading of the methods pages by one reader, Claude, 2026-11-28; the 27 Nov Neon rating asked about a power analysis). | none |
| S-12 | Confidence Intervals | Not addressed | Gemini 4 Neon (high) | n/a | Results, Tables 2–4 | Neon rates this not-addressed with high confidence (one rater). | none |
| S-13 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.39; Liquid d1.2-ultra 0.57 | Materials and Methods, Section 2.4; PDF p. 4 | "Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/chance-corrected-metrics__neon.jpg|image]] |
| S-14 | Hype/spin | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.62; Liquid d1.2-ultra 0.82 | Conclusions, Section 5; PDF p. 7 | "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutiniz ing submitted manuscripts more effectively for citation integ rity errors." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/spin__neon.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. Checks: Statistical accuracy (scripted) (ok, stat_checks.py and stat_checks_more.py, 2026-11-29) | none |
| S-16 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.07; Liquid d1.2-ultra 0.51 | Results, Section 3.3.3, Table 4; PDF p. 5 | "The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/ablation-experiments__neon.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions. howfairis second opinion: 2 of 5. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-11-29); Code repository (ok, GitHub API, Software Heritage, Zenodo, 2026-11-29) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-11-29); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-11-29) | none |
| S-19 | 1: Title | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.78; Liquid d1.2-ultra 0.56 | Title; PDF p. 1 | "Assessing citation integrity in biomedical publications: corpus annotation and NLP models" | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-1__neon.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.96; Liquid d1.2-ultra 0.84 | 1 Introduction; PDF p. 2 | "Citation integrity errors are difficult to detect, because they require the reader, editor, or peer reviewer to be very familiar with the cited article and be able to judge whether the cited information is consistent with the original text. Given that an article on average cites about 45 articles (Dai et al. 2021) and the judgment requires expertise, this is a challenging task. In this article, we pose the question of whether natural language processing (NLP) techniques can help address the problem of inaccurate citations in a scalable manner." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-3a__neon.jpg|image]] |
| S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.85; Liquid d1.2-ultra 0.55 | 5 Conclusions; PDF p. 7 | "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutiniz ing submitted manuscripts more effectively for citation integ rity errors." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-3b__neon.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.95; Liquid d1.2-ultra 0.76 | 1 Introduction; PDF p. 2 | "In this study, we aim to address this gap by developing an annotated corpus and NLP models toward automating cita tion integrity screening." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-4__neon.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98; Liquid d1.2-ultra 0.88 | 2.1 Data collection and processing; PDF p. 2 | "We collected 100 highly-cited research articles available in full text from the PubMed Central Open Access Subset (PMC-OA) to form our reference article set. To ensure a di verse set of articles, we searched PubMed for specific diseases (e.g. diabetes, COVID-19)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5a__neon.jpg|image]] |
| S-24 | 5b: Data points + distribution | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.67; Liquid d1.2-ultra 0.67 | 3.1 Corpus statistics, Table 1; PDF p. 5 | "A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5b__neon.jpg|image]] |
| S-25 | 5c: Date range of data | Not reported | Gemini 4 Neon (high) | n/a | 2.1 Data collection and processing | Neon rates this not-reported with high confidence (one rater). | none |
| S-26 | 5d: Pre-processing / quality checks | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.17; Liquid d1.2-ultra 0.28 | 2.1 Data collection and processing; PDF p. 2 | "After full texts of the citing articles were retrieved from the PMC-OA subset, we employed the process used in OpCitance to locate the citation marker in the citing article. For annotation, we extracted the paragraph containing the ci tation marker and highlighted the citation marker of interest in the paragraph." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5d__neon.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.64; Liquid d1.2-ultra 0.67 | 4.3 Limitations; PDF p. 7 | "We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5e__neon.jpg|image]] |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.79; Liquid d1.2-ultra 0.82 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 4 | "We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6a__neon.jpg|image]] |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.68; Liquid d1.2-ultra 0.57 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 4 | "Generative large language models (LLMs) have been shown to be competitive for various NLP tasks when the task is specified by a natural language instruction (i.e. prompt) along with a few examples of the task (in-context learning) (Brown et al. 2020). Prompting the model to reason about the steps to arrive at a conclusion is shown to further improve perfor mance for complex reasoning tasks (Wei et al. 2022). We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6b__neon.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.96; Liquid d1.2-ultra 0.90 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE and IRRELEVANT, and two for NOT_ACCURATE). The test case follows the demonstra tions. XML-like tags and markdown elements are used to dif ferentiate between the different parts of the prompt." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6c__neon.jpg|image]] |
| S-31 | 6d: Output | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.66; Liquid d1.2-ultra 0.78 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "to return a prediction (ACCURATE, NOT_ACCURATE, or IRRELEVANT) along with their reasoning for the prediction." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6d__neon.jpg|image]] |
| S-32 | 6e: Classification thresholds | Not applicable | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.54; Liquid d1.2-ultra 0.65 | 2.5.3 Citation accuracy classification using MultiVerS; PDF p. 4 | "The representation of the entire citation context and evidence sentences were then fed into a threeway classification head for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6e__neon.jpg|image]] |
| S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.81; Liquid d1.2-ultra 0.76 | 2.6 Model evaluation; PDF p. 5 | "We report standard evaluation metrics, precision, recall, and their harmonic mean, Fscore, for citation context identifica tion and accuracy classification tasks. For citation accuracy classification, we report both microand macro-averaged results." | none |
| S-34 | 7b: Relevance to downstream use | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.58; Liquid d1.2-ultra 0.80 | 4.2 NLP models; PDF p. 7 | "On the other hand, its performance on NOT_ACCURATE class is quite poor, which makes it unsuitable for practical use as this is arguably the most im portant label." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7b__neon.jpg|image]] |
| S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.71; Liquid d1.2-ultra 0.70 | 2.5.3 Citation accuracy classification using MultiVerS; PDF p. 4 | "We consolidated our labels into the three categories used by MultiVerS. Specifically, we mapped the ACCURATE and INDIRECT labels to Support; CONTRADICT, NOT_SUBSTANTIATE, OVERSIMPLIFY, MISQUOTE, and ETIQUETTE to Refute; and IRRELEVANT to Not Enough Information." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7c__neon.jpg|image]] |
| S-36 | 7d: Subjective interpretation | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.88; Liquid d1.2-ultra 0.60 | 4.1 Annotation; PDF p. 6 | "Citation er ror categories presented further challenges. For example, OVERSIMPLIFY and NOT_SUBSTANTIATE can be viewed as related categories differing in severity, but some subjectiv ity is involved in distinguishing them. This challenge led us to use a simplified three-way categorization in NLP develop ment." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7d__neon.jpg|image]] |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.81; Liquid d1.2-ultra 0.67 | 3.3.3 Citation accuracy classification, Table 4; PDF p. 5 | "The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4. Using title and abstract as the evidence is considered the base line." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7e__neon.jpg|image]] |
| S-38 | 8a: Annotation guidelines | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.94; Liquid d1.2-ultra 0.85 | 2.3 Corpus annotation; PDF p. 3 | "Initial annota tion guidelines were developed by the investigators, and they were extended and refined throughout the annotation pro cess. The guidelines, including screenshots from brat inter face, are provided in Supplementary Material." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-8a__neon.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.11; Liquid d1.2-ultra 0.22 | 3.2 Inter-annotator agreement; PDF p. 5 | "We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation (30 reference articles). We obtained high agreement on citation context annotation (κ 1⁄4 0.96), as expected, as the agreement was measured at the sentence level and in most cases, citation context sentences are simply the citances. Agreement was lower on evidence sentence and accuracy la bel annotations, although the agreement improved in the sec ond phase to fair agreement levels (evidence sentence: 0.20 in the first phase to 0.37 in the second; accuracy labels: 0.18–0.31)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-8b__neon.jpg|image]] |
| S-40 | 8c: Annotator background | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98; Liquid d1.2-ultra 0.97 | 2.3 Corpus annotation; PDF p. 3 | "Annotators were graduate and undergraduate students in life sciences with experience in reading life sciences papers." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-8c__neon.jpg|image]] |
| S-41 | 9a: Prompt design | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.74; Liquid d1.2-ultra 0.79 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "XML-like tags and markdown elements are used to dif ferentiate between the different parts of the prompt. The prompt template and an example are provided in the Supplementary Material." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-9a__neon.jpg|image]] |
| S-42 | 9b: Prompt-development data | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.49; Liquid d1.2-ultra 0.62 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE and IRRELEVANT, and two for NOT_ACCURATE). The test case follows the demonstra tions." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-9b__neon.jpg|image]] |
| S-43 | 10: Summarization | Not applicable | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.97; Liquid d1.2-ultra 0.90 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 4 | "We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-10__neon.jpg|image]] |
| S-44 | 11: Instruction tuning / alignment | Needs_human | Gemini 4 Neon (low); GPT-6.2 Sol (low) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.53; Liquid d1.2-ultra 0.48 | 4.2 NLP models; PDF p. 7; Discussion, §4.2 NLP models | "We performed additional experiments (fine-tuning, binary task formulation) with GPT-3.5-turbo, which showed mixed results (the results in Supplementary Material)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-11__neon.jpg|image]] |
| S-45 | 12: Compute | Not reported | Gemini 4 Neon (high) | n/a | 3.3.3 Citation accuracy classification | Neon rates this not-reported with high confidence (one rater). | none |
| S-46 | 13: Ethical approval | Not reported | Gemini 4 Neon (high) | n/a | Declarations | Neon rates this not-reported with high confidence (one rater). | none |
| S-47 | 14a: Funding | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 1.00; Liquid d1.2-ultra 0.98 | Funding; PDF p. 8 | "This study was supported by the Office of Research Integrity (ORI) of the US Department of Health and Human Services (HHS) (grant number: ORIIR220073)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14a__neon.jpg|image]] |
| S-48 | 14b: Conflicts of interest | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.94; Liquid d1.2-ultra 0.89 | Conflict of interest; PDF p. 7 | "No competing interest is declared." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14b__neon.jpg|image]] |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high) | n/a | Declarations | Neon rates this not-reported with high confidence (one rater). | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high) | n/a | Declarations | Neon rates this not-reported with high confidence (one rater). | none |
| S-51 | 14e: Data availability | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.97; Liquid d1.2-ultra 0.95 | Abstract, Availability and implementation; PDF p. 1 | "We make the corpus and the best-performing NLP model publicly available at https://github.com/ ScienceNLP-Lab/Citation-Integrity/." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14e__neon.jpg|image]] |
| S-52 | 14f: Code availability | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.97; Liquid d1.2-ultra 0.92 | Abstract, Availability and implementation; PDF p. 1 | "We make the corpus and the best-performing NLP model publicly available at https://github.com/ ScienceNLP-Lab/Citation-Integrity/." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14f__neon.jpg|image]] |
| S-53 | 15: Patient/public involvement | Not applicable | Gemini 4 Neon (medium) | n/a | 2.3 Corpus annotation | Neon rates this not-applicable with medium confidence (one rater). | none |
| S-54 | 16a: Flow of data | Partial | Gemini 4 Neon (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.59; Liquid d1.2-ultra 0.45 | 3.1 Corpus statistics; PDF p. 5 | "A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation). The median number of citations per reference arti cle was 27 (range: 11–74, IQR: 8.25). The median number of citing articles per reference article was 22 (range: 5–29, IQR: 6)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-16a__neon.jpg|image]] |
| S-55 | 16b: Characteristics | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.76; Liquid d1.2-ultra 0.68 | 3.1 Corpus statistics, Table 1; PDF p. 5 | "A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation). The median number of citations per reference arti cle was 27 (range: 11–74, IQR: 8.25). The median number of citing articles per reference article was 22 (range: 5–29, IQR: 6)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-16b__neon.jpg|image]] |
| S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high) | n/a | 3.1 Corpus statistics | Neon rates this not-reported with high confidence (one rater). | none |
| S-57 | 16d: N per analysis | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.56; Liquid d1.2-ultra 0.66 | 3.2 Inter-annotator agreement; PDF p. 5 | "We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation (30 reference articles)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-16d__neon.jpg|image]] |
| S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high) | n/a | 2.5.4 In-context learning for citation accuracy classification | Neon rates this not-reported with high confidence (one rater). | none |
| S-59 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.07; Liquid d1.2-ultra 0.51 | Results, Section 3.3.3, Table 4; PDF p. 5 | "The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/ablation-experiments__neon.jpg|image]] |
| S-60 | Confidence Intervals | Not addressed | Gemini 4 Neon (high) | n/a | Results, Tables 2–4 | Neon rates this not-addressed with high confidence (one rater). | none |
| S-61 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.39; Liquid d1.2-ultra 0.57 | Materials and Methods, Section 2.4; PDF p. 4 | "Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/chance-corrected-metrics__neon.jpg|image]] |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.76; Liquid d1.2-ultra 0.90 | Introduction, Section 1; PDF p. 2 | "In this article, we pose the question of whether natural language processing (NLP) techniques can help address the problem of inaccurate citations in a scalable manner." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/study-type__neon.jpg|image]] |
| S-63 | Effect size | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.45; Liquid d1.2-ultra 0.63 | Discussion, Section 4.2; PDF p. 7 | "Using gold evidence sentences (oracle in Table 4) yields 14% and 23% points higher microand macro-F, respectively." | none |
| S-64 | Exact p-values | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.52; Liquid d1.2-ultra 0.51 | Results, Section 3.3.3; PDF p. 6 | "The performance differences between GPT-4 and the baseline MultiVerS and the best MultiVers model (top-20) were statistically significant (McNemar’s test: P≤:001 and P≤:05, respectively). The differences between GPT-3.5-turbo and the MultiverS models were not statisti cally significant." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/exact-p-values__neon.jpg|image]] |
| S-65 | Hype/spin | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.62; Liquid d1.2-ultra 0.82 | Conclusions, Section 5; PDF p. 7 | "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutiniz ing submitted manuscripts more effectively for citation integ rity errors." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/spin__neon.jpg|image]] |

</details>


<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value | Source |
| --- | --- | --- |
| `dg_type` | Source | template |
| `status` | test, not validated | write_src.py |
| `cssclasses` | src-page |  |
| `displayTitle` | Sarol et al. 2024 - Assessing Citation Integrity |  |
| `keywords` | not available | not extracted by the pipeline yet |
| `rating` | not rated | set by JP after review |
| `tags` | dg/source; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/prompt-engineering/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/partial; top/repository-check/addressed | quality-signals export (signal tag plus rating) |
| `doi` | 10.1093/bioinformatics/btae420 | extraction (picost) |
| `license` | https://creativecommons.org/licenses/by/4.0/ | link check in the provenance store |
| `license_source` | provenance link check | n/a |
| `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
| `citationCount` | 40 | OpenAlex, provenance store |
| `citationCountSource` | OpenAlex | n/a |
| `predatoryPublisherFlag` | not available | not checked |
| `critiqueStatus` | not available | not checked |
| `authors` | Maria Janina Sarol; Shufan Ming; Shruthan Radhakrishna; Jodi Schneider; Halil Kilicoglu | extraction (picost) |
| `authorTrackRecord` | OpenAlex lists no retracted research works for the 5 authors with an OpenAlex id. | OpenAlex, provenance store |
| `pubType` | journal-article | provenance store |
| `selfCitationRate` | 0.089 | provenance store |
| `selfCitationChecked` | 4 of 45 references had author metadata sharing an author | provenance store |
| `doajListed` | True | DOAJ, provenance store |
| `pubpeerCommentCount` | 0 | PubPeer, provenance store |
| `crossNodeChecked` | not available | needs the cross-node check |
| `crossNodeCorroborated` | not available | needs the cross-node check |
| `nameConsistency` | not available | not checked |
| `nameConsistencyNote` | not available | n/a |
| `apaTitle` | Assessing citation integrity in biomedical publications: corpus annotation and NLP models | extraction (picost) |
| `apaContainer` | Bioinformatics | extraction (picost) |
| `apaYear` | 2024 | extraction (picost) |
| `apaVolume` | not available | needs the Crossref record |
| `apaArticleNumber` | not available | needs the Crossref record |
| `apaLandingUrl` | https://doi.org/10.1093/bioinformatics/btae420 | built from the DOI |
| `apaAuthors` | Maria Janina Sarol; Shufan Ming; Shruthan Radhakrishna; Jodi Schneider; Halil Kilicoglu | extraction (picost) |
| `peerReviewStatus` | peer-reviewed | provenance store |
| `peerReviewNote` | Published as journal-article in Bioinformatics (2024), a venue of type journal in OpenAlex. | provenance store |
| `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 | call log of the run |
| `curatedWithModelDate` | 2026-11-28 | call log of the run |
| `citekey` | sarolAssessingCitationIntegrity2024 | vault |
| `nodeTypeId` | node_WloBZlAOaEodMKQ82S_Dn | Discourse Graph node type of Source pages |
| `nodeInstanceId` | 01a22514-a7c8-72a9-85b6-11e97ecf2eff | new time-ordered id (UUID 7) on first write, kept on every rewrite |
| `title` | Assessing citation integrity in biomedical publications: corpus annotation and NLP models |  |
| `venue` | Bioinformatics |  |
| `written_by` | GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch) |  |
| `prompt` | src-write-v3 |  |
| `judged_by` | Gemini 4 Neon (gemini-4-neon, medium effort, batch) |  |
| `run_id` | 2026-11-27_batch02 |  |
| `checked_by` | write_src.py checks only; no human has read this page |  |
| `queNodes` | Q-Q2: 01a22514-b187-7612-a178-294f1f0b855d |  |
| `evdNodes` | E-F11: 01a22514-adb1-7c1a-8497-92ac8ee19380; E-F10: 01a22514-acfa-7d8e-aa90-cdf36db2231f; E-F9: 01a22514-ac43-7c81-ae37-232abd814e19; E-F6: 01a22514-aab9-737a-8253-e28ed13a2753; E-F8: 01a22514-ab90-77f5-8361-7a2654635de3; E-F3: 01a22514-a933-7237-a0f4-32d5dc0ed6a7; E-F5: 01a22514-aa05-785f-9db8-54bbc51c26db; E-F2: 01a22514-a920-7e03-8fe9-d39fe5db195b; E-F4: 01a22514-a9f2-7550-995d-6f49a66c1b8c; E-F1: 01a22514-a85b-7474-be5b-608741270f06; E-F7: 01a22514-aaca-7a20-a5a9-16591c591d92 |  |
| `clmNodes` | C-C4: 01a22608-3f7d-70df-91fb-9e8df6fac96d; C-C3: 01a22608-3ec7-7f58-a48e-d9dde34c9252 |  |
| `cvtNodes` | V-V2: 01a22514-b60c-70e6-8f22-034d53bebd7e; V-V1: 01a22514-b553-7582-90fa-ce81d655056c; V-V3: 01a22514-b6c5-7a86-af42-2829352c82c0; V-V4: 01a22514-b77c-7edf-bdf7-2ecb9d604c39; V-V5: 01a22514-b836-7994-a4b5-2901ef258e0b; V-V6: 01a22514-b8f1-7656-ad13-9a60bb8cc97e |  |

</details>


<details class="provenance-quiet">
<summary>AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 · 2026-11-28 · not yet human-checked</summary>

| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon | judged the Evidence bullets; rated the two tables | extracted findings from the PDF, checked node details, judged Evidence bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4<br>picost-v7<br>rate-signals-v3<br>src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose; rated the two tables | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page, rated quality signals and TRIPOD items | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4<br>quote-check-v1<br>rate-signals-v3<br>recheck-v2<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets; quote found in PDF by script; verifier models score it |
| Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 to 2026-11-30 | adjudicate-v2<br>draft-nodes-v4<br>src-tools-v1 | high, low, medium | not yet human-checked | person spot-checks |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
