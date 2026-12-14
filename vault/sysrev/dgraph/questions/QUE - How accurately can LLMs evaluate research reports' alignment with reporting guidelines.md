---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f7c-7edb-81fc-2557ba81609b
draftID: Q-Q3
title: "How accurately can LLMs evaluate research reports' alignment with reporting guidelines?"
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/spieroUsingLargeLanguage2026"
  - "paper/kataokaLargeLanguageModels2025"
  - "paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026"
  - "paper/goldbergUsefulnessLLMsAuthor2024"
  - "paper/cumminsAutomatingClinicalTrial2026"
  - "paper/chenAutoReporterDevelopmentArtificial2025"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/prompt-engineering/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "2"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How accurately can LLMs evaluate research reports' alignment with reporting guidelines?"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
que_tier: primary
que_tier_reason: "accuracy on one appraisal task"
answers_RQ: "P, I, O"
taskType: "Reporting-guideline adherence and misreporting"
---

## Question

How accurately can LLMs evaluate research reports' alignment with reporting guidelines?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]
> [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]
> [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]
> [[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024|Goldberg et al. 2024]]
> [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]
> [[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]
> [[sysrev/dgraph/source/spieroUsingLargeLanguage2026|Spiero et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) and methodological rigor (AMSTAR) of systematic reviews, and degree of pragmatism of clinical trials (PRECIS-2)."<span class="cite" data-cite="Woelfle et al., 2024, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Woelfle et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs alone appraise reporting quality less accurately than human raters|CLM C-C1a - LLMs alone appraise reporting quality less accurately than human raters.]]
    - [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]

- [[sysrev/dgraph/claims/CLM - Page-image input gives LLMs only a modest advantage in evidence appraisal|CLM C-C5 - Page-image input gives LLMs only a modest advantage in evidence appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Claude led on average, not everywhere|EVD E-F4 · Claude led on average, not everywhere]]

- [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]
- [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items|EVD E-F8 · Human and model agreement filtered reporting items]]
- [[sysrev/dgraph/evidence/EVD - Repeatability varied across models on reporting|EVD E-F13 · Repeatability varied across models on reporting]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.

### Also asked in Chen et al. 2025

> [!info] Quotes
>
> "To address this task, we created AutoReporter, a large language model–based system that automates item-wise assessment of reporting guideline adherence."<span class="cite" data-cite="Chen et al., 2025, p. 2, Abstract">2</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Chen et al., 2025, p. 2, Abstract, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-que-Q-Q1-quote.png]]

#### Supported By (Chen et al. 2025)

