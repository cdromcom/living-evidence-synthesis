---
dg_type: Source
status: test, not validated
citekey: sarolAssessingCitationIntegrity2024
title: "Assessing citation integrity in biomedical publications: corpus annotation and NLP models"
authors: "Maria Janina Sarol, Shufan Ming, Shruthan Radhakrishna, Jodi Schneider, Halil Kilicoglu"
year: "2024"
venue: "Bioinformatics"
doi: 10.1093/bioinformatics/btae420
written_by: GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)
prompt: src-write-v3
judged_by: Gemini 4 Neon (gemini-4-neon, medium effort, batch)
run_id: 2026-11-27_batch02
checked_by: write_src.py checks only; no human has read this page
---

> [!warning] Test page, not validated. 28 item(s) are flagged for a human to examine in `sarolAssessingCitationIntegrity2024.audit.json`. No person has read this page.

> [!info]- Properties
>
> | Property | Value | Source |
> | --- | --- | --- |
> | `dg_type` | Source | template |
> | `status` | test, not validated | write_src.py |
> | `keywords` | not available | not extracted by the pipeline yet |
> | `rating` | not rated | set by JP after review |
> | `tags` | dg/source, appraisal/construct-validity/some-concerns, appraisal/internal-validity/some-concerns, appraisal/external-validity/some-concerns, appraisal/statistical-rigor/some-concerns, trust/reproducibility/some-concerns, rigor/baseline-adequacy/partial, rigor/human-baseline/partial, rigor/train-dev-test/partial, rigor/ablation-experiments/addressed, rigor/prompt-engineering/partial, rigor/confidence-intervals/not-addressed, rigor/chance-corrected-metrics/partial, rigor/multiple-comparisons/not-addressed, rigor/data-leakage/partial, rigor/statistical-power/not-addressed, rigor/study-type/exploratory, transparency/effect-size/partial, transparency/exact-p-values/partial, integrity/spin/addressed, top/study-registration/not-disclosed, top/study-protocol/not-disclosed, integrity/ethical-approval/not-applicable, integrity/funding-disclosure/disclosed, integrity/coi-disclosure/disclosed, top/code-check/partial, top/repository-check/addressed | quality-signals export (signal tag plus rating) |
> | `doi` | 10.1093/bioinformatics/btae420 | extraction (picost) |
> | `license` | not available | link check in the provenance store |
> | `license_source` | not available |  |
> | `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
> | `citationCount` | not available | OpenAlex, provenance store |
> | `citationCountSource` | not available |  |
> | `predatoryPublisherFlag` | not available | not checked |
> | `critiqueStatus` | not available | not checked |
> | `authors` | Maria Janina Sarol; Shufan Ming; Shruthan Radhakrishna; Jodi Schneider; Halil Kilicoglu | extraction (picost) |
> | `authorTrackRecord` | not available | OpenAlex, provenance store |
> | `pubType` | not available | provenance store |
> | `selfCitationRate` | not available | provenance store |
> | `selfCitationChecked` | not available | provenance store |
> | `doajListed` | not available | DOAJ, provenance store |
> | `pubpeerCommentCount` | not available | PubPeer, provenance store |
> | `crossNodeChecked` | not available | needs the cross-node check |
> | `crossNodeCorroborated` | not available | needs the cross-node check |
> | `nameConsistency` | not available | not checked |
> | `nameConsistencyNote` | not available |  |
> | `apaTitle` | Assessing citation integrity in biomedical publications: corpus annotation and NLP models | extraction (picost) |
> | `apaContainer` | Bioinformatics | extraction (picost) |
> | `apaYear` | 2024 | extraction (picost) |
> | `apaVolume` | not available | needs the Crossref record |
> | `apaArticleNumber` | not available | needs the Crossref record |
> | `apaLandingUrl` | https://doi.org/10.1093/bioinformatics/btae420 | built from the DOI |
> | `apaAuthors` | Maria Janina Sarol; Shufan Ming; Shruthan Radhakrishna; Jodi Schneider; Halil Kilicoglu | extraction (picost) |
> | `peerReviewStatus` | not available | provenance store |
> | `peerReviewNote` | not available | provenance store |
> | `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 | call log of the run |
> | `curatedWithModelDate` | 2026-11-28 | call log of the run |
> | `citekey` | sarolAssessingCitationIntegrity2024 | vault |
> | `nodeTypeId` | assigned when the page is written to the vault |  |
> | `nodeInstanceId` | assigned when the page is written to the vault |  |

> [!success] **Summary**
> Can natural language processing check whether biomedical research reports accurately describe the papers they cite, and can it do so at scale? The authors annotated citations and their supporting passages, then tested systems that retrieved evidence and judged citation accuracy against human labels. The authors favored a fine-tuned model over prompted GPT models for screening because it better detected citations that misrepresented their sources. GPT performed better at recognizing accurate citations, but the authors concluded that none of the tested systems was ready for routine screening. The retriever missed many relevant sentences, annotators often disagreed about evidence and accuracy, and the study excluded citations that depended on tables, figures, or supplementary material.


### ❓ Question

[[sysrev/dgraph/questions/QUE - How well can NLP models identify citation errors in biomedical research reports|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]] How well can natural language processing models spot citation errors in biomedical research reports?

[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]] How well can these models find inaccurate citations when checking many reports?

[[sysrev/dgraph/questions/QUE - How well can NLP models screen research reports for citation errors|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]] How well can these models screen research reports for citation errors?


### 🔬 Methods

- [[sysrev/dgraph/evidence/EVD - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed|EVD E-F13 - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed Central Open Access (3791 vs. 3420; 1.24 vs. 1.12 per citation; medians per report 27 citations and 22 citing reports).]] **Design.** The authors built a manually annotated biomedical citation corpus and used the human labels to benchmark natural language processing models.

