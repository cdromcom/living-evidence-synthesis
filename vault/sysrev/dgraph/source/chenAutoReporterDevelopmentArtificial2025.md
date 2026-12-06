---
dg_type: "Source"
status: "test, not validated"
cssclasses:
  - "src-page"
displayTitle: "Chen et al. 2025 - AutoReporter"
keywords: "not available"
rating: "not rated"
tags:
  - "dg/source"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
doi: "10.1101/2025.04.18.25326076"
license: "http://creativecommons.org/licenses/by-nc-nd/4.0/"
license_source: "provenance link check"
oa_status: "not available"
citationCount: 11
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "David Chen"
  - "Patrick Li"
  - "Ealia Khoshkish"
  - "Seungmin Lee"
  - "Tony Ning"
  - "Umair Tahir"
  - "Henry CY Wong"
  - "Michael SF Lee"
  - "Srinivas Raman"
authorTrackRecord: "OpenAlex lists no retracted research works for the 9 authors with an OpenAlex id."
pubType: "journal-article"
selfCitationRate: 0.000
selfCitationChecked: "0 of 44 references had author metadata sharing an author"
doajListed: false
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment"
apaContainer: "medRxiv"
apaYear: 2025
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/10.1101/2025.04.18.25326076"
apaAuthors:
  - given: "David"
    family: "Chen"
  - given: "Patrick"
    family: "Li"
  - given: "Ealia"
    family: "Khoshkish"
  - given: "Seungmin"
    family: "Lee"
  - given: "Tony"
    family: "Ning"
  - given: "Umair"
    family: "Tahir"
  - given: "Henry CY"
    family: "Wong"
  - given: "Michael SF"
    family: "Lee"
  - given: "Srinivas"
    family: "Raman"
peerReviewStatus: "peer-reviewed"
peerReviewNote: "Published as journal-article in Journal of the American Medical Informatics Association (2025), a venue of type journal in OpenAlex."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5"
curatedWithModelDate: "2026-12-06"
citekey: "chenAutoReporterDevelopmentArtificial2025"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a24d1d-bc6a-7a56-af9f-ad5c312c6f42"
title: "AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment"
venue: "medRxiv"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-12-05_o3-e4b-h1a"
checked_by: "write_src.py checks only; no human has read this page"
queNodes:
  - "Q-Q3: 01a224db-5f7c-7edb-81fc-2557ba81609b"
evdNodes:
  - "E-F9: 01a24d49-1453-7ac2-b78d-be009b953a7b"
  - "E-F8: 01a24d49-1285-7f20-ac94-03be0b57ede5"
  - "E-F4: 01a24d49-0eef-7e88-b341-d89352eae56c"
  - "E-F6: 01a24d49-10c2-772f-b3c4-b9e48d45a8e0"
  - "E-F1: 01a24d49-1461-7391-939c-7e1c3001d835"
  - "E-F3: 01a24d49-162a-70eb-a595-e1e5dfb7a770"
clmNodes:
  - "C-C3: 01a24d49-1d70-7cc5-a3ad-efa5f77c9185"
  - "C-C4: 01a24d49-1f49-7380-a064-0fa03d732f22"
  - "C-C2: 01a24d49-1d5e-76db-9e35-67213705d91b"
  - "C-C1b: 01a24d49-1b94-7dd9-b96e-579f6abf139f"
  - "C-C1a: 01a24d49-19cb-7cc4-87ee-e4a49b8dcba1"
cvtNodes:
  - "V-V3: 01a24d49-2134-7fd6-adaf-9df5c46171ce"
  - "V-V1: 01a24d49-2119-7044-aabe-b1379dc66c7d"
  - "V-V2: 01a24d49-2126-71df-ac32-ad5e741323ba"
---

> [!success] **Summary**
> How closely can large language models match human reviewers when checking whether research reports include the information that reporting guidelines ask for?
>
> The authors compared models and prompting methods on trial reports and protocols, then tested their chosen setup across several biomedical reporting guidelines.
>
> They conclude that a reasoning model can check reporting without prompt examples, retrieval, or fine-tuning. Agreement with human ratings was generally high but varied across reviews.
>
> The evaluations covered only English text. The same tool scored the revisions it helped guide, so the pilot did not independently establish that the revised reports met every reporting requirement.

### ❓ Questions

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]

### 🔬 Methods

- **Design:** The authors selected a prompt on validation data, tested it on separate trial reports and protocols, and compared its ratings with published human ratings.
**Tools**

| Type | Tool |
| --- | --- |
| LLMs | o3-mini: the reasoning model selected for AutoReporter. |
|  | o1: another reasoning model used for comparison. |
|  | GPT-4o: a general-purpose model used for comparison. |
|  | GPT-4o-mini: a smaller general-purpose model used for comparison. |
| PLMs | PubMedBERT: the fine-tuned comparison model. |
| Datasets | SPIRIT-CONSORT-TM: an annotated corpus for CONSORT, the trial report checklist, and SPIRIT, the trial protocol checklist. |
|  | BenchReport: a benchmark that combines published human ratings of reporting completeness. |
| Scripts & Packages | AutoReporter: the automated checker, using o3-mini without prompt examples or retrieval. |
| Instruments & Guidelines | PRISMA: the reporting checklist for systematic reviews used in the revision pilot. |

**Sample**

**SPIRIT-CONSORT-TM corpus**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 200 trial documents | 100 English randomized trial reports and 100 English trial protocols<span class="cite" data-cite="Section Datasets, p. 3">1</span>. |
| Screened out | Not reported | The authors did not report an exclusion count<span class="cite" data-cite="Section Evaluation Procedure, p. 3">2</span>. |
| Final sample | Not reported | The paper gives split sizes only, not one total analyzed<span class="cite" data-cite="Section Evaluation Procedure, p. 3">3</span>. |
| Final sample, prompt development (CONSORT Train) | 10 reports | Used to test the template prompt<span class="cite" data-cite="Section Evaluation Procedure, p. 3">4</span>. |
| Final sample, validation (CONSORT Validate) | 20 reports | Used to compare eight prompt and retrieval combinations<span class="cite" data-cite="Section Evaluation Procedure, p. 3">5</span>. |
| Final sample, cONSORT Test | 20 reports | Held-out test set<span class="cite" data-cite="Section Evaluation Procedure, p. 3">6</span>. |
| Final sample, sPIRIT Test | 20 protocols | Held-out test set<span class="cite" data-cite="Section Evaluation Procedure, p. 3">7</span>. |

**BenchReport**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 506 English articles | Articles included in 10 systematic reviews, with 10,710 human ratings<span class="cite" data-cite="Section Datasets, p. 3">8</span>. |
| Screened out | Not reported | The paper gives no exclusion count<span class="cite" data-cite="Section Datasets, p. 3">9</span>. |
| Final sample | 506 article texts | Evaluated against 10,710 human ratings of reporting item adherence (Results, p. 5). |
| Final sample, systematic reviews | 10 reviews | Spanning 10 reporting guidelines (Results, p. 5). |

**Case study**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 10 systematic reviews | Reviews first-authored or supervised by two of the authors<span class="cite" data-cite="Section Datasets, p. 3">10</span>. |
| Screened out | Not reported | The paper gives no exclusion count<span class="cite" data-cite="Section Datasets, p. 3">11</span>. |
| Final sample | 10 systematic reviews | Assessed for PRISMA adherence, then revised and reassessed (Results, p. 5). |
| Final sample, reviews linked to H.C.Y.W. | 5 reviews |<span class="cite" data-cite="Section Datasets, p. 3">12</span>. |
| Final sample, reviews linked to M.S.F.L | 5 reviews |<span class="cite" data-cite="Section Datasets, p. 3">13</span>. |