- [[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines|CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]: The claim says that examples in the prompt need not improve the accuracy of reporting checks
    - [[sysrev/dgraph/evidence/EVD - Secondary Retrieval did not improve CONSORT validation|EVD E-F1 · Secondary: Retrieval did not improve CONSORT validation]] (supports): Zero-shot prompting was non-inferior to few-shot prompting on the CONSORT validation set
    - [[sysrev/dgraph/evidence/EVD - Secondary The paper compares models, not splits|EVD E-F3 · Secondary: The paper compares models, not splits]] (supports): The zero-shot comparison also held on the CONSORT and SPIRIT test sets

- [[sysrev/dgraph/claims/CLM - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it|CLM C-C1b - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it.]]: The claim identifies a setup that can preserve the accuracy of reporting checks without retrieval
    - [[sysrev/dgraph/evidence/EVD - Secondary Retrieval did not improve CONSORT validation|EVD E-F1 · Secondary: Retrieval did not improve CONSORT validation]] (supports): No retrieval beat BM25S and hybrid retrieval and was comparable to contextual retrieval for the reasoning model

- [[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence|CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]: The claim compares reporting assessment performance with that of a fine-tuned model
    - [[sysrev/dgraph/evidence/EVD - Primary CONSORT results depended on the metric|EVD E-F4 · Primary: CONSORT results depended on the metric]] (supports): The CONSORT comparison tests the LLM against fine-tuned PubMedBERT on trial reports
    - [[sysrev/dgraph/evidence/EVD - Primary o3-mini led on SPIRIT protocol checks|EVD E-F6 · Primary: o3-mini led on SPIRIT protocol checks]] (supports): The SPIRIT comparison tests the LLM against fine-tuned PubMedBERT on trial protocols

- [[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types|CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]: The claim says that accurate reporting checks can extend beyond a single guideline or article type
    - [[sysrev/dgraph/evidence/EVD - Primary BenchReport ratings largely matched human judgments|EVD E-F8 · Primary: BenchReport ratings largely matched human judgments]] (supports): The BenchReport classification results test performance across reporting guidelines and article types
    - [[sysrev/dgraph/evidence/EVD - Primary BenchReport performance varied across reviews|EVD E-F9 · Primary: BenchReport performance varied across reviews]] (refutes): The BenchReport results add evidence about reporting assessment across biomedical research settings

- [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]: The claim identifies a setup that can assess guideline adherence without fine-tuning or retrieval
    - [[sysrev/dgraph/evidence/EVD - Primary CONSORT results depended on the metric|EVD E-F4 · Primary: CONSORT results depended on the metric]] (supports): The CONSORT benchmark tests reporting completeness checks on trial reports
    - [[sysrev/dgraph/evidence/EVD - Primary o3-mini led on SPIRIT protocol checks|EVD E-F6 · Primary: o3-mini led on SPIRIT protocol checks]] (supports): The SPIRIT benchmark tests reporting completeness checks on trial protocols
    - [[sysrev/dgraph/evidence/EVD - Primary BenchReport ratings largely matched human judgments|EVD E-F8 · Primary: BenchReport ratings largely matched human judgments]] (supports): The BenchReport benchmark tests automated reporting assessment across multiple guidelines

#### Refuted By (Chen et al. 2025)

None recorded. No claim of this paper refutes this question.

### Also asked in Cummins et al. 2026

> [!info] Quotes
>
> "In this study, we developed and evaluated a variant of RegCheck which was aimed specifically at the extraction of outcomes from study registrations/protocols and papers, and the comparison of the consistency of reporting between these materials in accordance with CONSORT."<span class="cite" data-cite="Cummins et al., 2026, p. 98, Introduction">3</span>

#### Supported By (Cummins et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]: Comparing registered and published outcomes tests one aspect of reporting guideline adherence
    - [[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes|EVD E-F1 · RegCheck found most COMPare trial outcomes]] (supports): Outcome extraction supplies the information needed to compare registrations and reports
    - [[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction|EVD E-F2 · Outcome classification was less reliable than extraction]] (supports): Outcome classification distinguishes what trials planned from what they did not
    - [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]] (supports): Agreement with the original human checks benchmarks how well automated screening flags misreporting
    - [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]] (supports): The adjudicated estimate offers a second, exploratory view of screening accuracy
    - [[sysrev/dgraph/evidence/EVD - The automated workflow had modest running costs|EVD E-F12 · The automated workflow had modest running costs]] (supports): The average running cost helps assess whether the screen is practical

- [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]: Flagging misreported outcomes helps reviewers check adherence to outcome reporting guidance
    - [[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes|EVD E-F1 · RegCheck found most COMPare trial outcomes]] (supports): Finding outcomes is a prerequisite for detecting misreporting
    - [[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction|EVD E-F2 · Outcome classification was less reliable than extraction]] (supports): Classifying outcomes is a prerequisite for deciding which reporting differences matter
    - [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]] (supports): The original human judgments provide the prespecified benchmark for detection accuracy
    - [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]] (supports): The exploratory adjudicated estimate suggests what detection accuracy could be after correcting some reference labels

#### Refuted By (Cummins et al. 2026)

None recorded. No claim of this paper refutes this question.

### Also asked in Goldberg et al. 2024

> [!info] Quotes
>
> "While the wider ethical implications and appropriate use cases of LLMs remain unclear and must be a larger community discussion, here, we evaluate a relatively clear-cut and low-risk use case: vetting paper submissions against submission standards, with results shown only to the authors."<span class="cite" data-cite="Goldberg et al., 2024, p. 1, Introduction">4</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Goldberg et al., 2024, p. 1, Introduction, highlighted on the page.
>
> ![[goldbergUsefulnessLLMsAuthor2024-que-Q-Q3-quote.png]]

