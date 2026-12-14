---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can LLMs evaluate research reports' methodological rigor?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f7d-7cfb-8a36-9a067df15a38
draftID: Q-Q4
title: "How accurately can LLMs evaluate research reports' methodological rigor?"
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/zhangLargeLanguageModels2026"
  - "paper/shereefdeenPilotStudyGenerative2025"
  - "paper/pitreChatGPTAssessingRisk2023"
  - "paper/okekeComparativePerformanceLarge2026"
  - "paper/nyrhiLargeLanguageModels2026"
  - "paper/lettnerNewPeerReviewer2026"
  - "paper/foreroAutomatedAnalysesRisk2025"
  - "paper/chengHeadToHeadEvaluationLarge2026"
  - "paper/adamLargeLanguageModel2026"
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
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "2"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How accurately can LLMs evaluate research reports' methodological rigor?"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
que_tier: primary
que_tier_reason: "accuracy on one appraisal task"
answers_RQ: "P, I, O"
taskType: "Risk-of-bias and critical appraisal"
---

## Question

How accurately can LLMs evaluate research reports' methodological rigor?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]
> [[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]
> [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]
> [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]
> [[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]
> [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]
> [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]
> [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]
> [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]
> [[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) and methodological rigor (AMSTAR) of systematic reviews, and degree of pragmatism of clinical trials (PRECIS-2)."<span class="cite" data-cite="Woelfle et al., 2024, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Woelfle et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-que-Q-Q4-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs alone appraise review methodology less accurately than human raters|CLM C-C1b - LLMs alone appraise review methodology less accurately than human raters.]]
    - [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods|EVD E-F2 · Models trailed humans on review methods]]

- [[sysrev/dgraph/claims/CLM - Page-image input gives LLMs only a modest advantage in evidence appraisal|CLM C-C5 - Page-image input gives LLMs only a modest advantage in evidence appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Claude led on average, not everywhere|EVD E-F4 · Claude led on average, not everywhere]]

- [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back|EVD E-F6 · Stricter agreement sent most methods items back]]
- [[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off|EVD E-F9 · Two methods pairings illustrate the trade-off]]
- [[sysrev/dgraph/evidence/EVD - Claude repeated methods ratings most consistently|EVD E-F14 · Claude repeated methods ratings most consistently]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.

### Also asked in Adam et al. 2026

> [!info] Quotes
>
> "In this study, we aim to evaluate the performance of a large language model (LLM) when given the questions from the RoB tool and the relevant passages from the full-text papers in assessing RoB in observational studies of environmental exposures and health outcomes."<span class="cite" data-cite="Adam et al., 2026, p. 1, Abstract">2</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Adam et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-que-Q-Q1-quote.png]]

#### Supported By (Adam et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can flag risk-of-bias judgments for humans to check|CLM C-C1a - LLMs can flag risk-of-bias judgments for humans to check.]]: The claim identifies a supervised use for risk-of-bias judgments that are not reliably exact

- [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]: The claim identifies a use for stricter judgments without assuming that they are more accurate
    - [[sysrev/dgraph/evidence/EVD - GPT-5-mini usually rated mismatches more strictly|EVD E-F14 · GPT-5-mini usually rated mismatches more strictly]] (supports): The model rated risk higher than human consensus far more often than it rated it lower
    - [[sysrev/dgraph/evidence/EVD - Expert reconsideration sometimes favored the model|EVD E-F25 · Expert reconsideration sometimes favored the model]] (refutes): The expert sometimes sided with the model, so some flagged disagreements merited reconsideration
    - [[sysrev/dgraph/evidence/EVD - Missing details often prompted higher ratings|EVD E-F26 · Missing details often prompted higher ratings]] (refutes): The analysis shows that missing information often prompted stricter judgments than human reviewers made

#### Refuted By (Adam et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs are not reliable enough to act as independent second reviewers for risk of bias|CLM C-C1b - LLMs are not reliable enough to act as independent second reviewers for risk of bias.]]: The claim states a practical limit on using model judgments without oversight
    - [[sysrev/dgraph/evidence/EVD - The first reviewer matched consensus more often|EVD E-F8 · The first reviewer matched consensus more often]] (supports): The first human reviewer's agreement provides a benchmark for the independent reviewer role
    - [[sysrev/dgraph/evidence/EVD - The second reviewer also matched more often|EVD E-F9 · The second reviewer also matched more often]] (supports): The second human reviewer's agreement provides a benchmark for the independent reviewer role
    - [[sysrev/dgraph/evidence/EVD - GPT-5-mini varied across repeated assessments|EVD E-F18 · GPT-5-mini varied across repeated assessments]] (supports): Exact labels varied across repeated runs, limiting their reliability without oversight
    - [[sysrev/dgraph/evidence/EVD - Gemini-3 also varied across repeated assessments|EVD E-F19 · Gemini-3 also varied across repeated assessments]] (supports): Exact labels varied across repeated runs, limiting their reliability without oversight

- [[sysrev/dgraph/claims/CLM - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments|CLM C-C4 - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments.]]: The claim states whether access to full research reports meaningfully improves appraisal accuracy
    - [[sysrev/dgraph/evidence/EVD - Model-selected passages yielded higher exact agreement|EVD E-F23 · Model-selected passages yielded higher exact agreement]] (supports): Exact agreement after model retrieval shows how closely full-text appraisal matched expert labels
    - [[sysrev/dgraph/evidence/EVD - Directional agreement changed little after retrieval|EVD E-F24 · Directional agreement changed little after retrieval]] (supports): Directional agreement after model retrieval shows how closely full-text appraisal matched the experts' risk direction

