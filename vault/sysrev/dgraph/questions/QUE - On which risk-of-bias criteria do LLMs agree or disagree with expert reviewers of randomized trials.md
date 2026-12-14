---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-7b06-7a93-b00c-993fd4aa7290
draftID: Q-Q4
title: "On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials?"
source: "[[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]"
citekey: lettnerNewPeerReviewer2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/que"
  - "paper/lettnerNewPeerReviewer2026"
  - "appraisal/construct-validity/high-risk"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "1446"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M2-H8
tripod_llm_pct: 75pct
summary: "On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials?"
que_tier: primary
que_tier_reason: "Measures which specific risk-of-bias criteria LLMs agree or disagree with experts on. It is a breakdown of the AI's accuracy by criterion, so it fills D and O (accuracy against the expert reference) for LLMs on trial reports. It is about the AI's performance itself, not the human baseline or an acceptance factor, so it counts as a primary answer."
answers_RQ: "P, I, R, D, O"
taskType: "Risk-of-bias and critical appraisal"
---

## Question

On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Specifically, we sought to determine the extent of agreement between AI- and human-generated assessments, identify domains in which AI aligns with or diverges from expert judgement, and evaluate the potential role of AI in supporting evidence synthesis workflows while preserving methodological rigor."<span class="cite" data-cite="Lettner et al., 2026, p. 1446, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1446
> **Caption:** The quote from Lettner et al., 2026, p. 1446, Introduction, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-que-Q-Q4-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can reliably assess risk of bias when checklist criteria are clear and predictable|CLM C-C1 - LLMs can reliably assess risk of bias when checklist criteria are clear and predictable.]]: The claim points to predictable criteria as areas of stronger agreement
    - [[sysrev/dgraph/evidence/EVD - All raters matched on some checklist items|EVD E-F1 · All raters matched on some checklist items]] (supports): The finding shows where models handled predictable appraisal criteria well
    - [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]] (supports): The model's agreement with the expert across criteria helps identify where checklist appraisal works
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]] (supports): The model's agreement with the expert across criteria helps identify where checklist appraisal works

- [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]: The claim uses differences across criteria to suggest where LLMs can assist
    - [[sysrev/dgraph/evidence/EVD - All raters matched on some checklist items|EVD E-F1 · All raters matched on some checklist items]] (supports): Stronger performance on predictable criteria supports using models for initial screening
    - [[sysrev/dgraph/evidence/EVD - Trial design drew the least agreement|EVD E-F2 · Trial design drew the least agreement]] (supports): Difficulty with interpretive criteria supports keeping those judgments with human reviewers
    - [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]] (supports): The model's deviations identify where an unchecked appraisal can differ from the expert's
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]] (supports): The model's deviations identify where an unchecked appraisal can differ from the expert's
    - [[sysrev/dgraph/evidence/EVD - The less experienced reviewer differed less often|EVD E-F5 · The less experienced reviewer differed less often]] (supports): The novice reviewer's closer match to the expert supports retaining a human role
    - [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]] (supports): Outright reversals of expert judgments support retaining human oversight

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias|CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]: The claim explains why disagreement on criteria that require interpretation matters
    - [[sysrev/dgraph/evidence/EVD - Trial design drew the least agreement|EVD E-F2 · Trial design drew the least agreement]] (supports): The finding identifies appraisal criteria where models struggled with interpretation
    - [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]] (supports): The model's deviations from the expert show where standalone judgments can diverge
    - [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]] (supports): The model's deviations from the expert show where standalone judgments can diverge
    - [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]] (supports): The finding counts outright reversals of the expert's yes and no judgments


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/da81a734aff4.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/204cedb732a3.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/9bc11188070a.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0cb34fda521.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/eed3c4d5daaa.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2513396f603.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/280d8bf45b04.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ede71ce3e682.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/68d894534eda.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d3b475b7b470.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/85434c7feb8e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/62a007971e63.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-7b06-7a93-b00c-993fd4aa7290 |
| `draftID` | Q-Q4 |
| `title` | On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials? |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/que; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 1446 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `summary` | On which risk-of-bias criteria do LLMs agree or disagree with expert reviewers of randomized trials? |
| `que_tier` | primary |
| `que_tier_reason` | Measures which specific risk-of-bias criteria LLMs agree or disagree with experts on. It is a breakdown of the AI's accuracy by criterion, so it fills D and O (accuracy against the expert reference) for LLMs on trial reports. It is about the AI's performance itself, not the human baseline or an acceptance factor, so it counts as a primary answer. |
| `answers_RQ` | P, I, R, D, O |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
