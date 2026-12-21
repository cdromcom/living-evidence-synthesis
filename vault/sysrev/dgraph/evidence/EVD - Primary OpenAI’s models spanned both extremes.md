---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o3 and GPT-4o mini appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among OpenAI models against human judgments (F1 score: 66.9% vs. 30.9%; accuracy: 65.4% vs. 12.9%)."
evd_tier: primary
evd_tier_reason: "Reports within-provider comparative accuracy and F1 across the 14 evaluated OpenAI models."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-5a57-7ca7-9796-dcf7801dbb10
draftID: E-F5
title: "Primary: OpenAI’s models spanned both extremes"
summary: "Primary: OpenAI’s models spanned both extremes. Against expert APPRAISE ratings, o3 scored 65.4% accuracy and 66.9% macro F1, versus 12.9% and 30.9% for GPT-4o mini (Figure 1, p. 1067). The full provider ranking is not yet confirmed by a human."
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
check_decision_model_score: 0.78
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

o3 and GPT-4o mini appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among OpenAI models against human judgments (F1 score: 66.9% vs. 30.9%; accuracy: 65.4% vs. 12.9%).

> "66.9% (58.7-78.5)"<span class="cite" data-cite="Okeke et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Okeke et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F5-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence, absence, or uncertainty of bias across structured APPRAISE items..
>
> **Outcome measured:** accuracy: Overall accuracy (GPT-4o mini) = 12.9 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-4o mini) = 30.9 % (PDF page 6); accuracy: Overall accuracy (o3) = 65.4 % (PDF page 6); accuracy: Macro-averaged F1 (o3) = 66.9 % (PDF page 6); accuracy: Overall accuracy (GPT-5.1) = 61.8 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-5.1) = 61.6 % (PDF page 6); accuracy: Overall accuracy (o4-mini) = 61.4 % (PDF page 6); accuracy: Macro-averaged F1 (o4-mini) = 59.8 % (PDF page 6); accuracy: Overall accuracy (GPT-5.4) = 61.4 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-5.4) = 57.5 % (PDF page 6); accuracy: Overall accuracy (o3-mini) = 59.3 % (PDF page 6); accuracy: Macro-averaged F1 (o3-mini) = 58.0 % (PDF page 6); accuracy: Overall accuracy (GPT-4.1) = 58.2 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-4.1) = 58.4 % (PDF page 6); accuracy: Overall accuracy (GPT-5.4-nano) = 23.6 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-5.4-nano) = 32.4 % (PDF page 6); accuracy: Overall accuracy (GPT-4o) = 33.2 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-4o) = 38.0 % (PDF page 6).
>
> **Index test (AI system):** 14 OpenAI LLMs spanning GPT-5, GPT-4.1, GPT-4o, GPT-4 turbo, and o-series families with 3-layer prompt..

### How?

> **Reference test:** Human-adjudicated reference standard from 2 independent pharmacoepidemiology-trained reviewers with third-reviewer adjudication..

### When?

> **Timeframe:** Study execution dates not reported; RWE studies published 2016–2025; model versions available early 2026 (API docs accessed Feb–Apr 2026)..

### Who?

> **Population:** 10 published RWE pharmacoepidemiology studies (2016–2025), 280 items for accuracy and 260 items (3–28) for F1 per model..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of OpenAI models | 14 | models | 8 |
| GPT-4o mini accuracy | 12.9 | % | 6 |
| o3 accuracy | 65.4 | % | 6 |
| GPT-4o mini F1 | 30.9 | % | 6 |
| o3 F1 | 66.9 | % | 6 |
| GPT-5.1 accuracy | 61.8 | % | 6 |
| GPT-5.1 F1 | 61.6 | % | 6 |
| o4-mini accuracy | 61.4 | % | 6 |
| o4-mini F1 | 59.8 | % | 6 |
| GPT-5.4 accuracy | 61.4 | % | 6 |
| GPT-5.4 F1 | 57.5 | % | 6 |
| o3-mini accuracy | 59.3 | % | 6 |
| o3-mini F1 | 58.0 | % | 6 |
| GPT-4.1 accuracy | 58.2 | % | 6 |
| GPT-4.1 F1 | 58.4 | % | 6 |
| GPT-5.4-nano accuracy | 23.6 | % | 6 |
| GPT-5.4-nano F1 | 32.4 | % | 6 |
| GPT-4o accuracy | 33.2 | % | 6 |
| GPT-4o F1 | 38.0 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Sample and reference standard

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: The selected studies may not reflect how often these judgments occur elsewhere

- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]: The interpretation of classification errors depends on the expert-assigned labels

#### Input and model constraints

- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]: A missing passage may have contained evidence needed to distinguish the ratings

- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: The reported comparison applies to the versions tested

#### Evaluation scope and scoring

- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]: The scores cannot distinguish sound reasoning from a correct guess

- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: It is unknown whether another run would produce the same errors

- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]: Equal penalties can hide differences in the kinds of errors models make

- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: Different instructions might change the observed pattern of errors

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]: The classification results help assess performance beyond the most common judgments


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
| `aliases` | EVD - o3 and GPT-4o mini appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among OpenAI models against human judgments (F1 score: 66.9% vs. 30.9%; accuracy: 65.4% vs. 12.9%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports within-provider comparative accuracy and F1 across the 14 evaluated OpenAI models. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy/CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-5a57-7ca7-9796-dcf7801dbb10 |
| `draftID` | E-F5 |
| `title` | Primary: OpenAI’s models spanned both extremes |
| `summary` | Primary: OpenAI’s models spanned both extremes. Against expert APPRAISE ratings, o3 scored 65.4% accuracy and 66.9% macro F1, versus 12.9% and 30.9% for GPT-4o mini (Figure 1, p. 1067). The full provider ranking is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.78 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
