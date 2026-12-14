---
NodeFormality: draft
human_reviewed: yes
aliases:
  - "QUE - In benchmarking experiments, how accurately, consistently, quickly, and cost-effectively can large language models (LLMs), fine-tuned or pretrained language models from 2023 onward, and AI agents judge the quality, validity, or correctness of research outputs, including abstracts, preprints, manuscripts, published journal articles and conference papers, theses and dissertations, peer review reports, and citations, when their judgments are compared with human experts or another reference standard?"
created: 2026-11-29
updated: 2026-12-06
nodeID: 01a226a9-3412-79d3-9335-07cd1eff04fc
title: "How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?"
summary: "How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks? Every question taken from a paper is a sub-question of this one."
source: "Jay Patel & Joel Chan"
cssclasses:
  - dg-node
tags:
  - "dg/que"
  - "overarching-rq"
---

## Source

Jay Patel & Joel Chan

## Question

In benchmarking experiments, how accurately, consistently, quickly, and cost-effectively can large language models (LLMs), fine-tuned or pretrained language models from 2023 onward, and AI agents judge the quality, validity, or correctness of research outputs, including abstracts, preprints, manuscripts, published journal articles and conference papers, theses and dissertations, peer review reports, and citations, when their judgments are compared with human experts or another reference standard?

### PIRD-OT

> [!info] The question broken into PIRD-OT elements (population, index test, reference test, diagnosis of interest, outcome, timeframe). It has no snippet, because no paper states it.

| Element | In the question |
| --- | --- |
| P (population) | Research outputs: abstracts, preprints, manuscripts, published journal articles and conference papers, theses and dissertations, peer review reports, and citations or references. Not eligible: research proposals, ethics-review materials, and student coursework |
| I (index test) | AI systems: large language models, fine-tuned or pretrained language models from 2023 onward, and AI agents (with the prompt and decision rule when the paper states them) |
| R (reference test) | Human experts or another reference standard: reviewer scores, editorial decisions, inserted errors, labelled error sets, reporting-guideline checklists, or another model |
| D (diagnosis of interest) | The quality, validity, or correctness judgement the AI makes: writing or scoring a peer review, finding errors or flaws, assessing risk of bias or rigor, checking reporting-guideline adherence, verifying citations or claims, assessing novelty, predicting replicability, or scoring and ranking papers by quality. Not eligible: finding, screening, or selecting literature, extracting data, summarising, or coding studies |
| O (outcome) | Accuracy against the reference test, consistency (agreement across runs, models, or raters), time, and cost, each with its measure and value |
| T (timeframe) | The study period and the dates or versions of the models tested |

## Sub-Questions

> [!info] Every question taken from a paper answers part of this question. Each sub-question lists the papers that ask it.

- [[sysrev/dgraph/questions/QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters|QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
- [[sysrev/dgraph/questions/QUE - Does combining multiple LLMs improve accuracy in evidence appraisal|QUE - Does combining multiple LLMs improve accuracy in evidence appraisal]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
- [[sysrev/dgraph/questions/QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus|QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check claims against figures in research reports|QUE - How accurately can LLMs check claims against figures in research reports]]
    - [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|lalMuSciClaimsMultimodalScientific2025]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE - How accurately can LLMs check scientific claims against published evidence]]
    - [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|alvarezZeroShotScientificClaim2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check whether figures and captions support claims in research reports|QUE - How accurately can LLMs check whether figures and captions support claims in research reports]]
    - [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|lalMuSciClaimsMultimodalScientific2025]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist|QUE - How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist]]
    - [[sysrev/dgraph/source/kataokaLargeLanguageModels2025|kataokaLargeLanguageModels2025]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports|QUE - How accurately can LLMs detect misreporting or deviations in research reports]]
    - [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|cumminsAutomatingClinicalTrial2026]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]
    - [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|chenAutoReporterDevelopmentArtificial2025]]
    - [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|cumminsAutomatingClinicalTrial2026]]
    - [[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024|goldbergUsefulnessLLMsAuthor2024]]
    - [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|jiangSPIRITCONSORTELMElementLevelAnnotated2026]]
    - [[sysrev/dgraph/source/kataokaLargeLanguageModels2025|kataokaLargeLanguageModels2025]]
    - [[sysrev/dgraph/source/spieroUsingLargeLanguage2026|spieroUsingLargeLanguage2026]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE - How accurately can LLMs evaluate research reports' methodological rigor]]
    - [[sysrev/dgraph/source/adamLargeLanguageModel2026|adamLargeLanguageModel2026]]
    - [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|chengHeadToHeadEvaluationLarge2026]]
    - [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|foreroAutomatedAnalysesRisk2025]]
    - [[sysrev/dgraph/source/lettnerNewPeerReviewer2026|lettnerNewPeerReviewer2026]]
    - [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|nyrhiLargeLanguageModels2026]]
    - [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|okekeComparativePerformanceLarge2026]]
    - [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|pitreChatGPTAssessingRisk2023]]
    - [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|shereefdeenPilotStudyGenerative2025]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
    - [[sysrev/dgraph/source/zhangLargeLanguageModels2026|zhangLargeLanguageModels2026]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint|QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint]]
    - [[sysrev/dgraph/source/koechliLargeLanguageModels2025|koechliLargeLanguageModels2025]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim|QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]]
    - [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|alvarezZeroShotScientificClaim2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether the evidence in a research report supports a claim|QUE - How accurately can LLMs judge whether the evidence in a research report supports a claim]]
    - [[sysrev/dgraph/source/javajiCanAIValidate2025|javajiCanAIValidate2025]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE - How accurately can LLMs predict whether conferences will accept research reports]]
    - [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|bougieGenerativeAdversarialReviews2024a]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal|QUE - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal]]
    - [[sysrev/dgraph/source/koCanLLMsReliably2026|koCanLLMsReliably2026]]
