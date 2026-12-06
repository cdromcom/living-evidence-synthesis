---
dg_type: Source
status: test, not validated
citekey: Bougie-et-al-2024-Generative-Adversarial-Reviews
title: "Generative Adversarial Reviews: When LLMs Become the Critic"
authors: "Nicolas Bougie, Narimasa Watanabe"
year: "2024"
venue: "arXiv"
doi: 
written_by: GPT-6.2 Sol (gpt-6.2-sol, medium effort, batch)
prompt: src-write-v3
judged_by: Gemini 4 Neon (gemini-4-neon, medium effort, batch)
run_id: 2026-11-27_batch04
checked_by: write_src.py checks only; no human has read this page
---

> [!warning] Test page, not validated. 30 item(s) are flagged for a human to examine in `Bougie-et-al-2024-Generative-Adversarial-Reviews.audit.json`. No person has read this page.

> [!info]- Properties
>
> | Property | Value | Source |
> | --- | --- | --- |
> | `dg_type` | Source | template |
> | `status` | test, not validated | write_src.py |
> | `keywords` | not available | not extracted by the pipeline yet |
> | `rating` | not rated | set by JP after review |
> | `tags` | not available | quality-signals export (signal tag plus rating) |
> | `doi` | not available | extraction (picost) |
> | `license` | not available | link check in the provenance store |
> | `license_source` | not available |  |
> | `oa_status` | not available | needs the open-access lookup (oa_lookup.py) |
> | `citationCount` | not available | OpenAlex, provenance store |
> | `citationCountSource` | not available |  |
> | `predatoryPublisherFlag` | not available | not checked |
> | `critiqueStatus` | not available | not checked |
> | `authors` | Nicolas Bougie; Narimasa Watanabe | extraction (picost) |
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
> | `apaTitle` | Generative Adversarial Reviews: When LLMs Become the Critic | extraction (picost) |
> | `apaContainer` | arXiv | extraction (picost) |
> | `apaYear` | 2024 | extraction (picost) |
> | `apaVolume` | not available | needs the Crossref record |
> | `apaArticleNumber` | not available | needs the Crossref record |
> | `apaLandingUrl` | not available | built from the DOI |
> | `apaAuthors` | Nicolas Bougie; Narimasa Watanabe | extraction (picost) |
> | `peerReviewStatus` | not available | provenance store |
> | `peerReviewNote` | not available | provenance store |
> | `curatedWithModel` | Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 | call log of the run |
> | `curatedWithModelDate` | 2026-11-28 | call log of the run |
> | `citekey` | Bougie-et-al-2024-Generative-Adversarial-Reviews | vault |
> | `nodeTypeId` | assigned when the page is written to the vault |  |
> | `nodeInstanceId` | assigned when the page is written to the vault |  |

> [!success] **Summary**
> Bougie and Watanabe ask whether large language models can give useful peer feedback, predict conference decisions, and review better when assigned more expert roles. They tested a system that links each report’s claims to evidence, retrieves related reviews, and drafts and revises feedback before making an acceptance prediction. Human judges ranked its reviews slightly ahead of existing human reviews, and the system predicted acceptance better than the other automated reviewers tested. The authors recommend using it for early feedback, not to replace reviewers. The human benchmark for acceptance came from a separate study, the models may have seen benchmark reports during training, and the paper reports no direct fairness test.


### ❓ Question

- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q1 - How well can LLMs review research reports]] How well can large language models, or LLMs, review research reports?

- [[sysrev/dgraph/questions/QUE - How fair are peer reviews of research reports|QUE Q-Q2 - How fair are peer reviews of research reports]] How fair are peer reviews of research reports?

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]] How does the quality of LLM-written feedback compare with feedback written by humans?

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether major conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether major conferences will accept research reports]] How accurately can LLMs predict whether major conferences will accept research reports?