- [[sysrev/dgraph/claims/CLM - Majority voting across runs of the same LLM does not improve risk-of-bias ratings|CLM C-C5 - Majority voting across runs of the same LLM does not improve risk-of-bias ratings.]]: The claim addresses whether combining repeated judgments improves appraisal accuracy
    - [[sysrev/dgraph/evidence/EVD - Voting gave GPT-5-mini little benefit|EVD E-F20 · Voting gave GPT-5-mini little benefit]] (supports): Voting across GPT-5-mini runs yielded little change from the single-run result
    - [[sysrev/dgraph/evidence/EVD - Voting gave Gemini-3 little benefit|EVD E-F21 · Voting gave Gemini-3 little benefit]] (supports): The Gemini-3 vote was checked against human consensus and did not show a performance gain

### Also asked in Cheng et al. 2026

> [!info] Quotes
>
> "To this end, we systematically evaluated the accuracy, consistency, and efficiency of two representative LLMs in conducting Cochrane Risk of Bias 2 (RoB-2) assessments, through a head-to-head comparison integrated with a two-phase analytical design that introduced post-hoc chain-of-thought prompt optimization to mirror the human adjudication process."<span class="cite" data-cite="Cheng et al., 2026, p. 1, Abstract">3</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Cheng et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-que-Q-Q1-quote.png]]

#### Supported By (Cheng et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns|CLM C-C1a - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns.]]: The claim addresses accuracy when low-risk domains are separated from all domains with concerns
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]] (supports): DeepSeek-R1 often matched the human binary ratings with the revised prompts
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]] (supports): ChatGPT-5 often matched the human binary ratings with the revised prompts

- [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories|CLM C-C1b - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories.]]: The claim addresses overall accuracy when models must distinguish all risk categories
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]] (supports): DeepSeek-R1 often matched the human ternary ratings with the revised prompts
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]] (supports): ChatGPT-5 often matched the human ternary ratings with the revised prompts

- [[sysrev/dgraph/claims/CLM - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias|CLM C-C2b - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias.]]: Agreement with human reference ratings is one measure of appraisal accuracy
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]] (supports): DeepSeek-R1's ternary ratings show agreement with the human reference
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]] (supports): ChatGPT-5's ternary ratings show agreement with the human reference

#### Refuted By (Cheng et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]: The claim distinguishes useful appraisal accuracy from the reliability needed for autonomous use
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]] (supports): DeepSeek-R1's binary performance shows that it can carry out an initial risk appraisal
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]] (supports): ChatGPT-5's binary performance shows that it can carry out an initial risk appraisal
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]] (supports): DeepSeek-R1's ternary results show useful but imperfect agreement with human ratings
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]] (supports): ChatGPT-5's ternary results show useful but imperfect agreement with human ratings
    - [[sysrev/dgraph/evidence/EVD - Model responses took less time than manual appraisal|EVD E-F10 · Model responses took less time than manual appraisal]] (supports): Shorter processing times make the models practical as appraisal aids
    - [[sysrev/dgraph/evidence/EVD - Models matched human low-risk ratings most often|EVD E-F18 · Models matched human low-risk ratings most often]] (supports): Weak performance on high-risk ratings shows why human oversight remains necessary

### Also asked in Forero et al. 2025

> [!info] Quotes
>
> "To explore the performance of 4 large language model (LLM) chatbots for the analysis of 2 of the most commonly used tools for the advanced analysis of systematic reviews (SRs) and meta-analyses."<span class="cite" data-cite="Forero et al., 2025, p. 1471, Abstract">4</span>

> [!grounding]- Grounding screenshot: quote, p. 1471
> **Caption:** The quote from Forero et al., 2025, p. 1471, Abstract, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-que-Q-Q1-quote.png]]

#### Supported By (Forero et al. 2025)

- [[sysrev/dgraph/claims/CLM - A chatbot can lead its peers in both accuracy and agreement with experts on review risk of bias|CLM C-C1a - A chatbot can lead its peers in both accuracy and agreement with experts on review risk of bias.]]: The comparison shows how the leading chatbot performs when judging risk of bias
    - [[sysrev/dgraph/evidence/EVD - Gemini led on overall ROBIS accuracy|EVD E-F1 · Gemini led on overall ROBIS accuracy]] (supports): The leading chatbot matches expert risk-of-bias ratings most accurately
    - [[sysrev/dgraph/evidence/EVD - Gemini led on chance-adjusted ROBIS agreement|EVD E-F5 · Gemini led on chance-adjusted ROBIS agreement]] (supports): The same chatbot leads the comparison on interrater reliability for risk of bias

- [[sysrev/dgraph/claims/CLM - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings|CLM C-C1b - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings.]]: The comparison shows why the most accurate chatbot need not have the strongest agreement with experts
    - [[sysrev/dgraph/evidence/EVD - Gemini tied for highest confidence-rating accuracy|EVD E-F9 · Gemini tied for highest confidence-rating accuracy]] (supports): Gemini shares the accuracy lead on review confidence ratings
    - [[sysrev/dgraph/evidence/EVD - QWEN shared the highest confidence-rating accuracy|EVD E-F10 · QWEN shared the highest confidence-rating accuracy]] (supports): QWEN ties Gemini on the accuracy of review confidence ratings
    - [[sysrev/dgraph/evidence/EVD - Gemini trailed QWEN after chance adjustment|EVD E-F13 · Gemini trailed QWEN after chance adjustment]] (supports): Gemini does not lead on interrater reliability for review confidence
    - [[sysrev/dgraph/evidence/EVD - QWEN led on chance-adjusted confidence agreement|EVD E-F14 · QWEN led on chance-adjusted confidence agreement]] (supports): QWEN exceeds Gemini on interrater reliability for review confidence

- [[sysrev/dgraph/claims/CLM - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias|CLM C-C2a - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias.]]: The comparison shows how a runner-up chatbot ranks when judging review risk of bias
    - [[sysrev/dgraph/evidence/EVD - ChatGPT ranked second on overall ROBIS accuracy|EVD E-F2 · ChatGPT ranked second on overall ROBIS accuracy]] (supports): ChatGPT ranks just below the leader on risk-of-bias accuracy
    - [[sysrev/dgraph/evidence/EVD - ChatGPT showed low chance-adjusted ROBIS agreement|EVD E-F6 · ChatGPT showed low chance-adjusted ROBIS agreement]] (supports): ChatGPT also ranks just below the leader on risk-of-bias interrater reliability

