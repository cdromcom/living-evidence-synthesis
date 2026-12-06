---
dg_type: "Source"
status: "test, not validated"
cssclasses:
  - "src-page"
displayTitle: "Wadden et al. 2020 - Fact or Fiction"
keywords: "not available"
rating: "not rated"
tags:
  - "dg/source"
  - "appraisal/construct-validity/low-risk"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
doi: "Not reported"
license: "not available"
license_source: "not available"
oa_status: "not available"
citationCount: 1290
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "David Wadden"
  - "Shanchuan Lin"
  - "Kyle Lo"
  - "Lucy Lu Wang"
  - "Madeleine van Zuylen"
  - "Arman Cohan"
  - "Hannaneh Hajishirzi"
authorTrackRecord: "OpenAlex lists no retracted research works for the 7 authors with an OpenAlex id."
pubType: "conference-paper"
selfCitationRate: 0.206
selfCitationChecked: "7 of 34 references had author metadata sharing an author"
doajListed: true
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "Fact or Fiction: Verifying Scientific Claims"
apaContainer: "arXiv"
apaYear: 2020
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/Not reported"
apaAuthors:
  - given: "David"
    family: "Wadden"
  - given: "Shanchuan"
    family: "Lin"
  - given: "Kyle"
    family: "Lo"
  - given: "Lucy Lu"
    family: "Wang"
  - given: "Madeleine van"
    family: "Zuylen"
  - given: "Arman"
    family: "Cohan"
  - given: "Hannaneh"
    family: "Hajishirzi"
peerReviewStatus: "not available"
peerReviewNote: "Published as conference-paper in Conference on Empirical Methods in Natural Language Processing (EMNLP) (2020), a venue of type conference in OpenAlex."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5"
curatedWithModelDate: "2026-12-06"
citekey: "waddenFactFictionVerifying2020"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a24d1d-b440-7722-8eb3-64cbcff187c1"
title: "Fact or Fiction: Verifying Scientific Claims"
venue: "arXiv"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-12-05_o3-e4b-h1a"
checked_by: "write_src.py checks only; no human has read this page"
queNodes:
  - "Q-Q5: 01a24d46-543a-76c2-b681-30d7bc0fd430"
  - "Q-Q3: 01a24d46-50ac-7c71-b0b0-b5be34127aa7"
evdNodes:
  - "E-F11: 01a24d46-4d29-7cde-a134-16dba46911b4"
  - "E-F6: 01a24d46-42af-7b96-9137-0b6848dfbb44"
  - "E-F9: 01a24d46-49ad-7a3a-bf7c-bbb3950f0443"
  - "E-F8: 01a24d46-4636-7111-889a-4ae43350c2b6"
clmNodes:
  - "C-C4: 01a24d46-5eeb-7b27-9bc5-46d0e9068f79"
  - "C-C3: 01a24d46-5b68-774f-8a9d-bddb48e18d87"
  - "C-C1: 01a24d46-57ec-7fda-86d9-fb658719d211"
cvtNodes:
  - "V-V5: 01a24d46-69b8-7004-9afc-f9823ac7cd5a"
  - "V-V7: 01a24d46-6d58-7dc8-ad58-4ebc320661ee"
  - "V-V1: 01a24d46-6272-7afb-8091-e3ecd8850e32"
  - "V-V6: 01a24d46-6d41-7212-bd06-c4867f14b735"
  - "V-V2: 01a24d46-6281-768c-bbc7-17104a093209"
  - "V-V4: 01a24d46-6623-703b-9d5c-88022203f5d5"
  - "V-V3: 01a24d46-6610-79fd-b7b1-d4cac364872f"
---

> [!success] **Summary**
> **Question:** Can a model find abstracts that support or refute a scientific claim and justify its judgment, including for COVID-19 claims?
>
> **Method:** The authors built SciFact from biomedical citation sentences rewritten as claims and tested the VeriSci pipeline against human-labeled abstracts and rationales, with and without evidence abstracts supplied.
>
> **Results:** Training on SciFact improved results, and FEVER pretraining helped label prediction. Retrieving abstracts lowered scores. A medical student judged most COVID-19 responses plausible.
>
> **Claims:** Models can be trained for scientific claim verification and work reasonably on real-world COVID-19 claims.
>
> **Caveats:** The model labels single abstracts, not overall truth. The COVID-19 test was exploratory with one annotator, and the prototype is not for medical decisions.

### ❓ Questions

- [[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports|QUE Q-Q3 - How accurately can models verify scientific claims against research reports]]

- [[sysrev/dgraph/questions/QUE - How accurately can models verify COVID-19 scientific claims against research reports|QUE Q-Q5 - How accurately can models verify COVID-19 scientific claims against research reports]]

### 🔬 Methods

- **Design:** A benchmark against human-labeled abstracts, plus a separate exploratory evaluation on COVID-19 claims.
  - Annotators rewrote citation sentences into atomic claims, and separate annotators labeled each claim and cited abstract pair<span class="cite" data-cite="Sections 3.2 and 3.3, p. 4">1</span>.
  - The system was tested in an Oracle abstract setting with gold abstracts supplied and an Open setting where it retrieves abstracts<span class="cite" data-cite="Section 4, p. 5">2</span>.
  - Training data, encoders and model inputs were compared on the SciFact dev set<span class="cite" data-cite="Section 6.1, p. 6">3</span>.
  - A medical student wrote COVID-19 claims and judged the system responses<span class="cite" data-cite="Section 6.3, p. 8">4</span>.

- **Population (P):** Biomedical claims written from citation sentences in research articles, plus COVID-19 claims; see the Sample table.
  - Seed articles were randomly sampled from curated journals spanning basic science to clinical medicine, and only articles with at least 10 citations were kept<span class="cite" data-cite="Section 3.1, p. 3">5</span>.
  - Claims were verified against a corpus that also holds co-cited articles and five distractor abstracts per source citance<span class="cite" data-cite="Section 3.1, p. 3">6</span>.
  - For the case study, a medical student wrote the COVID-19 claims<span class="cite" data-cite="Section 6.3, p. 8">7</span>.

**Sample**

**Main dataset**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | Not reported | Seed articles were randomly sampled from curated journals; the paper gives no count before screening<span class="cite" data-cite="Section 3.1, p. 3">8</span>. |
| Screened out | Not reported | The paper gives two screening rules but no counts removed<span class="cite" data-cite="Sections 3.1 and 3.2, pp. 3-4">9</span>. |
| Screened out, seed articles with fewer than 10 citations | Not reported | The paper kept only articles with at least 10 citations<span class="cite" data-cite="Section 3.1, p. 3">10</span>. |
| Screened out, citances without a specific finding | Not reported | Annotators skipped citances that make no statement about specific scientific findings<span class="cite" data-cite="Section 3.2, p. 4">11</span>. |
| Final sample | 1,409 claims | Claims verified against a corpus of 5,183 abstracts<span class="cite" data-cite="Section 3, p. 3">12</span>. |
| Final sample, training set | 809 claims |<span class="cite" data-cite="Table 2a, p. 5">13</span>. |
| Final sample, development set | 300 claims |<span class="cite" data-cite="Table 2a, p. 5">14</span>. |
| Final sample, test set | 300 claims |<span class="cite" data-cite="Table 2a, p. 5">15</span>. |

**COVID-19 case study**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 36 claims | COVID-related claims written by a medical student<span class="cite" data-cite="Section 6.3, p. 8">16</span>. |
| Screened out | Not reported | The paper reports no exclusions<span class="cite" data-cite="Section 6.3, p. 8">17</span>. |
| Final sample | 36 claims | All claims were checked with the system and judged by the annotator<span class="cite" data-cite="Section 6.3, p. 8">18</span>. |
| Final sample, judged plausible | 23 claims | System response judged plausible by the annotator<span class="cite" data-cite="Section 6.3, p. 8">19</span>. |

- **Index test (I):** VeriSci, a pipeline that retrieves abstracts, selects rationale sentences and predicts labels; see the Tools table.
  - Abstract retrieval takes the top 3 abstracts by TF-IDF similarity to the claim<span class="cite" data-cite="Section 6.2, p. 7">20</span>.
  - Rationale selection is trained on SciFact and label prediction on FEVER then SciFact, both with RoBERTa-large<span class="cite" data-cite="Section 6.2, p. 7">21</span>.
  - SciBERT, BioMedRoBERTa and RoBERTa-base were compared as encoders<span class="cite" data-cite="Section 6.1, p. 6">22</span>.
  - A Longformer label predictor reading whole abstracts was not competitive with the pipeline<span class="cite" data-cite="Section 5, p. 6">23</span>.

**Tools**