- [[sysrev/dgraph/questions/QUE - How consistent are LLM-generated peer reviews compared with human peer reviews|QUE Q-Q5 - How consistent are LLM-generated peer reviews compared with human peer reviews]] How consistent are LLM reviews compared with human reviews?

- [[sysrev/dgraph/questions/QUE - How does simulated reviewer expertise affect how well LLMs review research reports|QUE Q-Q6 - How does simulated reviewer expertise affect how well LLMs review research reports]] Does assigning LLM reviewers more expertise improve their reviews or acceptance predictions?


### 🔬 Methods

- **Design.** The authors compared anonymous reviews in pairs, tested acceptance predictions against past conference decisions, and varied the system’s design to see what affected performance.

- **Tools.**
  - **Generative Agent Reviewers (GAR):** The review framework, which links claims to evidence and retrieves examples from past reviews.
  - **GPT-4o-mini:** The default model for the reviewer and meta-reviewer agents (Section 5, p. 9).
  - **GPT-4o:** An alternative reviewer model that also captioned figures and judged review preferences and human-likeness (Section 4, p. 9; Sections 5.1 and 5.9, pp. 10 and 14; Table 8, p. 16).
  - **Mistral-7b Instruct:** An open-weight reviewer model tested within GAR (Table 8, p. 16).
  - **Llama-3.1 (8b and 70b):** Two sizes of an open-weight reviewer model tested within GAR (Section 5, p. 9; Table 8, p. 16).
  - **AI-Scientist:** An automated research system used as a review comparator.
  - **OpenReviewer:** An automated review comparator.
  - **ReviewerGPT:** An LLM review comparator that can check manuscripts for errors.
  - **AI-Review:** An LLM review comparator.
  - **OpenReview:** The source of conference submissions and human reviews.
  - **Nougat:** A PDF parser that preserves manuscript structure.
  - **Molmo-7b:** A model used to identify figures that contain empirical results (Section 4, p. 9).
  - **Leiden:** An algorithm that groups related claims, methods, and results.
  - **mxbai-embed-large:** A text model that helps retrieve similar groups of claims and their reviews.

- **Sample.** The main ICLR 2023 corpus contained 3,797 submissions, each with at least three reviewers (Section 5, p. 9).

- **Sample split.** Acceptance prediction used 1,000 reports per dataset; the remaining 2,797 ICLR 2023 reports supplied reviews for memory (Section 5.3, p. 11; Table 3, p. 12).

- **Procedure.**
  1. Convert each manuscript to structured text with captions for figures that report results.
  2. Build a graph that links ideas, claims, methods, and evidence.
  3. Summarize related parts of the graph as community descriptors.
  4. Assign reviewer profiles with traits such as strictness, expertise, and technical focus.
  5. Assess novelty against retrieved prior work.
  6. Draft a review and scores for each reviewer.
  7. Revise each review using retrieved comments on similar claims.
  8. Predict acceptance through a meta-reviewer or a fixed score threshold.
  9. Compare the reviews and predictions with human or automated benchmarks.

**Table 8, p. 16.** Foundation models tested within GAR for how human their reviews sounded.

|  | NeurIPS | ICLR 22 | ICLR 23 |
| --- | --- | --- | --- |
| GPT-4o | 3.91 ± 0.10 | 4.08 ± 0.10 | 4.11 ± 0.10 |
| Mistral-7b Instruct | 3.59 ± 0.08 | 3.67 ± 0.10 | 3.68 ± 0.11 |
| Llama-3.1 (8b) | 3.33 ± 0.08 | 3.64 ± 0.11 | 3.64 ± 0.12 |
| Llama-3.1 (70b) | 3.66 ± 0.09 | 3.63 ± 0.10 | 3.73 ± 0.07 |
| GPT-4o-mini | 3.89 ± 0.11 | 4.02 ± 0.10 | 3.99 ± 0.09 |


### 📊 Findings