- [[sysrev/dgraph/claims/CLM - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings|CLM C-C2b - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings.]]: The comparison shows that an accuracy tie can mask differences in agreement with experts
    - [[sysrev/dgraph/evidence/EVD - Gemini tied for highest confidence-rating accuracy|EVD E-F9 · Gemini tied for highest confidence-rating accuracy]] (supports): Gemini has the same accuracy as QWEN on review confidence ratings
    - [[sysrev/dgraph/evidence/EVD - QWEN shared the highest confidence-rating accuracy|EVD E-F10 · QWEN shared the highest confidence-rating accuracy]] (supports): QWEN has the same accuracy as Gemini on review confidence ratings
    - [[sysrev/dgraph/evidence/EVD - Gemini trailed QWEN after chance adjustment|EVD E-F13 · Gemini trailed QWEN after chance adjustment]] (supports): Gemini has lower interrater reliability despite the accuracy tie
    - [[sysrev/dgraph/evidence/EVD - QWEN led on chance-adjusted confidence agreement|EVD E-F14 · QWEN led on chance-adjusted confidence agreement]] (supports): QWEN has higher interrater reliability despite the accuracy tie

#### Refuted By (Forero et al. 2025)

- [[sysrev/dgraph/claims/CLM - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do|CLM C-C3a - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do.]]: Underestimating risk of bias is one way a chatbot's appraisal can differ from an expert's
    - [[sysrev/dgraph/evidence/EVD - Some chatbots understated risk of bias|EVD E-F18 · Some chatbots understated risk of bias]] (supports): The ROBIS error analysis found lower risk-of-bias ratings than those given by experts

- [[sysrev/dgraph/claims/CLM - Some chatbots rate confidence in systematic review results higher than human experts do|CLM C-C3b - Some chatbots rate confidence in systematic review results higher than human experts do.]]: Overstating confidence is one way a chatbot's appraisal can differ from an expert's
    - [[sysrev/dgraph/evidence/EVD - Some chatbots overstated confidence in results|EVD E-F19 · Some chatbots overstated confidence in results]] (supports): The AMSTAR 2 error analysis found instances of higher confidence ratings than experts gave

- [[sysrev/dgraph/claims/CLM - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews|CLM C-C4 - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews.]]: A preference for middle ratings could explain a pattern of errors in review appraisal
    - [[sysrev/dgraph/evidence/EVD - Some chatbots understated risk of bias|EVD E-F18 · Some chatbots understated risk of bias]] (supports): One chatbot repeatedly chose moderate even though it was not a valid risk-of-bias rating

- [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]: The claim explains why appraisal errors matter for relying on chatbots in research
    - [[sysrev/dgraph/evidence/EVD - Gemini led on overall ROBIS accuracy|EVD E-F1 · Gemini led on overall ROBIS accuracy]] (supports): The accuracy comparison measures errors in overall risk-of-bias ratings
    - [[sysrev/dgraph/evidence/EVD - ChatGPT ranked second on overall ROBIS accuracy|EVD E-F2 · ChatGPT ranked second on overall ROBIS accuracy]] (supports): The accuracy comparison measures errors in overall risk-of-bias ratings
    - [[sysrev/dgraph/evidence/EVD - DeepSeek tied Gemini on two ROBIS domains|EVD E-F3 · DeepSeek tied Gemini on two ROBIS domains]] (supports): The accuracy comparison measures errors in overall risk-of-bias ratings
    - [[sysrev/dgraph/evidence/EVD - QWEN matched no overall ROBIS ratings|EVD E-F4 · QWEN matched no overall ROBIS ratings]] (supports): The accuracy comparison measures errors in overall risk-of-bias ratings
    - [[sysrev/dgraph/evidence/EVD - Gemini led on chance-adjusted ROBIS agreement|EVD E-F5 · Gemini led on chance-adjusted ROBIS agreement]] (supports): The reliability comparison measures agreement with experts on overall risk of bias
    - [[sysrev/dgraph/evidence/EVD - ChatGPT showed low chance-adjusted ROBIS agreement|EVD E-F6 · ChatGPT showed low chance-adjusted ROBIS agreement]] (supports): The reliability comparison measures agreement with experts on overall risk of bias
    - [[sysrev/dgraph/evidence/EVD - DeepSeek’s ROBIS agreement was near chance|EVD E-F7 · DeepSeek’s ROBIS agreement was near chance]] (supports): The reliability comparison measures agreement with experts on overall risk of bias
    - [[sysrev/dgraph/evidence/EVD - QWEN’s ROBIS agreement fell below chance|EVD E-F8 · QWEN’s ROBIS agreement fell below chance]] (supports): The reliability comparison measures agreement with experts on overall risk of bias
    - [[sysrev/dgraph/evidence/EVD - ChatGPT trailed both leaders on confidence|EVD E-F11 · ChatGPT trailed both leaders on confidence]] (supports): The accuracy comparison measures errors in overall review confidence ratings
    - [[sysrev/dgraph/evidence/EVD - DeepSeek scored better on individual items|EVD E-F12 · DeepSeek scored better on individual items]] (supports): The accuracy comparison measures errors in overall review confidence ratings
    - [[sysrev/dgraph/evidence/EVD - ChatGPT showed moderate agreement on confidence|EVD E-F15 · ChatGPT showed moderate agreement on confidence]] (supports): The reliability comparison measures agreement with experts on overall review confidence
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed low agreement on confidence|EVD E-F16 · DeepSeek showed low agreement on confidence]] (supports): The reliability comparison measures agreement with experts on overall review confidence
    - [[sysrev/dgraph/evidence/EVD - Some chatbots understated risk of bias|EVD E-F18 · Some chatbots understated risk of bias]] (supports): Underestimated bias and repeated invalid ratings show concrete risks of relying on chatbot appraisals
    - [[sysrev/dgraph/evidence/EVD - Some chatbots overstated confidence in results|EVD E-F19 · Some chatbots overstated confidence in results]] (supports): Overstated confidence and nearly fixed ratings show concrete risks of relying on chatbot appraisals

