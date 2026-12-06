---
dg_type: "Source"
status: "test, not validated"
cssclasses:
  - "src-page"
displayTitle: "Wahle et al. 2022 - How Large Language Models Are Transforming Machine-Paraphrased Plagiarism"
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
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/partial"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
doi: "10.18653/v1/2022.emnlp-main.62"
license: "not available"
license_source: "not available"
oa_status: "not available"
citationCount: 114
citationCountSource: "OpenAlex"
predatoryPublisherFlag: "not available"
critiqueStatus: "not available"
authors:
  - "Jan Philip Wahle"
  - "Terry Ruas"
  - "Frederic Kirstein"
  - "Bela Gipp"
authorTrackRecord: "OpenAlex lists no retracted research works for the 4 authors with an OpenAlex id."
pubType: "conference-paper"
selfCitationRate: 0.132
selfCitationChecked: "5 of 38 references had author metadata sharing an author"
doajListed: true
pubpeerCommentCount: 0
crossNodeChecked: "not available"
crossNodeCorroborated: "not available"
nameConsistency: "not available"
nameConsistencyNote: "not available"
apaTitle: "How Large Language Models are Transforming Machine-Paraphrased Plagiarism"
apaContainer: "Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing"
apaYear: 2022
apaVolume: "not available"
apaArticleNumber: "not available"
apaLandingUrl: "https://doi.org/10.18653/v1/2022.emnlp-main.62"
apaAuthors:
  - given: "Jan Philip"
    family: "Wahle"
  - given: "Terry"
    family: "Ruas"
  - given: "Frederic"
    family: "Kirstein"
  - given: "Bela"
    family: "Gipp"
peerReviewStatus: "not available"
peerReviewNote: "Published as conference-paper in Conference on Empirical Methods in Natural Language Processing (EMNLP) (2022), a venue of type conference in OpenAlex."
curatedWithModel: "Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5"
curatedWithModelDate: "2026-12-06"
citekey: "wahleHowLargeLanguage2022"
nodeTypeId: "node_WloBZlAOaEodMKQ82S_Dn"
nodeInstanceId: "01a24d11-f719-785f-bee7-30abaa751620"
title: "How Large Language Models are Transforming Machine-Paraphrased Plagiarism"
venue: "Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing"
written_by: "GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)"
prompt: "src-write-v3"
judged_by: "Gemini 4 Neon (gemini-4-neon, medium effort, batch)"
run_id: "2026-12-05_o1b-m3"
checked_by: "write_src.py checks only; no human has read this page"
---

> [!success] **Summary**
> **Question:** Do larger language models write better paraphrases, and can people or software tell those rewrites from human writing?
>
> **Method:** The authors had T5 and GPT-3 rewrite passages from arXiv articles, student theses and Wikipedia, then compared human raters, a plagiarism checker and classifiers against the known labels of original or machine-rewritten text.
>
> **Results:** People caught synonym tool rewrites far more often than rewrites from the largest models, which they judged near chance. GPT-3 detected its own rewrites best, though its scores stayed modest.
>
> **Claims:** Large language models can produce convincing paraphrases that fool people and current detection software, so they may increase automated plagiarism.
>
> **Caveats:** The benchmark tests machine rewriting, not uncredited borrowing, and the classifiers name no sources, so a flag only justifies review.

### ❓ Questions

- How does model size affect the quality of a rewrite?

- Can people tell whether a passage is original or machine-paraphrased?

- How similar are machine rewrites to human rewrites of the same text?

- How do people rate the clarity, fluency, and coherence of machine rewrites?

- How well do existing tools detect machine-paraphrased text?

### 🔬 Methods

- **Design:** A benchmark of machine rewrites, tested with a human study and automated detectors
  - The authors built the benchmark from arXiv articles, student theses and Wikipedia, and generated rewrites with T5 and GPT-3 using few-shot prompts<span class="cite" data-cite="Section 3.1, p. 954">1</span>.
  - They kept one Pareto-optimal candidate per text, which keeps the meaning close and limits overlap in wording<span class="cite" data-cite="Section 3.1, p. 955">2</span>.
  - Readers classified single passages without seeing an original beside its rewrite, and could answer "I don't know"<span class="cite" data-cite="Section 4, Q2, p. 956">3</span>.
  - A separate group rated the quality of the rewrites<span class="cite" data-cite="Section 4, Q4, p. 957">4</span>.
  - Automated classifications were compared with known labels and a random baseline<span class="cite" data-cite="Table 6, p. 959">5</span>.

- **Population (P):** Passages from arXiv, student theses and Wikipedia, plus human readers; see the Sample table
  - The source passages come from the machine paraphrase corpus, mainly arXiv publications, Wikipedia and student graduation theses; see the Sample table<span class="cite" data-cite="Section 3.1, p. 955">6</span>.
  - Human-written rewrite examples were sampled equally from P4P and PPDB 2.0<span class="cite" data-cite="Section 3.1, p. 955">7</span>.
  - AMT readers needed over a 95% acceptance rate, a US location and over 1,000 completed tasks<span class="cite" data-cite="Section 3.2, p. 955">8</span>.
  - Experts had published in plagiarism detection in the past five years<span class="cite" data-cite="Section 3.2, p. 955">9</span>.
  - The detection test used 30 machine-written paragraphs per model and 30 matching originals<span class="cite" data-cite="Section 4, Q2, p. 956">10</span>.

**Sample**

**Benchmark dataset**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | Not reported | The paper does not give the number of generated candidates before selection<span class="cite" data-cite="Section 3.1, p. 954">11</span>. |
| Screened out | Not reported | The paper selects one Pareto-optimal candidate per text but gives no removal count<span class="cite" data-cite="Section 3.1, p. 955">12</span>. |
| Final sample | 200,000 examples | Machine-paraphrased examples built with the best configuration of GPT-3 and T5<span class="cite" data-cite="Section 3, p. 954">13</span>. |
| Final sample, arXiv | 20,966 examples | Listed as an arXiv source<span class="cite" data-cite="Section 3, p. 954">14</span>. |
| Final sample, wikipedia | 39,241 examples | Listed as a Wikipedia source<span class="cite" data-cite="Section 3, p. 954">15</span>. |
| Final sample, student graduation theses | 5,226 examples | Listed as a student thesis source<span class="cite" data-cite="Section 3, p. 954">16</span>. |

**Human study**

| Step | Number | Details |
| --- | --- | --- |
| Initial sample | 105 participants | Planned 1,250 and 1,340 text evaluations in the two experiments<span class="cite" data-cite="Section 3.2, p. 955">17</span>. |
| Screened out | 138 assessments | About 10% of assessments were rejected across experiments<span class="cite" data-cite="Section 3.2, p. 955">18</span>. |
| Screened out, copied explanations | Not reported | Explanations copied from the task with over 90% text match<span class="cite" data-cite="Section 3.2, p. 955">19</span>. |
| Screened out, explanation did not match classification | Not reported | No separate count given<span class="cite" data-cite="Section 3.2, p. 955">20</span>. |
| Screened out, short, vague or non-interpretable explanations | Not reported | No separate count given<span class="cite" data-cite="Section 3.2, p. 955">21</span>. |
| Final sample | Not reported | The paper gives no clear final count of assessments after exclusion<span class="cite" data-cite="Section 3.2, p. 955">22</span>. |
| Final sample, detection experiment (Q2) | 50 participants | Judged whether texts were machine-paraphrased or original<span class="cite" data-cite="Section 3.2, p. 955">23</span>. |
| Final sample, quality experiment (Q4) | 55 participants | Fifty AMT participants and five experts rated clarity, fluency and coherence<span class="cite" data-cite="Table 5, p. 957">24</span>. |

- **Index test (I):** T5 and GPT-3 as rewriters and detectors, plus other detectors; see the Tools table
  - The authors tested T5 in four sizes and GPT-3 in four sizes, called Ada, Babbage, Curie and Davinci in the OpenAI API<span class="cite" data-cite="Section 4, Q1, p. 956">25</span>.
  - Human readers were compared across SpinnerChief, BERT, RoBERTa, T5 and GPT-3 rewrites<span class="cite" data-cite="Section 4, Q2, p. 956">26</span>.
  - Detectors were PlagScan, word2vec with naïve Bayes, BERT, RoBERTa and Longformer<span class="cite" data-cite="Section 4, Q5, p. 957">27</span>.
  - The largest T5 and GPT-3 versions also detected rewrites using few-shot prediction<span class="cite" data-cite="Section 4, Q5, p. 957">28</span>.

**Tools**

| Type | Tool |
| --- | --- |
| LLMs | T5 and GPT-3 generated rewrites and classified passages using a few examples in the prompt rather than task-specific fine-tuning for detection<span class="cite" data-cite="Sections 3.1 and 4, pp. 954, 957–958">29</span>. |
| PLMs | BERT and RoBERTa supplied comparison rewrites and also served as detectors. Longformer was a detector designed for long documents. |
|  | Word2vec represented words numerically for a naïve Bayes classifier<span class="cite" data-cite="Section 4, p. 957">30</span>. |
| Scripts & Packages | AutoPrompt used model gradients to select rewriting instructions. |
|  | BERTScore and BARTScore estimated similarity in meaning. ROUGE-L and BLEU measured overlap in wording. |
| Platforms & Apps | SpinnerChief replaced words with synonyms and served as the control in the human detection study. |
|  | PlagScan checked for matching text. The authors treated a text match greater than 50% as a positive result<span class="cite" data-cite="Section 4, p. 958">31</span>. |
|  | Amazon Mechanical Turk recruited readers. The quality survey used a 1-to-5 scale for clarity, fluency, and coherence<span class="cite" data-cite="Table 5, p. 958">32</span>. |