- **Tools.**
  - **brat:** A tool for marking citation context and evidence in text.
  - **PubMedBERT:** A biomedical language model fine-tuned to identify which sentences belong to the citation context.
  - **BM25:** A keyword-based method for retrieving candidate evidence sentences (Section 2.5.2, p. 4).
  - **MonoT5:** A model that reorders candidate sentences by relevance (Section 2.5.2, p. 4).
  - **MultiVerS:** A claim verification model adapted to classify citation accuracy.
  - **GPT-3.5-turbo-0613:** A generative large language model prompted with examples to judge citation accuracy (Section 2.5.4, p. 4).
  - **GPT-4:** A generative large language model tested on the same prompted classification task (Section 2.5.4, p. 4).

- **Sample.** The authors selected 100 highly cited reference articles from the PubMed Central Open Access Subset (Section 2.1, p. 2). They excluded cases requiring evidence from tables, figures, or supplementary material and annotated 3063 citation instances (Section 4.3, p. 7; Table 1, p. 5).

- **Procedure.**
  1. Randomly sample research reports from those that cite a selected reference article multiple times.
  2. Extract the paragraph containing the target citation marker.
  3. Mark the text that discusses the cited article.
  4. Locate relevant evidence in the cited article’s full text.
  5. Label the citation as accurate or assign a specific error category.
  6. Review and reconcile annotations across successive rounds.
  7. Compare context identification models with a baseline that selects only the sentence containing the citation.
  8. Retrieve and rerank candidate evidence sentences from the cited article.
  9. Test fine-tuned and prompted classifiers against the human labels for accurate, not accurate, and irrelevant citations.

**Table 1, p. 5.** Human citation labels before consolidation for modeling, selected rows.

| Label | Total | Percentage |
| --- | --- | --- |
| ACCURATE | 1863 | 60.82 |
| MAJOR | 552 | 18.02 |
| MINOR | 648 | 21.16 |
| Total errors | 1200 | 39.18 |
| Total | 3063 | 100 |


### 📊 Findings

- [[sysrev/dgraph/evidence/EVD - Fine-tuned PubMedBERT identified citation contexts in PMC-OA biomedical research reports but scored slightly below|EVD E-F1 - Fine-tuned PubMedBERT identified citation contexts in PMC-OA biomedical research reports but scored slightly below the baseline that selected only the citation sentence (F1 score 0.93 vs. 0.94).]] **The citation sentence beat fine-tuned PubMedBERT.** *Primary evidence.* Using only the citation sentence scored 0.94 F1, the harmonic mean of precision and recall, versus 0.93 for PubMedBERT (Table 2, p. 5). The baseline had higher precision, 1.00 versus 0.97, while both had 0.90 recall against human-marked context sentences (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo used 5-shot prompting to identify citation contexts in PMC-OA biomedical research reports but scored|EVD E-F2 - GPT-3.5-turbo used 5-shot prompting to identify citation contexts in PMC-OA biomedical research reports but scored below the baseline that selected only the citation sentence (F1 score 0.89 vs. 0.94).]] **Prompting did not improve context selection.** *Primary evidence.* Given 5 examples, GPT-3.5-turbo scored 0.89 F1 against human-marked citation context (Section 4.2, p. 6). The citation-sentence baseline scored 0.94 F1 on the same task (Table 2, p. 5).

- [[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of annotated context and citance alone (recall at 20 0.55 vs. 0.54 vs. 0.53; mean reciprocal rank 0.33 vs. 0.31 vs. 0.32).]] **Wider queries retrieved slightly more annotated evidence.** *Primary evidence, not yet confirmed by a human.* Recall, the share of annotated evidence retrieved, reached 0.55 at 20 sentences with full context, versus 0.54 with annotated context and 0.53 with the citation sentence alone (Table 3, p. 6). Mean reciprocal rank, which rewards finding the first relevant sentence sooner, was 0.33, 0.31, and 0.32, respectively (Table 3, p. 6).

- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title and abstract (F1 score 0.59 vs. 0.56; accurate 0.69 vs. 0.69; not accurate 0.43 vs. 0.38; irrelevant 0.42 vs. 0.20).]] **Top retrieval scores did not significantly improve.** *Primary evidence.* With 20 retrieved sentences, MultiVerS scored 0.59 micro-F1 and 0.52 macro-F1, versus 0.56 and 0.43 with title and abstract (Table 4, p. 6). Micro-F1 pools decisions, while macro-F1 weights classes equally. Class F1 was 0.69 versus 0.69 for accurate, 0.43 versus 0.38 for not accurate, and 0.42 versus 0.20 for irrelevant (Table 4, p. 6). McNemar’s test did not find a significant difference from the title-and-abstract baseline (Section 3.3.3, p. 5).

- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations (F1 score overall, accurate, not accurate, irrelevant 0.58, 0.69, 0.43, 0.37; 0.56, 0.67, 0.41, 0.36; 0.58, 0.69, 0.43, 0.38).]] **Smaller evidence sets yielded similar classification scores.** *Primary evidence.* With 5 and 10 retrieved sentences, MultiVerS scored 0.58 and 0.56 micro-F1, and 0.50 and 0.48 macro-F1, respectively (Table 4, p. 6). Adding annotated evidence during training to the top-20 setup produced 0.58 micro-F1 and 0.50 macro-F1, versus 0.59 and 0.52 without it (Table 4, p. 6).

- [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring higher overall than MultiVerS (F1 score 0.65 overall; 0.80 accurate; 0.09 not accurate; 0.48 irrelevant).]] **GPT-4 recognized accurate citations but missed errors.** *Primary evidence.* GPT-4 scored 0.65 micro-F1 and 0.45 macro-F1, versus 0.59 and 0.52 for the top-20 MultiVerS model (Table 4, p. 6). Compared with that model, GPT-4 scored higher on accurate and irrelevant citations, 0.80 versus 0.69 and 0.48 versus 0.42 F1, respectively (Table 4, p. 6). On not accurate citations, GPT-4 scored 0.09 F1 versus 0.43 for MultiVerS (Table 4, p. 6). McNemar’s test found differences from baseline and top-20 MultiVerS at p ≤ .001 and p ≤ .05, respectively (Section 3.3.3, p. 6).

