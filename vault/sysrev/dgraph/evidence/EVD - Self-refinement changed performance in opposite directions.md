---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o mini classified conclusions in multidisciplinary abstracts worse with self-refinement than basic prompting, while Claude Opus 4.6 improved (weighted F1 score change: -0.088 vs. +0.012; predictions flipped: 40.1% vs. 5.8%)."
evd_tier: primary
evd_tier_reason: "Evaluates the model-dependent calibration and revision effects of Self-Refinement prompting across all eight LLMs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-ef09-7f3d-afda-9c289814aa0a
draftID: E-F10
title: "Self-refinement changed performance in opposite directions"
summary: "Self-refinement changed performance in opposite directions. Primary, not yet confirmed by a human. Compared with Basic, weighted F1 against author labels fell by 0.088 for GPT-4o mini but rose by 0.012 for Claude Opus 4.6 (Table 2, p. 12597). They reversed 40.1% and 5.8% of their initial labels, respectively (Table 2, p. 12597). Qwen 3.5 397B cut its false-positive rate by 32.7 percentage points ..."
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.83
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

## Evidence

GPT-4o mini classified conclusions in multidisciplinary abstracts worse with self-refinement than basic prompting, while Claude Opus 4.6 improved (weighted F1 score change: -0.088 vs. +0.012; predictions flipped: 40.1% vs. 5.8%).

> "GPT-4o mini flips 40.1% of predictions but achieves no net improvement (0.0 pp)"<span class="cite" data-cite="Ko et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Ko et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F10-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Ko et al. 2026, the table that the numbers come from.
>
> ![[koCanLLMsReliably2026-src-table2-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Effect of second-pass self-verification on false-positive rate, prediction flip rate, and weighted F1..
>
> **Outcome measured:** accuracy: ΔFPR (Qwen 3.5 397B SR) = -32.7 percentage points (PDF page 6); consistency: Flip rate (Qwen 3.5 397B SR) = 27.4 % (PDF page 6); accuracy: Δ weighted F1 (Qwen 3.5 397B SR) = -0.054 proportion (PDF page 6); accuracy: ΔFPR (GPT-5 SR) = +8.1 percentage points (PDF page 6); consistency: Flip rate (GPT-5 SR) = 7.5 % (PDF page 6); accuracy: Δ weighted F1 (GPT-5 SR) = -0.014 proportion (PDF page 6); consistency: Flip rate (GPT-4o mini SR) = 40.1 % (PDF page 6); accuracy: ΔFPR (GPT-4o mini SR) = 0.0 percentage points (PDF page 6); accuracy: Δ weighted F1 (GPT-4o mini SR) = -0.088 proportion (PDF page 6); accuracy: Δ weighted F1 (Claude Opus 4.6 SR) = +0.012 proportion (PDF page 6); accuracy: ΔFPR (Claude Opus 4.6 SR) = -4.3 percentage points (PDF page 6); consistency: Flip rate (Claude Opus 4.6 SR) = 5.8 % (PDF page 6).
>
> **Index test (AI system):** Eight frontier LLMs with Self-Refinement prompting (second-pass binary verification that flips the Basic label on 'No')..

### How?

> **Reference test:** Same eight LLMs under Basic prompting, evaluated against human consensus labels..

### When?

> **Timeframe:** Inference conducted 2026-05-13 to 2026-05-26; model versions per Table B.4..

### Who?

> **Population:** 1,000 scientific abstracts spanning 20 disciplines..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Qwen 3.5 397B SR ΔFPR | -32.7 | percentage points | 6 |
| Qwen 3.5 397B SR Flip rate | 27.4 | % | 6 |
| Qwen 3.5 397B SR Δ weighted F1 | -0.054 | proportion | 6 |
| GPT-5 SR ΔFPR | +8.1 | percentage points | 6 |
| GPT-5 SR Flip rate | 7.5 | % | 6 |
| GPT-5 SR Δ weighted F1 | -0.014 | proportion | 6 |
| GPT-4o mini SR Flip rate | 40.1 | % | 6 |
| GPT-4o mini SR ΔFPR | 0.0 | percentage points | 6 |
| GPT-4o mini SR Δ weighted F1 | -0.088 | proportion | 6 |
| Claude Opus 4.6 SR Δ weighted F1 | +0.012 | proportion | 6 |
| Claude Opus 4.6 SR ΔFPR | -4.3 | percentage points | 6 |
| Claude Opus 4.6 SR Flip rate | 5.8 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Hosted models can change|CVT V-V3 - Uncontrolled updates to hosted models limited reproducibility across API versions.]]: The best setup for avoiding a particular error may change with a new model version

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]: The trade-off between missed and false causal labels limits what a screening setup can establish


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
| `aliases` | EVD - GPT-4o mini classified conclusions in multidisciplinary abstracts worse with self-refinement than basic prompting, while Claude Opus 4.6 improved (weighted F1 score change: -0.088 vs. +0.012; predictions flipped: 40.1% vs. 5.8%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates the model-dependent calibration and revision effects of Self-Refinement prompting across all eight LLMs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings/CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-ef09-7f3d-afda-9c289814aa0a |
| `draftID` | E-F10 |
| `title` | Self-refinement changed performance in opposite directions |
| `summary` | Self-refinement changed performance in opposite directions. Primary, not yet confirmed by a human. Compared with Basic, weighted F1 against author labels fell by 0.088 for GPT-4o mini but rose by 0.012 for Claude Opus 4.6 (Table 2, p. 12597). They reversed 40.1% and 5.8% of their initial labels, respectively (Table 2, p. 12597). Qwen 3.5 397B cut its false-positive rate by 32.7 percentage points ... |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
