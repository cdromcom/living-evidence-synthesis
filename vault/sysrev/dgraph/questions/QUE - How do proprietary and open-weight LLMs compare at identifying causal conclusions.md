---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f6ba-7c35-8fc7-b904cb844a97
draftID: Q-Q3
title: "How do proprietary and open-weight LLMs compare at identifying causal conclusions?"
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
  - "paper/koCanLLMsReliably2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "12592"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
summary: "How do proprietary and open-weight LLMs compare at identifying causal conclusions?"
que_tier: primary
que_tier_reason: "Compares proprietary and open-weight LLMs on the same task. This fills I (which model types) and O (accuracy by model) directly, so an answer is a performance result for the AI systems."
answers_RQ: "I, O"
taskType: "Claim verification and conclusion judging"
---

## Question

How do proprietary and open-weight LLMs compare at identifying causal conclusions?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We then use this dataset to evaluate eight LLMs, including six proprietary and two open-weight models, under four prompting strategies for causal conclusion identification."<span class="cite" data-cite="Ko et al., 2026, p. 12592, Introduction">1</span>

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions|CLM C-C6 - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions.]]: The claim directly compares open-weight and proprietary models on the same task
    - [[sysrev/dgraph/evidence/EVD - Gemini led with the basic prompt|EVD E-F1 · Gemini led with the basic prompt]] (supports): Benchmark scores provide a shared basis for comparing the model families
    - [[sysrev/dgraph/evidence/EVD - Open-weight models kept pace with proprietary models|EVD E-F3 · Open-weight models kept pace with proprietary models]] (supports): The comparison between open-weight and proprietary models supports the conclusion that their performance is similar

- [[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more|CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]]: The claim explains why model comparisons can favor different setups depending on which error matters most
    - [[sysrev/dgraph/evidence/EVD - Few-shot examples reduced false causal labels|EVD E-F8 · Few-shot examples reduced false causal labels]] (supports): Prompt changes affect the balance between false alarms and missed causal claims
    - [[sysrev/dgraph/evidence/EVD - Biomedical results showed better rejection of non-causal labels|EVD E-F21 · Biomedical results showed better rejection of non-causal labels]] (supports): Variation in error patterns across fields helps explain why a setup may not suit every application

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions|CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]: The same direction of error occurs across the tested proprietary and open-weight models
    - [[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions|EVD E-F6 · Models scored higher on causal conclusions]] (supports): Comparing errors on causal and non-causal conclusions shows which kind of mistake is more common
    - [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]] (supports): False-positive rates across models show that overcalling causality is not confined to one model

- [[sysrev/dgraph/claims/CLM - Supervised fine-tuning improves overall performance at classifying scientific conclusions as causal|CLM C-C2a - Supervised fine-tuning improves overall performance at classifying scientific conclusions as causal.]]: The claim gives a point of comparison for proprietary and open-weight LLMs on causal labeling
    - [[sysrev/dgraph/evidence/EVD - SciBERT led when given human-written conclusions|EVD E-F15 · SciBERT led when given human-written conclusions]] (supports): The supervised classifier's aggregate performance supports the conclusion on classification

- [[sysrev/dgraph/claims/CLM - Supervised fine-tuning alone does not reliably prevent false causal labels|CLM C-C2b - Supervised fine-tuning alone does not reliably prevent false causal labels.]]: The claim shows why comparing models on overall scores alone can miss differences in false causal labels
    - [[sysrev/dgraph/evidence/EVD - SciBERT produced more false causal labels|EVD E-F16 · SciBERT produced more false causal labels]] (supports): The classification-only comparison shows that supervised training does not guarantee fewer false positives


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/b71f3ae0700b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/d08cc772d965.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ed6752137920.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0d631c6a5f6d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2db67a1b23c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/835944e736f7.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/074b8c7b8e70.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/c849d7d73a58.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f55c53a26127.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/e73a8de6c924.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f6ba-7c35-8fc7-b904cb844a97 |
| `draftID` | Q-Q3 |
| `title` | How do proprietary and open-weight LLMs compare at identifying causal conclusions? |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 12592 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `summary` | How do proprietary and open-weight LLMs compare at identifying causal conclusions? |
| `que_tier` | primary |
| `que_tier_reason` | Compares proprietary and open-weight LLMs on the same task. This fills I (which model types) and O (accuracy by model) directly, so an answer is a performance result for the AI systems. |
| `answers_RQ` | I, O |
| `taskType` | Claim verification and conclusion judging |

</details>