#### Supported By (Goldberg et al. 2024)

None recorded.

#### Refuted By (Goldberg et al. 2024)

- [[sysrev/dgraph/claims/CLM - Authors report that LLM checklist feedback can misinterpret scientific content or reporting guidelines|CLM C-C3a - Authors report that LLM checklist feedback can misinterpret scientific content or reporting guidelines.]]: The reports identify perceived errors, although they do not establish an accuracy rate

- [[sysrev/dgraph/claims/CLM - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions|CLM C-C3b - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions.]]: Reports of excessive strictness point to possible overflagging, not a measured false-positive rate
    - [[sysrev/dgraph/evidence/EVD - The assistant flagged most items on every submission|EVD E-F10 · The assistant flagged most items on every submission]] (supports): The tool flagged most items on each submission, putting reports of strictness in context

### Also asked in Jiang et al. 2026

> [!info] Quotes
>
> "We then developed an automated pipeline for element-level assessment using SPIRIT-CONSORT-ELM."<span class="cite" data-cite="Jiang et al., 2026, p. 2, Abstract">5</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Jiang et al., 2026, p. 2, Abstract, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-que-Q-Q2-quote.png]]

#### Supported By (Jiang et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]: The claim describes how accurately models assess reporting guidelines with and without an example
    - [[sysrev/dgraph/evidence/EVD - Default GPT-5 pipeline outscored the baseline|EVD E-F1 · Default GPT-5 pipeline outscored the baseline]] (supports): GPT-5 agreed reasonably well with experts without a worked example
    - [[sysrev/dgraph/evidence/EVD - Local Qwen-2.5 scored close to GPT-5|EVD E-F2 · Local Qwen-2.5 scored close to GPT-5]] (supports): Qwen-2.5 provides another zero-shot comparison against expert labels
    - [[sysrev/dgraph/evidence/EVD - Most frequent answers scored below both models|EVD E-F3 · Most frequent answers scored below both models]] (supports): The majority-class baseline shows that always choosing the common response scored lower
    - [[sysrev/dgraph/evidence/EVD - A matched example offered a small gain|EVD E-F13 · A matched example offered a small gain]] (supports): A single semantically matched example slightly improved the default F1 score