- **Reference test (R):** Known labels of original or machine-paraphrased text, with random guessing as a baseline
  - Automated classifications were compared with the known labels and with random guesses<span class="cite" data-cite="Section 4, Q5, p. 957; Table 6, p. 959">33</span>.
  - Human detection was tested against SpinnerChief as the control model, using a Bonferroni-corrected two-sided t-test<span class="cite" data-cite="Section 4, Q2, p. 956">34</span>.
  - PlagScan counted a text as positive when the text match was greater than 50%<span class="cite" data-cite="Section 4, Q5, p. 958">35</span>.
  - Quality ratings of machine rewrites were compared with ratings of original texts<span class="cite" data-cite="Table 5, p. 958">36</span>.

- **Diagnosis of interest (D):** Whether a passage is machine-paraphrased or original, and how good the rewrite reads
  - Readers chose between "machine-paraphrased", "original" and "I don't know"<span class="cite" data-cite="Section 4, Q2, p. 956; Appendix A.3, p. 963">37</span>.
  - Quality covered clarity (easy to follow), fluency (reads like a native speaker) and coherence (one consistent central idea)<span class="cite" data-cite="Appendix A.3, p. 963">38</span>.
  - Similarity of human and machine rewrites to originals was estimated with BERTScore<span class="cite" data-cite="Section 4, Q3, p. 957">39</span>.

- **Outcome (O):** Detection accuracy and F1, quality ratings, similarity scores and rater agreement
  - Human accuracy was the ratio of correct assignments to non-neutral assignments per participant<span class="cite" data-cite="Section 4, Q2, p. 956">40</span>.
  - Automated detectors were scored with F1-macro<span class="cite" data-cite="Section 4, Q5, p. 958; Table 6, p. 959">41</span>.
  - Quality was the average rating on a Likert scale from 1 to 5 for clarity, fluency and coherence<span class="cite" data-cite="Table 5, p. 958">42</span>.
  - Similarity between originals, human rewrites and machine rewrites was measured with BERTScore<span class="cite" data-cite="Section 4, Q3, p. 957">43</span>.
  - Agreement between raters was measured with Fleiss kappa<span class="cite" data-cite="Appendix A.2, p. 962">44</span>.

- **Timeframe (T):** Not reported

- **Procedure**
  1. Prompt the generators with human rewrite examples from P4P, a collection of plagiarism cases, and PPDB, the Paraphrase Database<span class="cite" data-cite="Sections 3.1 and 4, pp. 955, 957">45</span>.
  2. Select rewrites that preserve meaning while limiting overlap in wording, as illustrated by the selected output<span class="cite" data-cite="Table 3, p. 956">46</span>.
  3. Compare machine rewrites with human rewrites and their shared originals using BERTScore.
  4. Ask readers to classify passages without showing an original alongside its rewrite, and allow them to answer “I don’t know.”
  5. Have a separate group rate how easy passages are to follow, how naturally they read, and how well they hold together.
  6. Compare automated classifications with known labels and a random-guessing baseline.

**Table 3, p. 956:** Candidate selection example, with the asterisk marking the selected rewrite.

| | | BERTSc. | BARTSc. | Rouge-L | BLEU |
| --- | --- | --- | --- | --- | --- |
| In: | Later in his career, Gates has pursued many business and philanthropic endeavors. | - | - | - | - |
| Out 1: | Later, his time was allocated to business and philanthropic endeavors. | 0.79 | 0.74 | 0.55 | 0.63 |
| Out 2: | Later in his career, Gates focused on business and charity. | 0.84 | 0.83 | 0.64 | 0.51 |
| Out 3*: | Gates focused on business and charitable efforts later in his career. | 0.83 | 0.85 | 0.35 | 0.49 |

### 📊 Evidence

- **Primary: Larger models preserved more meaning.** Across 500 random PPDB examples, larger versions of each model scored higher on semantic similarity to the original than smaller versions<span class="cite" data-cite="Figure 1, p. 956">47</span>. They also tended to reuse more wording, so higher semantic similarity did not mean more varied rewrites<span class="cite" data-cite="Figure 1, p. 956">48</span>.

> [!grounding]- Grounding screenshot: Figure 1, p. 956
> **Caption:** Paraphrasing similarity scores for a sample of the dataset with different model sizes of GPT-3 and T5.
>
> **Source:** Wahle et al. 2022, Figure 1, p. 956.
>
> ![[wahleHowLargeLanguage2022-src-figure1-p5.png]]

- **Primary: Human and machine rewrites scored closest.** Across 500 PPDB pairs, mean BERTScore was 81% between human and machine rewrites<span class="cite" data-cite="Section 4, p. 957">49</span>. Machine rewrites scored 79% against originals, compared with 76% for human rewrites against originals<span class="cite" data-cite="Section 4, p. 957">50</span>.

- **Primary: Readers spotted simpler rewrites more often.** Mean accuracy in distinguishing rewrites from originals was 82% for SpinnerChief, 67% for BERT, and 65% for RoBERTa<span class="cite" data-cite="Table 4, p. 958">51</span>. The BERT result is not yet confirmed by a human.

- **Primary: Readers struggled with large-model rewrites.** Excluding “I don’t know” answers, mean accuracy was 56% for T5 and 53% for GPT-3 on the original-versus-rewrite task<span class="cite" data-cite="Table 4, p. 958">52</span>. The GPT-3 confidence interval of 49%–55% includes the paper’s 50% chance benchmark<span class="cite" data-cite="Table 4, p. 958; Section 4, p. 957">53</span>.

- **Primary: GPT-3 rewrites rated lower on fluency.** On the quality survey, original Wikipedia passages averaged 3.98 for clarity, 4.21 for fluency, and 3.81 for coherence<span class="cite" data-cite="Table 5, p. 958">54</span>. GPT-3 rewrites averaged 3.92, 3.60, and 3.72, respectively<span class="cite" data-cite="Table 5, p. 958">55</span>. The finding that originals led on all dimensions is not yet confirmed by a human.

- **Primary: Quality rankings depended on the dimension.** SpinnerChief rewrites had the lowest mean ratings for clarity, fluency, and coherence<span class="cite" data-cite="Table 5, p. 958">56</span>. BERT rewrites slightly exceeded GPT-3 rewrites on coherence, 3.73 versus 3.72, despite trailing on clarity and fluency<span class="cite" data-cite="Table 5, p. 958">57</span>.

- **Primary: Automated detection depended on the generator.** Macro-F1 gives equal weight to each class and balances precision and recall. The GPT-3 detector reached 83.20% on SpinnerChief rewrites and 87.21% on BERT rewrites from arXiv<span class="cite" data-cite="Table 6, p. 959">58</span>. These results are not yet confirmed by a human.

- **Primary: Conventional detectors hovered near random guessing.** On GPT-3 rewrites from student theses, PlagScan scored 48.90% macro-F1, compared with 50.30% for random guessing<span class="cite" data-cite="Table 6, p. 959">59</span>. On arXiv, Longformer scored 54.70% macro-F1 on GPT-3 rewrites, compared with 78.34% on SpinnerChief rewrites<span class="cite" data-cite="Table 6, p. 959">60</span>.

- **Primary: The generator best detected its rewrites.** On GPT-3 rewrites, GPT-3 scored 66.52% macro-F1 on arXiv, 64.38% on theses, and 65.79% on Wikipedia<span class="cite" data-cite="Table 6, p. 959">61</span>. T5 scored 59.80%, 61.42%, and 62.72% on the same task, respectively<span class="cite" data-cite="Table 6, p. 959">62</span>. These rankings are not yet confirmed by a human.

- **Secondary: Experts and other readers rated differently.** Kappa measures agreement beyond chance. For rewrite quality ratings, kappa was 0.66 within the expert group and 0.79 within the Mechanical Turk group, compared with 0.41 between groups<span class="cite" data-cite="Appendix A.2, p. 962">63</span>.

### 💡 Claims

- On this benchmark, the largest language model produced rewrites that readers and most automated tools struggled to distinguish from originals. The same model was the strongest tested detector of its rewrites.

- In practice, a detector flag can guide a closer look, but a plagiarism decision requires checking the source and whether the writer gave credit.

### 🛑 Caveats

- **Detection is not proof of plagiarism.** The benchmark labels passages by how they were produced, and the language model classifiers do not show what source a passage may have borrowed from. "the classification from our language models currently does not provide references or sources for their results"<span class="cite" data-cite="p. 959">64</span>

- **Human and automated scores use different measures.** The paper reports accuracy for readers and macro-F1 for automated detectors, so the numbers do not directly establish how much better a detector is<span class="cite" data-cite="Table 6, p. 959">65</span>. "Table 6 shows the average F1-macro except for the human baseline, which shows accuracy."<span class="cite" data-cite="p. 958">66</span>

- **The abstract and quality table differ.** The abstract’s rounded quality ratings match the original passages in the table rather than the GPT-3 row<span class="cite" data-cite="Section Abstract, p. 952; Table 5, p. 958">67</span>. "While original contents achieve the highest rating for all three dimensions, the largest version of GPT-3 achieves similar ratings."<span class="cite" data-cite="p. 957">68</span>