### Also asked in Lettner et al. 2026

> [!info] Quotes
>
> "To compare the performance of AI models and human raters in RoB assessment of randomized controlled trials (RCTs) using the revised JBI critical appraisal tool."<span class="cite" data-cite="Lettner et al., 2026, p. 1445, Abstract">5</span>

> [!grounding]- Grounding screenshot: quote, p. 1445
> **Caption:** The quote from Lettner et al., 2026, p. 1445, Abstract, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-que-Q-Q1-quote.png]]

#### Supported By (Lettner et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can reliably assess risk of bias when checklist criteria are clear and predictable|CLM C-C1 - LLMs can reliably assess risk of bias when checklist criteria are clear and predictable.]]: The claim identifies when LLMs can assess trial methods reliably
    - [[sysrev/dgraph/evidence/EVD - All raters matched on some checklist items|EVD E-F1 · All raters matched on some checklist items]] (supports): The finding shows where models handled predictable appraisal criteria well
    - [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]] (supports): The model's agreement with the expert across criteria helps identify where checklist appraisal works
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]] (supports): The model's agreement with the expert across criteria helps identify where checklist appraisal works

#### Refuted By (Lettner et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias|CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]: Reversing an expert judgment limits the validity of an appraisal
    - [[sysrev/dgraph/evidence/EVD - Trial design drew the least agreement|EVD E-F2 · Trial design drew the least agreement]] (supports): The finding identifies appraisal criteria where models struggled with interpretation
    - [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]] (supports): The model's deviations from the expert show where standalone judgments can diverge
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]] (supports): The model's deviations from the expert show where standalone judgments can diverge
    - [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]] (supports): The finding counts outright reversals of the expert's yes and no judgments

- [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]: The claim compares appraisal performance when the criteria require interpretation
    - [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]] (supports): The model's deviations from the expert provide one side of the human-model comparison
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]] (supports): The model's deviations from the expert provide one side of the human-model comparison
    - [[sysrev/dgraph/evidence/EVD - The less experienced reviewer differed less often|EVD E-F5 · The less experienced reviewer differed less often]] (supports): The novice reviewer's deviation rate gives the model error rates a human benchmark
    - [[sysrev/dgraph/evidence/EVD - The human pair matched on most items|EVD E-F7 · The human pair matched on most items]] (supports): Agreement between the human reviewers gives the model results a human benchmark
    - [[sysrev/dgraph/evidence/EVD - Human and model pairs ranked items similarly|EVD E-F8 · Human and model pairs ranked items similarly]] (supports): The agreement results help compare human and model judgments
    - [[sysrev/dgraph/evidence/EVD - Model ratings correlated most strongly with each other|EVD E-F9 · Model ratings correlated most strongly with each other]] (supports): The agreement results help compare human and model judgments
    - [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]] (supports): The reversal counts compare how often models and the novice reached the opposite judgment from the expert

### Also asked in Nyrhi et al. 2026

> [!info] Quotes
>
> "Advances in reasoning-enabled models warrant evaluation of their accuracy and consistency for RoB screening across randomised trials to reduce reviewer workload."<span class="cite" data-cite="Nyrhi et al., 2026, p. 1, Abstract">6</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Nyrhi et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[nyrhiLargeLanguageModels2026-que-Q-Q1-quote.png]]

#### Supported By (Nyrhi et al. 2026)

- [[sysrev/dgraph/claims/CLM - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers|CLM C-C3 - On contextual bias assessments, the best LLM agreement approaches levels reported for trained reviewers.]]: The claim puts screening agreement on the more contextual tool in perspective
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]] (refutes): This model's result helps establish the range of agreement on the contextual tool
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): This result sets the upper end of model agreement used for the comparison with trained reviewers
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]] (refutes): This model's lower result helps distinguish the best agreement from typical model agreement
    - [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]] (refutes): This model's result helps show that the comparison to trained reviewers is about the best model

#### Refuted By (Nyrhi et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to judge trial risk of bias without human oversight|CLM C-C1 - LLMs are not yet reliable enough to judge trial risk of bias without human oversight.]]: The claim sets a limit on using LLMs alone to screen trials for bias
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]] (supports): The model's fair agreement on the simpler tool falls short of what the authors consider reliable
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)|EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]] (supports): The model shows only fair agreement with expert ratings on the simpler tool
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]] (supports): The model's fair agreement on the simpler tool does not establish independent reliability
    - [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]] (supports): The model agrees only fairly with the published ratings on the simpler tool
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): Weak agreement on the newer tool limits confidence in this model's ratings without review
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): Even the best kappa on the newer tool shows limited agreement with expert ratings
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): The model's low agreement on the newer tool argues against independent use
    - [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): The model's agreement on the newer tool does not support replacing expert judgment
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F21 · ChatGPT o3 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): This model's diagnostic results show limitations in separating risk categories on the newer tool
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F22 · Gemini Flash 2.0 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): The diagnostic results show why agreement alone does not establish readiness for independent use
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F23 · DeepSeek v3 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): The model's diagnostic performance on the newer tool shows errors that matter for independent use
    - [[sysrev/dgraph/evidence/EVD - Grok 3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F24 · Grok 3 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): The diagnostic results show that the model did not reliably distinguish risk levels on the newer tool

- [[sysrev/dgraph/claims/CLM - LLMs show only fair agreement with expert ratings on basic risk-of-bias checks|CLM C-C2 - LLMs show only fair agreement with expert ratings on basic risk-of-bias checks.]]: Fair agreement describes how well model ratings serve as a basic bias screen
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]] (supports): This model's agreement with the basic tool's expert ratings was fair
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)|EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]] (supports): This model also showed fair agreement with expert ratings on the basic tool
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]] (supports): This model's agreement with expert ratings was fair on the basic tool
    - [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]] (supports): This model provides another instance of fair agreement on the basic tool