- [[sysrev/dgraph/evidence/EVD - GAR with GPT-4o-mini reviewed 200 OpenReview research reports and won more head-to-head review comparisons than|EVD E-F1 - GAR with GPT-4o-mini reviewed 200 OpenReview research reports and won more head-to-head review comparisons than humans or the four AI baselines when GPT-4o judged the reviews (win rate 0.56 vs. humans; 0.62-0.80 vs. AI baselines).]] **The model judge preferred GAR in direct comparisons.** Primary evidence: The review comparison covered 200 reports (Section 5.1, p. 10). With GPT-4o judging, GAR’s reported win rate was 0.56 against human reviews and 0.62 to 0.80 against automated comparators (Figure 2, p. 10). The win rates are not yet confirmed by a human.

- [[sysrev/dgraph/evidence/EVD - GAR with GPT-4o-mini reviewed 200 OpenReview research reports and ranked ahead of human reviewers and all AI|EVD E-F2 - GAR with GPT-4o-mini reviewed 200 OpenReview research reports and ranked ahead of human reviewers and all AI baselines in GPT-4o's review comparisons (Bradley-Terry score 0.684 vs. 0.523 for humans and 0.242 for AI-Scientist, the top AI baseline).]] **GAR led the model judge’s overall ranking.** Primary evidence: A Bradley-Terry score ranks review sources by how often judges prefer them in pairs. The model judge’s scores were 0.684 for GAR, 0.523 for human reviews, and 0.242 for AI-Scientist, the strongest automated comparator (Table 1, p. 10).

- [[sysrev/dgraph/evidence/EVD - GAR with GPT-4o-mini reviewed 200 OpenReview research reports and ranked just ahead of human reviewers when 5 experts|EVD E-F3 - GAR with GPT-4o-mini reviewed 200 OpenReview research reports and ranked just ahead of human reviewers when 5 experts compared the reviews (Bradley-Terry score 0.143 vs. 0.112 for humans and 0.000 for AI-Scientist, the top AI baseline).]] **Human judges ranked GAR just above humans.** Primary evidence: Five experts took part in the review comparison, which covered 200 reports (Sections 5.1 and 5.2, pp. 10–11). Their Bradley-Terry scores were 0.143 for GAR, 0.112 for existing human reviews, and 0.000 for AI-Scientist, the strongest automated comparator (Table 2, p. 11). The paper does not report whether GAR’s lead over human reviews was statistically significant.

- [[sysrev/dgraph/evidence/EVD - GAR predicted acceptance for 1,000 machine learning research reports per dataset at NeurIPS 2023 and ICLR 2022 and|EVD E-F4 - GAR predicted acceptance for 1,000 machine learning research reports per dataset at NeurIPS 2023 and ICLR 2022 and 2023, beating AI-Scientist (mean F1 score 0.66 vs. 0.54; external human benchmark 0.49).]] **A fixed threshold improved acceptance prediction overall.** Primary evidence: F1 balances missed acceptances against false acceptance predictions; higher is better. For acceptance prediction, GAR averaged 0.66 on F1, versus 0.54 for AI-Scientist and 0.49 for an external human benchmark (Section 5.3, p. 11). That GAR variant used a score threshold of 6 (Section 5.3, p. 12).

- [[sysrev/dgraph/evidence/EVD - GAR predicted acceptance for 1,000 machine learning research reports from NeurIPS 2023, beating GAR and the external|EVD E-F5 - GAR predicted acceptance for 1,000 machine learning research reports from NeurIPS 2023, beating GAR and the external human benchmark (F1 score 0.62 vs. 0.61 vs. 0.49; balanced accuracy 0.68 vs. 0.64 vs. 0.66).]] **Threshold GAR led on NeurIPS acceptance prediction.** Primary evidence: Balanced accuracy averages how often a system correctly identifies acceptances and rejections, giving both groups equal weight. On NeurIPS, acceptance F1 was 0.62 for threshold GAR, 0.61 for meta-reviewer GAR, and 0.49 for the external human benchmark (Table 3, p. 12). Balanced accuracy was 0.68, 0.64, and 0.66, respectively (Table 3, p. 12).

- [[sysrev/dgraph/evidence/EVD - GAR predicted acceptance for 1,000 machine learning research reports from ICLR 2022, beating GAR and the external|EVD E-F6 - GAR predicted acceptance for 1,000 machine learning research reports from ICLR 2022, beating GAR and the external human benchmark (F1 score 0.67 vs. 0.66 vs. 0.49; balanced accuracy 0.71 vs. 0.68 vs. 0.66).]] **Threshold GAR narrowly led on ICLR acceptance.** Primary evidence: On ICLR 2022, acceptance F1 was 0.67 for threshold GAR and 0.66 for meta-reviewer GAR (Table 3, p. 12). Their balanced accuracies were 0.71 and 0.68, respectively (Table 3, p. 12). This comparison is not yet confirmed by a human.

- [[sysrev/dgraph/evidence/EVD - GAR predicted acceptance for 1,000 machine learning research reports from ICLR 2023, beating GAR and the external|EVD E-F7 - GAR predicted acceptance for 1,000 machine learning research reports from ICLR 2023, beating GAR and the external human benchmark (F1 score 0.69 vs. 0.60 vs. 0.49; balanced accuracy 0.70 vs. 0.66 vs. 0.66).]] **Threshold GAR gained more on later ICLR reports.** Primary evidence: On ICLR 2023, acceptance F1 was 0.69 for threshold GAR, 0.60 for meta-reviewer GAR, and 0.55 for AI-Scientist (Table 3, p. 12). Their balanced accuracies were 0.70, 0.66, and 0.63, respectively (Table 3, p. 12).

- [[sysrev/dgraph/evidence/EVD - GAR with expert personas predicted acceptance of ICLR 2022 research reports with higher balanced accuracy than with|EVD E-F12 - GAR with expert personas predicted acceptance of ICLR 2022 research reports with higher balanced accuracy than with novice or intermediate personas, but trailed intermediate personas on F1 (balanced accuracy 0.68 vs. 0.63 vs. 0.66; F1 score 0.63 vs. 0.64).]] **Expert profiles improved balanced accuracy, not every metric.** Primary evidence: On ICLR 2022 acceptance prediction, expert, intermediate, and novice profiles reached balanced accuracies of 0.68, 0.66, and 0.63 with threshold GAR (Table 6, p. 14). Experts had lower acceptance F1 than intermediate profiles, 0.63 versus 0.64; profiles based on actual OpenReview confidence scores reached 0.67 (Table 6, p. 14). This comparison is not yet confirmed by a human.

- [[sysrev/dgraph/evidence/EVD - GAR scored 1,000 machine learning research reports from ICLR 2023 and correlated more strongly with human scores than|EVD E-F13 - GAR scored 1,000 machine learning research reports from ICLR 2023 and correlated more strongly with human scores than the four AI baselines did (Pearson correlation 0.78 for presentation; 0.72 for soundness; 0.62 for contribution).]] **GAR tracked presentation scores more closely than contribution.** Primary evidence: Pearson correlation measures how closely two sets of scores move together. Against human scores, GAR’s reported correlations were 0.78 for presentation, 0.72 for soundness, and 0.62 for contribution (Figure 4, p. 15). The correlations are not yet confirmed by a human.

- [[sysrev/dgraph/evidence/EVD - GAR reviewed research reports from NeurIPS 2023 and ICLR 2022 and 2023 and sounded more human to GPT-4o than the|EVD E-F14 - GAR reviewed research reports from NeurIPS 2023 and ICLR 2022 and 2023 and sounded more human to GPT-4o than the other AI reviewers (human-likeness on a 5-point scale 3.89, 4.02 and 3.99 vs. 3.34, 3.42 and 3.38 for the best baseline at each venue).]] **The model judge rated GAR most human-like.** Primary evidence: GPT-4o rated how closely reviews resembled human writing on a five-point scale (Section 5.9, pp. 14–15). GAR scored 3.89, 4.02, and 3.99 on NeurIPS and the two ICLR datasets, versus 3.34, 3.42, and 3.38 for the strongest automated comparator at each venue (Table 7, p. 15).

- [[sysrev/dgraph/evidence/EVD - GAR reviewed research reports and mentioned novelty less often than humans, but came closer to human reviewers than|EVD E-F15 - GAR reviewed research reports and mentioned novelty less often than humans, but came closer to human reviewers than OpenReviewer, ReviewerGPT or AI-Review did (log frequency ratio relative to humans -0.33 vs. -0.63, -0.85 and -0.79).]] **GAR still mentioned novelty less than humans.** Primary evidence: A log frequency ratio below zero means a topic appeared less often than in human reviews. For novelty, GAR scored −0.33, closer to human reviews than OpenReviewer at −0.63, ReviewerGPT at −0.85, or AI-Review at −0.79 (Section 5.10, p. 16).

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR˃ predicted acceptance for 1,000 NeurIPS and ICLR research reports per dataset better with|EVD E-F8 - Bespoke GAR˃ predicted acceptance for 1,000 NeurIPS and ICLR research reports per dataset better with neural-network-selected personas than with historical or random personas, except for a tie with random on ICLR 22 (F1 score 0.69 vs. 0.69).]] **Learned profiles improved balanced accuracy but tied on F1.** Secondary evidence: On ICLR 2022, threshold GAR reached acceptance balanced accuracy of 0.74 with learned profiles, versus 0.71 with historical profiles and 0.63 with random profiles (Table 4, p. 12). Learned and random profiles tied at 0.69 on acceptance F1 (Table 4, p. 12). This comparison is not yet confirmed by a human.

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR and GAR˃ predicted acceptance less well for NeurIPS and ICLR research reports without the memory module|EVD E-F9 - Bespoke GAR and GAR˃ predicted acceptance less well for NeurIPS and ICLR research reports without the memory module than with it (F1 score without memory 0.52-0.54 for GAR and 0.54-0.58 for GAR˃).]] **Removing review memory reduced acceptance prediction scores.** Secondary evidence: Without memory, threshold GAR’s acceptance F1 ranged from 0.54 to 0.58 across datasets (Table 4, p. 12). With memory, it ranged from 0.62 to 0.69 on the same task (Table 4, p. 12).

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR˃ predicted acceptance of NeurIPS and ICLR research reports better from community descriptors than from|EVD E-F10 - Bespoke GAR˃ predicted acceptance of NeurIPS and ICLR research reports better from community descriptors than from node-edge graphs or raw text (F1 score 0.62-0.69 vs. 0.57-0.63 vs. 0.53-0.64).]] **Grouped summaries beat raw text for prediction.** Secondary evidence: On ICLR 2023, threshold GAR’s acceptance F1 was 0.69 with community descriptors, 0.64 with raw text, and 0.57 with graph nodes and edges (Table 5, p. 13). Community descriptors also led on acceptance F1 in the other datasets (Table 5, p. 13).

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR gave ICLR 23 research reports a wider spread of overall ratings than AI-Scientist, while ReviewerGPT and|EVD E-F11 - Bespoke GAR gave ICLR 23 research reports a wider spread of overall ratings than AI-Scientist, while ReviewerGPT and OpenReviewer tended to score higher (GAR ratings 1-10 vs. AI-Scientist ratings clustered around 4).]] **GAR used a wider range of ratings.** Secondary evidence: On ICLR 2023, GAR’s overall review scores spanned 1 to 10, while AI-Scientist’s clustered around 4 (Section 5.6, pp. 13–14). ReviewerGPT and OpenReviewer tended to give higher overall scores (Figure 3, p. 13).

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR reviews of NeurIPS and ICLR research reports scored higher for human-likeness with GPT-4o than with|EVD E-F16 - Bespoke GAR reviews of NeurIPS and ICLR research reports scored higher for human-likeness with GPT-4o than with GPT-4o-mini or the open-weight models tested (3.91-4.11 vs. 3.89-4.02 vs. 3.33-3.73).]] **Model choice affected how human reviews sounded.** Secondary evidence: On ICLR 2023, the human-likeness score was 4.11 with GPT-4o, 3.99 with GPT-4o-mini, and 3.73 with the strongest open-weight model tested (Table 8, p. 16). The same judge model also generated reviews, so it may have favored its own style.

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR with GPT-4o best predicted acceptance for 1,000 NeurIPS and ICLR research reports per dataset; its|EVD E-F17 - Bespoke GAR with GPT-4o best predicted acceptance for 1,000 NeurIPS and ICLR research reports per dataset; its fixed-threshold version scored lower, unlike with the other models (F1 score 0.71-0.73 vs. 0.68-0.71).]] **The strongest model benefited from a meta-reviewer.** Secondary evidence: With GPT-4o, meta-reviewer GAR reached acceptance F1 of 0.71 to 0.73, versus 0.68 to 0.71 for fixed-threshold GAR (Table 9, p. 17). The fixed threshold performed better than the meta-reviewer for every other foundation model tested (Table 9, p. 17).

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR with Llama-3.1 (8b) ran on one NVIDIA A100 40 GB GPU, with no comparable timings reported for the other|EVD E-F18 - Bespoke GAR with Llama-3.1 (8b) ran on one NVIDIA A100 40 GB GPU, with no comparable timings reported for the other models (about 20 minutes per run; 20 independent runs).]] **Runtime was reported for one model only.** Secondary evidence: A Llama-3.1 (8b) run took about 20 minutes on one NVIDIA A100 40 GB GPU (Section 5, p. 9). The paper gives no comparable timing for other models.

