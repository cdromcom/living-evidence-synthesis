---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude-Sonnet-4.6 and GPT-4o mini appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last against human judgments (accuracy: 66.1% vs. 12.9%; median across 40 models: 52.0%)."
evd_tier: primary
evd_tier_reason: "Directly measures overall accuracy of all 40 evaluated LLMs against the human-adjudicated APPRAISE reference standard."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]"
  - "[[sysrev/dgraph/claims/CLM - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments|CLM C-C2 - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments.]]"
  - "[[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal|CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-52dd-70e6-92c6-2dfd6726c9e5
draftID: E-F1
title: "Primary: Overall agreement varied widely"
summary: "Primary: Overall agreement varied widely. Accuracy was the share of APPRAISE ratings that matched the adjudicated expert ratings, across 280 items per model (Outcomes and Statistical Analysis, p. 1065). Claude-Sonnet-4.6 led at 66.1%, ahead of o3 at 65.4% and Gemini-3.1-pro-preview at 65.0%; GPT-4o mini scored lowest at 12.9% (Figure 1, p. 1067). Median APPRAISE accuracy against the expert ..."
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
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.81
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

Claude-Sonnet-4.6 and GPT-4o mini appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last against human judgments (accuracy: 66.1% vs. 12.9%; median across 40 models: 52.0%).

> "Overall accuracy ranged from 12.9% to 66.1%. The highest-performing model was Claude-Sonnet-4.6, which achieved an accuracy of 66.1%, followed by o3 (65.4%) and Gemini-3.1-pro-preview (65.0%)."<span class="cite" data-cite="Okeke et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Okeke et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence, absence, or uncertainty of bias across 28 structured APPRAISE items (3 primary bias domains, 9 subdomains)..
>
> **Outcome measured:** accuracy: Overall accuracy (minimum, GPT-4o mini) = 12.9 % (PDF page 6); accuracy: Overall accuracy (maximum, Claude-Sonnet-4.6) = 66.1 % (PDF page 6); accuracy: Overall median accuracy (all 40 models) = 52.0 % (PDF page 9); accuracy: Overall accuracy (o3) = 65.4 % (PDF page 6); accuracy: Overall accuracy (Gemini-3.1-pro-preview) = 65.0 % (PDF page 6); accuracy: Overall accuracy (GROK-4.2 FNR) = 13.6 % (PDF page 6).
>
> **Index test (AI system):** 40 LLMs from OpenAI, Anthropic, Google, xAI, Meta, and DeepSeek using a 3-layer chain-of-thought prompt with conditional rubric injection..

### How?

> **Reference test:** Human-adjudicated reference standard from 2 independent pharmacoepidemiology-trained reviewers with third-reviewer adjudication of disagreements..

### When?

> **Timeframe:** Study execution dates not reported; RWE studies published 2016–2025; model versions available early 2026 (API docs accessed Feb–Apr 2026)..

### Who?

> **Population:** 10 published RWE pharmacoepidemiology studies (2016–2025), 280 APPRAISE item-level assessments per model (10 studies × 28 items)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total item-level assessments per model | 280 | assessments | 5 |
| Included RWE studies | 10 | studies | 5 |
| APPRAISE items per study | 28 | items | 1 |
| Total LLMs evaluated | 40 | models | 9 |
| Overall accuracy minimum (GPT-4o mini) | 12.9 | % | 6 |
| GPT-4o mini accuracy 95% CI lower | 8.9 | % | 6 |
| GPT-4o mini accuracy 95% CI upper | 16.8 | % | 6 |
| Overall accuracy maximum (Claude-Sonnet-4.6) | 66.1 | % | 6 |
| Claude-Sonnet-4.6 accuracy 95% CI lower | 60.7 | % | 6 |
| Claude-Sonnet-4.6 accuracy 95% CI upper | 71.4 | % | 6 |
| Overall median accuracy across 40 models | 52.0 | % | 9 |
| o3 overall accuracy | 65.4 | % | 6 |
| o3 accuracy 95% CI lower | 60.0 | % | 6 |
| o3 accuracy 95% CI upper | 70.4 | % | 6 |
| Gemini-3.1-pro-preview overall accuracy | 65.0 | % | 6 |
| Gemini-3.1-pro-preview accuracy 95% CI lower | 59.6 | % | 6 |
| Gemini-3.1-pro-preview accuracy 95% CI upper | 70.7 | % | 6 |
| GROK-4.2 FNR overall accuracy | 13.6 | % | 6 |
| GROK-4.2 FNR accuracy 95% CI lower | 9.3 | % | 6 |
| GROK-4.2 FNR accuracy 95% CI upper | 17.5 | % | 6 |
| Confidence interval level | 95 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Sample and reference standard

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: Overall accuracy may differ on a more representative set of reports

