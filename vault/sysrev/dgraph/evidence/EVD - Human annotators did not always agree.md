---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - The two human raters who set the reference labels for 1,000 AI4Science abstracts across 20 disciplines agreed with each other imperfectly on whether conclusions were causal before resolving disagreements (Cohen's kappa: 0.638)."
evd_tier: secondary
evd_tier_reason: "Quantifies human inter-annotator reliability for the ground-truth reference labels used across all evaluations."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f3de-7e9e-9ea3-13c16d7d55e7
draftID: E-F22
title: "Human annotators did not always agree"
summary: "Human annotators did not always agree. Secondary. Before resolving disagreements, the two annotators reached Cohen’s kappa of 0.638 on causal versus non-causal labels, measuring agreement beyond chance (Section 3, p. 12594)."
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
page: "3"
check_detail_check: "minor (supported, partly; by another model)"
check_decision_model_score: 0.79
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

The two human raters who set the reference labels for 1,000 AI4Science abstracts across 20 disciplines agreed with each other imperfectly on whether conclusions were causal before resolving disagreements (Cohen's kappa: 0.638).

> "Pre-adjudication Cohen’s κ for the causal/non-causal classification is 0.638, indicating substantial inter-annotator agreement."<span class="cite" data-cite="Ko et al., 2026, p. 3, Dataset">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Ko et al., 2026, p. 3, Dataset, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F22-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Inter-annotator reliability of causal vs non-causal conclusion labeling..
>
> **Outcome measured:** consistency: Cohen's kappa = 0.638 none (PDF page 3).
>
> **Index test (AI system):** Not reported.

### How?

> **Reference test:** Independent binary causal/non-causal annotations by two authors prior to consensus adjudication..

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 1,000 scientific abstracts spanning 20 disciplines from the AI4Science corpus..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of human annotators | 2 | annotators | 3 |
| Annotated abstracts | 1,000 | abstracts | 3 |
| Pre-adjudication Cohen's kappa | 0.638 | none | 3 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Binary labels flatten differences in causal language|CVT V-V2 - Binary reference labels forced graded scientific claims into causal or non-causal categories.]]: Human agreement reflects choices between binary labels, not agreement on degrees of causal meaning

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]: Human disagreement before adjudication also shows that the binary boundary is not always clear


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
| `aliases` | EVD - The two human raters who set the reference labels for 1,000 AI4Science abstracts across 20 disciplines agreed with each other imperfectly on whether conclusions were causal before resolving disagreements (Cohen's kappa: 0.638). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies human inter-annotator reliability for the ground-truth reference labels used across all evaluations. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation/CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f3de-7e9e-9ea3-13c16d7d55e7 |
| `draftID` | E-F22 |
| `title` | Human annotators did not always agree |
| `summary` | Human annotators did not always agree. Secondary. Before resolving disagreements, the two annotators reached Cohen’s kappa of 0.638 on causal versus non-causal labels, measuring agreement beyond chance (Section 3, p. 12594). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 3 |
| `check_detail_check` | minor (supported, partly; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