- [[sysrev/dgraph/evidence/EVD - Bespoke GAR's main dataset contained 3,797 ICLR 2023 research reports from OpenReview, with at least 3 reviewers per|EVD E-F19 - Bespoke GAR's main dataset contained 3,797 ICLR 2023 research reports from OpenReview, with at least 3 reviewers per report, and kept the test set separate from the reports used to initialize memory.]] **The main test set stayed outside memory.** Tertiary evidence: The ICLR 2023 dataset had 3,797 reports, each with at least three reviewers (Section 5, p. 9). The authors held out 1,000 reports for acceptance prediction and used reviews from the remaining 2,797 to initialize memory (Section 5.3, p. 11; Table 3, p. 12).


### 💡 Claim supported

- [[sysrev/dgraph/claims/CLM - LLM agents can give human-like feedback and help assess whether research reports meet publication standards at major|CLM C-C1 - LLM agents can give human-like feedback and help assess whether research reports meet publication standards at major machine learning conferences.]] GAR can produce feedback that people and a model judge prefer to some existing reviews, and it can predict past conference decisions. Predicting those decisions does not establish that GAR can independently judge scientific merit.

- [[sysrev/dgraph/claims/CLM - In the benchmarks, automated reviews approached human standards, with GPT-4o leading the models tested and sometimes|CLM C-C2 - In the benchmarks, automated reviews approached human standards, with GPT-4o leading the models tested and sometimes scoring above the human benchmark.]] Review quality approached human benchmarks in these tests, and acceptance prediction improved with the strongest foundation model. The results depend on which model and decision rule the system uses.