| Type | Tool |
| --- | --- |
| PLMs | **Tools. RoBERTa-large:** The text encoder used in both learned stages of the final pipeline. |
|  | **Tools. RoBERTa-base:** A smaller comparison encoder. |
|  | **Tools. SciBERT:** A text encoder pretrained on scientific writing. |
|  | **Tools. BioMedRoBERTa:** A text encoder adapted to biomedical writing. |
|  | **Tools. Longformer:** A comparison encoder that reads the entire abstract before predicting a label. |
| Datasets | **Tools. SciFact:** The benchmark of biomedical claims, abstracts, and human-marked evidence sentences. |
|  | **Tools. FEVER:** A Wikipedia claim-verification dataset used for training comparisons and pretraining. |
|  | **Tools. UKP Snopes:** A political fact-checking dataset used for training comparisons. |
|  | **Tools. S2ORC:** The Semantic Scholar Open Research Corpus, which supplied papers and citation links. |
|  | **Tools. CORD-19:** The COVID-19 Open Research Dataset, which supplied abstracts for the separate case study. |
| Scripts & Packages | **Tools. VeriSci:** A pipeline that retrieves abstracts, selects evidence sentences, and labels the relation between the claim and each abstract. |
|  | **Tools. TF-IDF:** A text similarity method that gives rarer terms more weight when ranking abstracts. |
|  | **Tools. Huggingface Transformers:** The software package used to implement the models. |

- **Reference test (R):** Human annotator labels and rationales, and a medical student's plausibility judgments for COVID-19 claims.
  - Annotators labeled each claim and cited abstract pair as SUPPORTS, REFUTES or NOINFO, and marked rationale sentences<span class="cite" data-cite="Section 3.3, p. 4">24</span>.
  - An NLP expert wrote negations of existing claims to create refuting examples<span class="cite" data-cite="Section 3.2, p. 4">25</span>.
  - Independent re-annotation of 232 pairs gave a label kappa of 0.75 and a rationale kappa of 0.71<span class="cite" data-cite="Section 3.3, p. 4">26</span>.
  - A COVID-19 response was plausible if evidence was returned and at least half of the evidence abstracts had reasonable rationales and labels<span class="cite" data-cite="Section 6.3, p. 8">27</span>.

- **Diagnosis of interest (D):** Whether an abstract supports or refutes a claim, and which sentences justify that decision.
  - The system labels each claim and abstract pair as SUPPORTS, REFUTES or NOINFO, not the overall truth of the claim<span class="cite" data-cite="Section 2, p. 3">28</span>.
  - A rationale is a minimal set of sentences that a domain expert could judge as implying the claim<span class="cite" data-cite="Section 2, p. 3">29</span>.

- **Outcome (O):** Label and rationale accuracy at abstract and sentence level, plus COVID-19 plausibility.
  - Abstract-level Label-Only and Label+Rationale scores are micro-F1 of precision and recall over correctly labeled or rationalized evidence abstracts<span class="cite" data-cite="Section 4, p. 5">30</span>.
  - Sentence-level Selection-Only and Selection+Label scores are micro-F1 over correctly selected or labeled rationale sentences<span class="cite" data-cite="Section 4, p. 5">31</span>.
  - Component tests report rationale selection precision, recall and F1, and three-way label accuracy, on the dev set<span class="cite" data-cite="Table 3, p. 6">32</span>.
  - Standard deviations come from 10,000 bootstrap-resampled test sets<span class="cite" data-cite="Section 6.2, p. 8">33</span>.
  - For COVID-19 claims, the annotator judged 23 of 36 responses plausible<span class="cite" data-cite="Section 6.3, p. 8">34</span>.

- **Timeframe (T):** Not reported

- **Procedure**
  1. Sample research reports and identify sentences in other reports that cite them.
  2. Ask annotators to turn citation sentences into claims about a single finding without seeing the cited abstracts.
  3. Write negated versions of existing claims to create examples that cited abstracts can refute.
  4. Ask separate annotators to label each claim and cited abstract pair as supports, refutes, or no information.
  5. Have annotators mark the smallest sets of sentences that justify each support or refutation label.
  6. Train the sentence selector on SciFact and the label predictor on FEVER followed by SciFact.
  7. Test the pipeline with gold evidence abstracts supplied and with the model retrieving abstracts itself.
  8. Have the medical student who wrote the COVID-19 claims judge the plausibility of the returned evidence and labels.

**Table 2, p. 5:** Claim counts by split and reference label, panel (a).

| Fold | SUPPORTS | NOINFO | REFUTES | All |
| --- | --- | --- | --- | --- |
| Train | 332 | 304 | 173 | 809 |
| Dev | 124 | 112 | 64 | 300 |
| Test | 100 | 100 | 100 | 300 |
| All | 556 | 516 | 337 | 1409 |

### 📊 Evidence

- **In-domain training improved evidence sentence selection.** *Primary.* F1 balances precision, the share of predictions that are correct, and recall, the share of reference items found. With gold abstracts on the development set, RoBERTa-large scored 72.1 F1 on SciFact alone versus 69.7 after FEVER pretraining<span class="cite" data-cite="Table 3, p. 6">35</span>. Training on UKP Snopes alone scored 50.5, and FEVER alone scored 48.4 on the same task<span class="cite" data-cite="Table 3, p. 6">36</span>.

- **FEVER pretraining improved labels given evidence.** *Primary.* With gold evidence sentences where available, RoBERTa-large reached 81.9% accuracy at matching the reference label after FEVER pretraining, versus 75.7% with SciFact alone<span class="cite" data-cite="Table 3, p. 6">37</span>. UKP Snopes alone reached 71.3%, and FEVER alone reached 67.6% on the same label task<span class="cite" data-cite="Table 3, p. 6">38</span>.

- **SciBERT led the standalone evidence selection comparison.** *Primary.* On the development set, SciBERT reached 74.4 F1 for sentence selection, ahead of BioMedRoBERTa at 72.5, RoBERTa-large at 72.1, and RoBERTa-base at 70.8<span class="cite" data-cite="Table 3, p. 6">39</span>. This comparison is not yet confirmed by a human. The authors report that RoBERTa-large worked best in the full pipeline on the development set<span class="cite" data-cite="Section 6.2, p. 7">40</span>.

- **RoBERTa-large led the standalone label prediction comparison.** *Primary.* Trained only on SciFact and given gold rationales where available, RoBERTa-large reached 75.7% accuracy on the development-set label task<span class="cite" data-cite="Table 3, p. 6">41</span>. BioMedRoBERTa reached 71.7%, SciBERT reached 69.2%, and RoBERTa-base reached 62.9% on that task<span class="cite" data-cite="Table 3, p. 6">42</span>.

- **Given gold abstracts, VeriSci labeled evidence better.** *Primary.* For abstract labeling alone, VeriSci reached 74.7 F1, versus 66.3 for FEVER without SciFact training and 83.3 with gold evidence sentences supplied<span class="cite" data-cite="Table 4, p. 7">43</span>. Requiring a correct label and a complete gold rationale yielded 72.7, 51.8, and 83.3 F1, respectively<span class="cite" data-cite="Table 4, p. 7">44</span>.

- [[sysrev/dgraph/evidence/EVD - Given gold abstracts, VeriSci selected evidence better|EVD E-F6 · Given gold abstracts, VeriSci selected evidence better]]

- **With open search, gains depended on justification.** *Primary.* For abstract labels with a complete rationale, VeriSci reached 46.5 F1, versus 36.4 for FEVER without SciFact training and 67.2 with gold rationales<span class="cite" data-cite="Table 4, p. 7">45</span>. Without the rationale requirement, VeriSci scored 47.4, slightly below FEVER’s 48.2; the gold-rationale comparison scored 67.2<span class="cite" data-cite="Table 4, p. 7">46</span>.

- [[sysrev/dgraph/evidence/EVD - With open search, sentence scores remained low|EVD E-F8 · With open search, sentence scores remained low]]

- [[sysrev/dgraph/evidence/EVD - Most COVID-19 responses met the plausibility rule|EVD E-F9 · Most COVID-19 responses met the plausibility rule]]

- **Annotators agreed more on labels than sentences.** *Secondary.* Cohen’s kappa measures agreement beyond chance. On 232 independently re-annotated claim and abstract pairs, kappa was 0.75 for support, refutation, or no-information labels and 0.71 for sentence-level rationale membership<span class="cite" data-cite="Section 3.3, p. 4">47</span>.

- [[sysrev/dgraph/evidence/EVD - Both inputs helped the model match labels|EVD E-F11 · Both inputs helped the model match labels]]

- **Pretraining helped recover evidence missed by classification.** *Secondary.* The SciFact-only model predicted no information in 36 of 44 cases where the FEVER-pretrained model got the label right and the SciFact-only model did not<span class="cite" data-cite="Section 6.1, p. 7">48</span>. The authors suggest pretraining helped the model recognize wording that signals support or refutation.

- **FEVER sentence selection matched a published benchmark.** *Secondary.* On the FEVER test set, the FEVER-trained selector reached 79.9 F1 for evidence sentences, compared with 79.6 from DeYoung and colleagues<span class="cite" data-cite="Section 6.1, footnote 6, p. 6">49</span>. This comparison used Wikipedia evidence, not research abstracts.

- **Whole-abstract labeling trailed the evidence-first pipeline.** *Secondary.* The authors report that Longformer was not competitive with VeriSci for label prediction when it classified from the whole abstract rather than selected sentences. They give no scores for this comparison.

