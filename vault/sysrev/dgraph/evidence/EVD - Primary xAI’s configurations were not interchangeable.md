---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GROK-4 and GROK-4.2 FNR appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among xAI models against human judgments (F1 score: 65.5% vs. 31.0%; accuracy: 61.8% vs. 13.6%)."
evd_tier: primary
evd_tier_reason: "Reports within-provider comparative accuracy and F1 across all 8 evaluated xAI Grok models."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-5dc7-73d9-b8c9-6f6a0de21b23
draftID: E-F7
title: "Primary: xAI’s configurations were not interchangeable"
summary: "Primary: xAI’s configurations were not interchangeable. Against expert APPRAISE ratings, GROK-4 scored 61.8% accuracy and 65.5% macro F1, versus 13.6% and 31.0% for GROK-4.2 FNR (Figure 1, p. 1067). The full provider ranking is not yet confirmed by a human."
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
page: "6"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.82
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

GROK-4 and GROK-4.2 FNR appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among xAI models against human judgments (F1 score: 65.5% vs. 31.0%; accuracy: 61.8% vs. 13.6%).

> "65.5% (59.0-78.0)"<span class="cite" data-cite="Okeke et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Okeke et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F7-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence, absence, or uncertainty of bias across structured APPRAISE items..
>
> **Outcome measured:** accuracy: Overall accuracy (GROK-4.2 FNR) = 13.6 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4.2 FNR) = 31.0 % (PDF page 6); accuracy: Overall accuracy (GROK-4) = 61.8 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4) = 65.5 % (PDF page 6); accuracy: Overall accuracy (GROK-code-fast 1) = 56.4 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-code-fast 1) = 58.5 % (PDF page 6); accuracy: Overall accuracy (GROK-3 mini-beta) = 48.6 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-3 mini-beta) = 53.0 % (PDF page 6); accuracy: Overall accuracy (GROK-4.1 FR) = 41.1 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4.1 FR) = 46.9 % (PDF page 6); accuracy: Overall accuracy (GROK-4.1 FNR) = 40.7 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4.1 FNR) = 47.1 % (PDF page 6); accuracy: Overall accuracy (GROK-3-beta) = 25.0 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-3-beta) = 33.8 % (PDF page 6); accuracy: Overall accuracy (GROK-4.2 FR) = 14.3 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4.2 FR) = 33.1 % (PDF page 6).
>
> **Index test (AI system):** 8 xAI Grok LLMs (GROK-3 mini-beta, GROK-3-beta, GROK-4, GROK-4.1 FNR/FR, GROK-4.2 FNR/FR, GROK-code-fast 1) with 3-layer prompt..

### How?

> **Reference test:** Human-adjudicated reference standard from 2 independent pharmacoepidemiology-trained reviewers with third-reviewer adjudication..

### When?

> **Timeframe:** Study execution dates not reported; RWE studies published 2016–2025; model versions available early 2026 (API docs accessed Feb 2026)..

### Who?

> **Population:** 10 published RWE pharmacoepidemiology studies (2016–2025), 280 items for accuracy and 260 items (3–28) for F1 per model..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of xAI models | 8 | models | 8 |
| GROK-4.2 FNR accuracy | 13.6 | % | 6 |
| GROK-4 accuracy | 61.8 | % | 6 |
| GROK-4.2 FNR F1 | 31.0 | % | 6 |
| GROK-4 F1 | 65.5 | % | 6 |
| GROK-code-fast 1 accuracy | 56.4 | % | 6 |
| GROK-code-fast 1 F1 | 58.5 | % | 6 |
| GROK-3 mini-beta accuracy | 48.6 | % | 6 |
| GROK-3 mini-beta F1 | 53.0 | % | 6 |
| GROK-4.1 FR accuracy | 41.1 | % | 6 |
| GROK-4.1 FR F1 | 46.9 | % | 6 |
| GROK-4.1 FNR accuracy | 40.7 | % | 6 |
| GROK-4.1 FNR F1 | 47.1 | % | 6 |
| GROK-3-beta accuracy | 25.0 | % | 6 |
| GROK-3-beta F1 | 33.8 | % | 6 |
| GROK-4.2 FR accuracy | 14.3 | % | 6 |
| GROK-4.2 FR F1 | 33.1 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Study and reference data

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: Other reports may pose appraisal problems not represented in this sample

- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]: Some mismatches may reflect judgment calls rather than clear errors

- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]: Some items may have been harder to assess because relevant text fell beyond the cutoff

#### Model versions and repeatability

- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: Updated models may handle these appraisal judgments differently

- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: The model may judge the same appraisal item differently on another run

#### Evaluation design scope

- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]: The appraisal labels do not establish whether the explanations are coherent

- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]: A model can score poorly without making the most consequential kinds of mistakes

- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: Appraisal performance under alternative instructions remains unknown

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]: The results help assess judgments that an overall accuracy figure can obscure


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
| `aliases` | EVD - GROK-4 and GROK-4.2 FNR appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among xAI models against human judgments (F1 score: 65.5% vs. 31.0%; accuracy: 61.8% vs. 13.6%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports within-provider comparative accuracy and F1 across all 8 evaluated xAI Grok models. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy/CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-5dc7-73d9-b8c9-6f6a0de21b23 |
| `draftID` | E-F7 |
| `title` | Primary: xAI’s configurations were not interchangeable |
| `summary` | Primary: xAI’s configurations were not interchangeable. Against expert APPRAISE ratings, GROK-4 scored 61.8% accuracy and 65.5% macro F1, versus 13.6% and 31.0% for GROK-4.2 FNR (Figure 1, p. 1067). The full provider ranking is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
