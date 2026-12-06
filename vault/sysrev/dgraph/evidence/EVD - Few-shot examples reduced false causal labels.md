---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude Sonnet 4.5 and the other models labeled fewer non-causal conclusions as causal in multidisciplinary abstracts with few-shot than basic prompts (false-positive rate: down 13.3 percentage points on average; F1 score: weighted -0.007; non-causal +0.026)."
evd_tier: primary
evd_tier_reason: "Evaluates the calibration effect of Few-Shot prompting relative to Basic prompting across all eight LLMs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more|CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-ee10-7398-bb61-0f6596c23cee
draftID: E-F8
title: "Few-shot examples reduced false causal labels"
summary: "Few-shot examples reduced false causal labels. Primary. Against author labels, few-shot prompting lowered the false-positive rate for all eight models compared with Basic, by 13.3 percentage points on average (Section 4.3, p. 12596). Mean non-causal F1 rose by 0.026, while mean weighted F1 fell by 0.007 (Section 4.3, p. 12596)."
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
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.76
check_writing_rules: "flagged: length_ok"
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

Claude Sonnet 4.5 and the other models labeled fewer non-causal conclusions as causal in multidisciplinary abstracts with few-shot than basic prompts (false-positive rate: down 13.3 percentage points on average; F1 score: weighted -0.007; non-causal +0.026).

> "Across all eight models, Few-Shot examples reduce false positives by an average of 13.3 percentage points, with Claude Sonnet showing the largest reduction (−28.0 pp)."<span class="cite" data-cite="Ko et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Ko et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F8-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Calibration shift (change in false-positive rate, non-causal F1, and weighted F1) on causal conclusion identification..
>
> **Outcome measured:** accuracy: Mean ΔFPR (FS vs Basic) = -13.3 percentage points (PDF page 5); accuracy: ΔFPR (Claude Sonnet 4.5) = -28.0 percentage points (PDF page 6); accuracy: ΔFPR (Llama 3.3 70B) = -1.5 percentage points (PDF page 6); accuracy: Mean Δ non-causal F1 (FS vs Basic) = +0.026 proportion (PDF page 5); accuracy: Mean Δ weighted F1 (FS vs Basic) = -0.007 proportion (PDF page 5); accuracy: Δ weighted F1 (GPT-4o) = -0.028 proportion (PDF page 6); accuracy: Δ weighted F1 (Qwen 3.5 397B) = +0.006 proportion (PDF page 6).
>
> **Index test (AI system):** Eight frontier LLMs with Few-Shot prompting (two causal and two non-causal held-out examples)..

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
| Number of LLMs | 8 | models | 5 |
| Mean FPR reduction under FS | -13.3 | percentage points | 5 |
| Llama 3.3 70B FS ΔFPR | -1.5 | percentage points | 6 |
| Claude Sonnet 4.5 FS ΔFPR | -28.0 | percentage points | 6 |
| Models improving non-causal F1 under FS | 6 | models | 5 |
| Mean Δ non-causal F1 under FS | +0.026 | proportion | 5 |
| Mean Δ weighted F1 under FS | -0.007 | proportion | 5 |
| GPT-4o FS Δ weighted F1 | -0.028 | proportion | 6 |
| Qwen 3.5 397B FS Δ weighted F1 | +0.006 | proportion | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Hosted models can change|CVT V-V3 - Uncontrolled updates to hosted models limited reproducibility across API versions.]]: The effect of changing prompts may depend on the hosted model version

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more|CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]]: Prompt changes affect the balance between false alarms and missed causal claims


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
| `aliases` | EVD - Claude Sonnet 4.5 and the other models labeled fewer non-causal conclusions as causal in multidisciplinary abstracts with few-shot than basic prompts (false-positive rate: down 13.3 percentage points on average; F1 score: weighted -0.007; non-causal +0.026). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates the calibration effect of Few-Shot prompting relative to Basic prompting across all eight LLMs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - The best LLM setup depends on whether false alarms or missed causal claims matter more/CLM C-C7 - The best LLM setup depends on whether false alarms or missed causal claims matter more.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-ee10-7398-bb61-0f6596c23cee |
| `draftID` | E-F8 |
| `title` | Few-shot examples reduced false causal labels |
| `summary` | Few-shot examples reduced false causal labels. Primary. Against author labels, few-shot prompting lowered the false-positive rate for all eight models compared with Basic, by 13.3 percentage points on average (Section 4.3, p. 12596). Mean non-causal F1 rose by 0.026, while mean weighted F1 fell by 0.007 (Section 4.3, p. 12596). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 5 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.76 |
| `check_writing_rules` | flagged: length_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