- **Resampling preserved the gap under open search.** *Secondary.* On resampled test claims, VeriSci’s mean F1 went from 60.6 to 39.5 for sentence selection with labeling, comparing gold abstracts with open search<span class="cite" data-cite="Table 6, p. 13">50</span>. Under the same comparison, mean F1 for abstract labels with rationales went from 72.6 to 46.4<span class="cite" data-cite="Table 6, p. 13">51</span>.

- **Correct retrieval did not ensure correct interpretation.** *Secondary.* The authors compared predictions with reference answers when VeriSci retrieved the right abstract but selected no relevant rationale or gave the wrong label. They identified errors involving scientific background, direction of effects, numerical reasoning, cause and effect, and identifying what a phrase refers to.

- **Evidence selection thresholds varied by training dataset.** *Secondary.* A cutoff of 0.5 worked well for SciFact-trained sentence selection; tuned cutoffs were 0.025 for FEVER and 0.75 for UKP Snopes<span class="cite" data-cite="Section A.1, p. 12">52</span>. The authors chose the out-of-domain cutoffs on the SciFact development set.

- **Training on FEVER took the most time.** *Secondary.* On one Nvidia P100, sentence selection took about 700 minutes on FEVER, 150 on SciFact, and 120 on UKP Snopes<span class="cite" data-cite="Section A.4, p. 12">53</span>. Label prediction took about 640, 130, and 160 minutes, respectively, under the same hardware setup<span class="cite" data-cite="Section A.4, p. 12">54</span>.

- **Support was the most common benchmark label.** *Tertiary.* SciFact had 556 support claims, compared with 516 no-information claims and 337 refutation claims<span class="cite" data-cite="Table 2, p. 5">55</span>. Annotators found evidence in 63% of cited abstracts, and 28 rationales used sentences that were not next to each other<span class="cite" data-cite="Section 3.3, p. 4">56</span>. This dataset summary is not yet confirmed by a human.

### 💡 Claims

- [[sysrev/dgraph/claims/CLM - Scientific fact-checking models can verify real-world COVID-19 claims with some success|CLM C-C1 - Scientific fact-checking models can verify real-world COVID-19 claims with some success.]]

- [[sysrev/dgraph/claims/CLM - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors|CLM C-C3 - Retrieving abstracts, selecting evidence, and predicting verdicts contribute similarly to verification errors.]]

- [[sysrev/dgraph/claims/CLM - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts|CLM C-C4 - Poor verification from claims alone suggests that writing negated claims creates no obvious shortcuts.]]

### 🛑 Caveats

- [[sysrev/dgraph/caveats/CVT - Not for medical decisions|CVT V-V1 - VeriSci is a research prototype and should not be used to make medical decisions.]]

- [[sysrev/dgraph/caveats/CVT - Support from an abstract is not overall truth|CVT V-V2 - The benchmark checks whether individual abstracts support claims, not whether the claims hold across the research literature.]]

- [[sysrev/dgraph/caveats/CVT - The benchmark uses written negations|CVT V-V3 - SciFact uses expert-written negations to create refuted claims instead of drawing them from naturally occurring refutations.]]

- [[sysrev/dgraph/caveats/CVT - The benchmark lacks conflicting evidence|CVT V-V4 - SciFact contains no claims that one abstract supports and another refutes.]]

- [[sysrev/dgraph/caveats/CVT - Abstracts can omit useful evidence|CVT V-V5 - SciFact checks claims against abstracts, which can omit evidence available in full research reports.]]

- [[sysrev/dgraph/caveats/CVT - Open search used a restricted corpus|CVT V-V6 - SciFact tests open retrieval on a sampled set of abstracts rather than the full S2ORC research corpus.]]

- [[sysrev/dgraph/caveats/CVT - Finding evidence is not the same as interpreting it|CVT V-V7 - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence.]]

---

## Quality signals

> [!info] One row per signal. A row copied from the Quality appraisal or TRIPOD-LLM table shows that row's value unchanged and its S-key; rows no table covers were rated by two models with a third deciding differences; link, FAIR and statistics rows come from scripts.
> Prompt Engineering is Level 1 (none) when TRIPOD items 9a and 6c are both not reported, Level 3 (extensive) when both are fully reported, Level 2 (some) otherwise.