- **The study did not explain what makes rewrites hard to spot.** Its similarity scores compare meaning, but they do not identify which features distinguish human rewrites from machine rewrites. "we did not detail the similarities and differences between human- and machine-generated paraphrases."<span class="cite" data-cite="p. 959">69</span>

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
| Rigor | **Human-Baseline Comparability** | 🟢 Addressed | Quality appraisal table | Same value as the Quality appraisal row [S-10] |
| Rigor | **Train/Dev/Test Hygiene** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-08] |
| Rigor | **Data Leakage** | 🟡 Unresolved | Quality appraisal table | Same value as the Quality appraisal row [S-06] |
| Rigor | **Multiple-Comparisons Correction** | 🟡 Partial | Quality appraisal table | Same value as the Quality appraisal row [S-09] |
| Rigor | **Sample Size Justification** | 🟢 Justified | Quality appraisal table | Same value as the Quality appraisal row [S-11] |
| Rigor | **Ablation Experiment(s)** | 🟡 Partial | two raters | Partial. *"With the increasing number of parameters, both models’ semantic similarity scores (BERTScore, BARTScore) also rise. T5 shows the highest increase when extending the model from 3 billion ..."* `p. 956` [S-59] |
| Rigor | **Uncertainty Intervals** | 🟡 Partial | two raters | Partial. *"GPT-3 175B 53% 49%–55% 19.2 (1e-34) 7.2%"* `p. 958` [S-60] |
| Rigor | **Chance-Corrected Metrics** | 🟡 Partial | two raters | Partial. *"The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84."* `p. 962` [S-61] |
| Rigor | **Study Type** | 🟡 Exploratory | two raters | Exploratory. *"This work explores T5 and GPT-3 for machine-paraphrase generation on scientific articles from arXiv, student theses, and Wikipedia."* `p. 952` [S-62] |
| Rigor | **Prompt Engineering** | Level 2: some | rule on TRIPOD 9a and 6c | 9a: Partly reported [S-41]; 6c: Partly reported [S-30] |
| Transparency | **Effect size** | 🟡 Partial | two raters | Partial. *"In contrast, human accuracy at detecting paraphrases produced by autoencoding models was significantly lower, ranging from 61% to 71%"* `p. 957` [S-63] |
| Transparency | **Exact p-values** | 🟡 Partial | two raters | Partial. *"GPT-3 175B 53% 49%–55% 19.2 (1e-34) 7.2%"* `p. 958` [S-64] |
| Integrity | **Hype/spin** | 🟡 Partial | two raters | Partial. *"Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)."* `p. 952` [S-65] |
| Integrity | **Ethical Approval** | ❌ Not reported | TRIPOD-LLM table, item 13 | Same value as TRIPOD-LLM item 13 [S-46] |
| Integrity | **Funding Disclosure** | ❌ Not reported | TRIPOD-LLM table, item 14a | Same value as TRIPOD-LLM item 14a [S-47] |
| Integrity | **Conflicts of Interest** | ❌ Not reported | TRIPOD-LLM table, item 14b | Same value as TRIPOD-LLM item 14b [S-48] |
| Integrity | **AI Writing Check** | 🟢 Mostly human (0% AI) | script (Pangram) | Pangram (pangram-4) rates the text mostly human: 0% AI, 0% AI-assisted, 100% human. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🔴 Not live | script: link opened now | https://copilot.github.com/5https://openai.com/blog/openai-api/6https://www.plagscan.com/en/7https://turnitin.com not live (HTTP 404); https://github.com/jpwahle/emnlp22-transforming live (HTTP 200) (checked 2026-12-06) |
| Openness | **Dataset link live** | ➖ No link in the paper | script: link opened now | No data link was found in the main text (checked 2026-12-06). |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-12-06). |
| Openness | **Code Quality** | 1 of 5 (howfairis) | script (howfairis) | https://github.com/jpwahle/emnlp22-transforming meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier ... |
| Openness | **Data Quality** | ➖ Not assessed | script (FAIR-Checker) | There is no dataset link to assess. |
| Statistics | **Statistical Accuracy** | 🟡 Clues for a person | script (stat_checks) | Examined 47 passages with 18 scripted checks; 1 clue for a person. |
| Summary | **Quality appraisal count** | 3 low, 8 medium, 0 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 58% (moderate) | script (counted from the TRIPOD-LLM table) | 15 fully, 13 partial, 9 not reported, 3 not applicable. |


## Quality appraisal

<details class="table-hidden">
<summary>Show the Quality appraisal table</summary>

> [!info] Risk-of-bias and validity appraisal. Ratings come from the quality-signals export (model ratings with a quote and its page, scripted checks for code, data and statistics). Each evidence cell ends with a key, such as [S-01], that opens its row under Evidence provenance.
> 🟢 low risk or addressed · 🟡 some concerns or partial · 🔴 high risk or not addressed · ➖ not applicable