- **Procedure**
  1. Develop the prompt on the CONSORT training reports.
  2. Compare prompts with and without examples across retrieval options on the CONSORT validation reports.
  3. Apply the selected prompt to held-out CONSORT reports and SPIRIT protocols.
  4. Ask the model to rate each item as wholly reported or not, quote evidence, and suggest fixes for gaps.
  5. Compare the model’s ratings with human ratings on the test sets and BenchReport.
  6. Use AutoReporter to rescore systematic reviews after revisions based on its feedback.

**Table 1, p. 12:** Test sets and model comparison, selected rows.

| Test Set | Metric | GPT-4o | GPT-4o-mini | o1 | o3-mini | SOTA PubMedBERT |
| --- | --- | --- | --- | --- | --- | --- |
| CONSORT | Accuracy | 84.630 (81.392 - 87.868) | 80.535 (77.678 - 83.392) | 91.650 (88.369 - 94.931) | 90.090 (87.204 - 92.976) | N.R. |
| SPIRIT | Accuracy | 86.978 (85.023 - 88.933) | 83.451 (81.325 - 85.578) | 90.336 (87.913 - 92.759) | 92.071 (89.892 - 94.250) | N.R. |

> [!grounding]- Grounding screenshot: Table 1, p. 12
> **Caption:** Classification and operative metrics of the zero-shot, no RAG retrieval prompt method applied to reasoning (o1, o3-mini) and general-purpose (gpt-4o, gpt-4o-mini) LLMs compared to the state-of-the-art PubMedBERT model ...
>
> **Cited by:** E-F4, E-F6
>
> **Source:** Chen et al. 2025, Table 1, p. 12.
>
> ![[chenAutoReporterDevelopmentArtificial2025-src-table1-p12.png]]

### 📊 Evidence

- [[sysrev/dgraph/evidence/EVD - Primary CONSORT results depended on the metric|EVD E-F4 · Primary: CONSORT results depended on the metric]]

- [[sysrev/dgraph/evidence/EVD - Primary o3-mini led on SPIRIT protocol checks|EVD E-F6 · Primary: o3-mini led on SPIRIT protocol checks]]

- [[sysrev/dgraph/evidence/EVD - Primary BenchReport ratings largely matched human judgments|EVD E-F8 · Primary: BenchReport ratings largely matched human judgments]]

- [[sysrev/dgraph/evidence/EVD - Primary BenchReport performance varied across reviews|EVD E-F9 · Primary: BenchReport performance varied across reviews]]

> [!grounding]- Grounding screenshot: Table 2, p. 14
> **Caption:** Classification and operative metrics of AutoReporter, the zero-shot, no RAG retrieval prompt method applied to the reasoning o3-mini LLM, across 10 systematic reviews in the BenchReport benchmark dataset.
>
> **Cited by:** E-F9
>
> **Source:** Chen et al. 2025, Table 2, p. 14.
>
> ![[chenAutoReporterDevelopmentArtificial2025-src-table2-p14.png]]

- **Primary: The tool scored its own revision pilot.** AutoReporter rated mean PRISMA adherence at 73.10% before revisions and rated all 10 reviews at 100% afterward<span class="cite" data-cite="Section Results, p. 5">14</span>. The paper reports no independent human rating of the revised reports.

- [[sysrev/dgraph/evidence/EVD - Secondary Retrieval did not improve CONSORT validation|EVD E-F1 · Secondary: Retrieval did not improve CONSORT validation]]

- [[sysrev/dgraph/evidence/EVD - Secondary The paper compares models, not splits|EVD E-F3 · Secondary: The paper compares models, not splits]]

- **Secondary: o3-mini cost less than o1.** Per CONSORT report, o3-mini averaged 617.259 seconds and US$0.676, compared with 868.741 seconds and US$5.721 for o1<span class="cite" data-cite="Table 1, p. 12">15</span>. Per SPIRIT protocol, o3-mini averaged 544.512 seconds and US$0.653, compared with 884.151 seconds and US$5.710 for o1<span class="cite" data-cite="Table 1, p. 13">16</span>.

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines|CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]

- [[sysrev/dgraph/claims/CLM - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it|CLM C-C1b - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it.]]