| Group | Signal | Value | Where the answer comes from | Evidence |
| --- | --- | --- | --- | --- |
| Validity | **Construct Validity** | 🟢 Low risk | Quality appraisal table | Same value as the Quality appraisal row [S-01] |
| Validity | **Internal Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-02] |
| Validity | **External Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-03] |
| Validity | **Statistical Conclusion Validity** | 🟡 Some concerns | Quality appraisal table | Same value as the Quality appraisal row [S-04] |
| Validity | **Reproducibility** | 🟢 Low risk | Quality appraisal table | Same value as the Quality appraisal row [S-05] |
| Rigor | **Baseline Adequacy** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-07] |
| Rigor | **Human-Baseline Comparability** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🔴 Not addressed | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🟢 Justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟢 Addressed | two raters | Addressed. *"Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set. The claim-only model cannot ..."* `p. 6` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟢 Addressed | two raters | Addressed. *"We evaluate the statistical robustness of our results by generating 10,000 bootstrap-resampled versions of the test set (Dror et al., 2018) and computing the standard deviation of all ..."* `p. 8` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🟡 Partial | two raters | Partial. *"The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 Cohen’s κ reported in Hanselowski et al. (2019). To measure rationale ..."* `p. 4` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"In our experiments, we (1) analyze the performance of each individual component of VERISCI, (2) evaluate full task performance in both the “Oracle abstract” and “Open” settings, (3) present ..."* `p. 6` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Not applicable [S-41]; 6c: Fully reported [S-30] |
| Transparency | **Effect size** | 🟢 Addressed | two raters | Addressed. *"leads to relative improvements of 47% on open SentenceSelection+Label, and 28% on open AbstractLabel+Rationale over FEVER alone (Row 6 vs. Row 5)."* `p. 8` [S-63] |
| Transparency | **Exact p-values** | 🔴 Not addressed | two raters | Not addressed. Neon and Opus both rate this not-addressed. [S-64] |
| Integrity | **Hype/spin** | 🟡 Partial | two raters | Partial. *"Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims related to COVID-19."* `p. 9` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ✅ Fully reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ❌ Not reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | ➖ Not run | script (Pangram) | The AI-writing check could not run. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟡 No answer | script: link opened now | https://github.com/allenai/scifact no answer (HTTP None) (checked 2026-12-06) |
| Openness | **Dataset link live** | 🟡 No answer | script: link opened now | https://github.com/allenai/scifact no answer (HTTP None) [code host, data mentioned nearby, not a dataset repository] (checked 2026-12-06) |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-12-06). |
| Openness | **Code Quality** | 3 of 6 (repository indicators) | script (howfairis) | https://github.com/allenai/scifact meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier, readme_instructions ... |
| Openness | **Data Quality** | 2 of 5 (repository data check) | script (repository data check) | https://github.com/allenai/scifact scores 2 of 5 on the repository data check: (1) open-format data files: yes (1 data files, 1 open format); (2) data description: yes; (3) licence: none recognised; (4) release or tag: no; (5) archived with a DOI: no; (6) 1 data files, 2,804 bytes in total. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 43 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 5 low, 3 medium, 3 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 76% (high) | script (counted from the TRIPOD-LLM table) | 23 fully, 6 partial, 5 not reported, 6 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟢 | Low risk. *"While SCIFACT claims are indeed verifiable assertions about scientific findings, accurately assigning a global truth label to a scientific claim (given a fixed scientific corpus) requires a ..."* `p. 3` [S-01] |
| **Internal validity**: could the comparison be biased? | 🟡 | Some concerns. *"To obtain examples where an abstract REFUTES a claim, an NLP expert wrote negations of existing claims, taking precautions not to bias the negations by using obvious keywords like “not” ..."* `p. 4` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"To ensure that documents in our dataset are of high quality, we randomly sample articles from a manually curated collection of wellregarded journals spanning domains from basic science ..."* `p. 3` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🟡 | Some concerns. *"We evaluate the statistical robustness of our results by generating 10,000 bootstrap-resampled versions of the test set (Dror et al., 2018) and computing the standard deviation of all ..."* `p. 8` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟢 | Low risk. *"Data and code for this new task are publicly available at https:// github.com/allenai/scifact. A leaderboard and COVID-19 fact-checking demo are available at https://scifact.apps ..."* `p. 1` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟢 | Addressed. *"We examine the effects of different training datasets, sentence encoders, and model inputs on the performance of the RATIONALESELECTION and LABELPREDICTION modules."* `p. 6` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🟢 | Addressed. *"Fold SUPPORTS NOINFO REFUTES All Train 332 304 173 809 Dev 124 112 64 300 Test 100 100 100 300 All 556 516 337 1409"* `p. 5` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🔴 | Not addressed. Neon and Opus both rate this not-addressed. [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🔴 | Not addressed. *"The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018),"* `p. 4` [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🟢 | Justified. *"SCIFACT is comparable in size to recent scientific datasets ... SciERC (Luan et al., 2018) has 500 annotated abstracts)."* [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🟢 | Addressed. *"We evaluate the statistical robustness of our results by generating 10,000 bootstrap-resampled versions of the test set (Dror et al., 2018) and computing the standard deviation of all ..."* `p. 8` [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🟡 | Partial. *"The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 Cohen’s κ reported in Hanselowski et al. (2019). To measure rationale ..."* `p. 4` [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟡 | Partial. *"Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims related to COVID-19."* `p. 9` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟢 | Examined 43 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟢 | Addressed. *"Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set. The claim-only model cannot ..."* `p. 6` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/allenai/scifact meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier, readme_instructions ... [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. [S-18] |

</details>


## TRIPOD-LLM reporting

<details class="table-hidden">
<summary>Show the TRIPOD-LLM table</summary>

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| No. | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ⚠️ | Partly reported. *"Fact or Fiction: Verifying Scientific Claims"* `p. 1` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"Due to rapid growth in the scientific literature, it is difficult for researchers – and the general public even more so – to stay up to date on the latest findings. This challenge is ..."* `p. 1` [S-20] |
| **3b** | Background: target population | ✅ | Fully reported. *"As a result, there is a need for automated tools to assist researchers and the public in evaluating the veracity of scientific claims."* `p. 1` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"In summary, our contributions include: (1) We introduce and formalize the scientific claim verification task. (2) We develop a novel annotation protocol to generate and verify 1.4K ..."* `p. 2` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"To construct SCIFACT, we use S2ORC (Lo et al., 2020), a publicly-available corpus of millions of scientific articles."* `p. 3` [S-23] |
| **5b** | Data points + distribution | ✅ | Fully reported. *"Table 2: Statistics on claim labels, and the number of evidence abstracts and rationales per claim."* `p. 5` [S-24] |
| **5c** | Date range of data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-25] |
| **5d** | Pre-processing / quality checks | ✅ | Fully reported. *"As a final check, all submitted claims were proofread (and edited if necessary) by an undergraduate whose claims were deemed especially high-quality by the expert annotators."* `p. 15` [S-26] |
| **5e** | Missing / imbalanced data | ⚠️ | Partly reported. *"These abstracts have no gold rationale sentences; as in §5, we provide the k most similar sentences from the abstract as input (more details in Appendix A)."* `p. 6` [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"We fine-tune SCIBERT (Beltagy et al., 2019), BioMedRoBERTa (Gururangan et al., 2020), RoBERTa-base, and RoBERTa-large."* `p. 6` [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"For models trained on SCIFACT, we use an initial learning rate of 1e-5 on the transformer base and 1e-3 on the linear layer. For FEVER + SCI- FACT, the learning rate is set to 1e-5 for the ..."* `p. 12` [S-29] |
| **6c** | Inference settings / prompting | ✅ | Fully reported. *"For the ABSTRACTRETRIEVAL module, VERISCI retrieves the top k = 3 documents ranked by TF- IDF similarity using unigram + bigram features. These parameters are tuned on the SCIFACT ..."* `p. 12` [S-30] |
| **6d** | Output | ✅ | Fully reported. *"For prediction, we use the predicted rationale sentences S(c, a) as input and predict ˆy(c, a) = argmax ̃y(c, a). NOINFO is predicted for abstracts with no rationale sentences."* `p. 6` [S-31] |
| **6e** | Classification thresholds | ✅ | Fully reported. *"When making predictions using the RATIO- NALESELECTION module described in §5, we find that the usual decision rule of predicting ˆzi = 1 when ̃zi ≥0.5 works well for models trained on ..."* `p. 12` [S-32] |
| **7a** | Quality metrics | ✅ | Fully reported. *"Overall performance is measured by the micro-F1 of the precision and recall over the correctly-labeled and correctly-rationalized evidence abstracts. We refer to these evaluations as ..."* `p. 5` [S-33] |
| **7b** | Relevance to downstream use | ⚠️ | Partly reported. *"For abstract-level evaluation, we assess the model’s ability to identify the abstracts that support or refute the claim. For sentence-level evaluation, we evaluate the model’s performance ..."* `p. 5` [S-34] |
| **7c** | Outcome definition | ✅ | Fully reported. *"A rationale is a minimal collection of sentences which, taken together as premises in the context of the abstract, can reasonably be judged by a domain expert as implying the claim."* `p. 3` [S-35] |
| **7d** | Subjective interpretation | ⚠️ | Partly reported. *"For 23 / 36 claims, the response of VERISCI was deemed plausible by our annotator, demonstrating that VERISCI is able to successfully retrieve and classify evidence in many cases."* `p. 8` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"We report performance of three model variants. For the “Oracle rationale” setting, the RATIONALESELECTION module is replaced by an oracle which outputs gold rationales for correctly ..."* `p. 7` [S-37] |
| **8a** | Annotation guidelines | ✅ | Fully reported. *"We show a screenshot of the claim writing interface in Figure 6, and the claim verification interface in Figure 7. The complete annotation guide for claim verification is available at the ..."* `p. 15` [S-38] |
| **8b** | Annotators + IAA | ✅ | Fully reported. *"We assign 232 claim-abstract pairs for independent re-annotation. The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 ..."* `p. 4` [S-39] |
| **8c** | Annotator background | ✅ | Fully reported. *"The verifiers included three NLP experts, five life science undergraduates, and five graduate students studying life sciences."* `p. 4` [S-40] |
| **9a** | Prompt design | ➖ | Not applicable. *"Following the “BERT-to-BERT” model presented in DeYoung et al. (2020a); Soleimani et al. (2019), VERISCI is a pipeline of three components:"* `p. 5` [S-41] |
| **9b** | Prompt-development data | ➖ | Not applicable. *"Following the “BERT-to-BERT” model presented in DeYoung et al. (2020a); Soleimani et al. (2019), VERISCI is a pipeline of three components:"* `p. 5` [S-42] |
| **10** | Summarization | ➖ | Not applicable. *"As illustrated in Figure 1, scientific claim verification is the task of identifying evidence from the research literature that SUPPORTS or REFUTES a given scientific claim."* `p. 2` [S-43] |
| **11** | Instruction tuning / alignment | ➖ | Not applicable. *"We fine-tune SCIBERT (Beltagy et al., 2019), BioMedRoBERTa (Gururangan et al., 2020), RoBERTa-base, and RoBERTa-large. SCIFACT is used as training data."* `p. 6` [S-44] |
| **12** | Compute | ✅ | Fully reported. *"All models are trained using a single Nvidia P100 GPU on Google Colabortoary Pro platform.For the RATIONALESELECTION module, it takes about 150 minutes to train on SCIFACT for 20 epochs ..."* `p. 12` [S-45] |
| **13** | Ethical approval | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-46] |
| **14a** | Funding | ✅ | Fully reported. *"This research was supported by the ONR MURI N00014-18-1-2670, ONR N00014-18-1-2826, DARPA N66001-19-2-4031, NSF (IIS 1616112), Allen Distinguished Investigator Award, and the Sloan ..."* `p. 9` [S-47] |
| **14b** | Conflicts of interest | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-50] |
| **14e** | Data availability | ✅ | Fully reported. *"Data and code for this new task are publicly available at https:// github.com/allenai/scifact."* `p. 1` [S-51] |
| **14f** | Code availability | ✅ | Fully reported. *"Data and code for this new task are publicly available at https:// github.com/allenai/scifact."* `p. 1` [S-52] |
| **15** | Patient/public involvement | ➖ | Not applicable. Neon and Opus both rate this not-applicable. [S-53] |
| **16a** | Flow of data | ⚠️ | Partly reported. *"The SCIFACT dataset consists of 1,409 scientific claimsverified against a corpus of 5,183 abstracts."* `p. 3` [S-54] |
| **16b** | Characteristics | ✅ | Fully reported. *"Figure 3: Most frequently occurring Medical Subject Headings (MeSH) terms (y-axis) among cited abstracts. MeSH is a controlled vocabulary used for indexing articles in PubMed. Topics range ..."* `p. 4` [S-55] |
| **16c** | Distribution comparison | ✅ | Fully reported. *"Table 2: Statistics on claim labels, and the number of evidence abstracts and rationales per claim."* `p. 5` [S-56] |
| **16d** | N per analysis | ✅ | Fully reported. *"Given our test set with ntest = 300 claims, we generate nboot = 10, 000 bootstrap-resampled test sets by resampling (uniformly, with replacement) ntest claims from the test set."* `p. 12` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ➖ | Not applicable. *"All models are implemented using the Huggingface Transformers package (Wolf et al., 2019)."* `p. 12` [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Low risk | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.37; Liquid d1.3-ultra 0.68; Baseten bison-1 0.48 | 3.2 Claim writing, Claim negation; PDF p. 4; Section 2, Background and task definition; PDF p. 3; §2, Supporting and refuting evidence; PDF p. 3 | "While SCIFACT claims are indeed verifiable assertions about scientific findings, accurately assigning a global truth label to a scientific claim (given a fixed scientific corpus) requires a systematic review by a team of experts. In this work we focus on the simpler task of assigning SUPPORTS or REFUTES relations to individual claim-abstract pairs." / "In §6.1, we demonstrate that a “claim-only” verification model performs poorly, suggesting that the negation process did not introduce severe artifacts." / "In this work we focus on the simpler task of assigning SUPPORTS or REFUTES relations to individual claim-abstract pairs." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/construct-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/construct-validity__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/construct-validity__sol.jpg|image]] |
| S-02 | Internal Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.25; Liquid d1.3-ultra 0.31; Baseten bison-1 0.32 | 6.1 Pipeline components, Table 3; PDF p. 6; Section 3.2, Claim negation; PDF p. 4 | "To obtain examples where an abstract REFUTES a claim, an NLP expert wrote negations of existing claims, taking precautions not to bias the negations by using obvious keywords like “not” (Schuster et al., 2019; Gururangan et al., 2018). In §6.1, we demonstrate that a “claim-only” verification model performs poorly, suggesting that the negation process did not introduce severe artifacts." / "Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/internal-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/internal-validity__opus.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.35; Liquid d1.3-ultra 0.68; Baseten bison-1 0.47 | 6.3 Verifying claims about COVID-19; PDF p. 8; Section 3.1, Data source and corpus construction; PDF p. 3 | "To ensure that documents in our dataset are of high quality, we randomly sample articles from a manually curated collection of wellregarded journals spanning domains from basic science (e.g., Cell, Nature) to clinical medicine (e.g., JAMA, BMJ)." / "We tasked a medical student to write 36 COVID-related claims." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/external-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/external-validity__opus.jpg|image]] |
| S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.12; Liquid d1.3-ultra 0.22; Baseten bison-1 0.12 | Appendix B Statistical analysis; PDF p. 12; Section 6.2, Results, Table 4; PDF p. 8 | "We evaluate the statistical robustness of our results by generating 10,000 bootstrap-resampled versions of the test set (Dror et al., 2018) and computing the standard deviation of all performance metrics. Table 4 shows the standard deviations in F1 score. Uncertainties on all metrics for both the dev and test set can be found in Appendix B. The results indicate that the observed differences in model performance are statistically robust and cannot be attributed to random variation in the dataset." / "Table 6 reports the mean and standard deviation of these metrics, computed over the bootstrap samples." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/statistical-rigor__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/statistical-rigor__opus.jpg|image]] |
| S-05 | Reproducibility | Low risk | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.93; Liquid d1.3-ultra 0.91; Baseten bison-1 0.85 | Abstract; PDF p. 1 | "Data and code for this new task are publicly available at https:// github.com/allenai/scifact. A leaderboard and COVID-19 fact-checking demo are available at https://scifact.apps. allenai.org." / "Data and code for this new task are publicly available at" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/reproducibility__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/reproducibility__opus.jpg|image]] |
| S-06 | Data Leakage | Not addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | 3 The SCIFACT dataset; Section 3.3, Table 2a | Neon and Opus both rate this not-addressed. | none |
| S-07 | Baseline Adequacy | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.08; Liquid d1.3-ultra 0.23; Baseten bison-1 0.33 | 6.2 Full task, Model comparisons, Table 4; PDF p. 7; Section 6.1, Table 3; PDF p. 6 | "We examine the effects of different training datasets, sentence encoders, and model inputs on the performance of the RATIONALESELECTION and LABELPREDICTION modules." / "We report performance of three model variants." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/baseline-adequacy__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/baseline-adequacy__opus.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.91; Liquid d1.3-ultra 0.96; Baseten bison-1 0.70 | Section 3.3, Table 2a; PDF p. 5; Table 2a; PDF p. 5 | "Fold SUPPORTS NOINFO REFUTES All Train 332 304 173 809 Dev 124 112 64 300 Test 100 100 100 300 All 556 516 337 1409" / "Fold SUPPORTS NOINFO REFUTES All Train 332 304 173 809 Dev 124 112 64 300 Test 100 100 100 300" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/train-dev-test__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/train-dev-test__opus.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Appendix B, Statistical analysis; Results, Tables 3 and 4 | Neon and Opus both rate this not-addressed. | none |
| S-10 | Human-Baseline Comparability | Not addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.75; Perplexity Decider 1.3 0.73; Liquid d1.3-ultra 0.50; Baseten bison-1 0.34 | 3.3 Claim verification, Quality; PDF p. 4; Section 6.2, Table 4; §3.3, Claim verification, Quality; PDF p. 4 | "The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018)," / "We assign 232 claim-abstract pairs for independent re-annotation." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/human-baseline__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/human-baseline__sol.jpg|image]] |
| S-11 | Sample Size Justification | Justified | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.84; Liquid d1.3-ultra 0.63; Baseten bison-1 0.65 | 3 The SCIFACT dataset, footnote 3; PDF p. 3; Section 3, Footnote 3 | "SCIFACT is comparable in size to recent scientific datasets ... SciERC (Luan et al., 2018) has 500 annotated abstracts)." / "SCIFACT is comparable in size to recent scientific datasets for tasks such as QA (e.g. PubMedQA" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/statistical-power__opus.jpg|image]] |
| S-12 | Uncertainty Intervals | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.95; Baseten bison-1 0.98 | Appendix B, Table 6; PDF p. 13; Section 6.2, Results, Table 4; PDF p. 8 | "We evaluate the statistical robustness of our results by generating 10,000 bootstrap-resampled versions of the test set (Dror et al., 2018) and computing the standard deviation of all performance metrics. Table 4 shows the standard deviations in F1 score. Uncertainties on all metrics for both the dev and test set can be found in Appendix B." / "Table 6: Test set results as in Table 4, reporting mean and standard deviation over 10,000 bootstrap samples." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/confidence-intervals__opus.jpg|image]] |
| S-13 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.44; Liquid d1.3-ultra 0.31; Baseten bison-1 0.42 | 3.3 Claim verification, Quality; PDF p. 4; Section 3.3, Quality; PDF p. 4 | "The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 Cohen’s κ reported in Hanselowski et al. (2019). To measure rationale agreement, we treat each sentence as either classified as “part of a rationale” or “not part of a rationale” and compute sentence-level agreement. The resulting Cohen’s κ is 0.71." / "The resulting Cohen’s κ is 0.71." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/chance-corrected-metrics__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/chance-corrected-metrics__opus.jpg|image]] |
| S-14 | Hype/spin | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (low) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.20; Liquid d1.3-ultra 0.51; Baseten bison-1 0.22 | 8 Conclusion and future work; PDF p. 9; Section 8, Conclusion and future work; PDF p. 9 | "Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims related to COVID-19." / "Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/spin__opus.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 43 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. Checks: Statistical accuracy (scripted) (ok, stat_checks.py and stat_checks_more.py, 2026-12-06) | none |
| S-16 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.93; Baseten bison-1 0.95 | 6.1 Pipeline components, Table 3; PDF p. 6; Section 6.1, Table 3; PDF p. 6 | "Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set. The claim-only model cannot select rationales." / "We examine the effects of different training datasets, sentence encoders, and model inputs on the performance of the RATIONALESELECTION and LABELPREDICTION modules." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/ablation-experiments__opus.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | https://github.com/allenai/scifact meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier, readme_instructions. howfairis second opinion: not available this time (requests.exceptions.ConnectionError: HTTPSConnectionPool(host='api.github.com', port=443): Max retries exceeded with url: /repos/allenai/scifact (Caused by NewConnectionError("HTTPSConnection(host='ap); optional. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-12-06); Code repository (flag, GitHub API, Software Heritage, Zenodo, 2026-12-06) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-12-06); Data quality (GitHub-hosted data) (ok, GitHub API, Zenodo, 2026-12-06); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-12-06) | none |
| S-19 | 1: Title | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.65; Liquid d1.3-ultra 0.62; Baseten bison-1 0.22 | Title; PDF p. 1 | "Fact or Fiction: Verifying Scientific Claims" / "Fact or Fiction: Verifying Scientific Claims" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-1__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-1__opus.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.95; Liquid d1.3-ultra 0.93; Baseten bison-1 0.98 | 1 Introduction; PDF p. 1 | "Due to rapid growth in the scientific literature, it is difficult for researchers – and the general public even more so – to stay up to date on the latest findings. This challenge is especially acute during public health crises like the current COVID-19 pandemic, due to the extremely fast rate at which new findings are reported and the risks associated with making decisions based on outdated or incomplete information. As a result, there is a need for automated tools to assist researchers and the public in evaluating the veracity of scientific claims." / "Due to rapid growth in the scientific literature, it is difficult for researchers – and the general public even more so – to stay up to date on the latest findings. This challenge is especially acute during public health crises like the current COVID-19 pandemic, due to the extremely fast rate at which new findings are reported and the risks associated with making decisions based on outdated or incomplete information. As a result, there is a need for automated tools to assist researchers and the public in evaluating the veracity of scientific claims." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-3a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-3a__opus.jpg|image]] |
| S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.87; Liquid d1.3-ultra 0.80; Baseten bison-1 0.78 | 1 Introduction; PDF p. 1 | "As a result, there is a need for automated tools to assist researchers and the public in evaluating the veracity of scientific claims." / "As a result, there is a need for automated tools to assist researchers and the public in evaluating the veracity of scientific claims." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-3b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-3b__opus.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.92; Liquid d1.3-ultra 0.82; Baseten bison-1 0.97 | 1 Introduction; PDF p. 2 | "In summary, our contributions include: (1) We introduce and formalize the scientific claim verification task. (2) We develop a novel annotation protocol to generate and verify 1.4K naturallyoccurring claims about scientific findings. (3) We establish strong baselines on this task, and identify substantial opportunities for improvement at all stages of the modeling pipeline. (4) We demonstrate the efficacy of our system in a real-world case study verifying claims about COVID-19 against the research literature." / "In summary, our contributions include: (1) We introduce and formalize the scientific claim verification task. (2) We develop a novel annotation protocol to generate and verify 1.4K naturallyoccurring claims about scientific findings. (3) We establish strong baselines on this task, and identify substantial opportunities for improvement at all stages of the modeling pipeline. (4) We demonstrate the efficacy of our system in a real-world case study verifying claims about COVID-19 against the research literature." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-4__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-4__opus.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.95; Liquid d1.3-ultra 0.94; Baseten bison-1 1.00 | 3.1 Data source and corpus construction; PDF p. 3 | "To construct SCIFACT, we use S2ORC (Lo et al., 2020), a publicly-available corpus of millions of scientific articles." / "To construct SCIFACT, we use S2ORC (Lo et al., 2020), a publicly-available corpus of millions of scientific articles." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5a__opus.jpg|image]] |
| S-24 | 5b: Data points + distribution | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.59; Liquid d1.3-ultra 0.76; Baseten bison-1 0.73 | 3.3 Claim verification, Table 2; PDF p. 5; Table 2; PDF p. 5 | "Table 2: Statistics on claim labels, and the number of evidence abstracts and rationales per claim." / "Table 2: Statistics on claim labels, and the number of evidence abstracts and rationales per claim." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5b__opus.jpg|image]] |
| S-25 | 5c: Date range of data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | 3.1 Data source and corpus construction | Neon and Opus both rate this not-reported. | none |
| S-26 | 5d: Pre-processing / quality checks | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.74; Liquid d1.3-ultra 0.78; Baseten bison-1 0.89 | 3.1 Data source and corpus construction; PDF p. 3; C.3 Annotators and quality control; PDF p. 15 | "As a final check, all submitted claims were proofread (and edited if necessary) by an undergraduate whose claims were deemed especially high-quality by the expert annotators." / "To ensure that documents in our dataset are of high quality, we randomly sample articles from a manually curated collection of wellregarded journals spanning domains from basic science (e.g., Cell, Nature) to clinical medicine (e.g., JAMA, BMJ). The full list of journals is included in Appendix C.1. We restrict to articles with at least 10 citations." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5d__opus.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (low) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.37; Liquid d1.3-ultra 0.40; Baseten bison-1 0.41 | 3.2 Claim writing; PDF p. 4; 6.1 Pipeline components; PDF p. 6 | "These abstracts have no gold rationale sentences; as in §5, we provide the k most similar sentences from the abstract as input (more details in Appendix A)." / "Annotators are asked to skip citances that do not make statements about specific scientific findings." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-5e__opus.jpg|image]] |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.60; Liquid d1.3-ultra 0.73; Baseten bison-1 0.54 | 6.1 Pipeline components; PDF p. 6; §6.1, Pipeline components, Sentence encoder; PDF p. 6 | "We fine-tune SCIBERT (Beltagy et al., 2019), BioMedRoBERTa (Gururangan et al., 2020), RoBERTa-base, and RoBERTa-large." / "We fine-tune SCIBERT (Beltagy et al., 2019), BioMedRoBERTa (Gururangan et al., 2020), RoBERTa-base, and RoBERTa-large." / "We fine-tune SCIBERT (Beltagy et al., 2019), BioMedRoBERTa (Gururangan et al., 2020), RoBERTa-base, and RoBERTa-large." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6a__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6a__sol.jpg|image]] |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.81; Liquid d1.3-ultra 0.63; Baseten bison-1 1.00 | A.2 Training the RATIONALESELECTION module; PDF p. 12; Appendix A.2; PDF p. 12 | "For models trained on SCIFACT, we use an initial learning rate of 1e-5 on the transformer base and 1e-3 on the linear layer. For FEVER + SCI- FACT, the learning rate is set to 1e-5 for the entire model for pre-training on FEVER and fine-tuning on SCIFACT. We use a batch size of 256 through gradient accumulation and apply cosine learning rate decay over 20 epochs to find the best performing model on the dev set." / "For models trained on SCIFACT, we use an initial learning rate of 1e-5 on the transformer base and 1e-3 on the linear layer. For FEVER + SCI- FACT, the learning rate is set to 1e-5 for the entire model for pre-training on FEVER and fine-tuning on SCIFACT. We use a batch size of 256 through gradient accumulation and apply cosine learning rate decay over 20 epochs to find the best performing model on the dev set." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6b__opus.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (low) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.03; Liquid d1.3-ultra 0.16; Baseten bison-1 0.65 | A.1 Parameters for the final VERISCI system; PDF p. 12; Appendix A.1; PDF p. 12 | "For the ABSTRACTRETRIEVAL module, VERISCI retrieves the top k = 3 documents ranked by TF- IDF similarity using unigram + bigram features. These parameters are tuned on the SCIFACT development set." / "For the ABSTRACTRETRIEVAL module, VERISCI retrieves the top k = 3 documents ranked by TF- IDF similarity using unigram + bigram features." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6c__opus.jpg|image]] |
| S-31 | 6d: Output | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.48; Liquid d1.3-ultra 0.64; Baseten bison-1 0.87 | 5 VERISCI: Baseline model, Label prediction; PDF p. 6; 5 VERISCI: Baseline model; PDF p. 6 | "For prediction, we use the predicted rationale sentences S(c, a) as input and predict ˆy(c, a) = argmax ̃y(c, a). NOINFO is predicted for abstracts with no rationale sentences." / "NOINFO is predicted for abstracts with no rationale sentences." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6d__opus.jpg|image]] |
| S-32 | 6e: Classification thresholds | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.99; Liquid d1.3-ultra 0.98 | A.1 Parameters for the final VERISCI system; PDF p. 12; Appendix A.1; PDF p. 12 | "When making predictions using the RATIO- NALESELECTION module described in §5, we find that the usual decision rule of predicting ˆzi = 1 when ̃zi ≥0.5 works well for models trained on SCIFACT. However, for models trained on FEVER and UKP Snopes, we achieve better performance by tuning the classification threshold t, such that ˆzi = 1 when ̃zi ≥t, on the SCIFACT dev set. The best threshold was t = 0.025 when training on FEVER, and t = 0.75 when training on UKP Snopes." / "However, for models trained on FEVER and UKP Snopes, we achieve better performance by tuning the classification threshold t, such that ˆzi = 1 when ̃zi ≥t, on the SCIFACT dev set. The best threshold was t = 0.025 when training on FEVER, and t = 0.75 when training on UKP Snopes." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-6e__opus.jpg|image]] |
| S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.67; Liquid d1.3-ultra 0.78; Baseten bison-1 0.97 | 4 The SCIFACT task, Task Evaluation; PDF p. 5; 4 The SCIFACT task; PDF p. 5 | "Overall performance is measured by the micro-F1 of the precision and recall over the correctly-labeled and correctly-rationalized evidence abstracts. We refer to these evaluations as AbstractLabel-Only and AbstractLabel+Rationale, respectively." / "Overall performance is measured by the micro-F1 of the precision and recall over the correctly-labeled and correctly-rationalized evidence abstracts." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7a__opus.jpg|image]] |
| S-34 | 7b: Relevance to downstream use | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.67; Liquid d1.3-ultra 0.63; Baseten bison-1 0.53 | 3.1 Data source and corpus construction; PDF p. 4; 4 The SCIFACT task; PDF p. 5 | "For abstract-level evaluation, we assess the model’s ability to identify the abstracts that support or refute the claim. For sentence-level evaluation, we evaluate the model’s performance at identifying the sentences sufficient to justify the abstract-level predictions." / "increasing the difficulty of abstract retrieval and making our metrics more accurately reflect the system’s performance on a large research corpus." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7b__opus.jpg|image]] |
| S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.30; Liquid d1.3-ultra 0.50 | 2 Background and task definition; PDF p. 3 | "A rationale is a minimal collection of sentences which, taken together as premises in the context of the abstract, can reasonably be judged by a domain expert as implying the claim." / "A rationale is a minimal collection of sentences which, taken together as premises in the context of the abstract, can reasonably be judged by a domain expert as implying the claim." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7c__opus.jpg|image]] |
| S-36 | 7d: Subjective interpretation | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.41; Liquid d1.3-ultra 0.49 | 6.3 Verifying claims about COVID-19; PDF p. 8 | "For 23 / 36 claims, the response of VERISCI was deemed plausible by our annotator, demonstrating that VERISCI is able to successfully retrieve and classify evidence in many cases." / "tasked a medical student to write 36 COVID-related claims." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7d__opus.jpg|image]] |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.58; Baseten bison-1 0.53 | 6.1 Pipeline components, Table 3; PDF p. 6; 6.2 Full task; PDF p. 7 | "We report performance of three model variants. For the “Oracle rationale” setting, the RATIONALESELECTION module is replaced by an oracle which outputs gold rationales for correctly retrieved documents, and no rationales for incorrect retrievals. The “Zero-shot” setting reports the zero-shot generalization performance of a model trained on FEVER (the results on UKP Snopes were slightly worse). VERISCI reports the performance of our best system." / "Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-7e__opus.jpg|image]] |
| S-38 | 8a: Annotation guidelines | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.91; Baseten bison-1 0.98 | 3.3 Claim verification; PDF p. 4; D Annotation interfaces and guidelines; PDF p. 15 | "We show a screenshot of the claim writing interface in Figure 6, and the claim verification interface in Figure 7. The complete annotation guide for claim verification is available at the following URL:" / "Annotation guidelines are provided in Appendix D." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-8a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-8a__opus.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.10; Baseten bison-1 0.56 | 3.3 Claim verification, Quality; PDF p. 4; 3.3 Claim verification; PDF p. 4 | "We assign 232 claim-abstract pairs for independent re-annotation. The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 Cohen’s κ reported in Hanselowski et al. (2019)." / "We assign 232 claim-abstract pairs for independent re-annotation. The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 Cohen’s κ reported in Hanselowski et al. (2019). To measure rationale agreement, we treat each sentence as either classified as “part of a rationale” or “not part of a rationale” and compute sentence-level agreement. The resulting Cohen’s κ is 0.71." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-8b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-8b__opus.jpg|image]] |
| S-40 | 8c: Annotator background | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.96; Liquid d1.3-ultra 0.99; Baseten bison-1 1.00 | 3.3 Claim verification; PDF p. 4 | "The verifiers included three NLP experts, five life science undergraduates, and five graduate students studying life sciences." / "The verifiers included three NLP experts, five life science undergraduates, and five graduate students studying life sciences." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-8c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-8c__opus.jpg|image]] |
| S-41 | 9a: Prompt design | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.74; Baseten bison-1 0.50 | 5 VERISCI: Baseline model; 5 VERISCI: Baseline model; PDF p. 5 | "Following the “BERT-to-BERT” model presented in DeYoung et al. (2020a); Soleimani et al. (2019), VERISCI is a pipeline of three components:" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-9a__neon.jpg|image]] |
| S-42 | 9b: Prompt-development data | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.83; Liquid d1.3-ultra 0.67; Baseten bison-1 0.62 | 5 VERISCI: Baseline model; 5 VERISCI: Baseline model; PDF p. 5 | "Following the “BERT-to-BERT” model presented in DeYoung et al. (2020a); Soleimani et al. (2019), VERISCI is a pipeline of three components:" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-9b__neon.jpg|image]] |
| S-43 | 10: Summarization | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.96; Liquid d1.3-ultra 0.90; Baseten bison-1 0.71 | 2 Background and task definition; PDF p. 2; 4 The SCIFACT task | "As illustrated in Figure 1, scientific claim verification is the task of identifying evidence from the research literature that SUPPORTS or REFUTES a given scientific claim." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-10__neon.jpg|image]] |
| S-44 | 11: Instruction tuning / alignment | Not applicable | Gemini 4 Neon (medium); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.39; Liquid d1.3-ultra 0.68; Baseten bison-1 0.32 | 5 VERISCI: Baseline model; 6.1 Pipeline components; PDF p. 6 | "We fine-tune SCIBERT (Beltagy et al., 2019), BioMedRoBERTa (Gururangan et al., 2020), RoBERTa-base, and RoBERTa-large. SCIFACT is used as training data." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-11__neon.jpg|image]] |
| S-45 | 12: Compute | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.48; Liquid d1.3-ultra 0.63; Baseten bison-1 0.65 | A.4 Additional training details; PDF p. 12; Appendix A.4; PDF p. 12 | "All models are trained using a single Nvidia P100 GPU on Google Colabortoary Pro platform.For the RATIONALESELECTION module, it takes about 150 minutes to train on SCIFACT for 20 epochs. 120 minutes on UKP Snopes for 5 epochs, and 700 minutes on FEVER for 3 epochs." / "All models are trained using a single Nvidia P100 GPU on Google Colabortoary Pro platform.For" | none |
| S-46 | 13: Ethical approval | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-47 | 14a: Funding | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 1.00; Liquid d1.3-ultra 0.97; Baseten bison-1 1.00 | Acknowledgments; PDF p. 9 | "This research was supported by the ONR MURI N00014-18-1-2670, ONR N00014-18-1-2826, DARPA N66001-19-2-4031, NSF (IIS 1616112), Allen Distinguished Investigator Award, and the Sloan fellowship." / "This research was supported by the ONR MURI N00014-18-1-2670, ONR N00014-18-1-2826, DARPA N66001-19-2-4031, NSF (IIS 1616112), Allen Distinguished Investigator Award, and the Sloan fellowship." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-14a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-14a__opus.jpg|image]] |
| S-48 | 14b: Conflicts of interest | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-51 | 14e: Data availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.98; Liquid d1.3-ultra 0.97; Baseten bison-1 1.00 | Abstract; PDF p. 1 | "Data and code for this new task are publicly available at https:// github.com/allenai/scifact." / "Data and code for this new task are publicly available at https:// github.com/allenai/scifact." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-14e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-14e__opus.jpg|image]] |
| S-52 | 14f: Code availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.98; Liquid d1.3-ultra 0.98; Baseten bison-1 1.00 | Abstract; PDF p. 1 | "Data and code for this new task are publicly available at https:// github.com/allenai/scifact." / "Data and code for this new task are publicly available at https:// github.com/allenai/scifact." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-14f__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-14f__opus.jpg|image]] |
| S-53 | 15: Patient/public involvement | Not applicable | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Whole paper | Neon and Opus both rate this not-applicable. | none |
| S-54 | 16a: Flow of data | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.56; Liquid d1.3-ultra 0.59; Baseten bison-1 0.44 | 3 The SCIFACT dataset, Figure 2; PDF p. 3 | "The SCIFACT dataset consists of 1,409 scientific claimsverified against a corpus of 5,183 abstracts." / "The SCIFACT dataset consists of 1,409 scientific claimsverified against a corpus of 5,183 abstracts." | none |
| S-55 | 16b: Characteristics | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.36; Liquid d1.3-ultra 0.24; Baseten bison-1 0.41 | 3.1 Data source and corpus construction, Figure 3; PDF p. 4 | "Figure 3: Most frequently occurring Medical Subject Headings (MeSH) terms (y-axis) among cited abstracts. MeSH is a controlled vocabulary used for indexing articles in PubMed. Topics range from clinical trial reports (“Humans”, “Risk Factors”) to molecular biology (“Cell Line”, “RNA”)." / "Figure 3: Most frequently occurring Medical Subject Headings (MeSH) terms (y-axis) among cited abstracts." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-16b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-16b__opus.jpg|image]] |
| S-56 | 16c: Distribution comparison | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.10; Liquid d1.3-ultra 0.45; Baseten bison-1 0.47 | 3.3 Claim verification, Table 2a; PDF p. 5; Table 2a; PDF p. 5 | "Table 2: Statistics on claim labels, and the number of evidence abstracts and rationales per claim." / "(a) Distribution of claim labels in SCIFACT." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-16c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-16c__opus.jpg|image]] |
| S-57 | 16d: N per analysis | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.92; Liquid d1.3-ultra 0.84; Baseten bison-1 0.99 | Appendix B; PDF p. 12; B Statistical analysis; PDF p. 12 | "Given our test set with ntest = 300 claims, we generate nboot = 10, 000 bootstrap-resampled test sets by resampling (uniformly, with replacement) ntest claims from the test set." / "Given our test set with ntest = 300 claims, we generate nboot = 10, 000 bootstrap-resampled test sets by resampling (uniformly, with replacement) ntest claims from the test set." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-16d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-16d__opus.jpg|image]] |
| S-58 | 18: LLM updating | Not applicable | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.67; Baseten bison-1 0.50 | A Model implementation details; PDF p. 12; Whole paper | "All models are implemented using the Huggingface Transformers package (Wolf et al., 2019)." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/tripod-18__neon.jpg|image]] |
| S-59 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.93; Baseten bison-1 0.95 | 6.1 Pipeline components, Table 3; PDF p. 6; Section 6.1, Table 3; PDF p. 6 | "Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set. The claim-only model cannot select rationales." / "We examine the effects of different training datasets, sentence encoders, and model inputs on the performance of the RATIONALESELECTION and LABELPREDICTION modules." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/ablation-experiments__opus.jpg|image]] |
| S-60 | Uncertainty Intervals | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.95; Baseten bison-1 0.98 | Appendix B, Table 6; PDF p. 13; Section 6.2, Results, Table 4; PDF p. 8 | "We evaluate the statistical robustness of our results by generating 10,000 bootstrap-resampled versions of the test set (Dror et al., 2018) and computing the standard deviation of all performance metrics. Table 4 shows the standard deviations in F1 score. Uncertainties on all metrics for both the dev and test set can be found in Appendix B." / "Table 6: Test set results as in Table 4, reporting mean and standard deviation over 10,000 bootstrap samples." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/confidence-intervals__opus.jpg|image]] |
| S-61 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.44; Liquid d1.3-ultra 0.31; Baseten bison-1 0.42 | 3.3 Claim verification, Quality; PDF p. 4; Section 3.3, Quality; PDF p. 4 | "The label agreement is 0.75 Cohen’s κ, comparable with the 0.68 Fleiss’ κ reported in Thorne et al. (2018), and 0.70 Cohen’s κ reported in Hanselowski et al. (2019). To measure rationale agreement, we treat each sentence as either classified as “part of a rationale” or “not part of a rationale” and compute sentence-level agreement. The resulting Cohen’s κ is 0.71." / "The resulting Cohen’s κ is 0.71." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/chance-corrected-metrics__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/chance-corrected-metrics__opus.jpg|image]] |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.34; Liquid d1.3-ultra 0.76; Baseten bison-1 0.35 | Introduction, Experiments; Section 6, Experiments; PDF p. 6 | "In our experiments, we (1) analyze the performance of each individual component of VERISCI, (2) evaluate full task performance in both the “Oracle abstract” and “Open” settings, (3) present promising results verifying claims about COVID-19 using We truncate the rationale input if it exceeds the BERT token limit. c is never truncated. RATIONAL-SELECT. LABEL-PRED. Training data P R F1 ACC. FEVER 41.5 57.9 48.4 67.6 UKP Snopes 42.5 62.3 50.5 71.3 SCIFACT 73.7 70.5 72.1 75.7 FEVER + SCIFACT 72.4 67.2 69.7 81.9 Sentence encoder P R F1 ACC. SCIBERT 74.5 74.3 74.4 69.2 BioMedRoBERTa 75.3 69.9 72.5 71.7 RoBERTa-base 76.1 66.1 70.8 62.9 RoBERTa-large 73.7 70.5 72.1 75.7 Model inputs P R F1 ACC. Claim-only - - - 44.5 Abstract-only 60.1 60.9 60.5 53.3 Table 3: Comparison of different training datasets, encoders, and model inputs for RATIONALESELECTION and LABELPREDICTION, evaluated on the SCIFACT dev set. The claim-only model cannot select rationales. VERISCI, and (4) discuss some modeling challenges presented by the dataset." | none |
| S-63 | Effect size | Addressed | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.65; Liquid d1.3-ultra 0.76; Baseten bison-1 0.72 | 6.2 Full task, Results; PDF p. 8; Section 6.2, Results; PDF p. 8; §6.2, Full task, Results; PDF p. 8 | "leads to relative improvements of 47% on open SentenceSelection+Label, and 28% on open AbstractLabel+Rationale over FEVER alone (Row 6 vs. Row 5)." / "leads to relative improvements of 47% on open SentenceSelection+Label, and 28% on open AbstractLabel+Rationale over FEVER alone (Row 6 vs. Row 5)." / "Replacing RATIONALESELECTION with an oracle leads to a roughly 20-point rise in SentenceSelection+Label F1 (Row 6 vs. Row 4)." | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/effect-size__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/effect-size__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/effect-size__sol.jpg|image]] |
| S-64 | Exact p-values | Not addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Appendix B, Statistical analysis; Results | Neon and Opus both rate this not-addressed. | none |
| S-65 | Hype/spin | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (low) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.20; Liquid d1.3-ultra 0.51; Baseten bison-1 0.22 | 8 Conclusion and future work; PDF p. 9; Section 8, Conclusion and future work; PDF p. 9 | "Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims related to COVID-19." / "Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims" | [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/waddenFactFictionVerifying2020/spin__opus.jpg|image]] |