- [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ significantly from MultiVerS (F1 score 0.57 overall; 0.73 accurate; 0.05 not accurate; 0.34 irrelevant).]] **GPT-3.5-turbo seldom identified the not accurate class.** *Primary evidence, not yet confirmed by a human.* GPT-3.5-turbo scored 0.57 micro-F1 and 0.38 macro-F1, versus 0.56 and 0.43 for title-and-abstract MultiVerS (Table 4, p. 6). Its not accurate F1 was 0.05 versus 0.38 for that baseline (Table 4, p. 6). McNemar’s test did not find significant differences from the MultiVerS models (Section 3.3.3, p. 6).

- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations better with gold evidence than top-20 retrieval, and improved with added gold|EVD E-F8 - MultiVerS checked biomedical citations better with gold evidence than top-20 retrieval, and improved with added gold context (F1 score, overall 0.75 to 0.78; accurate 0.79 to 0.80; not accurate 0.52 to 0.57; irrelevant 0.93 to 0.96).]] **Human-selected evidence improved citation classification.** *Secondary evidence.* With human-marked evidence, MultiVerS scored 0.73 micro-F1 and 0.75 macro-F1, versus 0.59 and 0.52 with the top 20 retrieved sentences (Table 4, p. 6). Adding human-marked citation context raised those scores further to 0.75 and 0.78, respectively (Table 4, p. 6).

- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations more accurately when its top-20 retriever found at least one human-annotated|EVD E-F9 - MultiVerS checked biomedical citations more accurately when its top-20 retriever found at least one human-annotated evidence sentence than when it found none (accuracy 63% vs. 51%).]] **Predictions improved when retrieval found marked evidence.** *Secondary evidence.* MultiVerS classified 63% of citations correctly when retrieval found at least one human-marked evidence sentence, versus 51% when it found none (Section 4.2, p. 7). Both groups were scored against human citation accuracy labels.