- [[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence|CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]

- [[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types|CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]

- [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - English text only|CVT V-V1 - The evaluations used only English text, so they do not establish performance in other languages.]]

- [[sysrev/dgraph/caveats/CVT - Specialized fields may need different methods|CVT V-V2 - Zero-shot checks rely on the model's biomedical language knowledge, so retrieval or fine-tuning may still help in specialized fields.]]

- [[sysrev/dgraph/caveats/CVT - A quote does not verify a judgment|CVT V-V3 - Quoting supporting text does not verify the reasoning behind each reporting judgment.]]

---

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
| Rigor | **Baseline Adequacy** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🔴 Not justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"On the CONSORT Validate set (n=20), we evaluated eight combinations of prompt design (zero-shot, few-shot) and RAG retrieval methods (no retrieval, contextual retrieval, BM25S retrieval ..."* `p. 4` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟢 Addressed | two raters | Addressed. *"CONSORT Accuracy 84.630 (81.392 - 87.868) 80.535 (77.678 - 83.392) 91.650 (88.369 - 94.931) 90.090 (87.204 - 92.976) N.R."* `p. 12` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🟡 Partial | two raters | Partial. *"AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy ..."* `p. 5` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"Through iterative testing of prompt engineering and RAG methods on the CONSORT Train set (n=10), we developed a final template prompt specifying the LLM’s role, guideline details, RAG-based ..."* `p. 4` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Partly reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟡 Partial | two raters | Partial. *"The o3-mini LLM also performed comparably to the o1 LLM (90.09% vs. 91.65% accuracy) at substantially lower cost (US$0.68 vs. US$5.72)."* `p. 5` [S-63] |
| Transparency | **Exact p-values** | 🔴 Not addressed | two raters | Not addressed. Neon and Opus both rate this not-addressed. [S-64] |
| Integrity | **Hype/spin** | 🟡 Partial | two raters | Partial. *"In this study aimed to design AutoReporter, an LLM-based tool for automated research reporting guideline assessment, we observed that 1) zero-shot with no RAG retrieval achieves superior ..."* `p. 5` [S-65] |
| Integrity | **Ethical Approval** | ✅ Fully reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ✅ Fully reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ✅ Fully reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (0% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 0% AI, 0% AI-assisted, 100% human. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟢 Live | script: link opened now | https://github.com/davidchen0420/AutoReporter-Data live (HTTP 200); https://github.com/patrickli53/autoreporter live (HTTP 200) (checked 2026-12-06) |
| Openness | **Dataset link live** | 🟢 Live | script: link opened now | https://github.com/davidchen0420/AutoReporter-Data/tree/main live (HTTP 200) [code host, data mentioned nearby, not a dataset repository]; https://github.com/patrickli53/autoreporter live (HTTP 200) [code host, data mentioned nearby, not a dataset repository] (checked 2026-12-06) |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-12-06). |
| Openness | **Code Quality** | 2 of 6 (repository indicators) | script (howfairis) | https://github.com/davidchen0420/AutoReporter-Data meets 2 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence ... |
| Openness | **Data Quality** | 3 of 5 (repository data check) | script (repository data check) | https://github.com/davidchen0420/AutoReporter-Data scores 3 of 5 on the repository data check: (1) open-format data files: yes (696 data files, 666 open format); (2) data description: yes; (3) licence: CC0-1.0; (4) release or tag: no; (5) archived with a DOI: no; (6) 696 data files, 20,946,080 bytes in total ... |
| Statistics | **Statistical Accuracy** | 🟡 Clues for a person | script (stat_checks) | Examined 43 passages with 18 scripted checks; 2 clues for a person. |
| Summary | **Quality appraisal count** | 3 low, 7 medium, 1 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 60% (moderate) | script (counted from the TRIPOD-LLM table) | 16 fully, 10 partial, 9 not reported, 4 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"AutoReporter assessed all revised manuscripts to have 100% PRISMA adherence, confirming that the tool can effectively detect the edits made to address item-specific reporting deficiencies."* `p. 5` [S-01] |
| **Internal validity**: could the comparison be biased? | 🟡 | Some concerns. *"In consultation with the primary or supervising author of each review (H.C.Y.W. [n=5], M.S.F.L [n=5]), we revised the article text based on the AutoReporter assessment to address ..."* `p. 5` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters."* `p. 3` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🟡 | Some concerns. *"Notably, zero-shot prompting was non-inferior to few-shot for both generalist (Figure 1D) or reasoning (Figure 1E) LLMs."* `p. 4` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟡 | Some concerns. *"We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters."* `p. 3` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🟡 | Partial. *"Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs ..."* `p. 4` [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟢 | Addressed. *"Table 1. Classification and operative metrics of the zero-shot, no RAG retrieval prompt method applied to reasoning (o1, o3-mini) and general-purpose (gpt-4o, gpt-4o-mini) LLMs compared to ..."* `p. 12` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🟢 | Addressed. *"A) Diagram of study workflow for initial evaluation of prompt methods applied to LLMs using the CONSORT Train, Validation, and Test dataset splits."* `p. 11` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🟢 | Addressed. *"Differences between prompt methods and LLMs were compared using two sided Wilcoxon tests with Benjamini–Hochberg correction. Statistical analyses were conducted using Python 3.8.9 and scipy ..."* `p. 4` [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🟡 | Partial. *"BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical ..."* `p. 3` [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🔴 | Not justified. Neon and Opus both rate this not-justified. [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🟢 | Addressed. *"CONSORT Accuracy 84.630 (81.392 - 87.868) 80.535 (77.678 - 83.392) 91.650 (88.369 - 94.931) 90.090 (87.204 - 92.976) N.R."* `p. 12` [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🟡 | Partial. *"AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy ..."* `p. 5` [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟡 | Partial. *"In this study aimed to design AutoReporter, an LLM-based tool for automated research reporting guideline assessment, we observed that 1) zero-shot with no RAG retrieval achieves superior ..."* `p. 5` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟡 | Examined 43 passages with 18 scripted checks; 2 clues for a person. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟢 | Addressed. *"On the CONSORT Validate set (n=20), we evaluated eight combinations of prompt design (zero-shot, few-shot) and RAG retrieval methods (no retrieval, contextual retrieval, BM25S retrieval ..."* `p. 4` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/davidchen0420/AutoReporter-Data meets 2 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence ... [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. [S-18] |

</details>


## TRIPOD-LLM reporting

<details class="table-hidden">
<summary>Show the TRIPOD-LLM table</summary>

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| No. | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ✅ | Fully reported. *"AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment"* `p. 1` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"Concerns about scientific reproducibility have underscored the importance of comprehensive research reporting . Consensus guidelines such as CONSORT for randomized trials and SPIRIT for ..."* `p. 2` [S-20] |
| **3b** | Background: target population | ✅ | Fully reported. *"We developed AutoReporter, a generalizable LLM system that automates reporting guideline adherence of manuscripts, delivering real time feedback for authors and scalable bulk screening of ..."* `p. 3` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"We developed AutoReporter, a generalizable LLM system that automates reporting guideline adherence of manuscripts, delivering real time feedback for authors and scalable bulk screening of ..."* `p. 3` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"The SPIRIT-CONSORT-TM corpus contains 100 English RCT reports and 100 English RCT protocols, each annotated with reporting adherence for 83 SPIRIT and CONSORT items (Supplementary Figure ..."* `p. 3` [S-23] |
| **5b** | Data points + distribution | ⚠️ | Partly reported. *"The SPIRIT-CONSORT-TM corpus contains 100 English RCT reports and 100 English RCT protocols, each annotated with reporting adherence for 83 SPIRIT and CONSORT items (Supplementary Figure ..."* `p. 3` [S-24] |
| **5c** | Date range of data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-25] |
| **5d** | Pre-processing / quality checks | ⚠️ | Partly reported. *"Dataset methods described in the Datasets section of Supplement."* `p. 3` [S-26] |
| **5e** | Missing / imbalanced data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... LLMs via the OpenAI API with default parameters."* [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... LLMs via the OpenAI API with default parameters."* [S-29] |
| **6c** | Inference settings / prompting | ⚠️ | Partly reported. *"We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... no RAG, BM25, Contextual, and Hybrid RAG methods."* [S-30] |
| **6d** | Output | ✅ | Fully reported. *"The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting ..."* `p. 3` [S-31] |
| **6e** | Classification thresholds | ➖ | Not applicable. *"The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting ..."* `p. 3` [S-32] |
| **7a** | Quality metrics | ⚠️ | Partly reported. *"Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall ..."* `p. 4` [S-33] |
| **7b** | Relevance to downstream use | ⚠️ | Partly reported. *"The iterative design AutoReporter shows that a zero-shot, no RAG retrieval strategy paired with the reasoning gpt-o3-mini LLM delivers the optimal balance of classification performance ..."* `p. 6` [S-34] |
| **7c** | Outcome definition | ⚠️ | Partly reported. *"Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall ..."* `p. 4` [S-35] |
| **7d** | Subjective interpretation | ❌ | Not reported. *"Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall ..."* `p. 4` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"Table 1. Classification and operative metrics of the zero-shot, no RAG retrieval prompt method applied to reasoning (o1, o3-mini) and general-purpose (gpt-4o, gpt-4o-mini) LLMs compared to ..."* `p. 12` [S-37] |
| **8a** | Annotation guidelines | ➖ | No majority. *"BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical ..."* `p. 3` [S-38] |
| **8b** | Annotators + IAA | ❌ | Not reported. *"BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical ..."* `p. 3` [S-39] |
| **8c** | Annotator background | ❌ | Not reported. *"BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical ..."* `p. 3` [S-40] |
| **9a** | Prompt design | ⚠️ | Partly reported. *"Through iterative testing of prompt engineering and RAG methods on the CONSORT Train set (n=10), we developed a final template prompt specifying the LLM’s role, guideline details, RAG-based ..."* `p. 4` [S-41] |
| **9b** | Prompt-development data | ✅ | Fully reported. *"The template prompt structure was empirically tested on the CONSORT Train split (n = 10). Eight prompt and RAG method combinations were validated on CONSORT Validate (n = 20) using the ..."* `p. 3` [S-42] |
| **10** | Summarization | ➖ | Not applicable. Neon and Opus both rate this not-applicable. [S-43] |
| **11** | Instruction tuning / alignment | ➖ | Not applicable. *"We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... LLMs via the OpenAI API with default parameters."* [S-44] |
| **12** | Compute | ✅ | Fully reported. *"Benchmarks of reasoning and general-purpose LLMs across eight prompt-engineered and retrieval augmented generation method combinations compared to human ratings in the SPIRIT-CONSORT-TM ..."* `p. 2` [S-45] |
| **13** | Ethical approval | ✅ | Fully reported. *"This study did not require institutional review board (IRB) approval as it exclusively utilized publicly available, de-identified datasets. No human subjects were directly involved."* `p. 4` [S-46] |
| **14a** | Funding | ✅ | Fully reported. *"Funding: None."* `p. 7` [S-47] |
| **14b** | Conflicts of interest | ✅ | Fully reported. *"Disclosures: There are no conflicts of interest related to this work."* `p. 7` [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-50] |
| **14e** | Data availability | ✅ | Fully reported. *"Data generated and used in this study is available at https://github.com/davidchen0420/AutoReporter-Data/tree/main."* `p. 7` [S-51] |
| **14f** | Code availability | ✅ | Fully reported. *"Code generated and used in this study is available at https://github.com/patrickli53/autoreporter."* `p. 7` [S-52] |
| **15** | Patient/public involvement | ➖ | Not applicable. *"This study did not require institutional review board (IRB) approval as it exclusively utilized publicly available, de-identified datasets. No human subjects were directly involved."* `p. 4` [S-53] |
| **16a** | Flow of data | ⚠️ | Partly reported. *"The template prompt structure was empirically tested on the CONSORT Train split (n = 10). Eight prompt and RAG method combinations were validated on CONSORT Validate (n = 20) using the ..."* `p. 3` [S-54] |
| **16b** | Characteristics | ⚠️ | Partly reported. *"BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical ..."* `p. 3` [S-55] |
| **16c** | Distribution comparison | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-56] |
| **16d** | N per analysis | ✅ | Fully reported. *"Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs ..."* `p. 4` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.23; Liquid d1.3-ultra 0.38; Baseten bison-1 0.19 | Methods, LLM and Prompt Method Design; PDF p. 3; Results; PDF p. 5 | "AutoReporter assessed all revised manuscripts to have 100% PRISMA adherence, confirming that the tool can effectively detect the edits made to address item-specific reporting deficiencies." / "The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported)" | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/construct-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/construct-validity__opus.jpg|image]] |
| S-02 | Internal Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.17; Liquid d1.3-ultra 0.59; Baseten bison-1 0.17 | Results; PDF p. 5 | "In consultation with the primary or supervising author of each review (H.C.Y.W. [n=5], M.S.F.L [n=5]), we revised the article text based on the AutoReporter assessment to address item-specific reporting deficiencies. AutoReporter assessed all revised manuscripts to have 100% PRISMA adherence, confirming that the tool can effectively detect the edits made to address item-specific reporting deficiencies." / "AutoReporter assessed all revised manuscripts to have 100% PRISMA adherence, confirming that the tool can effectively detect the edits made to address item-specific reporting deficiencies." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/internal-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/internal-validity__opus.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.40; Liquid d1.3-ultra 0.45; Baseten bison-1 0.27 | Methods, LLM and Prompt Method Design; PDF p. 3; Results; PDF p. 5 | "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters." / "To confirm generalizability beyond SPIRIT-CONSORT-TM, we created the public BenchReport dataset, comprising 10 systematic reviews that assessed the adherence of included studies to 10 reporting guidelines, comprising a total of 506 article texts and 10,710 human ratings of reporting item adherence (Supplementary Table 4)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/external-validity__opus.jpg|image]] |
| S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.31; Liquid d1.3-ultra 0.53; Baseten bison-1 0.18 | Results, Figure 1; PDF p. 4; Results; PDF p. 4 | "Notably, zero-shot prompting was non-inferior to few-shot for both generalist (Figure 1D) or reasoning (Figure 1E) LLMs." / "Notably, zero-shot prompting was non-inferior to few-shot for both generalist (Figure 1D) or reasoning (Figure 1E) LLMs." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/statistical-rigor__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/statistical-rigor__opus.jpg|image]] |
| S-05 | Reproducibility | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.75; Perplexity Decider 1.3 0.78; Liquid d1.3-ultra 0.81; Baseten bison-1 0.60 | Code Availability; PDF p. 7; Methods, LLM and Prompt Method Design; PDF p. 3 | "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters." / "Code generated and used in this study is available at https://github.com/patrickli53/autoreporter." / "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/reproducibility__opus.jpg|image]] |
| S-06 | Data Leakage | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.46; Liquid d1.3-ultra 0.68; Baseten bison-1 0.38 | Methods; Methods, Evaluation Procedure; PDF p. 3; Results; PDF p. 4 | "Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs, confirming generalizability on hold-out data (Supplementary Figure 3)." / "The topperforming zero-shot, no RAG retrieval prompt was tested on CONSORT Test (n = 20) and SPIRIT Test (n = 20) with the general-purpose gpt-4o and gpt 4o mini as well as reasoning o1 and o3 mini LLMs." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/data-leakage__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/data-leakage__sol.jpg|image]] |
| S-07 | Baseline Adequacy | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.81; Liquid d1.3-ultra 0.70; Baseten bison-1 0.67 | Results, Table 1; PDF p. 12; Results, Table 1; PDF p. 5; Table 1, caption; PDF p. 12 | "Table 1. Classification and operative metrics of the zero-shot, no RAG retrieval prompt method applied to reasoning (o1, o3-mini) and general-purpose (gpt-4o, gpt-4o-mini) LLMs compared to the state-of-the-art PubMedBERT model using the CONSORT Test and SPIRIT Test dataset splits." / "The o3-mini LLM with zero-shot, no-retrieval prompts consistently matched or surpassed PubMedBERT on both CONSORT (92.7% vs. 87.5% macro precision) and SPIRIT (92.9% vs. 84.6% macro precision, 90.8% vs. 79.3% macro recall, 91.1% vs. 81.0% macro F1) Test evaluations (Table 1)." / "Classification and operative metrics of the zero-shot, no RAG retrieval prompt method applied to reasoning (o1, o3-mini) and general-purpose (gpt-4o, gpt-4o-mini) LLMs compared to the state-of-the-art PubMedBERT model using the CONSORT Test and SPIRIT Test dataset splits." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/baseline-adequacy__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/baseline-adequacy__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/baseline-adequacy__sol.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.66; Liquid d1.3-ultra 0.84; Baseten bison-1 0.78 | Results, Figure 1; PDF p. 11; Results; PDF p. 4 | "A) Diagram of study workflow for initial evaluation of prompt methods applied to LLMs using the CONSORT Train, Validation, and Test dataset splits." / "Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs, confirming generalizability on hold-out data (Supplementary Figure 3)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/train-dev-test__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/train-dev-test__opus.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 1.00; Liquid d1.3-ultra 0.98; Baseten bison-1 0.99 | Methods, Statistics; PDF p. 4 | "Differences between prompt methods and LLMs were compared using two sided Wilcoxon tests with Benjamini–Hochberg correction. Statistical analyses were conducted using Python 3.8.9 and scipy 1.11.3." / "Differences between prompt methods and LLMs were compared using two sided Wilcoxon tests with Benjamini–Hochberg correction." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/multiple-comparisons__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/multiple-comparisons__opus.jpg|image]] |
| S-10 | Human-Baseline Comparability | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.70; Liquid d1.3-ultra 0.73; Baseten bison-1 0.45 | Methods, Datasets; PDF p. 3 | "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." / "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types" | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/human-baseline__opus.jpg|image]] |
| S-11 | Sample Size Justification | Not justified | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Methods; Methods, Statistics | Neon and Opus both rate this not-justified. | none |
| S-12 | Uncertainty Intervals | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.97; Baseten bison-1 0.98 | Results, Table 1, Table 2; PDF p. 5; Results, Table 1; PDF p. 12 | "CONSORT Accuracy 84.630 (81.392 - 87.868) 80.535 (77.678 - 83.392) 91.650 (88.369 - 94.931) 90.090 (87.204 - 92.976) N.R." / "To pilot this real-world use case, we sampled 10 systematic reviews with a mean PRISMA adherence of 73.10% (95% CI 62.72–83.47%) assessed by AutoReporter." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/confidence-intervals__opus.jpg|image]] |
| S-13 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.75; Perplexity Decider 1.3 0.68; Liquid d1.3-ultra 0.66; Baseten bison-1 0.46 | Results, BenchReport evaluation; PDF p. 5; Results, Table 2; PDF p. 5 | "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." / "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." / "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/chance-corrected-metrics__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/chance-corrected-metrics__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/chance-corrected-metrics__sol.jpg|image]] |
| S-14 | Hype/spin | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.46; Liquid d1.3-ultra 0.57; Baseten bison-1 0.37 | Discussion, opening paragraph; PDF p. 5; Discussion; PDF p. 5 | "In this study aimed to design AutoReporter, an LLM-based tool for automated research reporting guideline assessment, we observed that 1) zero-shot with no RAG retrieval achieves superior performance compared to few-shot and RAG retrieval techniques, 2) the AutoReporter tool achieves non-inferior performance compared to the SOTA PubMedBERT method while foregoing the need for computational resources and annotated datasets for LLM fine-tuning, and 3) the AutoReporter tool generalizes well to assessing adherence across diverse sets of reporting guidelines, clinical domains, and article types." / "we observed that 1) zero-shot with no RAG retrieval achieves superior performance compared to few-shot and RAG retrieval techniques," / "In this study aimed to design AutoReporter, an LLM-based tool for automated research reporting guideline assessment, we observed that 1) zero-shot with no RAG retrieval achieves superior performance compared to few-shot and RAG retrieval techniques, 2) the AutoReporter tool achieves non-inferior performance compared to the SOTA PubMedBERT method while foregoing the need for computational resources and annotated datasets for LLM fine-tuning, and 3) the AutoReporter tool generalizes well to assessing adherence across diverse sets of reporting guidelines, clinical domains, and article types." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/spin__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/spin__sol.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 43 passages with 18 scripted checks; 2 clues for a person. Checks: Statistical accuracy (scripted) (flag, stat_checks.py and stat_checks_more.py, 2026-12-06) | none |
| S-16 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.61; Liquid d1.3-ultra 0.80; Baseten bison-1 0.99 | Results, Figure 1; PDF p. 4; Results; PDF p. 4 | "On the CONSORT Validate set (n=20), we evaluated eight combinations of prompt design (zero-shot, few-shot) and RAG retrieval methods (no retrieval, contextual retrieval, BM25S retrieval, hybrid retrieval) with generalist (gpt-4o-mini) and reasoning (gpt-o3-mini) LLMs (Supplementary Table 2)." / "On the CONSORT Validate set (n=20), we evaluated eight combinations of prompt design (zero-shot, few-shot) and RAG retrieval methods (no retrieval, contextual retrieval, BM25S retrieval, hybrid retrieval) with generalist (gpt-4o-mini) and reasoning (gpt-o3-mini) LLMs (Supplementary Table 2)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/ablation-experiments__opus.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | https://github.com/davidchen0420/AutoReporter-Data meets 2 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence. https://github.com/patrickli53/autoreporter meets 1 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public. howfairis second opinion: not available this time (requests.exceptions.ConnectionError: HTTPSConnectionPool(host='api.github.com', port=443): Max retries exceeded with url: /repos/davidchen0420/AutoReporter-Data (Caused by NewConnectionError("HTTPSCon); optional. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-12-06); Code repository (flag, GitHub API, Software Heritage, Zenodo, 2026-12-06) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-12-06); Data quality (GitHub-hosted data) (ok, GitHub API, Zenodo, 2026-12-06); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-12-06) | none |
| S-19 | 1: Title | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.97; Baseten bison-1 0.97 | Title; PDF p. 1 | "AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment" / "AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment" | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-1__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-1__opus.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.57; Liquid d1.3-ultra 0.68; Baseten bison-1 0.81 | Introduction; PDF p. 2 | "Concerns about scientific reproducibility have underscored the importance of comprehensive research reporting . Consensus guidelines such as CONSORT for randomized trials and SPIRIT for trial protocols aim to standardize methodological reporting, yet recent audits report modest post-guideline improvements and persistent omissions across clinical research guidelines and emerging artificial intelligence applications . There remains a translational research gap between theoretical endorsement and widespread adoption of reporting guidelines." / "There remains a translational research gap between theoretical endorsement and widespread adoption of reporting guidelines." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-3a__opus.jpg|image]] |
| S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.93; Liquid d1.3-ultra 0.85; Baseten bison-1 0.88 | Introduction; PDF p. 3 | "We developed AutoReporter, a generalizable LLM system that automates reporting guideline adherence of manuscripts, delivering real time feedback for authors and scalable bulk screening of reporting completeness for journal editorial teams." / "generalizable LLM system that automates reporting guideline adherence of manuscripts, delivering real time feedback for authors and scalable bulk screening of reporting completeness for journal editorial teams." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-3b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-3b__opus.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.55; Liquid d1.3-ultra 0.65; Baseten bison-1 0.45 | Abstract; PDF p. 2; Introduction, final paragraph; PDF p. 3; Introduction; PDF p. 3 | "We developed AutoReporter, a generalizable LLM system that automates reporting guideline adherence of manuscripts, delivering real time feedback for authors and scalable bulk screening of reporting completeness for journal editorial teams." / "To address this task, we created AutoReporter, a large language model–based system that automates item-wise assessment of reporting guideline adherence." / "We developed AutoReporter, a generalizable LLM system that automates reporting guideline adherence of manuscripts, delivering real time feedback for authors and scalable bulk screening of reporting completeness for journal editorial teams." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-4__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-4__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-4__sol.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (high); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.71; Liquid d1.3-ultra 0.66; Baseten bison-1 0.93 | Methods, Datasets; PDF p. 3 | "The SPIRIT-CONSORT-TM corpus contains 100 English RCT reports and 100 English RCT protocols, each annotated with reporting adherence for 83 SPIRIT and CONSORT items (Supplementary Figure 1). BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1). The case study evaluation dataset comprises 10 systematic reviews first-authored or supervised by H.C.Y.W. (n=5) or M.S.F.L (n=5)." / "The SPIRIT-CONSORT-TM corpus contains 100 English RCT reports and 100 English RCT protocols, each annotated with reporting adherence for 83 SPIRIT and CONSORT items (Supplementary Figure 1). BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types" / "The SPIRIT-CONSORT-TM corpus contains 100 English RCT reports and 100 English RCT protocols, each annotated with reporting adherence for 83 SPIRIT and CONSORT items (Supplementary Figure 1). BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1). The case study evaluation dataset comprises 10 systematic reviews first-authored or supervised by H.C.Y.W. (n=5) or M.S.F.L (n=5)." | none |
| S-24 | 5b: Data points + distribution | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.64; Liquid d1.3-ultra 0.69; Baseten bison-1 0.38 | Methods, Datasets; PDF p. 3; Results; PDF p. 5 | "The SPIRIT-CONSORT-TM corpus contains 100 English RCT reports and 100 English RCT protocols, each annotated with reporting adherence for 83 SPIRIT and CONSORT items (Supplementary Figure 1). BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." / "To confirm generalizability beyond SPIRIT-CONSORT-TM, we created the public BenchReport dataset, comprising 10 systematic reviews that assessed the adherence of included studies to 10 reporting guidelines, comprising a total of 506 article texts and 10,710 human ratings of reporting item adherence (Supplementary Table 4)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-5b__opus.jpg|image]] |
| S-25 | 5c: Date range of data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Methods, Datasets | Neon and Opus both rate this not-reported. | none |
| S-26 | 5d: Pre-processing / quality checks | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (low); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.26; Liquid d1.3-ultra 0.22; Baseten bison-1 0.46 | Methods, Datasets; PDF p. 3; Methods, LLM and Prompt Method Design; PDF p. 3 | "Dataset methods described in the Datasets section of Supplement." / "Zero shot and few shot prompts that included examples from the SPIRIT CONSORT TM annotation guide were tested with four retrieval augmented generation (RAG) modes: no RAG, BM25, Contextual, and Hybrid RAG methods." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-5d__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-5d__sol.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Methods | Neon and Opus both rate this not-reported. | none |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.65; Liquid d1.3-ultra 0.62; Baseten bison-1 0.62 | Methods, LLM and Prompt Method Design; Methods, LLM and Prompt Method Design; PDF p. 3 | "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... LLMs via the OpenAI API with default parameters." / "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters." | none |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.43; Liquid d1.3-ultra 0.35; Baseten bison-1 0.71 | Discussion; PDF p. 5; Methods, LLM and Prompt Method Design | "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... LLMs via the OpenAI API with default parameters." / "the AutoReporter tool achieves non-inferior performance compared to the SOTA PubMedBERT method while foregoing the need for computational resources and annotated datasets for LLM fine-tuning, and" | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-6b__opus.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.81; Liquid d1.3-ultra 0.84; Baseten bison-1 0.53 | Methods, LLM and Prompt Method Design; Methods, LLM and Prompt Method Design; PDF p. 3 | "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... no RAG, BM25, Contextual, and Hybrid RAG methods." / "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) and two reasoning (gpt-o1, gpt-o3-mini) LLMs via the OpenAI API with default parameters." | none |
| S-31 | 6d: Output | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (high); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.76; Liquid d1.3-ultra 0.64; Baseten bison-1 0.96 | Methods, LLM and Prompt Method Design; PDF p. 3 | "The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting deficiency." / "The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting deficiency." / "The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting deficiency." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-6d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-6d__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-6d__sol.jpg|image]] |
| S-32 | 6e: Classification thresholds | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.70; Liquid d1.3-ultra 0.67; Baseten bison-1 0.50 | Methods, LLM and Prompt Method Design; PDF p. 3 | "The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting deficiency." / "The output of the LLM included the binary rating of item reporting (0: not wholly reported; 1: wholly reported) with quoted evidence, and if absent, a suggestion to address the reporting deficiency." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-6e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-6e__opus.jpg|image]] |
| S-33 | 7a: Quality metrics | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.67; Perplexity Decider 1.3 0.47; Liquid d1.3-ultra 0.25; Baseten bison-1 0.62 | Methods, Outcomes; PDF p. 4 | "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." / "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." / "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." | none |
| S-34 | 7b: Relevance to downstream use | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.49; Liquid d1.3-ultra 0.63; Baseten bison-1 0.41 | Discussion; PDF p. 6; Results; PDF p. 5 | "The iterative design AutoReporter shows that a zero-shot, no RAG retrieval strategy paired with the reasoning gpt-o3-mini LLM delivers the optimal balance of classification performance, cost, and runtime." / "We expect that users of AutoReporter may first assess an article draft for reporting guideline adherence, make revisions to the draft text to address reporting deficiencies, and then run AutoReporter’s assessment to confirm that indeed these revisions have wholly addressed the reporting deficiencies." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-7b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-7b__opus.jpg|image]] |
| S-35 | 7c: Outcome definition | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.65; Liquid d1.3-ultra 0.56; Baseten bison-1 0.66 | Methods, Outcomes; PDF p. 4 | "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." / "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." / "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." | none |
| S-36 | 7d: Subjective interpretation | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.34; Baseten bison-1 0.50 | Methods; Methods, Outcomes; PDF p. 4 | "Automated assessments of reporting guideline adherence were compared against goldstandard human assessments using classification performance metrics including accuracy, precision, recall, and F1 score, the inter-assessor agreement metric Cohen’s kappa, and operative metrics including cost and run-time." | none |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.73; Baseten bison-1 0.95 | Results, Table 1; PDF p. 12; Results, Table 1; PDF p. 5 | "Table 1. Classification and operative metrics of the zero-shot, no RAG retrieval prompt method applied to reasoning (o1, o3-mini) and general-purpose (gpt-4o, gpt-4o-mini) LLMs compared to the state-of-the-art PubMedBERT model using the CONSORT Test and SPIRIT Test dataset splits." / "The o3-mini LLM with zero-shot, no-retrieval prompts consistently matched or surpassed PubMedBERT on both CONSORT (92.7% vs. 87.5% macro precision) and SPIRIT (92.9% vs. 84.6% macro precision, 90.8% vs. 79.3% macro recall, 91.1% vs. 81.0% macro F1) Test evaluations (Table 1)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-7e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-7e__opus.jpg|image]] |
| S-38 | 8a: Annotation guidelines | No majority | Gemini 4 Neon (medium); Claude Opus 5.5 (low); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.34; Liquid d1.3-ultra 0.38; Baseten bison-1 0.50 | Methods; Methods, Datasets; PDF p. 3; Methods, LLM and Prompt Method Design; PDF p. 3 | "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." / "Zero shot and few shot prompts that included examples from the SPIRIT CONSORT TM annotation guide were tested with four retrieval augmented generation (RAG) modes: no RAG, BM25, Contextual, and Hybrid RAG methods." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-8a__sol.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.59; Liquid d1.3-ultra 0.18; Baseten bison-1 0.38 | Methods; Methods, Datasets; PDF p. 3; Results, BenchReport evaluation; PDF p. 5 | "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." / "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-8b__sol.jpg|image]] |
| S-40 | 8c: Annotator background | Not reported | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.68; Liquid d1.3-ultra 0.48; Baseten bison-1 0.54 | Methods; Methods, Datasets; PDF p. 3 | "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." / "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." | none |
| S-41 | 9a: Prompt design | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.63; Liquid d1.3-ultra 0.43; Baseten bison-1 0.69 | Results, Figure 1A; PDF p. 4; Results; PDF p. 4 | "Through iterative testing of prompt engineering and RAG methods on the CONSORT Train set (n=10), we developed a final template prompt specifying the LLM’s role, guideline details, RAG-based article texts, and zeroor few-shot reporting examples (Figure 1A)." / "Through iterative testing of prompt engineering and RAG methods on the CONSORT Train set (n=10), we developed a final template prompt specifying the LLM’s role, guideline details, RAG-based article texts, and zeroor few-shot reporting examples (Figure 1A)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-9a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-9a__opus.jpg|image]] |
| S-42 | 9b: Prompt-development data | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.73; Liquid d1.3-ultra 0.77; Baseten bison-1 0.98 | Methods, Evaluation Procedure; PDF p. 3; Results, Figure 1A; PDF p. 4 | "The template prompt structure was empirically tested on the CONSORT Train split (n = 10). Eight prompt and RAG method combinations were validated on CONSORT Validate (n = 20) using the general-purpose gpt 4o mini and reasoning gpt o3 mini LLMs. The topperforming zero-shot, no RAG retrieval prompt was tested on CONSORT Test (n = 20) and SPIRIT Test (n = 20) with the general-purpose gpt-4o and gpt 4o mini as well as reasoning o1 and o3 mini LLMs." / "Through iterative testing of prompt engineering and RAG methods on the CONSORT Train set (n=10), we developed a final template prompt specifying the LLM’s role, guideline details, RAG-based article texts, and zeroor few-shot reporting examples (Figure 1A)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-9b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-9b__opus.jpg|image]] |
| S-43 | 10: Summarization | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Methods | Neon and Opus both rate this not-applicable. | none |
| S-44 | 11: Instruction tuning / alignment | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Methods; Methods, LLM and Prompt Method Design | "We evaluated two general-purpose (gpt-4o, gpt-4o-mini) 30 and two ... LLMs via the OpenAI API with default parameters." | none |
| S-45 | 12: Compute | Fully | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.51; Liquid d1.3-ultra 0.74; Baseten bison-1 0.69 | Abstract, Table 1, Table 2; PDF p. 2; Results, Table 1; PDF p. 5 | "Benchmarks of reasoning and general-purpose LLMs across eight prompt-engineered and retrieval augmented generation method combinations compared to human ratings in the SPIRIT-CONSORT-TM corpus demonstrate that the zero shot, no retrieval prompt coupled with the reasoning LLM offered the best balance of mean classification performance (CONSORT accuracy: 90.09%; SPIRIT accuracy: 92.07%), run-time (CONSORT run-time: 617.26 seconds; SPIRIT run-time: 544.51 seconds), and cost (CONSORT cost: 0.68 USD; SPIRIT cost: 0.65 USD)." / "The o3-mini LLM also performed comparably to the o1 LLM (90.09% vs. 91.65% accuracy) at substantially lower cost (US$0.68 vs. US$5.72)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-12__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-12__opus.jpg|image]] |
| S-46 | 13: Ethical approval | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 1.00; Liquid d1.3-ultra 0.99; Baseten bison-1 1.00 | Methods, Ethics; PDF p. 4 | "This study did not require institutional review board (IRB) approval as it exclusively utilized publicly available, de-identified datasets. No human subjects were directly involved." / "This study did not require institutional review board (IRB) approval as it exclusively utilized publicly available, de-identified datasets. No human subjects were directly involved." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-13__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-13__opus.jpg|image]] |
| S-47 | 14a: Funding | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.94; Liquid d1.3-ultra 0.88; Baseten bison-1 0.71 | Funding; PDF p. 7 | "Funding: None." / "Funding: None." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14a__opus.jpg|image]] |
| S-48 | 14b: Conflicts of interest | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.97; Baseten bison-1 0.99 | Disclosures; PDF p. 7 | "Disclosures: There are no conflicts of interest related to this work." / "There are no conflicts of interest related to this work." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14b__opus.jpg|image]] |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Back matter | Neon and Opus both rate this not-reported. | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Back matter | Neon and Opus both rate this not-reported. | none |
| S-51 | 14e: Data availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.98; Baseten bison-1 1.00 | Data Availability; PDF p. 7 | "Data generated and used in this study is available at https://github.com/davidchen0420/AutoReporter-Data/tree/main." / "Data generated and used in this study is available at https://github.com/davidchen0420/AutoReporter-Data/tree/main." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14e__opus.jpg|image]] |
| S-52 | 14f: Code availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.97; Liquid d1.3-ultra 0.99; Baseten bison-1 1.00 | Code Availability; PDF p. 7 | "Code generated and used in this study is available at https://github.com/patrickli53/autoreporter." / "Code generated and used in this study is available at https://github.com/patrickli53/autoreporter." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14f__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-14f__opus.jpg|image]] |
| S-53 | 15: Patient/public involvement | Not applicable | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.88; Baseten bison-1 0.84 | Methods; Methods, Ethics; PDF p. 4 | "This study did not require institutional review board (IRB) approval as it exclusively utilized publicly available, de-identified datasets. No human subjects were directly involved." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-15__neon.jpg|image]] |
| S-54 | 16a: Flow of data | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.70; Liquid d1.3-ultra 0.67; Baseten bison-1 0.62 | Figures, Figure 1A; PDF p. 11; Methods, Evaluation Procedure; PDF p. 3 | "The template prompt structure was empirically tested on the CONSORT Train split (n = 10). Eight prompt and RAG method combinations were validated on CONSORT Validate (n = 20) using the general-purpose gpt 4o mini and reasoning gpt o3 mini LLMs. The topperforming zero-shot, no RAG retrieval prompt was tested on CONSORT Test (n = 20) and SPIRIT Test (n = 20) with the general-purpose gpt-4o and gpt 4o mini as well as reasoning o1 and o3 mini LLMs." / "Diagram of study workflow for initial evaluation of prompt methods applied to LLMs using the CONSORT Train, Validation, and Test dataset splits." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-16a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-16a__opus.jpg|image]] |
| S-55 | 16b: Characteristics | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.61; Liquid d1.3-ultra 0.63; Baseten bison-1 0.39 | Methods, Datasets; PDF p. 3 | "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types (Supplementary Table 1, Supplementary Figure 1)." / "BenchReport is a novel benchmark dataset that aggregates 10,710 human ratings for 506 English articles included in 10 systematic reviews, spanning 10 reporting guidelines, 7 clinical domains, and 6 article types" | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-16b__opus.jpg|image]] |
| S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Results | Neon and Opus both rate this not-reported. | none |
| S-57 | 16d: N per analysis | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.97; Liquid d1.3-ultra 0.92; Baseten bison-1 0.94 | Results, Figure 3; PDF p. 4 | "Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs, confirming generalizability on hold-out data (Supplementary Figure 3)." / "Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs, confirming generalizability on hold-out data (Supplementary Figure 3)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-16d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/tripod-16d__opus.jpg|image]] |
| S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Methods | Neon and Opus both rate this not-reported. | none |
| S-59 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.61; Liquid d1.3-ultra 0.80; Baseten bison-1 0.99 | Results, Figure 1; PDF p. 4; Results; PDF p. 4 | "On the CONSORT Validate set (n=20), we evaluated eight combinations of prompt design (zero-shot, few-shot) and RAG retrieval methods (no retrieval, contextual retrieval, BM25S retrieval, hybrid retrieval) with generalist (gpt-4o-mini) and reasoning (gpt-o3-mini) LLMs (Supplementary Table 2)." / "On the CONSORT Validate set (n=20), we evaluated eight combinations of prompt design (zero-shot, few-shot) and RAG retrieval methods (no retrieval, contextual retrieval, BM25S retrieval, hybrid retrieval) with generalist (gpt-4o-mini) and reasoning (gpt-o3-mini) LLMs (Supplementary Table 2)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/ablation-experiments__opus.jpg|image]] |
| S-60 | Uncertainty Intervals | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.97; Baseten bison-1 0.98 | Results, Table 1, Table 2; PDF p. 5; Results, Table 1; PDF p. 12 | "CONSORT Accuracy 84.630 (81.392 - 87.868) 80.535 (77.678 - 83.392) 91.650 (88.369 - 94.931) 90.090 (87.204 - 92.976) N.R." / "To pilot this real-world use case, we sampled 10 systematic reviews with a mean PRISMA adherence of 73.10% (95% CI 62.72–83.47%) assessed by AutoReporter." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/confidence-intervals__opus.jpg|image]] |
| S-61 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.75; Perplexity Decider 1.3 0.68; Liquid d1.3-ultra 0.66; Baseten bison-1 0.46 | Results, BenchReport evaluation; PDF p. 5; Results, Table 2; PDF p. 5 | "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." / "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." / "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/chance-corrected-metrics__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/chance-corrected-metrics__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/chance-corrected-metrics__sol.jpg|image]] |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.27; Liquid d1.3-ultra 0.85; Baseten bison-1 0.41 | Methods; Results; PDF p. 4 | "Through iterative testing of prompt engineering and RAG methods on the CONSORT Train set (n=10), we developed a final template prompt specifying the LLM’s role, guideline details, RAG-based article texts, and zeroor few-shot reporting examples (Figure 1A)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/study-type__neon.jpg|image]] |
| S-63 | Effect size | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.60; Liquid d1.3-ultra 0.63; Baseten bison-1 0.35 | Results, Table 1; PDF p. 5; Results; PDF p. 5 | "The o3-mini LLM also performed comparably to the o1 LLM (90.09% vs. 91.65% accuracy) at substantially lower cost (US$0.68 vs. US$5.72)." / "The o3-mini LLM also performed comparably to the o1 LLM (90.09% vs. 91.65% accuracy) at substantially lower cost (US$0.68 vs. US$5.72)." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/effect-size__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/effect-size__opus.jpg|image]] |
| S-64 | Exact p-values | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Results, Figure 1; Results, Figure 1, Figure 2 | Neon and Opus both rate this not-addressed. | none |
| S-65 | Hype/spin | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.46; Liquid d1.3-ultra 0.57; Baseten bison-1 0.37 | Discussion, opening paragraph; PDF p. 5; Discussion; PDF p. 5 | "In this study aimed to design AutoReporter, an LLM-based tool for automated research reporting guideline assessment, we observed that 1) zero-shot with no RAG retrieval achieves superior performance compared to few-shot and RAG retrieval techniques, 2) the AutoReporter tool achieves non-inferior performance compared to the SOTA PubMedBERT method while foregoing the need for computational resources and annotated datasets for LLM fine-tuning, and 3) the AutoReporter tool generalizes well to assessing adherence across diverse sets of reporting guidelines, clinical domains, and article types." / "we observed that 1) zero-shot with no RAG retrieval achieves superior performance compared to few-shot and RAG retrieval techniques," / "In this study aimed to design AutoReporter, an LLM-based tool for automated research reporting guideline assessment, we observed that 1) zero-shot with no RAG retrieval achieves superior performance compared to few-shot and RAG retrieval techniques, 2) the AutoReporter tool achieves non-inferior performance compared to the SOTA PubMedBERT method while foregoing the need for computational resources and annotated datasets for LLM fine-tuning, and 3) the AutoReporter tool generalizes well to assessing adherence across diverse sets of reporting guidelines, clinical domains, and article types." | [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/spin__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/chenAutoReporterDevelopmentArtificial2025/spin__sol.jpg|image]] |