</details>


<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value | Source |
| --- | --- | --- |
| `dg_type` | Source | template |
| `status` | test, not validated | write_src.py |
| `cssclasses` | src-page |  |
| `displayTitle` | Wadden et al. 2020 - Fact or Fiction |  |
| `keywords` | not available | not extracted by the pipeline yet |
| `rating` | not rated | set by JP after review |
| `tags` | dg/source; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial | quality-signals export (signal tag plus rating) |
| `doi` | Not reported | extraction (picost) |
| `license` | not available | link check in the provenance store |
| `license_source` | not available | n/a |
| `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
| `citationCount` | 1290 | OpenAlex, provenance store |
| `citationCountSource` | OpenAlex | n/a |
| `predatoryPublisherFlag` | not available | not checked |
| `critiqueStatus` | not available | not checked |
| `authors` | David Wadden; Shanchuan Lin; Kyle Lo; Lucy Lu Wang; Madeleine van Zuylen; Arman Cohan; Hannaneh Hajishirzi | extraction (picost) |
| `authorTrackRecord` | OpenAlex lists no retracted research works for the 7 authors with an OpenAlex id. | OpenAlex, provenance store |
| `pubType` | conference-paper | provenance store |
| `selfCitationRate` | 0.206 | provenance store |
| `selfCitationChecked` | 7 of 34 references had author metadata sharing an author | provenance store |
| `doajListed` | True | DOAJ, provenance store |
| `pubpeerCommentCount` | 0 | PubPeer, provenance store |
| `crossNodeChecked` | not available | needs the cross-node check |
| `crossNodeCorroborated` | not available | needs the cross-node check |
| `nameConsistency` | not available | not checked |
| `nameConsistencyNote` | not available | n/a |
| `apaTitle` | Fact or Fiction: Verifying Scientific Claims | extraction (picost) |
| `apaContainer` | arXiv | extraction (picost) |
| `apaYear` | 2020 | extraction (picost) |
| `apaVolume` | not available | needs the Crossref record |
| `apaArticleNumber` | not available | needs the Crossref record |
| `apaLandingUrl` | https://doi.org/Not reported | built from the DOI |
| `apaAuthors` | David Wadden; Shanchuan Lin; Kyle Lo; Lucy Lu Wang; Madeleine van Zuylen; Arman Cohan; Hannaneh Hajishirzi | extraction (picost) |
| `peerReviewStatus` | not available | provenance store |
| `peerReviewNote` | Published as conference-paper in Conference on Empirical Methods in Natural Language Processing (EMNLP) (2020), a venue of type conference in OpenAlex. | provenance store |
| `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 | call log of the run |
| `curatedWithModelDate` | 2026-12-06 | call log of the run |
| `citekey` | waddenFactFictionVerifying2020 | vault |
| `nodeTypeId` | node_WloBZlAOaEodMKQ82S_Dn | Discourse Graph node type of Source pages |
| `nodeInstanceId` | 01a24d1d-b440-7722-8eb3-64cbcff187c1 | new time-ordered id (UUID 7) on first write, kept on every rewrite |
| `title` | Fact or Fiction: Verifying Scientific Claims |  |
| `venue` | arXiv |  |
| `written_by` | GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch) |  |
| `prompt` | src-write-v3 |  |
| `judged_by` | Gemini 4 Neon (gemini-4-neon, medium effort, batch) |  |
| `run_id` | 2026-12-05_o3-e4b-h1a |  |
| `checked_by` | write_src.py checks only; no human has read this page |  |
| `queNodes` | Q-Q5: 01a24d46-543a-76c2-b681-30d7bc0fd430; Q-Q3: 01a24d46-50ac-7c71-b0b0-b5be34127aa7 |  |
| `evdNodes` | E-F11: 01a24d46-4d29-7cde-a134-16dba46911b4; E-F6: 01a24d46-42af-7b96-9137-0b6848dfbb44; E-F9: 01a24d46-49ad-7a3a-bf7c-bbb3950f0443; E-F8: 01a24d46-4636-7111-889a-4ae43350c2b6 |  |
| `clmNodes` | C-C4: 01a24d46-5eeb-7b27-9bc5-46d0e9068f79; C-C3: 01a24d46-5b68-774f-8a9d-bddb48e18d87; C-C1: 01a24d46-57ec-7fda-86d9-fb658719d211 |  |
| `cvtNodes` | V-V5: 01a24d46-69b8-7004-9afc-f9823ac7cd5a; V-V7: 01a24d46-6d58-7dc8-ad58-4ebc320661ee; V-V1: 01a24d46-6272-7afb-8091-e3ecd8850e32; V-V6: 01a24d46-6d41-7212-bd06-c4867f14b735; V-V2: 01a24d46-6281-768c-bbc7-17104a093209; V-V4: 01a24d46-6623-703b-9d5c-88022203f5d5; V-V3: 01a24d46-6610-79fd-b7b1-d4cac364872f |  |

</details>


<details class="provenance-quiet">
<summary>AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 · 2026-12-06 · not yet human-checked</summary>

| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon | judged the Evidence bullets; rated the two tables | extracted findings from the PDF, checked node details, judged Evidence bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-12-06 | draft-nodes-v6<br>pirdot-v1<br>rate-signals-v3<br>src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-12-06 | draft-nodes-v6<br>quote-check-v1<br>recheck-v3<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets |
| Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-12-06 | adjudicate-v2<br>draft-nodes-v6<br>link-reasons-v1<br>link-stance-v2<br>que-tier-v2<br>src-pirdot-v1<br>src-sample-v1<br>src-tools-v1 | high, low, medium | not yet human-checked | person spot-checks |
| Claude Opus 5.5 | rated the two tables | rated quality signals and TRIPOD items | `claude-opus-5-5`, 2026-12-06 | link-check-new-v1<br>link-check-v1<br>rate-signals-v3 | high, medium | not yet human-checked | quote found in PDF by script; verifier models score it |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