- [[sysrev/dgraph/claims/CLM - Open-weight models scored lower in the review benchmarks but may offer a cost-effective and adaptable option for|CLM C-C3 - Open-weight models scored lower in the review benchmarks but may offer a cost-effective and adaptable option for automated peer review.]] Open-weight models offer an alternative, but the strongest proprietary model scored higher in these benchmarks. The paper does not establish relative costs.

- [[sysrev/dgraph/claims/CLM - Generative reviewers show promise for producing feedback close to human standards and predicting acceptance, so they|CLM C-C4 - Generative reviewers show promise for producing feedback close to human standards and predicting acceptance, so they may help human reviewers by giving early feedback rather than replacing them.]] The evidence supports testing GAR as a source of early feedback, not using it to replace human reviewers.


### 🚧 Caveats

- [[sysrev/dgraph/caveats/CVT - GAR's novelty module evaluates individual research reports, which limits its ability to recognize ideas that could|CVT V-V1 - GAR's novelty module evaluates individual research reports, which limits its ability to recognize ideas that could change a field.]] **Groundbreaking ideas remain hard to spot.** A report-level novelty check can miss what is new in a specific method or claim. "One remaining challenge is identifying genuinely groundbreaking or paradigm-shifting ideas." (p. 17)

- [[sysrev/dgraph/caveats/CVT - Bias in LLM training data may cause GAR to disadvantage some research fields or authors|CVT V-V2 - Bias in LLM training data may cause GAR to disadvantage some research fields or authors.]] **Training bias may carry into reviews.** The paper discusses possible disadvantages for some fields or authors but does not report a direct fairness test. "which can impact the evaluation process and potentially disadvantage certain research fields or authors" (p. 18)