</details>


<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value | Source |
| --- | --- | --- |
| `dg_type` | Source | template |
| `status` | test, not validated | write_src.py |
| `cssclasses` | src-page |  |
| `displayTitle` | Chen et al. 2025 - AutoReporter |  |
| `keywords` | not available | not extracted by the pipeline yet |
| `rating` | not rated | set by JP after review |
| `tags` | dg/source; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial | quality-signals export (signal tag plus rating) |
| `doi` | 10.1101/2025.04.18.25326076 | extraction (picost) |
| `license` | http://creativecommons.org/licenses/by-nc-nd/4.0/ | link check in the provenance store |
| `license_source` | provenance link check | n/a |
| `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
| `citationCount` | 11 | OpenAlex, provenance store |
| `citationCountSource` | OpenAlex | n/a |
| `predatoryPublisherFlag` | not available | not checked |
| `critiqueStatus` | not available | not checked |
| `authors` | David Chen; Patrick Li; Ealia Khoshkish; Seungmin Lee; Tony Ning; Umair Tahir; Henry CY Wong; Michael SF Lee; Srinivas Raman | extraction (picost) |
| `authorTrackRecord` | OpenAlex lists no retracted research works for the 9 authors with an OpenAlex id. | OpenAlex, provenance store |
| `pubType` | journal-article | provenance store |
| `selfCitationRate` | 0.0 | provenance store |
| `selfCitationChecked` | 0 of 44 references had author metadata sharing an author | provenance store |
| `doajListed` | False | DOAJ, provenance store |
| `pubpeerCommentCount` | 0 | PubPeer, provenance store |
| `crossNodeChecked` | not available | needs the cross-node check |
| `crossNodeCorroborated` | not available | needs the cross-node check |
| `nameConsistency` | not available | not checked |
| `nameConsistencyNote` | not available | n/a |
| `apaTitle` | AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment | extraction (picost) |
| `apaContainer` | medRxiv | extraction (picost) |
| `apaYear` | 2025 | extraction (picost) |
| `apaVolume` | not available | needs the Crossref record |
| `apaArticleNumber` | not available | needs the Crossref record |
| `apaLandingUrl` | https://doi.org/10.1101/2025.04.18.25326076 | built from the DOI |
| `apaAuthors` | David Chen; Patrick Li; Ealia Khoshkish; Seungmin Lee; Tony Ning; Umair Tahir; Henry CY Wong; Michael SF Lee; Srinivas Raman | extraction (picost) |
| `peerReviewStatus` | peer-reviewed | provenance store |
| `peerReviewNote` | Published as journal-article in Journal of the American Medical Informatics Association (2025), a venue of type journal in OpenAlex. | provenance store |
| `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 | call log of the run |
| `curatedWithModelDate` | 2026-12-06 | call log of the run |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 | vault |
| `nodeTypeId` | node_WloBZlAOaEodMKQ82S_Dn | Discourse Graph node type of Source pages |
| `nodeInstanceId` | 01a24d1d-bc6a-7a56-af9f-ad5c312c6f42 | new time-ordered id (UUID 7) on first write, kept on every rewrite |
| `title` | AutoReporter: Development and validation of an LLM-based tool for automated research reporting guideline assessment |  |
| `venue` | medRxiv |  |
| `written_by` | GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch) |  |
| `prompt` | src-write-v3 |  |
| `judged_by` | Gemini 4 Neon (gemini-4-neon, medium effort, batch) |  |
| `run_id` | 2026-12-05_o3-e4b-h1a |  |
| `checked_by` | write_src.py checks only; no human has read this page |  |
| `queNodes` | Q-Q3: 01a224db-5f7c-7edb-81fc-2557ba81609b |  |
| `evdNodes` | E-F9: 01a24d49-1453-7ac2-b78d-be009b953a7b; E-F8: 01a24d49-1285-7f20-ac94-03be0b57ede5; E-F4: 01a24d49-0eef-7e88-b341-d89352eae56c; E-F6: 01a24d49-10c2-772f-b3c4-b9e48d45a8e0; E-F1: 01a24d49-1461-7391-939c-7e1c3001d835; E-F3: 01a24d49-162a-70eb-a595-e1e5dfb7a770 |  |
| `clmNodes` | C-C3: 01a24d49-1d70-7cc5-a3ad-efa5f77c9185; C-C4: 01a24d49-1f49-7380-a064-0fa03d732f22; C-C2: 01a24d49-1d5e-76db-9e35-67213705d91b; C-C1b: 01a24d49-1b94-7dd9-b96e-579f6abf139f; C-C1a: 01a24d49-19cb-7cc4-87ee-e4a49b8dcba1 |  |
| `cvtNodes` | V-V3: 01a24d49-2134-7fd6-adaf-9df5c46171ce; V-V1: 01a24d49-2119-7044-aabe-b1379dc66c7d; V-V2: 01a24d49-2126-71df-ac32-ad5e741323ba |  |

</details>


<details class="provenance-quiet">
<summary>AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 · 2026-12-06 · not yet human-checked</summary>

| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon | judged the Evidence bullets; rated the two tables | extracted findings from the PDF, checked node details, judged Evidence bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-12-06 | draft-nodes-v6<br>pirdot-v1<br>rate-signals-v3<br>src-judge-v1 | high, low, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-12-06 | draft-nodes-v6<br>quote-check-v1<br>recheck-v3<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets |
| Claude Sonnet 5.5 | made the nodes this page links to | settled crop disputes | `claude-sonnet-5-5`, 2026-12-06 | draft-nodes-v6<br>link-reasons-v1<br>link-stance-v2<br>que-tier-v2<br>src-pirdot-v1<br>src-sample-v1<br>src-tools-v1 | high, low, medium | not yet human-checked | person spot-checks |
| Claude Opus 5.5 | rated the two tables | rated quality signals and TRIPOD items | `claude-opus-5-5`, 2026-12-06 | link-check-new-v1<br>link-check-v1<br>rate-signals-v3 | high, medium | not yet human-checked | quote found in PDF by script; verifier models score it |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
