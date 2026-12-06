---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max assessed 20 health sciences systematic reviews from Minozzi, Matthias, and Bojcic et al. with AMSTAR 2; some rated confidence higher than experts or gave nearly fixed ratings."
evd_tier: secondary
evd_tier_reason: "Failure analysis explaining AMSTAR 2 errors through overestimation of overall confidence and nearly fixed responses."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Some chatbots rate confidence in systematic review results higher than human experts do|CLM C-C3b - Some chatbots rate confidence in systematic review results higher than human experts do.]]"
  - "[[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d59-709c-704a-be48-9ee06c95e08a
draftID: E-F19
title: "Some chatbots overstated confidence in results"
summary: "Some chatbots overstated confidence in results. Some chatbots gave higher overall confidence ratings than experts did. The paper also describes nearly fixed ratings."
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
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.52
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

GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max assessed 20 health sciences systematic reviews from Minozzi, Matthias, and Bojcic et al. with AMSTAR 2; some rated confidence higher than experts or gave nearly fixed ratings.

> "A detailed analysis of the responses for each of the 4 LLM chatbots (Figure 2), for the selected sample of SRs, showed that, in multiple cases, some LLM chatbots overestimate the overall confidence of the results or exhibit an almost fixed answer, such as those for QWEN (moderate, in 90% of the answers for ROBIS)."<span class="cite" data-cite="Forero et al., 2025, p. 2, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Forero et al., 2025, p. 2, Results, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-evd-E-F19-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall confidence in systematic review results using AMSTAR 2 (high, moderate, low, critically low).
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Free web versions of ChatGPT (GPT-4o), Gemini (2.0 Flash), DeepSeek (V3), and QWEN (2.5 Max) with PDF uploads and text prompts.

### How?

> **Reference test:** Manual AMSTAR 2 assessments by human experts extracted from supplementary files of Minozzi et al., Matthias et al., and Bojcic et al..

### When?

> **Timeframe:** Evaluated in March 2025 using GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max; release dates not reported.

### Who?

> **Population:** 20 health sciences systematic reviews randomly selected from Minozzi et al. (2022), Matthias et al. (2020), and Bojcic et al. (2024).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Small, narrow samples|CVT V-V1 - The small sample of 20 systematic reviews per appraisal tool limits how broadly the findings apply.]]: The small sample limits how confidently the review confidence error pattern extends to other reviews
- [[sysrev/dgraph/caveats/CVT - Unclear causes of errors|CVT V-V3 - Limited access to model training details makes it hard to explain why chatbots gave erroneous ratings.]]: The review confidence errors are visible, but undisclosed training details make their causes hard to identify

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Some chatbots rate confidence in systematic review results higher than human experts do|CLM C-C3b - Some chatbots rate confidence in systematic review results higher than human experts do.]]: The AMSTAR 2 error analysis found instances of higher confidence ratings than experts gave
- [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]: Overstated confidence and nearly fixed ratings show concrete risks of relying on chatbot appraisals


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
| `aliases` | EVD - GPT-4o, Gemini 2.0 Flash, DeepSeek V3, and QWEN 2.5 Max assessed 20 health sciences systematic reviews from Minozzi, Matthias, and Bojcic et al. with AMSTAR 2; some rated confidence higher than experts or gave nearly fixed ratings. |
| `evd_tier` | secondary |
| `evd_tier_reason` | Failure analysis explaining AMSTAR 2 errors through overestimation of overall confidence and nearly fixed responses. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Some chatbots rate confidence in systematic review results higher than human experts do/CLM C-C3b - Some chatbots rate confidence in systematic review results higher than human experts do.]]; [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research/CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d59-709c-704a-be48-9ee06c95e08a |
| `draftID` | E-F19 |
| `title` | Some chatbots overstated confidence in results |
| `summary` | Some chatbots overstated confidence in results. Some chatbots gave higher overall confidence ratings than experts did. The paper also describes nearly fixed ratings. |
| `source` | [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025/Forero et al. 2025]] |
| `citekey` | foreroAutomatedAnalysesRisk2025 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/foreroAutomatedAnalysesRisk2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 2 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.52 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -4, 2.0, 2.5 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