- [[sysrev/dgraph/claims/CLM - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments|CLM C-C6 - LLMs distinguish trial bias levels better on simple categorical checks than on contextual assessments.]]: The claim identifies which kind of bias check the models handle better
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F1 · ChatGPT o3 agreement on RoB 1 (Table 2, p. 4)]] (supports): This agreement result provides a basic-tool baseline for the comparison
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)|EVD E-F2 · Gemini Flash 2.0 agreement on RoB 1 (Table 2, p. 4)]] (supports): This model's agreement on the basic tool helps establish the cross-tool contrast
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F3 · DeepSeek v3 agreement on RoB 1 (Table 2, p. 4)]] (supports): This finding anchors the comparison at the stronger end of basic-tool agreement
    - [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on RoB 1 (Table 2, p. 4)|EVD E-F4 · Grok 3 agreement on RoB 1 (Table 2, p. 4)]] (supports): This finding adds another model's basic-tool agreement to the comparison
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F5 · ChatGPT o3 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): This finding shows limited model agreement on the more contextual tool
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F6 · Gemini Flash 2.0 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): This finding shows that even the highest kappa on the contextual tool was low
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F7 · DeepSeek v3 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): This contextual-tool agreement result can be compared with the same model's basic-tool result
    - [[sysrev/dgraph/evidence/EVD - Grok 3 agreement on overall RoB 2 (Table 2, p. 4)|EVD E-F8 · Grok 3 agreement on overall RoB 2 (Table 2, p. 4)]] (supports): This finding adds another model's contextual-tool agreement to the comparison
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 trial classification on RoB 1 (Table 3, p. 6)|EVD E-F17 · ChatGPT o3 trial classification on RoB 1 (Table 3, p. 6)]] (supports): This finding measures how well the model distinguished bias levels on the basic tool
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 trial classification on RoB 1 (Table 3, p. 6)|EVD E-F18 · Gemini Flash 2.0 trial classification on RoB 1 (Table 3, p. 6)]] (supports): This finding contributes another model's diagnostic results on the basic tool
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 trial classification on RoB 1 (Table 3, p. 6)|EVD E-F19 · DeepSeek v3 trial classification on RoB 1 (Table 3, p. 6)]] (supports): This finding measures the non-reasoning model's ability to separate bias levels on the basic tool
    - [[sysrev/dgraph/evidence/EVD - Grok 3 trial classification on RoB 1 (Table 3, p. 6)|EVD E-F20 · Grok 3 trial classification on RoB 1 (Table 3, p. 6)]] (supports): This finding provides basic-tool diagnostic results for the cross-tool comparison
    - [[sysrev/dgraph/evidence/EVD - ChatGPT o3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F21 · ChatGPT o3 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): This finding measures how well the model distinguished bias levels on the contextual tool
    - [[sysrev/dgraph/evidence/EVD - Gemini Flash 2.0 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F22 · Gemini Flash 2.0 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): This finding adds another model's contextual-tool diagnostic results to the comparison
    - [[sysrev/dgraph/evidence/EVD - DeepSeek v3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F23 · DeepSeek v3 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): This finding measures the non-reasoning model's ability to separate bias levels on the contextual tool
    - [[sysrev/dgraph/evidence/EVD - Grok 3 trial classification on overall RoB 2 (Table 4, p. 6)|EVD E-F24 · Grok 3 trial classification on overall RoB 2 (Table 4, p. 6)]] (supports): This finding provides contextual-tool diagnostic results for the cross-tool comparison

### Also asked in Okeke et al. 2026

> [!info] Quotes
>
> "To compare the performance of LLMs from 6 major artificial intelligence (AI) technology providers against human expert assessments in appraising bias in published RWE studies using the Appraisal of Potential Bias in Real-World Evidence Studies framework."<span class="cite" data-cite="Okeke et al., 2026, p. 1062, Abstract">7</span>

> [!grounding]- Grounding screenshot: quote, p. 1062
> **Caption:** The quote from Okeke et al., 2026, p. 1062, Abstract, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-que-Q-Q1-quote.png]]

#### Supported By (Okeke et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]: The claim distinguishes appraisal across bias categories from accuracy averaged over all items
    - [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]] (refutes): Overall accuracy provides the comparison for judging performance across bias categories
    - [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]] (refutes): F1 scores show performance when less common classes receive equal weight
    - [[sysrev/dgraph/evidence/EVD - Primary Anthropic’s models differed substantially|EVD E-F4 · Primary: Anthropic’s models differed substantially]] (refutes): The classification results help show what overall accuracy can miss
    - [[sysrev/dgraph/evidence/EVD - Primary OpenAI’s models spanned both extremes|EVD E-F5 · Primary: OpenAI’s models spanned both extremes]] (refutes): The classification results help assess performance beyond the most common judgments
    - [[sysrev/dgraph/evidence/EVD - Primary xAI’s configurations were not interchangeable|EVD E-F7 · Primary: xAI’s configurations were not interchangeable]] (refutes): The results help assess judgments that an overall accuracy figure can obscure

- [[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal|CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]: The claim identifies which kinds of models may be better suited to detailed bias appraisal
    - [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]] (supports): Accuracy differences show why model choice matters for detailed appraisal
    - [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]] (supports): Differences in classification balance matter when detailed appraisal covers less common judgments

#### Refuted By (Okeke et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]: The claim says that accuracy in assessing risk of bias depends on the model
    - [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]] (supports): Overall accuracy shows how often models match the reference judgments
    - [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]] (supports): F1 scores show how classification performance differs across models
    - [[sysrev/dgraph/evidence/EVD - Primary Different models led precision and recall|EVD E-F3 · Primary: Different models led precision and recall]] (supports): The comparison with human judgments adds evidence of uneven model performance

- [[sysrev/dgraph/claims/CLM - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments|CLM C-C2 - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments.]]: The claim describes how limited overall model accuracy is on structured bias appraisal
    - [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]] (supports): Overall item accuracy shows how often even the best models miss the reference judgment

