---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-3.1-pro-preview and GROK-4 appraised 10 pharmacoepidemiology research reports with APPRAISE against human judgments, leading on precision and recall, respectively (precision: 68.1%, median 52.5%; recall: 61.3%, median 43.8%)."
evd_tier: primary
evd_tier_reason: "Directly measures macro-averaged precision and recall of all 40 LLMs against the human-adjudicated APPRAISE reference standard."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-56a4-7ec9-b64b-060c7c964d41
draftID: E-F3
title: "Primary: Different models led precision and recall"
summary: "Primary: Different models led precision and recall. Precision asks how often a model’s chosen category matches the experts; recall asks how often it finds the items experts assigned to that category. Gemini-3.1-pro-preview led on APPRAISE precision at 68.1%, versus a model median of 52.5% against expert ratings (Figure 1, p. 1067; Figure 3, p. 1069). GROK-4’s leading APPRAISE recall is not yet ..."
source: "[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]"
citekey: okekeComparativePerformanceLarge2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/okekeComparativePerformanceLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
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
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.65
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 71pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]

## Evidence

Gemini-3.1-pro-preview and GROK-4 appraised 10 pharmacoepidemiology research reports with APPRAISE against human judgments, leading on precision and recall, respectively (precision: 68.1%, median 52.5%; recall: 61.3%, median 43.8%).

> "N = 40 models . Dashed lines = overall median (recall = 43.8%, precision = 52.5%)"<span class="cite" data-cite="Okeke et al., 2026, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Okeke et al., 2026, p. 8, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Macro-averaged precision and recall of bias classification across APPRAISE items 3–28..
>
> **Outcome measured:** accuracy: Macro-averaged precision (minimum, GPT-4o mini) = 25.0 % (PDF page 6); accuracy: Macro-averaged precision (maximum, Gemini-3.1-pro-preview) = 68.1 % (PDF page 6); accuracy: Overall median precision (all 40 models) = 52.5 % (PDF page 8); accuracy: Macro-averaged recall (minimum, Llama-3.1-8B) = 22.9 % (PDF page 6); accuracy: Macro-averaged recall (maximum, GROK-4) = 61.3 % (PDF page 6); accuracy: Overall median recall (all 40 models) = 43.8 % (PDF page 8).
>
> **Index test (AI system):** 40 LLMs from OpenAI, Anthropic, Google, xAI, Meta, and DeepSeek using a 3-layer chain-of-thought prompt with conditional rubric injection..

### How?

> **Reference test:** Human-adjudicated reference standard from 2 independent pharmacoepidemiology-trained reviewers with third-reviewer adjudication of disagreements..

### When?

> **Timeframe:** Study execution dates not reported; RWE studies published 2016–2025; model versions available early 2026 (API docs accessed Feb–Apr 2026)..

### Who?

> **Population:** 10 published RWE pharmacoepidemiology studies (2016–2025), 260 APPRAISE item-level assessments per model (items 3–28 across 10 studies)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total LLMs evaluated | 40 | models | 8 |
| Assessments per model | 260 | assessments | 4 |
| Precision minimum (GPT-4o mini) | 25.0 | % | 6 |
| GPT-4o mini precision 95% CI lower | 14.0 | % | 6 |
| GPT-4o mini precision 95% CI upper | 31.1 | % | 6 |
| Precision maximum (Gemini-3.1-pro-preview) | 68.1 | % | 6 |
| Gemini-3.1-pro-preview precision 95% CI lower | 50.5 | % | 6 |
| Gemini-3.1-pro-preview precision 95% CI upper | 77.3 | % | 6 |
| Overall median precision | 52.5 | % | 8 |
| Recall minimum (Llama-3.1-8B) | 22.9 | % | 6 |
| Llama-3.1-8B recall 95% CI lower | 15.7 | % | 6 |
| Llama-3.1-8B recall 95% CI upper | 23.0 | % | 6 |
| Recall maximum (GROK-4) | 61.3 | % | 6 |
| GROK-4 recall 95% CI lower | 42.7 | % | 6 |
| GROK-4 recall 95% CI upper | 63.8 | % | 6 |
| Overall median recall | 43.8 | % | 8 |
| Confidence interval level | 95 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Sample and reference standard

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: Agreement with the reference may change on other types of studies

- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]: The model comparison inherits uncertainty in the reference judgments

#### Model and input constraints

- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]: Limited access to the report may account for some disagreement with reviewers

- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: Agreement with expert judgments may not persist across versions

#### Scoring scope

- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]: Agreement with the reference does not establish agreement in reasoning

- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]: The comparison does not show how far a model's ratings depart from expert judgments

#### Untested robustness

- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: Agreement with human judgments does not measure agreement across model runs

- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: Agreement with the reference may shift if the instructions change

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]: The comparison with human judgments adds evidence of uneven model performance


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/ef9147d5900e.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/8d4fdf2a9b57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/eb13ac1c7712.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/d58f024f1e94.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/425bf185635f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/e77810825d20.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/15b8408e1a37.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2a6cf75a4b73.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/90e9739b396d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/945f832db5bb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/9f4b81a142c7.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Gemini-3.1-pro-preview and GROK-4 appraised 10 pharmacoepidemiology research reports with APPRAISE against human judgments, leading on precision and recall, respectively (precision: 68.1%, median 52.5%; recall: 61.3%, median 43.8%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures macro-averaged precision and recall of all 40 LLMs against the human-adjudicated APPRAISE reference standard. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports/CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-56a4-7ec9-b64b-060c7c964d41 |
| `draftID` | E-F3 |
| `title` | Primary: Different models led precision and recall |
| `summary` | Primary: Different models led precision and recall. Precision asks how often a model’s chosen category matches the experts; recall asks how often it finds the items experts assigned to that category. Gemini-3.1-pro-preview led on APPRAISE precision at 68.1%, versus a model median of 52.5% against expert ratings (Figure 1, p. 1067; Figure 3, p. 1069). GROK-4’s leading APPRAISE recall is not yet ... |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.65 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