- [[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting|CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]: It describes how closely different classes of model can match each other on guideline assessment
    - [[sysrev/dgraph/evidence/EVD - Default GPT-5 pipeline outscored the baseline|EVD E-F1 · Default GPT-5 pipeline outscored the baseline]] (supports): GPT-5 provides the higher-capacity proprietary comparator
    - [[sysrev/dgraph/evidence/EVD - Local Qwen-2.5 scored close to GPT-5|EVD E-F2 · Local Qwen-2.5 scored close to GPT-5]] (supports): Qwen-2.5 provides the smaller open-weight comparator on the same benchmark
    - [[sysrev/dgraph/evidence/EVD - The open-weight model won some questions|EVD E-F18 · The open-weight model won some questions]] (supports): The open-weight model tied or beat the proprietary model on some questions despite trailing overall

- [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]: It identifies evidence retrieval as one factor in the accuracy of reporting assessments
    - [[sysrev/dgraph/evidence/EVD - Default GPT-5 pipeline outscored the baseline|EVD E-F1 · Default GPT-5 pipeline outscored the baseline]] (supports): The default system shows what the reporting assessment achieved using task-specific retrieval
    - [[sysrev/dgraph/evidence/EVD - Expert-selected passages improved all reporting scores|EVD E-F4 · Expert-selected passages improved all reporting scores]] (supports): Higher scores with expert-selected snippets show how strongly judgments depend on the evidence supplied
    - [[sysrev/dgraph/evidence/EVD - Direct full-text prompting scored lower|EVD E-F22 · Direct full-text prompting scored lower]] (supports): Direct full-text prompting scored lower than task-specific retrieval in the pilot
    - [[sysrev/dgraph/evidence/EVD - Asking the model to find passages helped|EVD E-F23 · Asking the model to find passages helped]] (supports): Asking the model to find relevant text first still scored below task-specific retrieval

- [[sysrev/dgraph/claims/CLM - With refinement, LLMs could help human assessors check how completely trials are reported|CLM C-C5 - With refinement, LLMs could help human assessors check how completely trials are reported.]]: It interprets model accuracy in terms of a possible supporting role for guideline checks
    - [[sysrev/dgraph/evidence/EVD - Automated retrieval fell short of expert agreement|EVD E-F20 · Automated retrieval fell short of expert agreement]] (supports): The automated model showed agreement with consensus but fell short of independent expert agreement
    - [[sysrev/dgraph/evidence/EVD - Expert passages narrowed the second-assessor gap|EVD E-F21 · Expert passages narrowed the second-assessor gap]] (supports): Expert-selected text improved the model's agreement with the reconciled labels

- [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]: It distinguishes demonstrated guideline assessment from the reliability needed in practice
    - [[sysrev/dgraph/evidence/EVD - Default GPT-5 pipeline outscored the baseline|EVD E-F1 · Default GPT-5 pipeline outscored the baseline]] (supports): GPT-5's scores show that it can assess reporting details but does not always match expert labels
    - [[sysrev/dgraph/evidence/EVD - Local Qwen-2.5 scored close to GPT-5|EVD E-F2 · Local Qwen-2.5 scored close to GPT-5]] (supports): Qwen-2.5 shows that the task is also feasible for a smaller open-weight model
    - [[sysrev/dgraph/evidence/EVD - Expert-selected passages improved all reporting scores|EVD E-F4 · Expert-selected passages improved all reporting scores]] (supports): Expert-selected snippets improved model performance, showing room to improve retrieval
    - [[sysrev/dgraph/evidence/EVD - Experts agreed more with reconciled labels|EVD E-F6 · Experts agreed more with reconciled labels]] (supports): Disagreement between experts puts the reliability of model judgments in context

#### Refuted By (Jiang et al. 2026)

- [[sysrev/dgraph/claims/CLM - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting|CLM C-C4b - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting.]]: It explains how much an explicit reasoning prompt improved alignment judgments
    - [[sysrev/dgraph/evidence/EVD - Default GPT-5 pipeline outscored the baseline|EVD E-F1 · Default GPT-5 pipeline outscored the baseline]] (supports): The default prompt provides the score with chain-of-thought
    - [[sysrev/dgraph/evidence/EVD - Skipping step-by-step prompting saved time and money|EVD E-F9 · Skipping step-by-step prompting saved time and money]] (supports): Removing chain-of-thought only slightly lowered the assessment scores

### Also asked in Kataoka et al. 2025

> [!info] Quotes
>
> "This study systematically evaluates LLM performance in PRISMA 2020 adherence assessment."<span class="cite" data-cite="Kataoka et al., 2025, p. 2, Introduction">6</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Kataoka et al., 2025, p. 2, Introduction, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-que-Q-Q2-quote.png]]

#### Supported By (Kataoka et al. 2025)

None recorded.

#### Refuted By (Kataoka et al. 2025)

- [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]: The claim explains why accuracy depends on whether a checklist item was reported or missing
    - [[sysrev/dgraph/evidence/EVD - Primary Models differed in what they detected|EVD E-F3 · Primary: Models differed in what they detected]] (supports): The development benchmark shows that models differ in their sensitivity and specificity
    - [[sysrev/dgraph/evidence/EVD - Primary Follow-up tests confirmed a model trade-off|EVD E-F4 · Primary: Follow-up tests confirmed a model trade-off]] (supports): The model comparison shows that models balance sensitivity and specificity differently
    - [[sysrev/dgraph/evidence/EVD - Primary Model differences persisted in rehabilitation reviews|EVD E-F5 · Primary: Model differences persisted in rehabilitation reviews]] (supports): The rehabilitation benchmark checks whether the model trade-offs persist in another clinical field

