---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Qwen 3.5 397B with few-shot prompting tied Claude Opus 4.6 for best causal classification of conclusions in multidisciplinary AI4Science abstracts (weighted F1 score: 0.836 each; basic: 0.830 for Qwen 3.5 397B vs. 0.831 for Llama 3.3 70B)."
evd_tier: primary
evd_tier_reason: "Directly compares open-weight models against proprietary models on end-to-end causal conclusion identification."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions|CLM C-C6 - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-ec38-760c-a4f0-28e7d5d6dc47
draftID: E-F3
title: "Open-weight models kept pace with proprietary models"
summary: "Open-weight models kept pace with proprietary models. Primary, not yet confirmed by a human. With Basic, Llama 3.3 70B scored 0.831 and Qwen 3.5 397B scored 0.830 on end-to-end weighted F1 against author labels (Table 1, p. 12595). With few-shot prompting, Qwen tied Claude Opus 4.6 for the best few-shot score, at 0.836 (Table 1, p. 12595)."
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
page: "4"
check_detail_check: "minor (partly, supported, supported; by another model)"
check_decision_model_score: 0.93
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

Qwen 3.5 397B with few-shot prompting tied Claude Opus 4.6 for best causal classification of conclusions in multidisciplinary AI4Science abstracts (weighted F1 score: 0.836 each; basic: 0.830 for Qwen 3.5 397B vs. 0.831 for Llama 3.3 70B).

> "Under Basic prompting, Llama ranks third and Qwen fourth; under Few-Shot prompting, Qwen ties Claude Opus for the best result across all models, with a weighted F1 of 0.836."<span class="cite" data-cite="Ko et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Ko et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 4
> **Caption:** Table 1 of Ko et al. 2026, the table that the numbers come from.
>
> ![[koCanLLMsReliably2026-src-table1-p4.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Whether a scientific abstract's main conclusion is causal or non-causal..
>
> **Outcome measured:** accuracy: Weighted F1 = 0.831 proportion (PDF page 4); accuracy: Weighted F1 = 0.830 proportion (PDF page 4); accuracy: Weighted F1 = 0.836 proportion (PDF page 4); accuracy: Weighted F1 = 0.836 proportion (PDF page 4).
>
> **Index test (AI system):** Two open-weight LLMs (Llama 3.3 70B Instruct, Qwen 3.5 397B A17B) under Basic and Few-Shot prompts..

### How?

> **Reference test:** Six proprietary LLMs (Gemini 3.1 Pro, Claude Opus 4.6, Claude Sonnet 4.5, GPT-4o, GPT-5, GPT-4o mini) evaluated against human consensus labels..

### When?

> **Timeframe:** Inference conducted 2026-05-13 to 2026-05-26; model versions per Table B.4..

### Who?

> **Population:** 1,000 scientific abstracts spanning 20 disciplines from the AI4Science corpus..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Llama 3.3 70B Basic Weighted F1 | 0.831 | proportion | 4 |
| Qwen 3.5 397B Basic Weighted F1 | 0.830 | proportion | 4 |
| Total models compared | 8 | models | 4 |
| Qwen 3.5 397B FS Weighted F1 | 0.836 | proportion | 4 |
| Claude Opus 4.6 FS Weighted F1 | 0.836 | proportion | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Hosted models can change|CVT V-V3 - Uncontrolled updates to hosted models limited reproducibility across API versions.]]: The comparison between model families reflects the hosted versions tested

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions|CLM C-C6 - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions.]]: The comparison between open-weight and proprietary models supports the conclusion that their performance is similar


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
| `aliases` | EVD - Qwen 3.5 397B with few-shot prompting tied Claude Opus 4.6 for best causal classification of conclusions in multidisciplinary AI4Science abstracts (weighted F1 score: 0.836 each; basic: 0.830 for Qwen 3.5 397B vs. 0.831 for Llama 3.3 70B). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares open-weight models against proprietary models on end-to-end causal conclusion identification. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions/CLM C-C6 - Open-weight LLMs perform about as well as proprietary LLMs at identifying causal conclusions.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-ec38-760c-a4f0-28e7d5d6dc47 |
| `draftID` | E-F3 |
| `title` | Open-weight models kept pace with proprietary models |
| `summary` | Open-weight models kept pace with proprietary models. Primary, not yet confirmed by a human. With Basic, Llama 3.3 70B scored 0.831 and Qwen 3.5 397B scored 0.830 on end-to-end weighted F1 against author labels (Table 1, p. 12595). With few-shot prompting, Qwen tied Claude Opus 4.6 for the best few-shot score, at 0.836 (Table 1, p. 12595). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 4 |
| `check_detail_check` | minor (partly, supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