- [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]: The claim explains what limited risk-of-bias accuracy means for using models in practice
    - [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]] (supports): Limited accuracy against adjudicated judgments weighs against replacing expert review
    - [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]] (supports): Uneven classification performance weighs against relying on models alone
    - [[sysrev/dgraph/evidence/EVD - Primary Model appraisals took less time|EVD E-F10 · Primary: Model appraisals took less time]] (supports): Faster appraisals give models a practical role even when experts retain the final judgment

### Also asked in Pitre et al. 2023

> [!info] Quotes
>
> "To evaluate the reliability of ChatGPT for performing risk of bias assessments of randomized trials."<span class="cite" data-cite="Pitre et al., 2023, p. 2, Abstract">8</span>

#### Supported By (Pitre et al. 2023)

None recorded.

#### Refuted By (Pitre et al. 2023)

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment|CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]: The claim answers the study aim by saying that agreement with reviewers is too low to assist with appraisal
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]] (supports): Overall agreement with reviewers was weak with the optimized prompt
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]] (supports): Overall agreement with reviewers was weak with the minimal prompt
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]] (supports): Overall agreement with reviewers was weak with the maximal prompt
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt fair agreement on randomization|EVD E-F4 · Optimized prompt: fair agreement on randomization]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on randomization|EVD E-F5 · Minimal prompt: slight agreement on randomization]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on randomization|EVD E-F6 · Maximal prompt: slight agreement on randomization]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt weakest agreement on intervention deviations|EVD E-F7 · Optimized prompt: weakest agreement on intervention deviations]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on intervention deviations|EVD E-F8 · Minimal prompt: slight agreement on intervention deviations]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on intervention deviations|EVD E-F9 · Maximal prompt: slight agreement on intervention deviations]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt best agreement on missing data|EVD E-F10 · Optimized prompt: best agreement on missing data]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt fair agreement on missing data|EVD E-F11 · Minimal prompt: fair agreement on missing data]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on missing data|EVD E-F12 · Maximal prompt: slight agreement on missing data]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on outcome measurement|EVD E-F13 · Optimized prompt: slight agreement on outcome measurement]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on outcome measurement|EVD E-F14 · Minimal prompt: slight agreement on outcome measurement]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on outcome measurement|EVD E-F15 · Maximal prompt: slight agreement on outcome measurement]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on selective reporting|EVD E-F16 · Optimized prompt: slight agreement on selective reporting]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt fair agreement on selective reporting|EVD E-F17 · Minimal prompt: fair agreement on selective reporting]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt fair agreement on selective reporting|EVD E-F18 · Maximal prompt: fair agreement on selective reporting]] (supports): Agreement on this bias domain contributes to the evidence of poor alignment with reviewers

- [[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail|CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]]: The claim says how agreement with reviewers changes when the model receives different prompts
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]] (supports): The optimized prompt supplies an overall agreement estimate for comparison with the other prompts
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]] (supports): The minimal prompt supplies an overall agreement estimate for comparison with the other prompts
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]] (supports): The maximal prompt supplies an overall agreement estimate for comparison with the other prompts
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt fair agreement on randomization|EVD E-F4 · Optimized prompt: fair agreement on randomization]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on randomization|EVD E-F5 · Minimal prompt: slight agreement on randomization]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on randomization|EVD E-F6 · Maximal prompt: slight agreement on randomization]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt weakest agreement on intervention deviations|EVD E-F7 · Optimized prompt: weakest agreement on intervention deviations]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on intervention deviations|EVD E-F8 · Minimal prompt: slight agreement on intervention deviations]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on intervention deviations|EVD E-F9 · Maximal prompt: slight agreement on intervention deviations]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt best agreement on missing data|EVD E-F10 · Optimized prompt: best agreement on missing data]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt fair agreement on missing data|EVD E-F11 · Minimal prompt: fair agreement on missing data]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on missing data|EVD E-F12 · Maximal prompt: slight agreement on missing data]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on outcome measurement|EVD E-F13 · Optimized prompt: slight agreement on outcome measurement]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on outcome measurement|EVD E-F14 · Minimal prompt: slight agreement on outcome measurement]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on outcome measurement|EVD E-F15 · Maximal prompt: slight agreement on outcome measurement]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on selective reporting|EVD E-F16 · Optimized prompt: slight agreement on selective reporting]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt fair agreement on selective reporting|EVD E-F17 · Minimal prompt: fair agreement on selective reporting]] (supports): This domain estimate contributes to the comparison of agreement across prompts
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt fair agreement on selective reporting|EVD E-F18 · Maximal prompt: fair agreement on selective reporting]] (supports): This domain estimate contributes to the comparison of agreement across prompts

- [[sysrev/dgraph/claims/CLM - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess|CLM C-C3 - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess.]]: The claim says whether the model judges bias more reliably in subgroups chosen as easier cases
    - [[sysrev/dgraph/evidence/EVD - Expected easier cases showed no clear gain|EVD E-F22 · Expected easier cases showed no clear gain]] (supports): Agreement stayed slight to fair in the subgroups the authors expected to be easier to assess