- [[sysrev/dgraph/caveats/CVT - Some benchmark research reports may have appeared in the LLMs' training data, which could skew evaluations by making|CVT V-V3 - Some benchmark research reports may have appeared in the LLMs' training data, which could skew evaluations by making those reports familiar to the models.]] **Training overlap could inflate performance.** The authors did not rule out prior exposure to public benchmark reports. "the model may demonstrate familiarity with the content, concepts, or style of certain papers" (p. 18)

- [[sysrev/dgraph/caveats/CVT - GAR's memory module starts with a limited set of research reports, which may narrow the range and depth of references|CVT V-V4 - GAR's memory module starts with a limited set of research reports, which may narrow the range and depth of references its agents can draw on.]] **Memory limits the examples GAR can retrieve.** The initial collection may not cover enough topics or kinds of feedback. "Currently, it is initialized with a limited set of papers, which may restrict the diversity and depth of contextual references available to reviewer agents." (p. 18)

- [[sysrev/dgraph/caveats/CVT - The authors advise using LLM reviews only as extra feedback under human oversight, not as a replacement for human|CVT V-V5 - The authors advise using LLM reviews only as extra feedback under human oversight, not as a replacement for human review.]] **Human oversight still matters.** Review preferences and writing style do not show that a system can take responsibility for publication decisions. "Although LLM-generated reviews can offer supplementary feedback, we advise against their use as replacements for human reviewers." (p. 18)

