---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude-sonnet-4.6 and Claude-haiku-4.5 appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among Anthropic models against human judgments (F1 score: 63.3% vs. 33.4%; accuracy: 66.1% vs. 24.3%)."
evd_tier: primary
evd_tier_reason: "Reports within-provider comparative accuracy and F1 across all 7 evaluated Anthropic Claude models."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-5a19-76e3-9920-966c12abae8b
draftID: E-F4
title: "Primary: Anthropic’s models differed substantially"
summary: "Primary: Anthropic’s models differed substantially. Against expert APPRAISE ratings, Claude-Sonnet-4.6 scored 66.1% accuracy versus 24.3% for Claude-Haiku-4.5 (Figure 1, p. 1067). Their macro F1 scores were 63.3% and 33.4%, respectively (Figure 1, p. 1067). The full provider ranking is not yet confirmed by a human."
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

Claude-sonnet-4.6 and Claude-haiku-4.5 appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among Anthropic models against human judgments (F1 score: 63.3% vs. 33.4%; accuracy: 66.1% vs. 24.3%).

> "63.3% (57.7-77.0)"<span class="cite" data-cite="Okeke et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Okeke et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence, absence, or uncertainty of bias across structured APPRAISE items..
>
> **Outcome measured:** accuracy: Overall accuracy (Claude-haiku-4.5) = 24.3 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-haiku-4.5) = 33.4 % (PDF page 6); accuracy: Overall accuracy (Claude-sonnet-4.6) = 66.1 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-sonnet-4.6) = 63.3 % (PDF page 6); accuracy: Overall accuracy (Claude-opus-4.6) = 62.9 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-opus-4.6) = 60.7 % (PDF page 6); accuracy: Overall accuracy (Claude-opus-4.5) = 62.1 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-opus-4.5) = 54.9 % (PDF page 6); accuracy: Overall accuracy (Claude-sonnet-4.5) = 55.7 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-sonnet-4.5) = 53.5 % (PDF page 6); accuracy: Overall accuracy (Claude-opus-4.1) = 53.9 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-opus-4.1) = 58.1 % (PDF page 6); accuracy: Overall accuracy (Claude-sonnet-4) = 51.1 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-sonnet-4) = 51.7 % (PDF page 6).
>
> **Index test (AI system):** 7 Anthropic LLMs (Claude-haiku-4.5, Claude-opus-4.1, Claude-sonnet-4, Claude-sonnet-4.5, Claude-sonnet-4.6, Claude-opus-4.5, Claude-opus-4.6) with 3-layer prompt..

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
| Number of Anthropic models | 7 | models | 8 |
| Claude-haiku-4.5 accuracy | 24.3 | % | 6 |
| Claude-sonnet-4.6 accuracy | 66.1 | % | 6 |
| Claude-haiku-4.5 F1 | 33.4 | % | 6 |
| Claude-sonnet-4.6 F1 | 63.3 | % | 6 |
| Claude-opus-4.6 accuracy | 62.9 | % | 6 |
| Claude-opus-4.6 F1 | 60.7 | % | 6 |
| Claude-opus-4.5 accuracy | 62.1 | % | 6 |
| Claude-opus-4.5 F1 | 54.9 | % | 6 |
| Claude-sonnet-4.5 accuracy | 55.7 | % | 6 |
| Claude-sonnet-4.5 F1 | 53.5 | % | 6 |
| Claude-opus-4.1 accuracy | 53.9 | % | 6 |
| Claude-opus-4.1 F1 | 58.1 | % | 6 |
| Claude-sonnet-4 accuracy | 51.1 | % | 6 |
| Claude-sonnet-4 F1 | 51.7 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Study sample and reference

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: The sampled reports may not cover the full range of appraisal cases

- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]: Some apparent model errors may reflect a debatable reference rating

#### Model and input constraints

- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]: Some classification errors may reflect methods details the model never saw

- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: A later model version may make different classification errors

#### Scoring scope

- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]: The classification results do not show whether the explanations justify the ratings

- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]: The scoring treats cautious and opposing misclassifications alike

#### Untested robustness

- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: The benchmark does not show whether the same classification pattern recurs

- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: The result does not show which parts of the prompt affected classifications

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]: The classification results help show what overall accuracy can miss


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
| `aliases` | EVD - Claude-sonnet-4.6 and Claude-haiku-4.5 appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last among Anthropic models against human judgments (F1 score: 63.3% vs. 33.4%; accuracy: 66.1% vs. 24.3%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports within-provider comparative accuracy and F1 across all 7 evaluated Anthropic Claude models. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy/CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-5a19-76e3-9920-966c12abae8b |
| `draftID` | E-F4 |
| `title` | Primary: Anthropic’s models differed substantially |
| `summary` | Primary: Anthropic’s models differed substantially. Against expert APPRAISE ratings, Claude-Sonnet-4.6 scored 66.1% accuracy versus 24.3% for Claude-Haiku-4.5 (Figure 1, p. 1067). Their macro F1 scores were 63.3% and 33.4%, respectively (Figure 1, p. 1067). The full provider ranking is not yet confirmed by a human. |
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
