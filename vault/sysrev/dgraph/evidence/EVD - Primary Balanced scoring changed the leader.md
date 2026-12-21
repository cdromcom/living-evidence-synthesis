---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o3 and GPT-4o mini appraised 10 pharmacoepidemiology research reports on APPRAISE items 3-28 and ranked first and last against human judgments (F1 score: 66.9% vs. 30.9%)."
evd_tier: primary
evd_tier_reason: "Directly measures macro-averaged F1 classification performance of all 40 LLMs against the human-adjudicated APPRAISE reference standard."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]"
  - "[[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal|CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-567f-72c0-8fbf-e67b467b1fdb
draftID: E-F2
title: "Primary: Balanced scoring changed the leader"
summary: "Primary: Balanced scoring changed the leader. Macro F1 balances precision and recall, giving each response category equal weight; the benchmark excluded the descriptive items and scored APPRAISE items 3–28 (Outcomes and Statistical Analysis, pp. 1065–1066). Against expert APPRAISE ratings, o3 led at 66.9%, ahead of GROK-4 at 65.5% and Gemini-3.1-pro-preview at 65.4% (Classification Performance, ..."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.86
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -28"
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

o3 and GPT-4o mini appraised 10 pharmacoepidemiology research reports on APPRAISE items 3-28 and ranked first and last against human judgments (F1 score: 66.9% vs. 30.9%).

> "F1 scores ranged from 30.9% to 66.9%, reflecting considerable variability in balanced classification performance across models."<span class="cite" data-cite="Okeke et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Okeke et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F2-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Balanced classification of bias presence, absence, or uncertainty across APPRAISE bias items 3–28..
>
> **Outcome measured:** accuracy: Macro-averaged F1 (minimum, GPT-4o mini) = 30.9 % (PDF page 6); accuracy: Macro-averaged F1 (maximum, o3) = 66.9 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4) = 65.5 % (PDF page 6); accuracy: Macro-averaged F1 (Gemini-3.1-pro-preview) = 65.4 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-Sonnet-4.6) = 63.3 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4.2 FNR) = 31.0 % (PDF page 6); accuracy: Macro-averaged F1 (GPT-5.4-nano) = 32.4 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-4.2 FR) = 33.1 % (PDF page 6); accuracy: Macro-averaged F1 (Claude-Haiku-4.5) = 33.4 % (PDF page 6); accuracy: Macro-averaged F1 (GROK-3-beta) = 33.8 % (PDF page 6).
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
| Assessments per model for F1 | 260 | assessments | 4 |
| First bias item index | 3 | item number | 4 |
| Last bias item index | 28 | item number | 4 |
| Included RWE studies | 10 | studies | 5 |
| Total LLMs evaluated | 40 | models | 4 |
| Macro F1 minimum (GPT-4o mini) | 30.9 | % | 6 |
| GPT-4o mini F1 95% CI lower | 25.8 | % | 6 |
| GPT-4o mini F1 95% CI upper | 43.4 | % | 6 |
| Macro F1 maximum (o3) | 66.9 | % | 6 |
| o3 F1 95% CI lower | 58.7 | % | 6 |
| o3 F1 95% CI upper | 78.5 | % | 6 |
| GROK-4 F1 | 65.5 | % | 6 |
| GROK-4 F1 95% CI lower | 59.0 | % | 6 |
| GROK-4 F1 95% CI upper | 78.0 | % | 6 |
| Gemini-3.1-pro-preview F1 | 65.4 | % | 6 |
| Gemini-3.1-pro-preview F1 95% CI lower | 63.2 | % | 6 |
| Gemini-3.1-pro-preview F1 95% CI upper | 74.8 | % | 6 |
| Claude-Sonnet-4.6 F1 | 63.3 | % | 6 |
| Claude-Sonnet-4.6 F1 95% CI lower | 57.7 | % | 6 |
| Claude-Sonnet-4.6 F1 95% CI upper | 77.0 | % | 6 |
| Count of models with F1 below 35.0% | 6 | models | 6 |
| Lower-performing F1 threshold | 35.0 | % | 5 |
| GROK-4.2 FNR F1 | 31.0 | % | 6 |
| GPT-5.4-nano F1 | 32.4 | % | 6 |
| GROK-4.2 FR F1 | 33.1 | % | 6 |
| Claude-Haiku-4.5 F1 | 33.4 | % | 6 |
| GROK-3-beta F1 | 33.8 | % | 6 |
| Confidence interval level | 95 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Sample and reference standard

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: F1 scores may change if other studies have a different mix of bias judgments

- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]: F1 scores depend on the bias classifications the experts assigned

#### Input and model versions

- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]: Missing details may have changed which bias categories models could identify

- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: Later versions may handle the bias categories differently

#### Scoring scope

- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]: The F1 score reflects label performance, not the quality of the explanations

- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]: F1 scores do not separate minor disagreements from more consequential ones

#### Untested robustness

- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: F1 scores may change if models assign different labels on reruns

- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: Other prompts might change how well models handle different bias categories

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]: F1 scores show how classification performance differs across models
- [[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal|CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]: Differences in classification balance matter when detailed appraisal covers less common judgments
- [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]: Uneven classification performance weighs against relying on models alone

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]: F1 scores show performance when less common classes receive equal weight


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
| `aliases` | EVD - o3 and GPT-4o mini appraised 10 pharmacoepidemiology research reports on APPRAISE items 3-28 and ranked first and last against human judgments (F1 score: 66.9% vs. 30.9%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures macro-averaged F1 classification performance of all 40 LLMs against the human-adjudicated APPRAISE reference standard. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports/CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]; [[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal/CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]; [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal/CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy/CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-567f-72c0-8fbf-e67b467b1fdb |
| `draftID` | E-F2 |
| `title` | Primary: Balanced scoring changed the leader |
| `summary` | Primary: Balanced scoring changed the leader. Macro F1 balances precision and recall, giving each response category equal weight; the benchmark excluded the descriptive items and scored APPRAISE items 3–28 (Outcomes and Statistical Analysis, pp. 1065–1066). Against expert APPRAISE ratings, o3 led at 66.9%, ahead of GROK-4 at 65.5% and Gemini-3.1-pro-preview at 65.4% (Classification Performance, ... |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.86 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -28 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