- [[sysrev/dgraph/caveats/CVT - GAR's scores correlated less with human scores for contribution than for soundness or presentation, possibly because|CVT V-V6 - GAR's scores correlated less with human scores for contribution than for soundness or presentation, possibly because GAR had less context for judging novelty.]] **Contribution scores align less closely.** GAR tracked human scores for contribution less closely than it tracked soundness or presentation. "While the correlation for the contribution attribute is comparatively lower, our approach still surpasses prior work." (p. 14)

- [[sysrev/dgraph/caveats/CVT - The acceptance benchmarks reuse human scores from one earlier NeurIPS experiment across all three datasets instead of|CVT V-V7 - The acceptance benchmarks reuse human scores from one earlier NeurIPS experiment across all three datasets instead of measuring a human baseline on each dataset.]] **The human decision benchmark was not matched.** The paper reused an earlier NeurIPS result across datasets instead of measuring human decision agreement on the same reports (Table 3, p. 12). "Human scores are based on the NeurIPS experiment Beygelzimer et al. (2021)." (p. 12)


### 📭 Not reported

- Full prompts and implementation details.

- Results of a direct fairness analysis.

- Per-model API costs, token use, and comparable inference times.

- Total corpus sizes for the other conference datasets.

- Sample size and annotator agreement for the feedback-topic analysis.

