---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max assessed 20 health sciences systematic reviews from Innocenti et al. with ROBIS; some rated bias lower than experts, and QWEN 2.5 Max used an invalid label (moderate: 90%)."
evd_tier: secondary
evd_tier_reason: "Failure analysis explaining low ROBIS agreement through underestimation of risk of bias and fixed moderate responses."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do|CLM C-C3a - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do.]]"
  - "[[sysrev/dgraph/claims/CLM - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews|CLM C-C4 - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews.]]"
  - "[[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d59-6fa8-710f-97a2-902621feb19c
draftID: E-F18
title: "Some chatbots understated risk of bias"
summary: "Some chatbots understated risk of bias. Some chatbots rated overall ROBIS risk lower than the experts did. QWEN used “moderate,” an invalid overall ROBIS label, in 90% of its answers (Results, p. 1472)."
source: "[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]"
citekey: foreroAutomatedAnalysesRisk2025
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/evd"
  - "paper/foreroAutomatedAnalysesRisk2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/partial"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "2"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.79
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -4, 2.0, 2.5"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 64pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]

## Evidence

GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max assessed 20 health sciences systematic reviews from Innocenti et al. with ROBIS; some rated bias lower than experts, and QWEN 2.5 Max used an invalid label (moderate: 90%).

> "A detailed analysis of the responses for each of the 4 LLM chatbots (Figure 1), for the selected sample of SRs, showed that, in multiple cases, some LLM chatbots underestimated the overall risk of bias or exhibited an almost fixed answer, such as those for QWEN."<span class="cite" data-cite="Forero et al., 2025, p. 2, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Forero et al., 2025, p. 2, Results, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-evd-E-F18-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall risk of bias in systematic reviews using ROBIS (high, low, unclear).
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Free web versions of ChatGPT (GPT-4o), Gemini (2.0 Flash), DeepSeek (V3), and QWEN (2.5 Max) with PDF uploads and text prompts.

### How?

> **Reference test:** Manual ROBIS assessments by human experts extracted from supplementary files of Innocenti et al. (2022).

### When?

> **Timeframe:** Evaluated in March 2025 using GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max; release dates not reported.

### Who?

> **Population:** 20 health sciences systematic reviews randomly selected from Innocenti et al. (2022) rehabilitation journals meta-research dataset.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Proportion of QWEN ROBIS responses rated moderate | 90 | % | 2 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Small, narrow samples|CVT V-V1 - The small sample of 20 systematic reviews per appraisal tool limits how broadly the findings apply.]]: The small sample limits how confidently the risk-of-bias error pattern extends to other reviews
- [[sysrev/dgraph/caveats/CVT - Unclear causes of errors|CVT V-V3 - Limited access to model training details makes it hard to explain why chatbots gave erroneous ratings.]]: The risk-of-bias errors are visible, but undisclosed training details make their causes hard to identify

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do|CLM C-C3a - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do.]]: The ROBIS error analysis found lower risk-of-bias ratings than those given by experts
- [[sysrev/dgraph/claims/CLM - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews|CLM C-C4 - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews.]]: One chatbot repeatedly chose moderate even though it was not a valid risk-of-bias rating
- [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]: Underestimated bias and repeated invalid ratings show concrete risks of relying on chatbot appraisals


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/4f0b91e47766.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/35e21b30e832.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/4d10ff9c9ad8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/cde559cd220c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/fdfe5b71a4fe.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/10e14b20349d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/21f2de71cc4c.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/68209e928b04.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/5c75ce051e19.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/911929dfd04b.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/096379d4294e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c97008213f6c.txt` |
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
| `aliases` | EVD - GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max assessed 20 health sciences systematic reviews from Innocenti et al. with ROBIS; some rated bias lower than experts, and QWEN 2.5 Max used an invalid label (moderate: 90%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Failure analysis explaining low ROBIS agreement through underestimation of risk of bias and fixed moderate responses. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do/CLM C-C3a - Some chatbots judge systematic reviews to be at lower risk of bias than human experts do.]]; [[sysrev/dgraph/claims/CLM - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews/CLM C-C4 - Some chatbots may favor middle ratings over more definite judgments when appraising systematic reviews.]]; [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research/CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d59-6fa8-710f-97a2-902621feb19c |
| `draftID` | E-F18 |
| `title` | Some chatbots understated risk of bias |
| `summary` | Some chatbots understated risk of bias. Some chatbots rated overall ROBIS risk lower than the experts did. QWEN used “moderate,” an invalid overall ROBIS label, in 90% of its answers (Results, p. 1472). |
| `source` | [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025/Forero et al. 2025]] |
| `citekey` | foreroAutomatedAnalysesRisk2025 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/foreroAutomatedAnalysesRisk2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 2 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -4, 2.0, 2.5 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