- [[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical|EVD E-F10 - Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical research reports (Cohen's kappa context 0.96; evidence 0.20 to 0.37; accuracy 0.18 to 0.31 from phase one to two).]] **Annotators agreed most on citation context.** *Secondary evidence.* Sentence-level citation context agreement between annotators reached 0.96 Cohen’s kappa, a measure of agreement beyond chance (Section 3.2, p. 5). From the first to the second phase, annotator agreement rose from 0.20 to 0.37 for evidence sentences and from 0.18 to 0.31 for citation accuracy labels (Section 3.2, p. 5).

- [[sysrev/dgraph/evidence/EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in|EVD E-F11 - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in PubMed Central Open Access (1200 errors, 39.18% vs. 1863 accurate, 60.82%; 552 major, 18.02%; 648 minor, 21.16%).]] **Accurate citations outnumbered citations with errors.** *Secondary evidence.* Annotators marked 1863 citations accurate, or 60.82%, versus 1200 with errors, or 39.18% (Table 1, p. 5). Minor errors accounted for 648 citations, or 21.16%, versus 552 major errors, or 18.02% (Table 1, p. 5).

- [[sysrev/dgraph/evidence/EVD - Human raters classified major and minor errors across 3063 PubMed Central Open Access biomedical citations (major 92|EVD E-F12 - Human raters classified major and minor errors across 3063 PubMed Central Open Access biomedical citations (major 92 contradict, 243 not substantiate, 217 irrelevant; minor 38 misquote, 111 oversimplify, 82 indirect, 417 etiquette).]] **Ambiguous citation style was the largest error category.** *Tertiary evidence.* Among minor errors, annotators counted 417 etiquette cases, compared with 111 oversimplifications, 82 indirect citations, and 38 misquotes (Table 1, p. 5). Among major errors, 243 citations did not substantiate the claim, versus 217 irrelevant citations and 92 contradictions (Table 1, p. 5).

- [[sysrev/dgraph/evidence/EVD - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed|EVD E-F13 - Raters counted more evidence than context sentences for 3063 citations to 100 biomedical research reports in PubMed Central Open Access (3791 vs. 3420; 1.24 vs. 1.12 per citation; medians per report 27 citations and 22 citing reports).]] **Annotations marked more evidence than context sentences.** *Tertiary evidence.* Annotators marked 3791 evidence sentences versus 3420 citation context sentences (Section 3.1, p. 5). The median reference article had 27 annotated citations from 22 citing articles (Section 3.1, p. 5).

- [[sysrev/dgraph/evidence/EVD - In citations to 100 biomedical research reports in PubMed Central Open Access, minor and major citation errors|EVD E-F14 - In citations to 100 biomedical research reports in PubMed Central Open Access, minor and major citation errors differed significantly in frequency per report (Student's t-test, p = 0.0085).]] **Minor errors occurred more often than major errors.** *Tertiary evidence.* Annotators counted 648 minor errors versus 552 major errors across the corpus (Table 1, p. 5). Student’s t-test found a significant per-paper difference between minor and major errors, p = .0085 (Section 3.1, p. 5).

- [[sysrev/dgraph/evidence/EVD - Biomedical reviews in PubMed Central Open Access had a slightly lower citation error rate than original research|EVD E-F15 - Biomedical reviews in PubMed Central Open Access had a slightly lower citation error rate than original research reports, but not significantly so (mean error rate 0.37 vs. 0.4, p = 0.095; mean error types 0.52 vs. 0.54, both 0-4).]] **Citations to reviews showed no clear advantage.** *Tertiary evidence.* Citations to reviews had a mean error rate of 0.37 versus 0.4 for original research articles, a nonsignificant difference with p = .095 (Section 3.1, p. 5). Reviews averaged 0.52 error types per paper versus 0.54 for original research articles (Section 3.1, p. 5).


### 💡 Claim supported

- [[sysrev/dgraph/claims/CLM - The authors favored fine-tuned MultiVerS with the top 20 retrieved sentences because it performed best on the not|CLM C-C1 - The authors favored fine-tuned MultiVerS with the top 20 retrieved sentences because it performed best on the not accurate class and second best on the irrelevant class.]] The authors favored MultiVerS with the largest retrieved evidence set. It tied for best on not accurate citations and ranked second on irrelevant citations.

- [[sysrev/dgraph/claims/CLM - GPT-4 performed too poorly on the not accurate class for practical citation screening in the tested setup|CLM C-C2 - GPT-4 performed too poorly on the not accurate class for practical citation screening in the tested setup.]] GPT-4 recognized accurate citations well but performed too poorly on not accurate citations for practical screening in the tested setup.

- [[sysrev/dgraph/claims/CLM - MultiVerS classified citation accuracy better when it received human-annotated citation context as well as|CLM C-C3 - MultiVerS classified citation accuracy better when it received human-annotated citation context as well as human-annotated evidence, suggesting that more precise context selection could help.]] MultiVerS classified citations better when it received human-marked context as well as human-marked evidence. That result suggests that selecting more precise passages could help.

- [[sysrev/dgraph/claims/CLM - The tested NLP models were not yet accurate enough for routine citation screening|CLM C-C4 - The tested NLP models were not yet accurate enough for routine citation screening.]] The authors concluded that the tested models were not ready for routine citation screening. In practice, a flag should prompt human review rather than serve as a verdict.


### 🚧 Caveats

- [[sysrev/dgraph/caveats/CVT - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]] **Annotators often disagreed.** Annotators lacked topic-specific expertise, and agreement on evidence and citation accuracy remained fair. "Hiring annotators with specific expertise in the topic areas of the reference papers could have improved agreement" (p. 7)

- [[sysrev/dgraph/caveats/CVT - The study did not distinguish citations that mattered to the citing report from those included in passing|CVT V-V2 - The study did not distinguish citations that mattered to the citing report from those included in passing.]] **Citation importance went unmeasured.** The study did not separate claims central to the citing report from citations made in passing. "We did not consider whether or not a citation is significant for the citing article" (p. 7)

- [[sysrev/dgraph/caveats/CVT - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]] **Some evidence sources were excluded.** The benchmark omitted cases where the relevant evidence appeared outside the main text. "We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material" (p. 7)

- [[sysrev/dgraph/caveats/CVT - The model evaluation used only three broad classes rather than testing whether models could distinguish specific|CVT V-V4 - The model evaluation used only three broad classes rather than testing whether models could distinguish specific citation errors.]] **Models did not distinguish specific errors.** The evaluation grouped detailed annotation labels into broader classes. "We focused on a three-way classification, whereas our annotation consists of fine-grained labels." (p. 7)

- [[sysrev/dgraph/caveats/CVT - GPT-3.5-turbo and GPT-4 were tested with only the top five retrieved sentences and slight variations on one|CVT V-V5 - GPT-3.5-turbo and GPT-4 were tested with only the top five retrieved sentences and slight variations on one hand-written prompt.]] **The prompted models had limited inputs.** They received only the top five retrieved sentences (Section 3.3.3, p. 5). "However, we only experimented with slight variations on a manual prompt" (p. 7)

- [[sysrev/dgraph/caveats/CVT - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when|CVT V-V6 - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results.]] **Retrieval missed much of the annotated evidence.** With the citation sentence as the query, the top 20 results reached 0.53 recall against human-marked evidence (Table 3, p. 6). "we decided to use a pre-trained model for sentence retrieval" (p. 7)


### 📭 Not reported

- Training, validation, and test split sizes for the experiments.

- Citation accuracy precision and recall beyond the reported GPT-4 recall for accurate citations.

- Inference speed, runtime, and monetary or computing costs.

- The exact GPT-4 snapshot identifier.

- Quantitative results for the additional GPT-3.5-turbo fine-tuning and binary classification experiments.

- Exact McNemar test p-values.

- Dates of corpus collection, manual annotation, and experiments with the fine-tuned models and sentence retriever.

- Counts of review articles and original research articles in the reference set.

- The total number of unique citing articles.

---

## Quality appraisal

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
| **Sample Size Justification**: does the paper give any justification for the sample size it used? | 🔴 | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-11] |
| **Uncertainty Intervals**: are point estimates accompanied by an interval (confidence, prediction, credibility)? | 🔴 | Not addressed. Neon rates this not-addressed with high confidence (one rater). [S-12] |
| **Chance-Corrected Metrics**: does agreement or accuracy correct for chance? | 🟡 | Partial. *"Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated."* `p. 4` [S-13] |
| **Hype/spin**: are null or negative findings framed plainly? | 🟢 | Addressed. *"While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in ..."* `p. 7` [S-14] |
| **Statistical Accuracy**: do the paper's own reported numbers check out? | 🟢 | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. [S-15] |
| **Ablation Experiment(s)**: does the paper isolate a component's contribution? | 🟢 | Addressed. *"The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4."* `p. 5` [S-16] |
| **Code Quality**: does the released code follow FAIR-software practices? | 🟡 | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions ... [S-17] |
| **Data Quality**: is the released dataset FAIR? | 🟡 | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. [S-18] |

## TRIPOD-LLM reporting

> [!info] Reporting compliance mapped to the TRIPOD-LLM checklist (items 1 to 18). Item 17 (Performance) is reported per EVD. Each evidence cell ends with a key that opens its row under Evidence provenance.
> ✅ fully reported · ⚠️ partial or unclear · ❌ not reported · ➖ not applicable

| # | Item | ✓ | Evidence |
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
| Integrity | **AI Writing Check** | ➖ Not run | script (Pangram) | Pangram has not run for this paper. |
| Openness | **Registration** | ❌ Not reported | TRIPOD-LLM table, item 14d | Same value as TRIPOD-LLM item 14d [S-50] |
| Openness | **Protocol** | ❌ Not reported | TRIPOD-LLM table, item 14c | Same value as TRIPOD-LLM item 14c [S-49] |
| Openness | **Code Check** | ✅ Fully reported | TRIPOD-LLM table, item 14f | Same value as TRIPOD-LLM item 14f [S-52] |
| Openness | **Dataset check** | ✅ Fully reported | TRIPOD-LLM table, item 14e | Same value as TRIPOD-LLM item 14e [S-51] |
| Openness | **Code link live** | 🟢 Live | script: link opened now | https://github.com/ScienceNLP-Lab/Citation-Integrity live (HTTP 200) (checked 2026-11-28) |
| Openness | **Dataset link live** | 🟢 Live | script: link opened now | https://github.com/ScienceNLP-Lab/Citation-Integrity/ live (HTTP 200) (checked 2026-11-28) |
| Openness | **Registration or protocol link live** | ➖ No link in the paper | script: link opened now | No registration link was found in the main text (checked 2026-11-28). |
| Openness | **Code Quality** | 2 of 5 (howfairis) | script (howfairis) | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions ... |
| Openness | **Data Quality** | 3 of 5 (repository data check) | script (repository data check) | https://github.com/ScienceNLP-Lab/Citation-Integrity scores 3 of 5 on the repository data check: (1) open-format data files: yes (8 data files, 7 open format); (2) data description: yes; (3) licence: MIT; (4) release or tag: no; (5) archived with a DOI: no; (6) 8 data files, 22,671,652 bytes in total. |
| Statistics | **Statistical Accuracy** | 🟢 Nothing flagged | script (stat_checks) | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. |
| Summary | **Quality appraisal count** | 0 low, 9 medium, 2 high | script (counted from the A rows) | Rows copied from the Quality appraisal table with a risk or addressed value. |
| Summary | **TRIPOD-LLM compliance** | 69% (moderate) | script (counted from the TRIPOD-LLM table) | 21 fully, 8 partial, 7 not reported, 3 not applicable. |


---

### 🖼️ Grounding: tables and figures cited

> Grounding table (Table 1, p. 5): Distribution of citation accuracy labels.
> ![[sarolAssessingCitationIntegrity2024-src-table1-p5.png]]

> Grounding table (Table 2, p. 5): Model performance for citation context classification.
> ![[sarolAssessingCitationIntegrity2024-src-table2-p5.png]]

> Grounding table (Table 3, p. 6): Recall@k and MRR for evidence sentence retrieval using BM25 þ MonoT5 reranker.
> ![[sarolAssessingCitationIntegrity2024-src-table3-p6.png]]

> Grounding table (Table 4, p. 6): Citation accuracy classification with citance as context and various evidence sentence retrieval strategies.
> ![[sarolAssessingCitationIntegrity2024-src-table4-p6.png]]


> [!info]- Evidence provenance (what each key in the two tables above points to)
>
> | Key | Signal | Rating | Rated by (model, confidence) | Verified by (score 0 to 1) | Locator | Quote or scripted result | Screenshot |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | S-01 | Construct Validity | Some concerns | Gemini 4 Neon (medium) | GPT-6.2 Sol 0.00 · Perplexity Decider 1.3 0.22 · Liquid d1.2-ultra 0.54 | Results, Section 3.2; PDF p. 5 | "Agreement was lower on evidence sentence and accuracy la bel annotations, although the agreement improved in the sec ond phase to fair agreement levels (evidence sentence: 0.20 in the first phase to 0.37 in the second; accuracy labels: 0.18–0.31)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/construct-validity__neon.jpg|image]] |
> | S-02 | Internal Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.19 · Liquid d1.2-ultra 0.41 | Results, Section 3.3.3; PDF p. 5 | "GPT models use the top five sentences only, due to computational costs of longer evidence segments." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/internal-validity__neon.jpg|image]] |
> | S-03 | External Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.30 · Liquid d1.2-ultra 0.27 | Discussion, Section 4.3; PDF p. 7 | "We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/external-validity__neon.jpg|image]] |
> | S-04 | Statistical Conclusion Validity | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.11 · Liquid d1.2-ultra 0.46 | Materials and Methods, Section 2.6; PDF p. 5 | "We report standard evaluation metrics, precision, recall, and their harmonic mean, Fscore, for citation context identifica tion and accuracy classification tasks. For citation accuracy classification, we report both microand macro-averaged results. We assess whether the performance differences be tween the baseline MultiVerS model and the other models are statistically significant using McNemar’s test." | none |
> | S-05 | Reproducibility | Some concerns | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.63 · Liquid d1.2-ultra 0.56 | Materials and Methods, Section 2.5.4; PDF p. 5 | "The prompt template and an example are provided in the Supplementary Material. The models were evaluated in February, 2024." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/reproducibility__neon.jpg|image]] |
> | S-06 | Data Leakage | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.61 · Liquid d1.2-ultra 0.66 | Results, Section 3.3.3; PDF p. 5 | "In experiments using the top 20 sentences along with an notated evidence, annotated sentences are only used in training." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/data-leakage__neon.jpg|image]] |
> | S-07 | Baseline Adequacy | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.72 · Liquid d1.2-ultra 0.82 | Results, Section 3.3.3, Table 4; PDF p. 5 | "Using title and abstract as the evidence is considered the base line. In experiments using the top 20 sentences along with an notated evidence, annotated sentences are only used in training. GPT models use the top five sentences only, due to computational costs of longer evidence segments." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/baseline-adequacy__neon.jpg|image]] |
> | S-08 | Train/Dev/Test Hygiene | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.80 · Liquid d1.2-ultra 0.63 | Materials and Methods, Section 2.5.4; PDF p. 5 | "The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE and IRRELEVANT, and two for NOT_ACCURATE). The test case follows the demonstra tions." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/train-dev-test__neon.jpg|image]] |
> | S-09 | Multiple-Comparisons Correction | Not addressed | Gemini 4 Neon (high) | n/a | Materials and Methods, Section 2.6; Results, Section 3.3.3 | Neon rates this not-addressed with high confidence (one rater). | none |
> | S-10 | Human-Baseline Comparability | Partial | Gemini 4 Neon (low); GPT-6.2 Sol (medium) | Perplexity Decider 1.3 0.71 · Liquid d1.2-ultra 0.75 | Results, 3.2 Inter-annotator agreement; PDF p. 5; Results, Section 3.3, Tables 2–4 | "We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation (30 reference articles)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/human-baseline__sol.jpg|image]] |
> | S-11 | Statistical Power | Not addressed | Gemini 4 Neon (high) | n/a | Materials and Methods | Neon rates this not-addressed with high confidence (one rater). | none |
> | S-12 | Confidence Intervals | Not addressed | Gemini 4 Neon (high) | n/a | Results, Tables 2–4 | Neon rates this not-addressed with high confidence (one rater). | none |
> | S-13 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.39 · Liquid d1.2-ultra 0.57 | Materials and Methods, Section 2.4; PDF p. 4 | "Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/chance-corrected-metrics__neon.jpg|image]] |
> | S-14 | Hype/spin | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.62 · Liquid d1.2-ultra 0.82 | Conclusions, Section 5; PDF p. 7 | "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutiniz ing submitted manuscripts more effectively for citation integ rity errors." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/spin__neon.jpg|image]] |
> | S-15 | Statistical Accuracy | script result | script, no model | n/a |  | Examined 26 passages with 18 scripted checks; nothing to flag. This is not proof the numbers are right. | none |
> | S-16 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.07 · Liquid d1.2-ultra 0.51 | Results, Section 3.3.3, Table 4; PDF p. 5 | "The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/ablation-experiments__neon.jpg|image]] |
> | S-17 | Code Quality | script result | script, no model | n/a |  | https://github.com/ScienceNLP-Lab/Citation-Integrity meets 3 of 6 indicators (public, licence, archived, CITATION.cff, README instructions, release or tag): public, licence, readme_instructions. howfairis second opinion: 2 of 5. Checks: Code FAIR indicators (flag, GitHub API, Software Heritage, Zenodo, howfairis, 2026-11-28); Code repository (ok, GitHub API, Software Heritage, Zenodo, 2026-11-28) | none |
> | S-18 | Data Quality | script result | script, no model | n/a |  | Only GitHub-hosted data was found; FAIR-Checker was not run on a code repository. Checks: Data FAIR indicators (unavailable, FAIR-Checker, DataCite, 2026-11-28); Data repository (flag, DataCite, Zenodo, OSF, Hugging Face, Dryad, 2026-11-28) | none |
> | S-19 | 1: Title | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.78 · Liquid d1.2-ultra 0.56 | Title; PDF p. 1 | "Assessing citation integrity in biomedical publications: corpus annotation and NLP models" | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-1__neon.jpg|image]] |
> | S-20 | 3a: Background: context + rationale | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.96 · Liquid d1.2-ultra 0.84 | 1 Introduction; PDF p. 2 | "Citation integrity errors are difficult to detect, because they require the reader, editor, or peer reviewer to be very familiar with the cited article and be able to judge whether the cited information is consistent with the original text. Given that an article on average cites about 45 articles (Dai et al. 2021) and the judgment requires expertise, this is a challenging task. In this article, we pose the question of whether natural language processing (NLP) techniques can help address the problem of inaccurate citations in a scalable manner." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-3a__neon.jpg|image]] |
> | S-21 | 3b: Background: target population | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.85 · Liquid d1.2-ultra 0.55 | 5 Conclusions; PDF p. 7 | "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutiniz ing submitted manuscripts more effectively for citation integ rity errors." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-3b__neon.jpg|image]] |
> | S-22 | 4: Objectives | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.95 · Liquid d1.2-ultra 0.76 | 1 Introduction; PDF p. 2 | "In this study, we aim to address this gap by developing an annotated corpus and NLP models toward automating cita tion integrity screening." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-4__neon.jpg|image]] |
> | S-23 | 5a: Data sources | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.88 | 2.1 Data collection and processing; PDF p. 2 | "We collected 100 highly-cited research articles available in full text from the PubMed Central Open Access Subset (PMC-OA) to form our reference article set. To ensure a di verse set of articles, we searched PubMed for specific diseases (e.g. diabetes, COVID-19)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5a__neon.jpg|image]] |
> | S-24 | 5b: Data points + distribution | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.67 · Liquid d1.2-ultra 0.67 | 3.1 Corpus statistics, Table 1; PDF p. 5 | "A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5b__neon.jpg|image]] |
> | S-25 | 5c: Date range of data | Not reported | Gemini 4 Neon (high) | n/a | 2.1 Data collection and processing | Neon rates this not-reported with high confidence (one rater). | none |
> | S-26 | 5d: Pre-processing / quality checks | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.17 · Liquid d1.2-ultra 0.28 | 2.1 Data collection and processing; PDF p. 2 | "After full texts of the citing articles were retrieved from the PMC-OA subset, we employed the process used in OpCitance to locate the citation marker in the citing article. For annotation, we extracted the paragraph containing the ci tation marker and highlighted the citation marker of interest in the paragraph." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5d__neon.jpg|image]] |
> | S-27 | 5e: Missing / imbalanced data | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.64 · Liquid d1.2-ultra 0.67 | 4.3 Limitations; PDF p. 7 | "We excluded cases in which the relevant evidence was in tables/figures or in Supplementary Material, which is fairly common." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-5e__neon.jpg|image]] |
> | S-28 | 6a: LLM name + version | Partial | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.79 · Liquid d1.2-ultra 0.82 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 4 | "We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6a__neon.jpg|image]] |
> | S-29 | 6b: Development process | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.68 · Liquid d1.2-ultra 0.57 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 4 | "Generative large language models (LLMs) have been shown to be competitive for various NLP tasks when the task is specified by a natural language instruction (i.e. prompt) along with a few examples of the task (in-context learning) (Brown et al. 2020). Prompting the model to reason about the steps to arrive at a conclusion is shown to further improve perfor mance for complex reasoning tasks (Wei et al. 2022). We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6b__neon.jpg|image]] |
> | S-30 | 6c: Inference settings / prompting | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.96 · Liquid d1.2-ultra 0.90 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE and IRRELEVANT, and two for NOT_ACCURATE). The test case follows the demonstra tions. XML-like tags and markdown elements are used to dif ferentiate between the different parts of the prompt." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6c__neon.jpg|image]] |
> | S-31 | 6d: Output | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.66 · Liquid d1.2-ultra 0.78 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "to return a prediction (ACCURATE, NOT_ACCURATE, or IRRELEVANT) along with their reasoning for the prediction." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6d__neon.jpg|image]] |
> | S-32 | 6e: Classification thresholds | Not applicable | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.54 · Liquid d1.2-ultra 0.65 | 2.5.3 Citation accuracy classification using MultiVerS; PDF p. 4 | "The representation of the entire citation context and evidence sentences were then fed into a threeway classification head for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-6e__neon.jpg|image]] |
> | S-33 | 7a: Quality metrics | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.81 · Liquid d1.2-ultra 0.76 | 2.6 Model evaluation; PDF p. 5 | "We report standard evaluation metrics, precision, recall, and their harmonic mean, Fscore, for citation context identifica tion and accuracy classification tasks. For citation accuracy classification, we report both microand macro-averaged results." | none |
> | S-34 | 7b: Relevance to downstream use | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.58 · Liquid d1.2-ultra 0.80 | 4.2 NLP models; PDF p. 7 | "On the other hand, its performance on NOT_ACCURATE class is quite poor, which makes it unsuitable for practical use as this is arguably the most im portant label." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7b__neon.jpg|image]] |
> | S-35 | 7c: Outcome definition | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.71 · Liquid d1.2-ultra 0.70 | 2.5.3 Citation accuracy classification using MultiVerS; PDF p. 4 | "We consolidated our labels into the three categories used by MultiVerS. Specifically, we mapped the ACCURATE and INDIRECT labels to Support; CONTRADICT, NOT_SUBSTANTIATE, OVERSIMPLIFY, MISQUOTE, and ETIQUETTE to Refute; and IRRELEVANT to Not Enough Information." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7c__neon.jpg|image]] |
> | S-36 | 7d: Subjective interpretation | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.88 · Liquid d1.2-ultra 0.60 | 4.1 Annotation; PDF p. 6 | "Citation er ror categories presented further challenges. For example, OVERSIMPLIFY and NOT_SUBSTANTIATE can be viewed as related categories differing in severity, but some subjectiv ity is involved in distinguishing them. This challenge led us to use a simplified three-way categorization in NLP develop ment." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7d__neon.jpg|image]] |
> | S-37 | 7e: Comparison | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.81 · Liquid d1.2-ultra 0.67 | 3.3.3 Citation accuracy classification, Table 4; PDF p. 5 | "The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4. Using title and abstract as the evidence is considered the base line." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-7e__neon.jpg|image]] |
> | S-38 | 8a: Annotation guidelines | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.94 · Liquid d1.2-ultra 0.85 | 2.3 Corpus annotation; PDF p. 3 | "Initial annota tion guidelines were developed by the investigators, and they were extended and refined throughout the annotation pro cess. The guidelines, including screenshots from brat inter face, are provided in Supplementary Material." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-8a__neon.jpg|image]] |
> | S-39 | 8b: Annotators + IAA | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.11 · Liquid d1.2-ultra 0.22 | 3.2 Inter-annotator agreement; PDF p. 5 | "We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation (30 reference articles). We obtained high agreement on citation context annotation (κ 1⁄4 0.96), as expected, as the agreement was measured at the sentence level and in most cases, citation context sentences are simply the citances. Agreement was lower on evidence sentence and accuracy la bel annotations, although the agreement improved in the sec ond phase to fair agreement levels (evidence sentence: 0.20 in the first phase to 0.37 in the second; accuracy labels: 0.18–0.31)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-8b__neon.jpg|image]] |
> | S-40 | 8c: Annotator background | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.98 · Liquid d1.2-ultra 0.97 | 2.3 Corpus annotation; PDF p. 3 | "Annotators were graduate and undergraduate students in life sciences with experience in reading life sciences papers." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-8c__neon.jpg|image]] |
> | S-41 | 9a: Prompt design | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.74 · Liquid d1.2-ultra 0.79 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "XML-like tags and markdown elements are used to dif ferentiate between the different parts of the prompt. The prompt template and an example are provided in the Supplementary Material." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-9a__neon.jpg|image]] |
> | S-42 | 9b: Prompt-development data | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.49 · Liquid d1.2-ultra 0.62 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 5 | "The prompt consists of a detailed task instruction along with descriptions of three classes, which is followed by four demonstrations selected from the training set (one each for ACCURATE and IRRELEVANT, and two for NOT_ACCURATE). The test case follows the demonstra tions." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-9b__neon.jpg|image]] |
> | S-43 | 10: Summarization | Not applicable | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.97 · Liquid d1.2-ultra 0.90 | 2.5.4 In-context learning for citation accuracy classification; PDF p. 4 | "We evaluated two LLMs from OpenAI (GPT-3.5-turbo-0613 and GPT-4) for citation accuracy classification." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-10__neon.jpg|image]] |
> | S-44 | 11: Instruction tuning / alignment | Needs_human | Gemini 4 Neon (low); GPT-6.2 Sol (low) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.53 · Liquid d1.2-ultra 0.48 | 4.2 NLP models; PDF p. 7; Discussion, §4.2 NLP models | "We performed additional experiments (fine-tuning, binary task formulation) with GPT-3.5-turbo, which showed mixed results (the results in Supplementary Material)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-11__neon.jpg|image]] |
> | S-45 | 12: Compute | Not reported | Gemini 4 Neon (high) | n/a | 3.3.3 Citation accuracy classification | Neon rates this not-reported with high confidence (one rater). | none |
> | S-46 | 13: Ethical approval | Not reported | Gemini 4 Neon (high) | n/a | Declarations | Neon rates this not-reported with high confidence (one rater). | none |
> | S-47 | 14a: Funding | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 1.00 · Liquid d1.2-ultra 0.98 | Funding; PDF p. 8 | "This study was supported by the Office of Research Integrity (ORI) of the US Department of Health and Human Services (HHS) (grant number: ORIIR220073)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14a__neon.jpg|image]] |
> | S-48 | 14b: Conflicts of interest | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.94 · Liquid d1.2-ultra 0.89 | Conflict of interest; PDF p. 7 | "No competing interest is declared." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14b__neon.jpg|image]] |
> | S-49 | 14c: Protocol | Not reported | Gemini 4 Neon (high) | n/a | Declarations | Neon rates this not-reported with high confidence (one rater). | none |
> | S-50 | 14d: Registration | Not reported | Gemini 4 Neon (high) | n/a | Declarations | Neon rates this not-reported with high confidence (one rater). | none |
> | S-51 | 14e: Data availability | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.97 · Liquid d1.2-ultra 0.95 | Abstract, Availability and implementation; PDF p. 1 | "We make the corpus and the best-performing NLP model publicly available at https://github.com/ ScienceNLP-Lab/Citation-Integrity/." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14e__neon.jpg|image]] |
> | S-52 | 14f: Code availability | Fully | Gemini 4 Neon (medium) | Perplexity Decider 1.3 0.97 · Liquid d1.2-ultra 0.92 | Abstract, Availability and implementation; PDF p. 1 | "We make the corpus and the best-performing NLP model publicly available at https://github.com/ ScienceNLP-Lab/Citation-Integrity/." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-14f__neon.jpg|image]] |
> | S-53 | 15: Patient/public involvement | Not applicable | Gemini 4 Neon (medium) | n/a | 2.3 Corpus annotation | Neon rates this not-applicable with medium confidence (one rater). | none |
> | S-54 | 16a: Flow of data | Partial | Gemini 4 Neon (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.59 · Liquid d1.2-ultra 0.45 | 3.1 Corpus statistics; PDF p. 5 | "A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation). The median number of citations per reference arti cle was 27 (range: 11–74, IQR: 8.25). The median number of citing articles per reference article was 22 (range: 5–29, IQR: 6)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-16a__neon.jpg|image]] |
> | S-55 | 16b: Characteristics | Fully | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.76 · Liquid d1.2-ultra 0.68 | 3.1 Corpus statistics, Table 1; PDF p. 5 | "A total of 3063 citation instances corresponding 3420 cita tion context sentences and 3791 evidence sentences were an notated (1.12 context and 1.24 evidence sentences per citation). The median number of citations per reference arti cle was 27 (range: 11–74, IQR: 8.25). The median number of citing articles per reference article was 22 (range: 5–29, IQR: 6)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-16b__neon.jpg|image]] |
> | S-56 | 16c: Distribution comparison | Not reported | Gemini 4 Neon (high) | n/a | 3.1 Corpus statistics | Neon rates this not-reported with high confidence (one rater). | none |
> | S-57 | 16d: N per analysis | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.56 · Liquid d1.2-ultra 0.66 | 3.2 Inter-annotator agreement; PDF p. 5 | "We calculated average pairwise inter-annotator agreement using Cohen’s κ for citation context, evidence sentence, and citation accuracy annotations over the first two phases of an notation (30 reference articles)." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/tripod-16d__neon.jpg|image]] |
> | S-58 | 18: LLM updating | Not reported | Gemini 4 Neon (high) | n/a | 2.5.4 In-context learning for citation accuracy classification | Neon rates this not-reported with high confidence (one rater). | none |
> | S-59 | Ablation Experiment(s) | Addressed | Gemini 4 Neon (high) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.07 · Liquid d1.2-ultra 0.51 | Results, Section 3.3.3, Table 4; PDF p. 5 | "The results for MultiVerS-based end-to-end models using various evidence sentence retrieval strategies as well as the results with GPT-based approach are presented in Table 4." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/ablation-experiments__neon.jpg|image]] |
> | S-60 | Confidence Intervals | Not addressed | Gemini 4 Neon (high) | n/a | Results, Tables 2–4 | Neon rates this not-addressed with high confidence (one rater). | none |
> | S-61 | Chance-Corrected Metrics | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.39 · Liquid d1.2-ultra 0.57 | Materials and Methods, Section 2.4; PDF p. 4 | "Cohen’s kappa (κ) was used for all tasks, and the average pairwise agreement between annotators was calcu lated." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/chance-corrected-metrics__neon.jpg|image]] |
> | S-62 | Study Type | Exploratory | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.76 · Liquid d1.2-ultra 0.90 | Introduction, Section 1; PDF p. 2 | "In this article, we pose the question of whether natural language processing (NLP) techniques can help address the problem of inaccurate citations in a scalable manner." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/study-type__neon.jpg|image]] |
> | S-63 | Effect size | Partial | Gemini 4 Neon (medium) | GPT-6.2 Sol 1.00 · Perplexity Decider 1.3 0.45 · Liquid d1.2-ultra 0.63 | Discussion, Section 4.2; PDF p. 7 | "Using gold evidence sentences (oracle in Table 4) yields 14% and 23% points higher microand macro-F, respectively." | none |
> | S-64 | Exact p-values | Partial | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.52 · Liquid d1.2-ultra 0.51 | Results, Section 3.3.3; PDF p. 6 | "The performance differences between GPT-4 and the baseline MultiVerS and the best MultiVers model (top-20) were statistically significant (McNemar’s test: P≤:001 and P≤:05, respectively). The differences between GPT-3.5-turbo and the MultiverS models were not statisti cally significant." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/exact-p-values__neon.jpg|image]] |
> | S-65 | Hype/spin | Addressed | Gemini 4 Neon (high) | Perplexity Decider 1.3 0.62 · Liquid d1.2-ultra 0.82 | Conclusions, Section 5; PDF p. 7 | "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutiniz ing submitted manuscripts more effectively for citation integ rity errors." | [[pipeline/provenance/quality-signal-screenshots/sarolAssessingCitationIntegrity2024/spin__neon.jpg|image]] |


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | Gemini 4 Neon | judged the Findings bullets; rated the two tables | extracted findings from the PDF, checked node details, judged Findings bullets, rated quality signals and TRIPOD items | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4, picost-v7, rate-signals-v3, src-judge-v1 | high, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; verdicts are audit flags for a person; quote found in PDF by script; verifier models score it |
> | GPT-6.2 Sol | wrote the prose; rated the two tables | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page, rated quality signals and TRIPOD items | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4, quote-check-v1, rate-signals-v3, recheck-v2, src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Findings; quote found in PDF by script; verifier models score it |
> | Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 | adjudicate-v2, draft-nodes-v4 | high, medium | not yet human-checked | person spot-checks |
> | Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |
>
> Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.