- [[sysrev/dgraph/claims/CLM - LLMs may judge trial bias more reliably if trained to distinguish low- from high-risk trial features|CLM C-C4 - LLMs may judge trial bias more reliably if trained to distinguish low- from high-risk trial features.]]: The claim identifies a possible way to improve the reliability of trial bias judgments
    - [[sysrev/dgraph/evidence/EVD - Model explanations revealed concrete judgment errors|EVD E-F24 · Model explanations revealed concrete judgment errors]] (supports): Confusion about low- and high-risk trial features motivates the training proposal, which the study did not test

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias|CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]]: The claim interprets the measured agreement as insufficient to replace human reviewers
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]] (supports): Weak overall agreement with the optimized prompt argues against replacing reviewers
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]] (supports): Weak overall agreement with the minimal prompt argues against replacing reviewers
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]] (supports): Weak overall agreement with the maximal prompt argues against replacing reviewers
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt pulled ratings toward the middle|EVD E-F19 · Optimized prompt pulled ratings toward the middle]] (supports): The optimized prompt often moved reviewers' low- and high-risk ratings to the middle category
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt also favored the middle|EVD E-F20 · Minimal prompt also favored the middle]] (supports): The minimal prompt often moved reviewers' low- and high-risk ratings to the middle category
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt showed the same rating shift|EVD E-F21 · Maximal prompt showed the same rating shift]] (supports): The maximal prompt often moved reviewers' low- and high-risk ratings to the middle category
    - [[sysrev/dgraph/evidence/EVD - Model explanations revealed concrete judgment errors|EVD E-F24 · Model explanations revealed concrete judgment errors]] (supports): Misapplied rules and flawed assumptions in the explanations give concrete reasons not to replace reviewers

- [[sysrev/dgraph/claims/CLM - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment|CLM C-C7 - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment.]]: The claim identifies a specialized approach worth testing given the general-purpose model's weak agreement
    - [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]] (supports): The optimized prompt's weak agreement motivates testing a specialized tool but does not establish its performance
    - [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]] (supports): The minimal prompt's weak agreement motivates testing a specialized tool but does not establish its performance
    - [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]] (supports): The maximal prompt's weak agreement motivates testing a specialized tool but does not establish its performance

### Also asked in Shereefdeen et al. 2025

> [!info] Quotes
>
> "This pilot study aims to evaluate the degree to which ChatGPT appraises qualitative research using popular appraisal tools compared to human assessments."<span class="cite" data-cite="Shereefdeen et al., 2025, p. 1, Abstract">9</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Shereefdeen et al., 2025, p. 1, Abstract, highlighted on the page.
>
> ![[shereefdeenPilotStudyGenerative2025-que-Q-Q1-quote.png]]

#### Supported By (Shereefdeen et al. 2025)

- [[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal|CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]: The claim identifies simpler reporting judgments as a relative strength
    - [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]] (supports): The CASP results give context for the relative strength on descriptive items
    - [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]] (supports): The JBI results give context for the relative strength on descriptive items
    - [[sysrev/dgraph/evidence/EVD - High agreement on aims reflected uniform ratings|EVD E-F3 · High agreement on aims reflected uniform ratings]] (supports): The study aims result tests a simple reporting judgment
    - [[sysrev/dgraph/evidence/EVD - CASP ethics ratings showed moderate adjusted agreement|EVD E-F9 · CASP ethics ratings showed moderate adjusted agreement]] (supports): The ethics result tests alignment on a reporting-related item
    - [[sysrev/dgraph/evidence/EVD - Both sides agreed on research value|EVD E-F12 · Both sides agreed on research value]] (supports): The research value result shows alignment on a descriptive item
    - [[sysrev/dgraph/evidence/EVD - Participant voice ratings showed close agreement|EVD E-F20 · Participant voice ratings showed close agreement]] (supports): The participant voices result tests whether the model and reviewers recognized the same reporting feature
    - [[sysrev/dgraph/evidence/EVD - Ethical approval matched more often than kappa suggests|EVD E-F21 · Ethical approval matched more often than kappa suggests]] (refutes): The ethical approval result tests a concrete reporting feature
    - [[sysrev/dgraph/evidence/EVD - ChatGPT marked every study aim clear|EVD E-F24 · ChatGPT marked every study aim clear]] (supports): The model and human reviewers nearly always marked study aims yes
    - [[sysrev/dgraph/evidence/EVD - Equal ethics totals hid differences in ratings|EVD E-F30 · Equal ethics totals hid differences in ratings]] (supports): Both sides used yes equally often for ethics, though their other ratings differed
    - [[sysrev/dgraph/evidence/EVD - Both sides marked every report valuable|EVD E-F33 · Both sides marked every report valuable]] (supports): Both sides rated research value yes for every report
    - [[sysrev/dgraph/evidence/EVD - Participant voice ratings had equal positive totals|EVD E-F41 · Participant voice ratings had equal positive totals]] (supports): Both sides marked participant voices yes equally often, though the other category totals differed
    - [[sysrev/dgraph/evidence/EVD - ChatGPT more often marked ethical approval present|EVD E-F42 · ChatGPT more often marked ethical approval present]] (supports): Both sides mostly rated ethical approval yes
    - [[sysrev/dgraph/evidence/EVD - Conclusion ratings nearly matched without adjusted agreement|EVD E-F43 · Conclusion ratings nearly matched without adjusted agreement]] (supports): The model differed from the unanimous human ratings on only one conclusion item

- [[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers|CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]]: The claim qualifies appraisal accuracy against reviewers as dependent on what the checklist asks
    - [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]] (supports): The CASP results provide one side of the comparison between checklists
    - [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]] (supports): The JBI results provide the other side of the comparison between checklists
    - [[sysrev/dgraph/evidence/EVD - Design and data collection fit matched closely|EVD E-F15 · Design and data collection fit matched closely]] (supports): Design and data collection fit illustrates an item about methodological congruity
    - [[sysrev/dgraph/evidence/EVD - Participant voice ratings showed close agreement|EVD E-F20 · Participant voice ratings showed close agreement]] (supports): Representation of participant voices illustrates a different kind of checklist judgment

#### Refuted By (Shereefdeen et al. 2025)