| Domain | Rating | Evidence |
| --- | :---: | --- |
| **Construct validity**: does the metric actually measure the construct? | 🟡 | Some concerns. *"Table 6 shows the average F1-macro except for the human baseline, which shows accuracy. For PlagScan, we assume positive examples when the text-match is greater than 50%."* `p. 958` [S-01] |
| **Internal validity**: could the comparison be biased? | 🟡 | Some concerns. *"While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper ..."* `p. 958` [S-02] |
| **External validity**: do findings generalize? | 🟡 | Some concerns. *"Over the scope of English, our approach could be applied to other languages and even generate paraphrases from one language to another using multilinugal models and data. Finally, as ..."* `p. 959` [S-03] |
| **Statistical conclusion validity**: appropriate uncertainty + comparisons? | 🟡 | Some concerns. *"Table 6: F1-Macro scores of detection models for text paraphrased by SpinnerChief, BERT, and GPT-3. Numbers in boldface are the overall best result. Results are statistically significant ..."* `p. 959` [S-04] |
| **Reproducibility**: code, data, determinism? | 🟡 | Some concerns. *"Instead of manually engineering suitable prompts for the task, we use AutoPrompt (Shin et al., 2020) to determine task instructions based on the model’s gradients. As suggested by the ..."* `p. 954` [S-05] |
| **Data leakage**: could models have seen this data in pretraining? | 🟡 | Unresolved. *"assume is due to their pre-training data containing Wikipedia examples."* `p. 959` [S-06] |
| **Baseline adequacy**: is there a meaningful floor to beat? | 🟢 | Addressed. *"We test a combination of naïve bayes classifier and word2vec (Mikolov et al., 2013), and three autoencoding transformers: BERT (Devlin et al., 2019), RoBERTa(Liu et al., 2019), and ..."* `p. 957` [S-07] |
| **Train/dev/test hygiene**: are data splits kept separate? | 🟡 | Partial. *"While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper ..."* `p. 958` [S-08] |
| **Multiple-comparisons correction**: controlled for repeated testing? | 🟡 | Partial. *"We performed a Bonferroni-corrected two-sided T-Test to test for statistical significance compared to a control model."* `p. 956` [S-09] |
| **Human-baseline comparability**: is there a human reference point? | 🟢 | Addressed. *"In the first part of the human study (Q2 in Section 4), 50 participants are provided with a mutually exclusive choice of whether a text was machineparaphrased or original and a text field ..."* `p. 955` [S-10] |
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🟢 | Justified. *"To have adequate statistical power in our analyses (Card et al., 2020), we included a total of 105 participants (see Appendix A.1 for details on demographic information about participants)."* `p. 955` [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🟡 | Partial. *"GPT-3 175B 53% 49%–55% 19.2 (1e-34) 7.2%"* `p. 958` [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🟡 | Partial. *"The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84."* `p. 962` [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟡 | Partial. *"Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)."* `p. 952` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟡 | Examined 47 passages with 18 scripted checks; 1 clue for a person. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟡 | Partial. *"With the increasing number of parameters, both models’ semantic similarity scores (BERTScore, BARTScore) also rise. T5 shows the highest increase when extending the model from 3 billion ..."* `p. 956` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/jpwahle/emnlp22-transforming meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier ... [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | There is no dataset link to assess. [S-18] |

</details>


## TRIPOD-LLM reporting

<details class="table-hidden">
<summary>Show the TRIPOD-LLM table</summary>

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| No. | Item | ✓ | Evidence |
| ------- | ------------------------------- | :-----: | --- |
| **1** | Title | ⚠️ | Partly reported. *"How Large Language Models are Transforming Machine-Paraphrased Plagiarism"* `p. 952` [S-19] |
| **2** | Abstract | ➖ | Assessed separately under the TRIPOD-LLM abstract extension, not scored here. |
| **3a** | Background: context + rationale | ✅ | Fully reported. *"Therefore, the number of machine-plagiarized texts will increase dramatically in the upcoming years. To counteract this problem, we need robust solutions before models are widely misused."* `p. 953` [S-20] |
| **3b** | Background: target population | ⚠️ | Partly reported. *"Academic plagiarism is serious misconduct as its perpetrators can unjustly advance their careers, obtain research funding that could be better spent, and make science less reliable if their ..."* `p. 952` [S-21] |
| **4** | Objectives | ✅ | Fully reported. *"This study focuses on understanding how humans and machines perceive large autoregressive machine-generated paraphrase examples."* `p. 954` [S-22] |
| **5a** | Data sources | ✅ | Fully reported. *"To provide data for common sources of academic plagiarism (i.e., scientific articles), we paraphrase the original examples of the machine paraphrase corpus (MPC) (Wahle et al., 2022a) which ..."* `p. 955` [S-23] |
| **5b** | Data points + distribution | ⚠️ | Partly reported. *"We then generate a dataset composed of 200,000 examples from arXiv (20,966), Wikipedia (39,241), and student graduation theses (5,226) using the best configuration of both models."* `p. 954` [S-24] |
| **5c** | Date range of data | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-25] |
| **5d** | Pre-processing / quality checks | ✅ | Fully reported. *"We excluded evaluators’ assessments if their explanations were directly copied text from the task (> 90% text match), did not match their classification, or were short, vague, or otherwise ..."* `p. 955` [S-26] |
| **5e** | Missing / imbalanced data | ⚠️ | Partly reported. *"Across experiments, 138 assessments (≈10%) were rejected and not included in the experiments."* `p. 955` [S-27] |
| **6a** | LLM name + version | ⚠️ | Partly reported. *"We test the 220M, 770M, 3B, and 11B versions of T5 and the 350M, 1.3B, 6.7B, and 175B versions of GPT-3 (also known as Ada, Babbage, Curie, and Davinci in the OpenAI APIrespectively)."* `p. 956` [S-28] |
| **6b** | Development process | ✅ | Fully reported. *"While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper ..."* `p. 958` [S-29] |
| **6c** | Inference settings / prompting | ⚠️ | Partly reported. *"We provide the model with the maximum number of human paraphrased examples that fit its context window with a maximum of 2048 tokens total. For both models, we use their default ..."* `p. 954` [S-30] |
| **6d** | Output | ⚠️ | Partly reported. *"In this paper, we choose generated candidates that maximize their semantic similarity against their original counterparts while minimizing their countbased similarity."* `p. 955` [S-31] |
| **6e** | Classification thresholds | ⚠️ | Partly reported. *"For PlagScan, we assume positive examples when the text-match is greater than 50%."* `p. 958` [S-32] |
| **7a** | Quality metrics | ✅ | Fully reported. *"Table 4 shows the mean human accuracy (i.e., the ratio of correct assignments to non-neutral assignments per participant) in detecting machineparaphrased text."* `p. 956` [S-33] |
| **7b** | Relevance to downstream use | ⚠️ | Partly reported. *"The quality of paraphrases is typically evaluated using three dimensions of quality (i.e., clarity, coherence, and fluency), where high-quality paraphrases are those with high semantic ..."* `p. 954` [S-34] |
| **7c** | Outcome definition | ✅ | Fully reported. *"In the first part of the human study (Q2 in Section 4), 50 participants are provided with a mutually exclusive choice of whether a text was machineparaphrased or original and a text field ..."* `p. 955` [S-35] |
| **7d** | Subjective interpretation | ✅ | Fully reported. *"As quality assessments are challenging to evaluate, we increased the requirements for participants. We asked the second group of 50 participants that required to have a higher education ..."* `p. 957` [S-36] |
| **7e** | Comparison | ✅ | Fully reported. *"To test the detection performance of automated plagiarism detection solutions, we evaluate five methods and compare them to random guesses and a human baseline."* `p. 957` [S-37] |
| **8a** | Annotation guidelines | ✅ | Fully reported. *"For the experiments in Q4, participants were given the following three instructions with the option to rate on a scale from one to five."* `p. 963` [S-38] |
| **8b** | Annotators + IAA | ✅ | Fully reported. *"The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84. The inter-annotator agreement of the five experts in Q4 was κ = 0.66 ..."* `p. 962` [S-39] |
| **8c** | Annotator background | ✅ | Fully reported. *"Education & First Language: Most participants from Q4 had a bachelor’s degree (68%). The remainder had a master’s degree (24%) or Ph.D. degree (8%)."* `p. 962` [S-40] |
| **9a** | Prompt design | ⚠️ | Partly reported. *"Instead of manually engineering suitable prompts for the task, we use AutoPrompt (Shin et al., 2020) to determine task instructions based on the model’s gradients. As suggested by the ..."* `p. 954` [S-41] |
| **9b** | Prompt-development data | ⚠️ | Partly reported. *"As human-authored examples, we sample equally from two of the most popular paraphrase datasets, i.e., P4P and PPDB 2.0 (Zhou and Bhat, 2021)."* `p. 955` [S-42] |
| **10** | Summarization | ➖ | Not applicable. Neon and Opus both rate this not-applicable. [S-43] |
| **11** | Instruction tuning / alignment | ➖ | Not applicable. *"While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper ..."* `p. 958` [S-44] |
| **12** | Compute | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-45] |
| **13** | Ethical approval | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-46] |
| **14a** | Funding | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-47] |
| **14b** | Conflicts of interest | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-48] |
| **14c** | Protocol | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-49] |
| **14d** | Registration | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-50] |
| **14e** | Data availability | ✅ | Fully reported. *"We make our code, data, and findings publicly available for research purposes."* `p. 952` [S-51] |
| **14f** | Code availability | ✅ | Fully reported. *"We make our code, data, and findings publicly available for research purposes."* `p. 952` [S-52] |
| **15** | Patient/public involvement | ➖ | Not applicable. Neon and Opus both rate this not-applicable. [S-53] |
| **16a** | Flow of data | ⚠️ | Partly reported. *"For the first experiment, each participant evaluated five texts for five models resulting in 1,250 text evaluations. For the second experiment, each participant evaluated ten texts for ..."* `p. 955` [S-54] |
| **16b** | Characteristics | ✅ | Fully reported. *"Age & Gender: Participants were 24 years old on average (18 - 41). There was no significant difference in age between men and women with a two-sided T-Test (p=0.87). Figure 2 shows age ..."* `p. 962` [S-55] |
| **16c** | Distribution comparison | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-56] |
| **16d** | N per analysis | ⚠️ | Partly reported. *"As examples, we sampled 30 machine-generated paragraphs for each model and their corresponding 30 original texts with an equal weighting between the three sources (Wikipedia, arXiv, and ..."* `p. 956` [S-57] |
| **17** | Performance | per-EVD | Reported per EVD; see each EVD node of this paper. |
| **18** | LLM updating | ❌ | Not reported. Neon and Opus both rate this not-reported. [S-58] |

</details>


---

<details class="provenance-quiet">
<summary>Evidence provenance (what each key in the tables above points to)</summary>

| Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.52; Baseten bison-1 0.32 | Research Questions & Experiments, Q3; PDF p. 6<span class="cite" data-cite="printed p. 957">70</span>; Section 4 (Q5); PDF p. 7<span class="cite" data-cite="printed p. 958">71</span> | "Table 6 shows the average F1-macro except for the human baseline, which shows accuracy. For PlagScan, we assume positive examples when the text-match is greater than 50%." / "As a proxy for similarity between originals, human-paraphrased, and machineparaphrased examples, we calculated their similarity using BERTScore." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/construct-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/construct-validity__opus.jpg|image]] |
| S-02 | Internal Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.71; Baseten bison-1 0.59 | Research Questions & Experiments, Q5; PDF p. 7<span class="cite" data-cite="printed p. 958">72</span>; Section 4 (Q5); PDF p. 7<span class="cite" data-cite="printed p. 958">73</span>; Section 4, Q5; PDF p. 7<span class="cite" data-cite="printed p. 958">74</span> | "While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." / "We assume GPT-3 is the best detection solution because it generated the paraphrased texts." / "We assume GPT-3 is the best detection solution because it generated the paraphrased texts." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/internal-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/internal-validity__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/internal-validity__sol.jpg|image]] |
| S-03 | External Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.72; Baseten bison-1 0.24 | Epilogue, Future Work; PDF p. 8<span class="cite" data-cite="printed p. 959">75</span>; Section 5 (Future Work); PDF p. 8<span class="cite" data-cite="printed p. 959">76</span> | "Over the scope of English, our approach could be applied to other languages and even generate paraphrases from one language to another using multilinugal models and data. Finally, as academic plagiarism mainly relies on scientific articles, we want to extend our study to large scientific corpora with high variation across domains and venues (Lo et al., 2020; Wahle et al., 2022b)." / "Over the scope of English, our approach could be applied to other languages" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/external-validity__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/external-validity__opus.jpg|image]] |
| S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.10; Liquid d1.3-ultra 0.36; Baseten bison-1 0.08 | Research Questions & Experiments, Q2, Table 4; PDF p. 5<span class="cite" data-cite="printed p. 956">77</span>; Section 4 (Q5), Table 6; PDF p. 8<span class="cite" data-cite="printed p. 959">78</span> | "Table 6: F1-Macro scores of detection models for text paraphrased by SpinnerChief, BERT, and GPT-3. Numbers in boldface are the overall best result. Results are statistically significant using random and permutation tests (Dror et al., 2018) with p < 0.05." / "We performed a Bonferroni-corrected two-sided T-Test to test for statistical significance compared to a control model." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/statistical-rigor__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/statistical-rigor__opus.jpg|image]] |
| S-05 | Reproducibility | Some concerns | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.28; Liquid d1.3-ultra 0.17; Baseten bison-1 0.20 | Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">79</span>; Section 3.1; PDF p. 3<span class="cite" data-cite="printed p. 954">80</span> | "Instead of manually engineering suitable prompts for the task, we use AutoPrompt (Shin et al., 2020) to determine task instructions based on the model’s gradients. As suggested by the authors, we place the predict-token at the end of our prompt. One example of a generated prompt was “Rephrase the following sentence.”" / "We make our code, data, and findings publicly available for research purposes." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/reproducibility__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/reproducibility__opus.jpg|image]] |
| S-06 | Data Leakage | Unresolved | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.59; Baseten bison-1 0.35 | Research Questions & Experiments, Q5; PDF p. 8<span class="cite" data-cite="printed p. 959">81</span>; Section 4 (Q5); PDF p. 8<span class="cite" data-cite="printed p. 959">82</span> | "assume is due to their pre-training data containing Wikipedia examples." / "assume is due to their pre-training data containing Wikipedia examples." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/data-leakage__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/data-leakage__opus.jpg|image]] |
| S-07 | Baseline Adequacy | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.93; Liquid d1.3-ultra 0.82; Baseten bison-1 0.90 | Research Questions & Experiments, Q5, Table 6; PDF p. 6<span class="cite" data-cite="printed p. 957">83</span>; Section 4 (Q5); PDF p. 6<span class="cite" data-cite="printed p. 957">84</span> | "We test a combination of naïve bayes classifier and word2vec (Mikolov et al., 2013), and three autoencoding transformers: BERT (Devlin et al., 2019), RoBERTa(Liu et al., 2019), and Longformer (Beltagy et al., 2020) which are the best performing models in machine-paraphrase detection of (Wahle et al., 2021, 2022a). Additionally, we evaluate the largest versions of T5 and GPT-3 using few-shot prediction." / "To test the detection performance of automated plagiarism detection solutions, we evaluate five methods and compare them to random guesses and a human baseline." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/baseline-adequacy__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/baseline-adequacy__opus.jpg|image]] |
| S-08 | Train/Dev/Test Hygiene | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.61; Liquid d1.3-ultra 0.66; Baseten bison-1 0.35 | Research Questions & Experiments, Q5; PDF p. 7<span class="cite" data-cite="printed p. 958">85</span>; Section 4 (Q5); PDF p. 7<span class="cite" data-cite="printed p. 958">86</span>; Section 4, Q5; PDF p. 7<span class="cite" data-cite="printed p. 958">87</span> | "While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." / "models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." / "While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/train-dev-test__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/train-dev-test__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/train-dev-test__sol.jpg|image]] |
| S-09 | Multiple-Comparisons Correction | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.05; Liquid d1.3-ultra 0.16; Baseten bison-1 0.12 | Research Questions & Experiments, Q2; PDF p. 5<span class="cite" data-cite="printed p. 956">88</span>; Section 4 (Q2); PDF p. 5<span class="cite" data-cite="printed p. 956">89</span> | "We performed a Bonferroni-corrected two-sided T-Test to test for statistical significance compared to a control model." / "We performed a Bonferroni-corrected two-sided T-Test to test for statistical significance compared to a control model." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/multiple-comparisons__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/multiple-comparisons__opus.jpg|image]] |
| S-10 | Human-Baseline Comparability | Addressed | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.32; Liquid d1.3-ultra 0.66; Baseten bison-1 0.29 | Methodology, Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">90</span>; Section 3.2; PDF p. 4<span class="cite" data-cite="printed p. 955">91</span> | "In the first part of the human study (Q2 in Section 4), 50 participants are provided with a mutually exclusive choice of whether a text was machineparaphrased or original and a text field to justify their reasoning. In the second part (Q3 in Section 4), 50 participants from AMT and five experts from the research community were provided with a mutually exclusive choice of 5 points on a Likert scale for each of the three parameters of clarity, fluency, and coherence." / "To have adequate statistical power in our analyses (Card et al., 2020), we included a total of 105 participants" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/human-baseline__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/human-baseline__opus.jpg|image]] |
| S-11 | Sample Size Justification | Justified | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.98; Baseten bison-1 0.80 | Methodology, Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">92</span>; Section 3.2; PDF p. 4<span class="cite" data-cite="printed p. 955">93</span> | "To have adequate statistical power in our analyses (Card et al., 2020), we included a total of 105 participants (see Appendix A.1 for details on demographic information about participants)." / "To have adequate statistical power in our analyses (Card et al., 2020), we included a total of 105 participants" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/statistical-power__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/statistical-power__opus.jpg|image]] |
| S-12 | Uncertainty Intervals | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.38; Liquid d1.3-ultra 0.39 | Research Questions & Experiments, Table 4; PDF p. 7<span class="cite" data-cite="printed p. 958">94</span>; Section 4 (Q2), Table 4; PDF p. 7<span class="cite" data-cite="printed p. 958">95</span> | "GPT-3 175B 53% 49%–55% 19.2 (1e-34) 7.2%" / "Mean accuracy 95% Confidence Interval (low, hi) t compared to control (p-value)" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/confidence-intervals__opus.jpg|image]] |
| S-13 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.67; Perplexity Decider 1.3 0.64; Liquid d1.3-ultra 0.78; Baseten bison-1 0.32 | Appendix A.2 Agreement; PDF p. 11<span class="cite" data-cite="printed p. 962">96</span>; Appendix A.2, Agreement; PDF p. 11<span class="cite" data-cite="printed p. 962">97</span>; Appendix A.2; PDF p. 11<span class="cite" data-cite="printed p. 962">98</span> | "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." / "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." / "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/chance-corrected-metrics__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/chance-corrected-metrics__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/chance-corrected-metrics__sol.jpg|image]] |
| S-14 | Hype/spin | Partial | Gemini 4 Neon (low); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.49; Liquid d1.3-ultra 0.58; Baseten bison-1 0.38 | Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">99</span>; Abstract; compare Table 5 on PDF p. 7; PDF p. 1<span class="cite" data-cite="printed p. 952">100</span> | "Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)." / "Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)." / "Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/spin__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/spin__sol.jpg|image]] |
| S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 47 passages with 18 scripted checks; 1 clue for a person. Checks: Statistical accuracy (scripted) (flag, stat_checks.py and stat_checks_more.py, 2026-12-06) | none |
| S-16 | Ablation Experiment(s) | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.67; Liquid d1.3-ultra 0.82 | Introduction; PDF p. 2<span class="cite" data-cite="printed p. 953">101</span>; Section 4 (Q1), Figure 1; PDF p. 5<span class="cite" data-cite="printed p. 956">102</span> | "With the increasing number of parameters, both models’ semantic similarity scores (BERTScore, BARTScore) also rise. T5 shows the highest increase when extending the model from 3 billion parameters to 11 billion." / "We test different configurations of model size, training schemes, and selection criteria for generating paraphrases." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/ablation-experiments__opus.jpg|image]] |
| S-17 | Code Quality | script result | script, no model | n/a |  | https://github.com/jpwahle/emnlp22-transforming meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, archived_with_identifier, readme_instructions. https://copilot.github.com/5https://openai.com/blog/openai-api/6https://www.plagscan.com/en/7https://turnitin.com could not be assessed. howfairis second opinion: 1 of 5. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-12-06); Code repository (flag, GitHub API, Software Heritage, Zenodo, 2026-12-06) | none |
| S-18 | Data Quality | script result | script, no model | n/a |  | There is no dataset link to assess. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-12-06); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-12-06) | none |
| S-19 | 1: Title | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (high); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.67; Perplexity Decider 1.3 0.60; Liquid d1.3-ultra 0.73; Baseten bison-1 0.43 | Title; PDF p. 1<span class="cite" data-cite="printed p. 952">103</span> | "How Large Language Models are Transforming Machine-Paraphrased Plagiarism" / "How Large Language Models are Transforming Machine-Paraphrased Plagiarism" / "How Large Language Models are Transforming Machine-Paraphrased Plagiarism" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-1__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-1__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-1__sol.jpg|image]] |
| S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.73; Liquid d1.3-ultra 0.57; Baseten bison-1 0.81 | 1 Introduction; PDF p. 2<span class="cite" data-cite="printed p. 953">104</span>; Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">105</span> | "Therefore, the number of machine-plagiarized texts will increase dramatically in the upcoming years. To counteract this problem, we need robust solutions before models are widely misused." / "The recent success of large language models for text generation poses a severe threat to academic integrity, as plagiarists can generate realistic paraphrases indistinguishable from original work." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-3a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-3a__opus.jpg|image]] |
| S-21 | 3b: Background: target population | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | Perplexity Decider 1.3 0.43; Liquid d1.3-ultra 0.46; Baseten bison-1 0.44 | 1 Introduction; PDF p. 1<span class="cite" data-cite="printed p. 952">106</span>; Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">107</span> | "Academic plagiarism is serious misconduct as its perpetrators can unjustly advance their careers, obtain research funding that could be better spent, and make science less reliable if their misbehavior remains undetected (Meuschke, 2021)." / "This work explores T5 and GPT-3 for machine-paraphrase generation on scientific articles from arXiv, student theses, and Wikipedia." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-3b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-3b__opus.jpg|image]] |
| S-22 | 4: Objectives | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.92; Liquid d1.3-ultra 0.83; Baseten bison-1 0.95 | 3 Methodology; PDF p. 3<span class="cite" data-cite="printed p. 954">108</span>; Section 3 Methodology; PDF p. 3<span class="cite" data-cite="printed p. 954">109</span> | "This study focuses on understanding how humans and machines perceive large autoregressive machine-generated paraphrase examples." / "This study focuses on understanding how humans and machines perceive large autoregressive machine-generated paraphrase examples." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-4__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-4__opus.jpg|image]] |
| S-23 | 5a: Data sources | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.97; Liquid d1.3-ultra 0.94; Baseten bison-1 0.99 | 3.1 Paraphrase Generation; PDF p. 4<span class="cite" data-cite="printed p. 955">110</span>; Section 3.1, Dataset Creation; PDF p. 4<span class="cite" data-cite="printed p. 955">111</span> | "To provide data for common sources of academic plagiarism (i.e., scientific articles), we paraphrase the original examples of the machine paraphrase corpus (MPC) (Wahle et al., 2022a) which is mainly composed of publications on arXiv, Wikipedia, and student’s graduation theses. As human-authored examples, we sample equally from two of the most popular paraphrase datasets, i.e., P4P and PPDB 2.0 (Zhou and Bhat, 2021)." / "To provide data for common sources of academic plagiarism (i.e., scientific articles), we paraphrase the original examples of the machine paraphrase corpus (MPC) (Wahle et al., 2022a) which is mainly composed of publications on arXiv, Wikipedia, and student’s graduation theses." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5a__opus.jpg|image]] |
| S-24 | 5b: Data points + distribution | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.55; Liquid d1.3-ultra 0.49; Baseten bison-1 0.71 | 3 Methodology; PDF p. 3<span class="cite" data-cite="printed p. 954">112</span>; Section 3 Methodology; PDF p. 3<span class="cite" data-cite="printed p. 954">113</span> | "We then generate a dataset composed of 200,000 examples from arXiv (20,966), Wikipedia (39,241), and student graduation theses (5,226) using the best configuration of both models." / "We then generate a dataset composed of 200,000 examples from arXiv (20,966), Wikipedia (39,241), and student graduation theses (5,226) using the best configuration of both models." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5b__opus.jpg|image]] |
| S-25 | 5c: Date range of data | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | 3 Methodology | Neon and Opus both rate this not-reported. | none |
| S-26 | 5d: Pre-processing / quality checks | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | Perplexity Decider 1.3 0.75; Liquid d1.3-ultra 0.77; Baseten bison-1 0.83 | 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">114</span>; Section 3.1, Candidate Selection; PDF p. 4<span class="cite" data-cite="printed p. 955">115</span>; Section 3.2, Human Evaluation; see also Section 3.1, Candidate Selection; PDF p. 4<span class="cite" data-cite="printed p. 955">116</span> | "We excluded evaluators’ assessments if their explanations were directly copied text from the task (> 90% text match), did not match their classification, or were short, vague, or otherwise non-interpretable." / "We select the Pareto-optimal candidate that minimizes ROUGE-L and BLEU (i.e., penalizing the exact usage of words compared to the original version) and maximizes BERTScore (Zhang et al., 2019) and BARTScore(Yuan et al., 2021) (i.e., encouraging a similar meaning compared to the original version)." / "We excluded evaluators’ assessments if their explanations were directly copied text from the task (> 90% text match), did not match their classification, or were short, vague, or otherwise non-interpretable." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5d__sol.jpg|image]] |
| S-27 | 5e: Missing / imbalanced data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.79; Liquid d1.3-ultra 0.91; Baseten bison-1 0.73 | 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">117</span>; Section 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">118</span> | "Across experiments, 138 assessments (≈10%) were rejected and not included in the experiments." / "Across experiments, 138 assessments (≈10%) were rejected and not included in the experiments." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-5e__opus.jpg|image]] |
| S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.48; Liquid d1.3-ultra 0.35; Baseten bison-1 0.73 | 4 Research Questions & Experiments; PDF p. 5<span class="cite" data-cite="printed p. 956">119</span>; Section 4, Q1; PDF p. 5<span class="cite" data-cite="printed p. 956">120</span> | "We test the 220M, 770M, 3B, and 11B versions of T5 and the 350M, 1.3B, 6.7B, and 175B versions of GPT-3 (also known as Ada, Babbage, Curie, and Davinci in the OpenAI APIrespectively)." / "We test the 220M, 770M, 3B, and 11B versions of T5 and the 350M, 1.3B, 6.7B, and 175B versions of GPT-3 (also known as Ada, Babbage, Curie, and Davinci in the OpenAI APIrespectively)." | none |
| S-29 | 6b: Development process | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.53; Liquid d1.3-ultra 0.56; Baseten bison-1 0.71 | 4 Research Questions & Experiments; PDF p. 7<span class="cite" data-cite="printed p. 958">121</span>; Section 4, Q5; PDF p. 7<span class="cite" data-cite="printed p. 958">122</span>; Section 4, Q5; see also Section 3.1, Paraphrase Generation; PDF p. 6<span class="cite" data-cite="printed p. 957">123</span> | "While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." / "While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." / "Additionally, we evaluate the largest versions of T5 and GPT-3 using few-shot prediction." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6b__sol.jpg|image]] |
| S-30 | 6c: Inference settings / prompting | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.85; Liquid d1.3-ultra 0.84; Baseten bison-1 0.73 | 3.1 Paraphrase Generation; PDF p. 3<span class="cite" data-cite="printed p. 954">124</span>; Section 3.1, Method; PDF p. 3<span class="cite" data-cite="printed p. 954">125</span> | "We provide the model with the maximum number of human paraphrased examples that fit its context window with a maximum of 2048 tokens total. For both models, we use their default configuration." / "We provide the model with the maximum number of human paraphrased examples that fit its context window with a maximum of 2048 tokens total. For both models, we use their default configuration." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6c__opus.jpg|image]] |
| S-31 | 6d: Output | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.56; Liquid d1.3-ultra 0.71; Baseten bison-1 0.53 | 3.1 Paraphrase Generation; PDF p. 4<span class="cite" data-cite="printed p. 955">126</span>; Section 3.1, Table 2; PDF p. 4<span class="cite" data-cite="printed p. 955">127</span> | "In this paper, we choose generated candidates that maximize their semantic similarity against their original counterparts while minimizing their countbased similarity." / "Table 2: Example of generating paraphrased plagiarism with few-shot learning. As input the model receives a prompt and human paraphrase example pairs . After inserting the to-be-paraphrased sentence , the model then generates a paraphrased version as the output." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6d__opus.jpg|image]] |
| S-32 | 6e: Classification thresholds | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.58; Liquid d1.3-ultra 0.44; Baseten bison-1 0.75 | 4 Research Questions & Experiments; PDF p. 7<span class="cite" data-cite="printed p. 958">128</span>; Section 4, Q5; PDF p. 7<span class="cite" data-cite="printed p. 958">129</span> | "For PlagScan, we assume positive examples when the text-match is greater than 50%." / "For PlagScan, we assume positive examples when the text-match is greater than 50%." / "For PlagScan, we assume positive examples when the text-match is greater than 50%." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6e__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-6e__sol.jpg|image]] |
| S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.87; Liquid d1.3-ultra 0.80; Baseten bison-1 0.87 | 4 Research Questions & Experiments; PDF p. 5<span class="cite" data-cite="printed p. 956">130</span>; Section 3.1, Candidate Selection; PDF p. 3<span class="cite" data-cite="printed p. 954">131</span> | "Table 4 shows the mean human accuracy (i.e., the ratio of correct assignments to non-neutral assignments per participant) in detecting machineparaphrased text." / "The quality of paraphrases is typically evaluated using three dimensions of quality (i.e., clarity, coherence, and fluency), where high-quality paraphrases are those with high semantic similarity and high lexical and syntactic diversity (McCarthy et al., 2009; Zhou and Bhat, 2021)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7a__opus.jpg|image]] |
| S-34 | 7b: Relevance to downstream use | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.63; Liquid d1.3-ultra 0.58; Baseten bison-1 0.59 | 3.1 Paraphrase Generation; PDF p. 3<span class="cite" data-cite="printed p. 954">132</span>; Section 3.1, Candidate Selection; PDF p. 3<span class="cite" data-cite="printed p. 954">133</span>; Section 3.1, Candidate Selection; see also Section 4, Q5; PDF p. 4<span class="cite" data-cite="printed p. 955">134</span> | "The quality of paraphrases is typically evaluated using three dimensions of quality (i.e., clarity, coherence, and fluency), where high-quality paraphrases are those with high semantic similarity and high lexical and syntactic diversity (McCarthy et al., 2009; Zhou and Bhat, 2021)." / "Paraphrases that are similar to their source are of limited value as they have repetitive patterns, while those with high linguistic diversity often make models more robust (Qian et al., 2019)." / "We select the Pareto-optimal candidate that minimizes ROUGE-L and BLEU (i.e., penalizing the exact usage of words compared to the original version) and maximizes BERTScore (Zhang et al., 2019) and BARTScore(Yuan et al., 2021) (i.e., encouraging a similar meaning compared to the original version)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7b__opus.jpg|image]] |
| S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.38; Liquid d1.3-ultra 0.70; Baseten bison-1 0.68 | 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">135</span>; Appendix A.3; PDF p. 12<span class="cite" data-cite="printed p. 963">136</span> | "In the first part of the human study (Q2 in Section 4), 50 participants are provided with a mutually exclusive choice of whether a text was machineparaphrased or original and a text field to justify their reasoning." / "Question: Do you think the above example was machine-paraphrased (which means a machine rewrote some human-authored text) then choose “machine-paraphrased”. If you think a human wrote the example, please choose “original”. If you cannot assign the example to either category, please choose “I don’t know”." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7c__opus.jpg|image]] |
| S-36 | 7d: Subjective interpretation | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.40; Liquid d1.3-ultra 0.38; Baseten bison-1 0.71 | 4 Research Questions & Experiments; PDF p. 6<span class="cite" data-cite="printed p. 957">137</span>; Section 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">138</span> | "As quality assessments are challenging to evaluate, we increased the requirements for participants. We asked the second group of 50 participants that required to have a higher education degree (bachelor’s, master’s, or Ph.D. degree)." / "We excluded evaluators’ assessments if their explanations were directly copied text from the task (> 90% text match), did not match their classification, or were short, vague, or otherwise non-interpretable." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7d__opus.jpg|image]] |
| S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.86; Liquid d1.3-ultra 0.65; Baseten bison-1 0.99 | 4 Research Questions & Experiments; PDF p. 6<span class="cite" data-cite="printed p. 957">139</span>; Section 4, Q5; PDF p. 6<span class="cite" data-cite="printed p. 957">140</span> | "To test the detection performance of automated plagiarism detection solutions, we evaluate five methods and compare them to random guesses and a human baseline." / "To test the detection performance of automated plagiarism detection solutions, we evaluate five methods and compare them to random guesses and a human baseline." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-7e__opus.jpg|image]] |
| S-38 | 8a: Annotation guidelines | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.60; Liquid d1.3-ultra 0.72; Baseten bison-1 0.80 | Appendix A.3 Details on Questions; PDF p. 12<span class="cite" data-cite="printed p. 963">141</span>; Appendix A.3; PDF p. 12<span class="cite" data-cite="printed p. 963">142</span> | "For the experiments in Q4, participants were given the following three instructions with the option to rate on a scale from one to five." / "Instruction 1: The first question is about fluency, which refers to the ability to write grammatically correctly and clearly. Does it sound like a native speaker wrote it (high rating), or does it sound like someone who just learned English (low rating)?" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-8a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-8a__opus.jpg|image]] |
| S-39 | 8b: Annotators + IAA | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.45; Liquid d1.3-ultra 0.51; Baseten bison-1 0.65 | Appendix A.2 Agreement; PDF p. 11<span class="cite" data-cite="printed p. 962">143</span>; Appendix A.2; PDF p. 11<span class="cite" data-cite="printed p. 962">144</span> | "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84. The inter-annotator agreement of the five experts in Q4 was κ = 0.66 and for the remaining 50 participants in Q4 it was κ = 0.79." / "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-8b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-8b__opus.jpg|image]] |
| S-40 | 8c: Annotator background | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.82; Liquid d1.3-ultra 0.81; Baseten bison-1 0.94 | Appendix A.1 Demographic Information of Participants; PDF p. 11<span class="cite" data-cite="printed p. 962">145</span>; Section 4, Q4; PDF p. 6<span class="cite" data-cite="printed p. 957">146</span> | "Education & First Language: Most participants from Q4 had a bachelor’s degree (68%). The remainder had a master’s degree (24%) or Ph.D. degree (8%)." / "We also asked additional five experts that have published at least two peer-reviews papers on plagiarism detection in the last five years." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-8c__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-8c__opus.jpg|image]] |
| S-41 | 9a: Prompt design | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.55; Liquid d1.3-ultra 0.62; Baseten bison-1 0.84 | 3.1 Paraphrase Generation; PDF p. 3<span class="cite" data-cite="printed p. 954">147</span>; Section 3.1, Method; PDF p. 3<span class="cite" data-cite="printed p. 954">148</span> | "Instead of manually engineering suitable prompts for the task, we use AutoPrompt (Shin et al., 2020) to determine task instructions based on the model’s gradients. As suggested by the authors, we place the predict-token at the end of our prompt. One example of a generated prompt was “Rephrase the following sentence.”" / "Instead of manually engineering suitable prompts for the task, we use AutoPrompt (Shin et al., 2020) to determine task instructions based on the model’s gradients." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-9a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-9a__opus.jpg|image]] |
| S-42 | 9b: Prompt-development data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.41; Liquid d1.3-ultra 0.66; Baseten bison-1 0.47 | 3.1 Paraphrase Generation; Section 3.1, Dataset Creation; PDF p. 4<span class="cite" data-cite="printed p. 955">149</span>; Section 3.1, Dataset Creation; see also Section 4, Q1 and Q3; PDF p. 4<span class="cite" data-cite="printed p. 955">150</span> | "As human-authored examples, we sample equally from two of the most popular paraphrase datasets, i.e., P4P and PPDB 2.0 (Zhou and Bhat, 2021)." / "As human-authored examples, we sample equally from two of the most popular paraphrase datasets, i.e., P4P and PPDB 2.0 (Zhou and Bhat, 2021)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-9b__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-9b__sol.jpg|image]] |
| S-43 | 10: Summarization | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | 3 Methodology | Neon and Opus both rate this not-applicable. | none |
| S-44 | 11: Instruction tuning / alignment | Not applicable | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 0.50; Perplexity Decider 1.3 0.47; Liquid d1.3-ultra 0.81; Baseten bison-1 0.62 | 4 Research Questions & Experiments; PDF p. 7<span class="cite" data-cite="printed p. 958">151</span> | "While detection results on large autoregressive paraphrasing seem low, models were not explicitly trained on the task and are predicted based on previous fine-tuning on other data (upper part) or not fine-tuning (lower part)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-11__neon.jpg|image]] |
| S-45 | 12: Compute | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-46 | 13: Ethical approval | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | Ethics Statement | Neon and Opus both rate this not-reported. | none |
| S-47 | 14a: Funding | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-48 | 14b: Conflicts of interest | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-51 | 14e: Data availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.50; Liquid d1.3-ultra 0.27 | Abstract, footnote 1; PDF p. 1<span class="cite" data-cite="printed p. 952">152</span>; Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">153</span> | "We make our code, data, and findings publicly available for research purposes." / "We make our code, data, and findings publicly available for research purposes." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-14e__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-14e__opus.jpg|image]] |
| S-52 | 14f: Code availability | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.00; Perplexity Decider 1.3 0.34; Liquid d1.3-ultra 0.27; Baseten bison-1 0.99 | Abstract, footnote 1; PDF p. 1<span class="cite" data-cite="printed p. 952">154</span>; Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">155</span> | "We make our code, data, and findings publicly available for research purposes." / "We make our code, data, and findings publicly available for research purposes." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-14f__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-14f__opus.jpg|image]] |
| S-53 | 15: Patient/public involvement | Not applicable | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | n/a | Whole paper | Neon and Opus both rate this not-applicable. | none |
| S-54 | 16a: Flow of data | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.73; Liquid d1.3-ultra 0.70; Baseten bison-1 0.62 | 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">156</span>; Section 3.2 Human Evaluation; PDF p. 4<span class="cite" data-cite="printed p. 955">157</span> | "For the first experiment, each participant evaluated five texts for five models resulting in 1,250 text evaluations. For the second experiment, each participant evaluated ten texts for three parameters, totaling 1,340 text evaluations." / "For the first experiment, each participant evaluated five texts for five models resulting in 1,250 text evaluations." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-16a__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-16a__opus.jpg|image]] |
| S-55 | 16b: Characteristics | Fully | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.85; Baseten bison-1 0.97 | Appendix A.1 Demographic Information of Participants; PDF p. 11<span class="cite" data-cite="printed p. 962">158</span>; Appendix A.1, Figure 2; PDF p. 11<span class="cite" data-cite="printed p. 962">159</span> | "Age & Gender: Participants were 24 years old on average (18 - 41). There was no significant difference in age between men and women with a two-sided T-Test (p=0.87). Figure 2 shows age distribution by gender. The majority of participants were younger than 25 years old." / "Participants were 24 years old on average (18 - 41)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-16b__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-16b__opus.jpg|image]] |
| S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | n/a | 3 Methodology | Neon and Opus both rate this not-reported. | none |
| S-57 | 16d: N per analysis | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.33; Baseten bison-1 0.89 | 4 Research Questions & Experiments; PDF p. 5<span class="cite" data-cite="printed p. 956">160</span>; Section 4, Q2; PDF p. 5<span class="cite" data-cite="printed p. 956">161</span> | "As examples, we sampled 30 machine-generated paragraphs for each model and their corresponding 30 original texts with an equal weighting between the three sources (Wikipedia, arXiv, and student theses)." / "As examples, we sampled 30 machine-generated paragraphs for each model and their corresponding 30 original texts with an equal weighting between the three sources (Wikipedia, arXiv, and student theses)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-16d__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/tripod-16d__opus.jpg|image]] |
| S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high); Claude Opus 5.5 (high) | n/a | Whole paper | Neon and Opus both rate this not-reported. | none |
| S-59 | Ablation Experiment(s) | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.67; Liquid d1.3-ultra 0.82 | Introduction; PDF p. 2<span class="cite" data-cite="printed p. 953">162</span>; Section 4 (Q1), Figure 1; PDF p. 5<span class="cite" data-cite="printed p. 956">163</span> | "With the increasing number of parameters, both models’ semantic similarity scores (BERTScore, BARTScore) also rise. T5 shows the highest increase when extending the model from 3 billion parameters to 11 billion." / "We test different configurations of model size, training schemes, and selection criteria for generating paraphrases." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/ablation-experiments__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/ablation-experiments__opus.jpg|image]] |
| S-60 | Uncertainty Intervals | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.38; Liquid d1.3-ultra 0.39 | Research Questions & Experiments, Table 4; PDF p. 7<span class="cite" data-cite="printed p. 958">164</span>; Section 4 (Q2), Table 4; PDF p. 7<span class="cite" data-cite="printed p. 958">165</span> | "GPT-3 175B 53% 49%–55% 19.2 (1e-34) 7.2%" / "Mean accuracy 95% Confidence Interval (low, hi) t compared to control (p-value)" | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/confidence-intervals__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/confidence-intervals__opus.jpg|image]] |
| S-61 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 0.67; Perplexity Decider 1.3 0.64; Liquid d1.3-ultra 0.78; Baseten bison-1 0.32 | Appendix A.2 Agreement; PDF p. 11<span class="cite" data-cite="printed p. 962">166</span>; Appendix A.2, Agreement; PDF p. 11<span class="cite" data-cite="printed p. 962">167</span>; Appendix A.2; PDF p. 11<span class="cite" data-cite="printed p. 962">168</span> | "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." / "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." / "The inter-annotator agreement according to Fleiss Kappa (Fleiss and Cohen, 1973) of participants for Q2 was κ = 0.84." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/chance-corrected-metrics__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/chance-corrected-metrics__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/chance-corrected-metrics__sol.jpg|image]] |
| S-62 | Study Type | Exploratory | Gemini 4 Neon (high); Claude Opus 5.5 (high) | Perplexity Decider 1.3 0.92; Liquid d1.3-ultra 0.85; Baseten bison-1 0.92 | Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">169</span>; Epilogue, Future Work; PDF p. 8<span class="cite" data-cite="printed p. 959">170</span> | "This work explores T5 and GPT-3 for machine-paraphrase generation on scientific articles from arXiv, student theses, and Wikipedia." / "This study is an initial step toward understanding how large language models can foster illicit activities in the scientific domain." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/study-type__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/study-type__opus.jpg|image]] |
| S-63 | Effect size | Partial | Gemini 4 Neon (medium); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.46; Liquid d1.3-ultra 0.63; Baseten bison-1 0.28 | Research Questions & Experiments, Q2; PDF p. 6<span class="cite" data-cite="printed p. 957">171</span>; Section 4, Q2; see also Table 4; PDF p. 6<span class="cite" data-cite="printed p. 957">172</span>; Section 4, Tables 4-6 | "In contrast, human accuracy at detecting paraphrases produced by autoencoding models was significantly lower, ranging from 61% to 71%" / "Plagiarism cases generated by large autoregressive models were usually hardly above chance (53% for GPT-3 and 56% for T5)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/effect-size__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/effect-size__sol.jpg|image]] |
| S-64 | Exact p-values | Partial | Gemini 4 Neon (high); Claude Opus 5.5 (high) | GPT-6.2 Sol 0.75; Perplexity Decider 1.3 0.31; Liquid d1.3-ultra 0.74; Baseten bison-1 0.44 | Research Questions & Experiments, Table 6; PDF p. 8<span class="cite" data-cite="printed p. 959">173</span>; Section 4 (Q2), Table 4; PDF p. 7<span class="cite" data-cite="printed p. 958">174</span> | "GPT-3 175B 53% 49%–55% 19.2 (1e-34) 7.2%" / "Results are statistically significant using random and permutation tests (Dror et al., 2018) with p < 0.05." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/exact-p-values__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/exact-p-values__opus.jpg|image]] |
| S-65 | Hype/spin | Partial | Gemini 4 Neon (low); Claude Opus 5.5 (medium); GPT-6.2 Sol (missing) | GPT-6.2 Sol 1.00; Perplexity Decider 1.3 0.49; Liquid d1.3-ultra 0.58; Baseten bison-1 0.38 | Abstract; PDF p. 1<span class="cite" data-cite="printed p. 952">175</span>; Abstract; compare Table 5 on PDF p. 7; PDF p. 1<span class="cite" data-cite="printed p. 952">176</span> | "Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)." / "Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)." / "Human experts rate the quality of paraphrases generated by GPT-3 as high as original texts (clarity 4.0/5, fluency 4.2/5, coherence 3.8/5)." | [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/spin__neon.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/spin__opus.jpg|image]] [[pipeline/provenance/quality-signal-screenshots/wahleHowLargeLanguage2022/spin__sol.jpg|image]] |