- [[sysrev/dgraph/caveats/CVT - Judgment-based reference|CVT V-V2 - The reference ratings still involve expert judgment after independent review and third-party adjudication.]]: Overall accuracy measures agreement with expert ratings, not with an objective truth

#### Model and input constraints

- [[sysrev/dgraph/caveats/CVT - Limited report text|CVT V-V3 - The 50,000-character input limit may have hidden relevant methods from models appraising longer reports.]]: Missing text may have lowered overall accuracy on items that needed later methods details

- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: Overall accuracy may change when developers update the models

#### Evaluation scope and scoring

- [[sysrev/dgraph/caveats/CVT - Explanations were not checked|CVT V-V5 - The benchmark checked final bias ratings, not whether the models' explanations were valid or coherent.]]: A matching rating does not show that the model reached it for the right reason

- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: Overall accuracy may differ when the same model repeats the appraisal

- [[sysrev/dgraph/caveats/CVT - All mismatches counted equally|CVT V-V7 - Scoring penalized every mismatch equally, even when one rating was closer to the expert judgment than another.]]: Accuracy counts a near miss the same as a directly opposing judgment

- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: Overall accuracy may depend on the prompt structure used in the benchmark

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports|CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]: Overall accuracy shows how often models match the reference judgments
- [[sysrev/dgraph/claims/CLM - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments|CLM C-C2 - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments.]]: Overall item accuracy shows how often even the best models miss the reference judgment
- [[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal|CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]: Accuracy differences show why model choice matters for detailed appraisal
- [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]: Limited accuracy against adjudicated judgments weighs against replacing expert review

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy|CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]]: Overall accuracy provides the comparison for judging performance across bias categories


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
| `aliases` | EVD - Claude-Sonnet-4.6 and GPT-4o mini appraised 10 pharmacoepidemiology research reports with APPRAISE and ranked first and last against human judgments (accuracy: 66.1% vs. 12.9%; median across 40 models: 52.0%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures overall accuracy of all 40 evaluated LLMs against the human-adjudicated APPRAISE reference standard. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs vary in how accurately they assess risk of bias in research reports/CLM C-C1a - LLMs vary in how accurately they assess risk of bias in research reports.]]; [[sysrev/dgraph/claims/CLM - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments/CLM C-C2 - Even the best-performing LLMs have limited accuracy on structured risk-of-bias assessments.]]; [[sysrev/dgraph/claims/CLM - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal/CLM C-C4b - Higher-capacity reasoning LLMs are better suited to detailed risk-of-bias appraisal.]]; [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal/CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can perform well across bias categories without leading in overall accuracy/CLM C-C3 - LLMs can perform well across bias categories without leading in overall accuracy.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-52dd-70e6-92c6-2dfd6726c9e5 |
| `draftID` | E-F1 |
| `title` | Primary: Overall agreement varied widely |
| `summary` | Primary: Overall agreement varied widely. Accuracy was the share of APPRAISE ratings that matched the adjudicated expert ratings, across 280 items per model (Outcomes and Statistical Analysis, p. 1065). Claude-Sonnet-4.6 led at 66.1%, ahead of o3 at 65.4% and Gemini-3.1-pro-preview at 65.0%; GPT-4o mini scored lowest at 12.9% (Figure 1, p. 1067). Median APPRAISE accuracy against the expert ... |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