- [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]: The claim explains what the observed accuracy is sufficient for in practice
    - [[sysrev/dgraph/evidence/EVD - Primary Models differed in what they detected|EVD E-F3 · Primary: Models differed in what they detected]] (supports): Development results show that detecting reported items well does not guarantee reliable detection of omissions
    - [[sysrev/dgraph/evidence/EVD - Primary Model differences persisted in rehabilitation reviews|EVD E-F5 · Primary: Model differences persisted in rehabilitation reviews]] (supports): Validation results show that the same trade-off persists in another clinical field
    - [[sysrev/dgraph/evidence/EVD - Primary Abstract judgments matched human ratings less often|EVD E-F6 · Primary: Abstract judgments matched human ratings less often]] (supports): The expanded evaluation shows why even a model with high sensitivity still needs human oversight

### Also asked in Spiero et al. 2026

> [!info] Quotes
>
> "Here, we aimed to explore the potential of LLMs for the development of an automated checklist assessment tool for assessing the reporting quality of a highly active medical research field, that of prediction model studies, using the TRIPOD checklist (www.tripod-statement.org) [7,20]."<span class="cite" data-cite="Spiero et al., 2026, p. 2, Introduction">7</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Spiero et al., 2026, p. 2, Introduction, highlighted on the page.
>
> ![[spieroUsingLargeLanguage2026-que-Q-Q2-quote.png]]

#### Supported By (Spiero et al. 2026)

- [[sysrev/dgraph/claims/CLM - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing|CLM C-C1 - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing.]]: The claim sets a lower bound on checklist scoring performance by comparing it with a random baseline
    - [[sysrev/dgraph/evidence/EVD - Highest mean F1 for checklist scoring|EVD E-F1 · Highest mean F1 for checklist scoring]] (supports): This model matched reviewer checklist scores better than the prevalence-based random baseline
    - [[sysrev/dgraph/evidence/EVD - Highest precision for identifying reported items|EVD E-F2 · Highest precision for identifying reported items]] (supports): This model matched reviewer checklist scores better than the prevalence-based random baseline
    - [[sysrev/dgraph/evidence/EVD - Random baseline ignored the report text|EVD E-F6 · Random baseline ignored the report text]] (supports): The baseline showed how well random guesses matched reviewer checklist scores

- [[sysrev/dgraph/claims/CLM - LLMs show similar reporting checklist performance across some study designs|CLM C-C5 - LLMs show similar reporting checklist performance across some study designs.]]: The claim suggests that reporting checklist performance can be similar across study designs
    - [[sysrev/dgraph/evidence/EVD - Highest mean F1 for checklist scoring|EVD E-F1 · Highest mean F1 for checklist scoring]] (supports): This score provides one point of comparison with earlier work on trial reporting
    - [[sysrev/dgraph/evidence/EVD - Highest precision for identifying reported items|EVD E-F2 · Highest precision for identifying reported items]] (supports): This score provides one point of comparison with earlier work on trial reporting
    - [[sysrev/dgraph/evidence/EVD - Best local model for checklist scoring|EVD E-F3 · Best local model for checklist scoring]] (supports): This score provides one point of comparison with earlier work on trial reporting

#### Refuted By (Spiero et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment|CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]]: The claim explains what current scoring accuracy means for relying on LLM judgments
    - [[sysrev/dgraph/evidence/EVD - Highest mean F1 for checklist scoring|EVD E-F1 · Highest mean F1 for checklist scoring]] (supports): The model still made checklist scoring errors when compared with human reviewers
    - [[sysrev/dgraph/evidence/EVD - Highest precision for identifying reported items|EVD E-F2 · Highest precision for identifying reported items]] (supports): The model still made checklist scoring errors when compared with human reviewers
    - [[sysrev/dgraph/evidence/EVD - Human review accepted more supporting quotes|EVD E-F7 · Human review accepted more supporting quotes]] (supports): Human review found that some quotes did not adequately support checklist judgments

> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f7c-7edb-81fc-2557ba81609b |
| `draftID` | Q-Q3 |
| `title` | How accurately can LLMs evaluate research reports' alignment with reporting guidelines? |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/que; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/reporting-guideline-adherence-and-misreporting |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How accurately can LLMs evaluate research reports' alignment with reporting guidelines? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `que_tier` | primary |
| `que_tier_reason` | accuracy on one appraisal task |
| `answers_RQ` | P, I, O |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