- [[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports|QUE - How accurately can different detectors distinguish human-written from machine-generated research reports]]
    - [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|abdallaBenchmarkDatasetDistinguish2023]]
- [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines]]
    - [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|jiangSPIRITCONSORTTMCorpusAssessing2025]]
    - [[sysrev/dgraph/source/jiangTextClassificationModels2024|jiangTextClassificationModels2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail|QUE - How accurately can language models identify reporting checklist items at different levels of detail]]
    - [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|jiangSPIRITCONSORTTMCorpusAssessing2025]]
- [[sysrev/dgraph/questions/QUE - How accurately can language models tell whether trial reports include items required by reporting guidelines|QUE - How accurately can language models tell whether trial reports include items required by reporting guidelines]]
    - [[sysrev/dgraph/source/jiangTextClassificationModels2024|jiangTextClassificationModels2024]]
- [[sysrev/dgraph/questions/QUE - How accurately can models verify COVID-19 scientific claims against research reports|QUE - How accurately can models verify COVID-19 scientific claims against research reports]]
    - [[sysrev/dgraph/source/waddenFactFictionVerifying2020|waddenFactFictionVerifying2020]]
- [[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports|QUE - How accurately can models verify scientific claims against research reports]]
    - [[sysrev/dgraph/source/waddenFactFictionVerifying2020|waddenFactFictionVerifying2020]]
    - [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|waddenSciFactOpenTowardsOpenDomain2022]]
- [[sysrev/dgraph/questions/QUE - How accurately do LLMs check individual reporting checklist items|QUE - How accurately do LLMs check individual reporting checklist items]]
    - [[sysrev/dgraph/source/kataokaLargeLanguageModels2025|kataokaLargeLanguageModels2025]]
- [[sysrev/dgraph/questions/QUE - How accurately do fine-tuned generative models recognize reporting checklist items compared with fine-tuned text|QUE - How accurately do fine-tuned generative models recognize reporting checklist items compared with fine-tuned text]]
    - [[sysrev/dgraph/source/jiangTextClassificationModels2024|jiangTextClassificationModels2024]]
- [[sysrev/dgraph/questions/QUE - How closely can LLMs match human reviewers' risk-of-bias judgments|QUE - How closely can LLMs match human reviewers' risk-of-bias judgments]]
    - [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|chengHeadToHeadEvaluationLarge2026]]
- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE - How closely do LLM appraisals of research reports match human consensus]]
    - [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|woelfleBenchmarkingHumanAICollaboration2024]]
- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE - How closely do LLM review scores match human review scores]]
    - [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|tyserAIDrivenReviewSystems2024]]
- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE - How closely do LLMs agree with human evaluators when ranking peer reviews]]
    - [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|tyserAIDrivenReviewSystems2024]]
- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]
    - [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|bougieGenerativeAdversarialReviews2024a]]
    - [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|tyserAIDrivenReviewSystems2024]]
- [[sysrev/dgraph/questions/QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments|QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments]]
    - [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|wuNovBenchEvaluatingLarge2026]]
