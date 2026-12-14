---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How closely can LLMs match human reviewers' risk-of-bias judgments?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-ae1d-7fec-a40f-25509fda4795
draftID: Q-Q5
title: "How closely can LLMs match human reviewers' risk-of-bias judgments?"
source: "[[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]"
citekey: chengHeadToHeadEvaluationLarge2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/que"
  - "paper/chengHeadToHeadEvaluationLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "2"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 80pct
summary: "How closely can LLMs match human reviewers' risk-of-bias judgments?"
que_tier: primary
que_tier_reason: "Measures agreement between LLM and human reviewer risk-of-bias judgments. This fills R (human reference) and O (agreement/consistency or accuracy) for I judging P on D, so it answers the overarching question directly."
answers_RQ: "P, I, R, D, O"
taskType: "Risk-of-bias and critical appraisal"
---

## Question

How closely can LLMs match human reviewers' risk-of-bias judgments?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We hypothesized that appropriately configured LLMs would achieve diagnostic accuracy comparable to manual evaluation while substantially reducing processing time and improving the standardization of assessment across studies."<span class="cite" data-cite="Cheng et al., 2026, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Cheng et al., 2026, p. 2, Introduction, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-que-Q-Q5-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns|CLM C-C1a - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns.]]: Binary accuracy measures how often the models match the human reference labels
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]] (supports): DeepSeek-R1 often matched the human binary ratings with the revised prompts
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]] (supports): ChatGPT-5 often matched the human binary ratings with the revised prompts

- [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories|CLM C-C1b - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories.]]: The accuracy reflects exact matches to the human risk categories
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]] (supports): DeepSeek-R1 often matched the human ternary ratings with the revised prompts
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]] (supports): ChatGPT-5 often matched the human ternary ratings with the revised prompts

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]: The claim explains why matching many human ratings does not justify replacing human reviewers
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]] (supports): DeepSeek-R1's binary performance shows that it can carry out an initial risk appraisal
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]] (supports): ChatGPT-5's binary performance shows that it can carry out an initial risk appraisal
    - [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]] (supports): DeepSeek-R1's ternary results show useful but imperfect agreement with human ratings
    - [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]] (supports): ChatGPT-5's ternary results show useful but imperfect agreement with human ratings
    - [[sysrev/dgraph/evidence/EVD - Model responses took less time than manual appraisal|EVD E-F10 · Model responses took less time than manual appraisal]] (supports): Shorter processing times make the models practical as appraisal aids
    - [[sysrev/dgraph/evidence/EVD - Models matched human low-risk ratings most often|EVD E-F18 · Models matched human low-risk ratings most often]] (supports): Weak performance on high-risk ratings shows why human oversight remains necessary


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/95b0715a9c85.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/dae59d2c3d10.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/d880cc98e93d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/855a928f9adc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/76c0e609db65.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/c8fdeb748bdb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/314a02fed8b6.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/57f56a957955.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d62f11671efc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/ff6bd1041228.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/aefb668b1103.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:28 | `caption-verify-v1.md` (not in a git repository) | `responses/b7d7d58879fd.txt` |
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
| `aliases` | QUE - How closely can LLMs match human reviewers' risk-of-bias judgments? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-ae1d-7fec-a40f-25509fda4795 |
| `draftID` | Q-Q5 |
| `title` | How closely can LLMs match human reviewers' risk-of-bias judgments? |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/que; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |
| `summary` | How closely can LLMs match human reviewers' risk-of-bias judgments? |
| `que_tier` | primary |
| `que_tier_reason` | Measures agreement between LLM and human reviewer risk-of-bias judgments. This fills R (human reference) and O (agreement/consistency or accuracy) for I judging P on D, so it answers the overarching question directly. |
| `answers_RQ` | P, I, R, D, O |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
