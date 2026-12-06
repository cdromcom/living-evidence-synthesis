---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 with few-shot prompting corrected 34 of 117 persistent false causal labels on scientific abstracts, recovering more often from extraction errors than from errors that remained with human-extracted conclusions (43.1% vs. 18.2%)."
evd_tier: secondary
evd_tier_reason: "Failure analysis diagnosing the root causes of GPT-5's persistent false-positive causal predictions and Few-Shot recovery."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f2d9-7c89-9820-448769f5b5e6
draftID: E-F18
title: "Few-shot prompting corrected some persistent false positives"
summary: "Few-shot prompting corrected some persistent false positives. Secondary. For GPT-5, few-shot prompting corrected 34 of 117 false causal labels shared by Basic and chain-of-thought (Table B.7, p. 12606). Few-shot prompting corrected 43.1% of errors that disappeared with human conclusions, compared with 18.2% of errors that persisted with those conclusions (Section C, p. 12606)."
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
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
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

GPT-5 with few-shot prompting corrected 34 of 117 persistent false causal labels on scientific abstracts, recovering more often from extraction errors than from errors that remained with human-extracted conclusions (43.1% vs. 18.2%).

> "Few-Shot prompting resolves 34 of the 117 persistent false positives (29.1%), recovering 22 extraction-induced cases (43.1%) versus 12 classification-inherent cases (18.2%)."<span class="cite" data-cite="Ko et al., 2026, p. 15, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Ko et al., 2026, p. 15, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F18-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Root cause of persistent false-positive causal predictions (extraction-induced vs classification-inherent) and Few-Shot recovery..
>
> **Outcome measured:** accuracy: Extraction-induced persistent FP share = 43.6 % (PDF page 15); accuracy: Classification-inherent persistent FP share = 56.4 % (PDF page 15); accuracy: Few-Shot recovery rate (overall) = 29.1 % (PDF page 15); accuracy: Few-Shot recovery rate (extraction-induced) = 43.1 % (PDF page 15); accuracy: Few-Shot recovery rate (classification-inherent) = 18.2 % (PDF page 15).
>
> **Index test (AI system):** GPT-5 (gpt-5) under Basic, CoT, Few-Shot, and human-annotated classification-only conditions..

### How?

> **Reference test:** Human-annotated conclusions and consensus non-causal labels..

### When?

> **Timeframe:** Inference conducted 2026-05-13 to 2026-05-26; model identifier gpt-5..

### Who?

> **Population:** 117 non-causal scientific abstracts persistently misclassified as causal by GPT-5 under Basic and CoT prompts..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total GPT-5 persistent false positives | 117 | abstracts | 15 |
| Extraction-induced persistent FPs (%) | 43.6 | % | 15 |
| Extraction-induced persistent FPs (count) | 51 | abstracts | 15 |
| Classification-inherent persistent FPs (%) | 56.4 | % | 15 |
| Classification-inherent persistent FPs (count) | 66 | abstracts | 15 |
| Overall FS recovery (%) | 29.1 | % | 15 |
| Overall FS recovery (count) | 34 | abstracts | 15 |
| Extraction-induced FS recovery (%) | 43.1 | % | 15 |
| Extraction-induced FS recovery (count) | 22 | abstracts | 15 |
| Classification-inherent FS recovery (%) | 18.2 | % | 15 |
| Classification-inherent FS recovery (count) | 12 | abstracts | 15 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]: Some non-causal conclusions still received causal labels after the extraction step was removed
- [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]: Persistent false positives show that changing the prompt does not eliminate the need for verification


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
| `aliases` | EVD - GPT-5 with few-shot prompting corrected 34 of 117 persistent false causal labels on scientific abstracts, recovering more often from extraction errors than from errors that remained with human-extracted conclusions (43.1% vs. 18.2%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Failure analysis diagnosing the root causes of GPT-5's persistent false-positive causal predictions and Few-Shot recovery. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation/CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]; [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings/CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f2d9-7c89-9820-448769f5b5e6 |
| `draftID` | E-F18 |
| `title` | Few-shot prompting corrected some persistent false positives |
| `summary` | Few-shot prompting corrected some persistent false positives. Secondary. For GPT-5, few-shot prompting corrected 34 of 117 false causal labels shared by Basic and chain-of-thought (Table B.7, p. 12606). Few-shot prompting corrected 43.1% of errors that disappeared with human conclusions, compared with 18.2% of errors that persisted with those conclusions (Section C, p. 12606). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 15 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