- [[sysrev/dgraph/claims/CLM - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation|CLM C-C2a - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation.]]: The claim identifies interpretive appraisal as a weak point against the human reference
    - [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]] (supports): The CASP results put the weakest interpretive items in the context of the full checklist
    - [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]] (supports): The JBI results put the weakest interpretive items in the context of the full checklist
    - [[sysrev/dgraph/evidence/EVD - Research design had the lowest CASP match|EVD E-F5 · Research design had the lowest CASP match]] (supports): The research design result tests agreement on an interpretive judgment
    - [[sysrev/dgraph/evidence/EVD - Researcher and participant relationships showed low agreement|EVD E-F8 · Researcher and participant relationships showed low agreement]] (supports): The researcher-participant result tests agreement on a context-dependent judgment
    - [[sysrev/dgraph/evidence/EVD - Worldview and methodology fit rarely matched|EVD E-F13 · Worldview and methodology fit rarely matched]] (supports): The worldview-methodology result tests agreement on a nuanced question of fit
    - [[sysrev/dgraph/evidence/EVD - Design and analysis fit showed limited agreement|EVD E-F16 · Design and analysis fit showed limited agreement]] (supports): The design-analysis result tests how well the model and reviewers aligned on methodological fit
    - [[sysrev/dgraph/evidence/EVD - Judgments about researcher influence rarely matched|EVD E-F19 · Judgments about researcher influence rarely matched]] (supports): The researcher influence result tests agreement on a judgment about the research context
    - [[sysrev/dgraph/evidence/EVD - ChatGPT more often endorsed the study design|EVD E-F26 · ChatGPT more often endorsed the study design]] (supports): The model mostly used yes for research design, while reviewers mostly used unclear
    - [[sysrev/dgraph/evidence/EVD - Relationship ratings differed in how they expressed doubt|EVD E-F29 · Relationship ratings differed in how they expressed doubt]] (supports): The model and reviewers favored different categories for researcher-participant ties
    - [[sysrev/dgraph/evidence/EVD - Reviewers and ChatGPT used different worldview ratings|EVD E-F34 · Reviewers and ChatGPT used different worldview ratings]] (supports): The model rarely used no for worldview-method fit, although reviewers always did
    - [[sysrev/dgraph/evidence/EVD - ChatGPT more often endorsed design and analysis fit|EVD E-F37 · ChatGPT more often endorsed design and analysis fit]] (supports): The model rated design-analysis fit yes much more often than reviewers
    - [[sysrev/dgraph/evidence/EVD - ChatGPT more often marked researcher influence unclear|EVD E-F40 · ChatGPT more often marked researcher influence unclear]] (supports): The model and reviewers favored different categories when judging researcher influence

- [[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal|CLM C-C4 - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal.]]: The claim sets a limit on using appraisals that do not consistently match human judgments
    - [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]] (supports): Variable agreement on CASP cautions against replacing human reviewers
    - [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]] (supports): Variable agreement on JBI also cautions against standalone use
    - [[sysrev/dgraph/evidence/EVD - Full checklist notes changed ratings little|EVD E-F44 · Full checklist notes changed ratings little]] (supports): More detailed checklist guidance did not resolve the inconsistency

### Also asked in Zhang et al. Not reported

> [!info] Quotes
>
> "Here, using causal mediation analysis as a representative methodological domain, we benchmarked state-of-the-art LLMs against expert human reviewers across 180 full-text scientific articles." (Zhang et al. Not reported, p. -27, Abstract)

> [!grounding]- Grounding screenshot: quote, p. -27
> **Caption:** The quote from Zhang et al. Not reported, p. -27, Abstract, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-que-Q-Q1-quote.png]]

#### Supported By (Zhang et al. Not reported)

- [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]: The claim identifies where LLMs can reach the average human reviewer’s performance
    - [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric|EVD E-F1 · Overall scores depended on the metric]] (supports): The overall comparison sets the human baseline for interpreting performance on simpler criteria
    - [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization|EVD E-F3 · Models came close on exposure randomization]] (supports): The comparison on straightforward criteria supports parity with average reviewers on explicit details
    - [[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing|EVD E-F4 · Reasoning models did better on timing]] (supports): The causal mediation result helps define the boundary of the claim about straightforward extraction
    - [[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify|EVD E-F5 · Baseline adjustment was easier to identify]] (supports): The criterion-level comparison helps show which details models can extract as well as people
    - [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]] (refutes): Performance on an individual criterion helps show why parity should be judged criterion by criterion
    - [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]] (refutes): Weak detection on difficult criteria limits the parity claim to straightforward extraction
    - [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer|EVD E-F9 · Interaction checks favored the top reviewer]] (refutes): Performance on harder judgments shows why parity on simple extraction does not imply parity across the appraisal
    - [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult|EVD E-F11 · Assumption and sensitivity checks remained difficult]] (refutes): Criterion-level errors help distinguish simple extraction from assessments that still challenge models

#### Refuted By (Zhang et al. Not reported)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: The claim answers whether the tested models reach the strongest human performance
    - [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric|EVD E-F1 · Overall scores depended on the metric]] (refutes): The overall benchmark compares model performance with the human reviewer baseline
    - [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization|EVD E-F3 · Models came close on exposure randomization]] (refutes): Strong performance on straightforward criteria does not establish parity across the full appraisal
    - [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]] (supports): Criterion-level performance adds context to the overall gap with the strongest reviewers
    - [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]] (supports): Poor detection on some criteria helps explain why high overall accuracy does not establish expert-level appraisal
    - [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer|EVD E-F9 · Interaction checks favored the top reviewer]] (supports): Results on difficult judgments show where model performance can fall short
    - [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult|EVD E-F11 · Assumption and sensitivity checks remained difficult]] (supports): Criterion-level errors help explain why strong models can still trail the best reviewers overall
    - [[sysrev/dgraph/evidence/EVD - Human performance varied across assigned reports|EVD E-F14 · Human performance varied across assigned reports]] (supports): The strongest reviewer’s results show how high the human benchmark was and where even that reviewer struggled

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
| `aliases` | QUE - How accurately can LLMs evaluate research reports' methodological rigor? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f7d-7cfb-8a36-9a067df15a38 |
| `draftID` | Q-Q4 |
| `title` | How accurately can LLMs evaluate research reports' methodological rigor? |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/que; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How accurately can LLMs evaluate research reports' methodological rigor? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `que_tier` | primary |
| `que_tier_reason` | accuracy on one appraisal task |
| `answers_RQ` | P, I, O |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