</details>


<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value | Source |
| --- | --- | --- |
| `dg_type` | Source | template |
| `status` | test, not validated | write_src.py |
| `cssclasses` | src-page |  |
| `displayTitle` | Wahle et al. 2022 - How Large Language Models Are Transforming Machine-Paraphrased Plagiarism |  |
| `keywords` | not available | not extracted by the pipeline yet |
| `rating` | not rated | set by JP after review |
| `tags` | dg/source; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/partial; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial | quality-signals export (signal tag plus rating) |
| `doi` | 10.18653/v1/2022.emnlp-main.62 | citekey_resolver.py (generated) |
| `license` | not available | link check in the provenance store |
| `license_source` | not available | n/a |
| `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
| `citationCount` | 114 | OpenAlex, provenance store |
| `citationCountSource` | OpenAlex | n/a |
| `predatoryPublisherFlag` | not available | not checked |
| `critiqueStatus` | not available | not checked |
| `authors` | Jan Philip Wahle; Terry Ruas; Frederic Kirstein; Bela Gipp | extraction (picost) |
| `authorTrackRecord` | OpenAlex lists no retracted research works for the 4 authors with an OpenAlex id. | OpenAlex, provenance store |
| `pubType` | conference-paper | provenance store |
| `selfCitationRate` | 0.132 | provenance store |
| `selfCitationChecked` | 5 of 38 references had author metadata sharing an author | provenance store |
| `doajListed` | True | DOAJ, provenance store |
| `pubpeerCommentCount` | 0 | PubPeer, provenance store |
| `crossNodeChecked` | not available | needs the cross-node check |
| `crossNodeCorroborated` | not available | needs the cross-node check |
| `nameConsistency` | not available | not checked |
| `nameConsistencyNote` | not available | n/a |
| `apaTitle` | How Large Language Models are Transforming Machine-Paraphrased Plagiarism | extraction (picost) |
| `apaContainer` | Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing | extraction (picost) |
| `apaYear` | 2022 | extraction (picost) |
| `apaVolume` | not available | needs the Crossref record |
| `apaArticleNumber` | not available | needs the Crossref record |
| `apaLandingUrl` | https://doi.org/10.18653/v1/2022.emnlp-main.62 | built from the DOI |
| `apaAuthors` | Jan Philip Wahle; Terry Ruas; Frederic Kirstein; Bela Gipp | extraction (picost) |
| `peerReviewStatus` | not available | provenance store |
| `peerReviewNote` | Published as conference-paper in Conference on Empirical Methods in Natural Language Processing (EMNLP) (2022), a venue of type conference in OpenAlex. | provenance store |
| `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 | call log of the run |
| `curatedWithModelDate` | 2026-12-06 | call log of the run |
| `citekey` | wahleHowLargeLanguage2022 | vault |
| `nodeTypeId` | node_WloBZlAOaEodMKQ82S_Dn | Discourse Graph node type of Source pages |
| `nodeInstanceId` | 01a24d11-f719-785f-bee7-30abaa751620 | new time-ordered id (UUID 7) on first write, kept on every rewrite |
| `title` | How Large Language Models are Transforming Machine-Paraphrased Plagiarism |  |
| `venue` | Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing |  |
| `written_by` | GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch) |  |
| `prompt` | src-write-v3 |  |
| `judged_by` | Gemini 4 Neon (gemini-4-neon, medium effort, batch) |  |
| `run_id` | 2026-12-05_o1b-m3 |  |
| `checked_by` | write_src.py checks only; no human has read this page |  |

</details>


<details class="provenance-quiet">
<summary>AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5, Claude Opus 5.5 · 2026-12-06 · not yet human-checked</summary>

| Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon | rated the two tables | extracted findings from the PDF, checked node details, fixed low-scoring EVDs, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-12-06 | draft-nodes-v6<br>evd-fix-v1<br>pirdot-v1<br>rate-signals-v3 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; decision models rescore; quote found in PDF by script; verifier models score it |
| GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-12-06 | draft-nodes-v6<br>quote-check-v1<br>recheck-v3<br>src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Evidence bullets |
| Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-12-06 | adjudicate-v2<br>draft-nodes-v6<br>link-reasons-v1<br>link-stance-v2<br>que-tier-v2<br>src-pirdot-v1<br>src-sample-v1<br>src-tools-v1 | high, low, medium | not yet human-checked | person spot-checks |
| Claude Opus 5.5 | rated the two tables | rated quality signals and TRIPOD items | `claude-opus-5-5`, 2026-12-06 | link-check-new-v1<br>link-check-v1<br>rate-signals-v3 | high, medium | not yet human-checked | quote found in PDF by script; verifier models score it |
| Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |

Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.

</details>