- [[sysrev/dgraph/questions/QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions|QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions]]
    - [[sysrev/dgraph/source/koCanLLMsReliably2026|koCanLLMsReliably2026]]
- [[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research|QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research]]
    - [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|cumminsAutomatingClinicalTrial2026]]
- [[sysrev/dgraph/questions/QUE - How much time and money do LLMs need to check research reports against reporting guidelines|QUE - How much time and money do LLMs need to check research reports against reporting guidelines]]
    - [[sysrev/dgraph/source/spieroUsingLargeLanguage2026|spieroUsingLargeLanguage2026]]
- [[sysrev/dgraph/questions/QUE - How practical are LLMs for checking outcome reporting in clinical trials|QUE - How practical are LLMs for checking outcome reporting in clinical trials]]
    - [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|cumminsAutomatingClinicalTrial2026]]
- [[sysrev/dgraph/questions/QUE - How quickly can LLMs evaluate research reports' risk of bias|QUE - How quickly can LLMs evaluate research reports' risk of bias]]
    - [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|chengHeadToHeadEvaluationLarge2026]]
- [[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports|QUE - How reliably can LLMs identify causal conclusions in research reports]]
    - [[sysrev/dgraph/source/koCanLLMsReliably2026|koCanLLMsReliably2026]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs detect conceptual plagiarism in research reports|QUE - How well can LLMs detect conceptual plagiarism in research reports]]
    - [[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026|mostafaNoveltyReviewerLargeScale2026]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs evaluate the novelty of research reports|QUE - How well can LLMs evaluate the novelty of research reports]]
    - [[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026|mostafaNoveltyReviewerLargeScale2026]]
    - [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|wuNovBenchEvaluatingLarge2026]]
    - [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|zhangNovGaugeFineGrainedBenchmark2026]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs find support for claims when the evidence is scattered across a research report|QUE - How well can LLMs find support for claims when the evidence is scattered across a research report]]
    - [[sysrev/dgraph/source/javajiCanAIValidate2025|javajiCanAIValidate2025]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions|QUE - How well can LLMs flag spin in research conclusions]]
    - [[sysrev/dgraph/source/koechliLargeLanguageModels2025|koechliLargeLanguageModels2025]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs follow the reasoning in research reports beyond matching words and phrases|QUE - How well can LLMs follow the reasoning in research reports beyond matching words and phrases]]
    - [[sysrev/dgraph/source/javajiCanAIValidate2025|javajiCanAIValidate2025]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE - How well can LLMs identify errors in research reports]]
    - [[sysrev/dgraph/source/brianLargeLanguageModels2026|brianLargeLanguageModels2026]]
    - [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|tuPaperAuditBenchBenchmarkingError2026]]
    - [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|tyserAIDrivenReviewSystems2024]]
    - [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|xiFLAWSBenchmarkError2026]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs identify methodological errors in research reports|QUE - How well can LLMs identify methodological errors in research reports]]
    - [[sysrev/dgraph/source/brianLargeLanguageModels2026|brianLargeLanguageModels2026]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs predict which of two LLM-generated reviews people will prefer|QUE - How well can LLMs predict which of two LLM-generated reviews people will prefer]]
    - [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|tyserAIDrivenReviewSystems2024]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE - How well can LLMs review research reports]]
    - [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|tuPaperAuditBenchBenchmarkingError2026]]
    - [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|tyserAIDrivenReviewSystems2024]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs trace claims to their supporting evidence in research reports|QUE - How well can LLMs trace claims to their supporting evidence in research reports]]
    - [[sysrev/dgraph/source/javajiCanAIValidate2025|javajiCanAIValidate2025]]
- [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE - How well can NLP models identify inaccurate citations at scale]]
    - [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|sarolAssessingCitationIntegrity2024]]
- [[sysrev/dgraph/questions/QUE - How well can vision-language models interpret scientific figures as evidence for a claim|QUE - How well can vision-language models interpret scientific figures as evidence for a claim]]
    - [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|lalMuSciClaimsMultimodalScientific2025]]
- [[sysrev/dgraph/questions/QUE - How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods|QUE - How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods]]
    - [[sysrev/dgraph/source/koCanLLMsReliably2026|koCanLLMsReliably2026]]
- [[sysrev/dgraph/questions/QUE - On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials|QUE - On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials]]
    - [[sysrev/dgraph/source/lettnerNewPeerReviewer2026|lettnerNewPeerReviewer2026]]