- Agreement among the human preference judges and exact match counts for each pair of review sources.

- Exact Pearson correlations for the automated comparators.

- Full statistical test details for preference rankings, manuscript representations, and human-likeness ratings.

- Architecture and training details for the neural network that selected reviewer profiles.

- Settings for profile comparisons, review rounds, retrieval counts, similarity thresholds, and meta-review rounds.

- Dates of data extraction and experimental runs.

---

### 🖼️ Grounding: tables and figures cited

> Grounding table (Table 2, p. 11): Human preference ranking of reviewers.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table2-p11.png]]

> Grounding table (Table 3, p. 12): Performance comparison of GAR and baselines on three datasets, each consisting of 1,000 papers.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table3-p12.png]]

> Grounding table (Table 4, p. 12): Ablation study of GAR on three datasets, each consisting of 1,000 papers.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table4-p12.png]]

> Grounding table (Table 5, p. 13): Effect of paper representation on the performance for predicting the acceptance of manuscripts.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table5-p13.png]]

> Grounding table (Table 6, p. 14): Performance for predicting the acceptance of manuscripts with varying levels of review expertise.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table6-p14.png]]

> Grounding table (Table 7, p. 15): Human-Likeness Scores by Reviewer Agent and Dataset
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table7-p15.png]]

> Grounding table (Table 8, p. 16): Human likeness with different types of foundation LLMs.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table8-p16.png]]

> Grounding table (Table 9, p. 17): Performance comparison of GAR and baselines on three datasets, each consisting of 1,000 papers.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-table9-p17.png]]

> Grounding figure (Figure 2, p. 10): Win rates between six types of reviews (five LLM-generated and a human reviewer) based on GPT-4 preferences.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-figure2-p10.png]]

> Grounding figure (Figure 3, p. 13): Violin plots showing the distribution of scores generated by several AI-generated models for ICLR 23 papers.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-figure3-p13.png]]

> Grounding figure (Figure 4, p. 15): Alignment Between Human and LLM Reviewer Scores.
> ![[Bougie-et-al-2024-Generative-Adversarial-Reviews-src-figure4-p15.png]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Claude Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Model | Task on this page | Task in the pipeline | Version and date (UTC) | Prompt ids | Effort | Human oversight | Verification |
> | --- | --- | --- | --- | --- | --- | --- | --- |
> | Gemini 4 Neon | judged the Findings bullets | extracted findings from the PDF, checked node details, judged Findings bullets | `gemini-4-neon`, 2026-11-28 | draft-nodes-v4, picost-v7, src-judge-v1 | high, low, medium | not yet human-checked | quotes located by script; second read; flagged nodes go to a person; verdicts are audit flags for a person |
> | GPT-6.2 Sol | wrote the prose | read quote screenshots, second read of the findings, looked at finding crops, drafted nodes, wrote this page | `gpt-6.2-sol`, 2026-11-28 | draft-nodes-v4, quote-check-v1, recheck-v2, src-write-v3 | high, low, medium | not yet human-checked | compared with quote text by script; compared with the first read by script; disputes to another model; writing-rules script; detail check by another model; script checks numbers, quotes, links, tables; Neon judges Findings |
> | Claude Sonnet 5.5 | made the nodes this page links to | settled read disagreements, settled crop disputes | `claude-sonnet-5-5`, 2026-11-28 | adjudicate-v2, draft-nodes-v4 | high, medium | not yet human-checked | person spot-checks |
> | Scripts (no model) | built the tables from data; cut the crops from the PDF | checks | `write_src.py`, `src_sections.py`, `src_crops.py` | n/a | n/a | not yet human-checked | tests in selftest.py; checks listed in the audit |
>
> Key elements of the GAMER checklist (tool and version, purpose, prompts, who reviewed, how verified). The nine GAMER items for the project are answered in [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]; the unedited responses are in `pipeline/runs/<run>/responses/`.
