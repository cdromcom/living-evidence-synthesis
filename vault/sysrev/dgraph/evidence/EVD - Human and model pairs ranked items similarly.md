---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 and DeepSeek-R1 gave 169 JBI ratings of orthopedic trials and lined up more closely with each other than either did with either human reviewer (Kendall's tau: 0.787 vs. 0.612-0.706; human pair: 0.792)."
evd_tier: primary
evd_tier_reason: "Directly compares rank-order concordance (Kendall's tau) across all AI–human, AI–AI, and human–human rater pairs, answering Q1–Q4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-73aa-7af6-9c55-271131d6ad00
draftID: E-F8
title: "Human and model pairs ranked items similarly"
summary: "Human and model pairs ranked items similarly. Primary finding. Kendall’s tau measures how similarly raters order items. For JBI ratings, tau was 0.792 for the human pair and 0.787 for the model pair (Correlation of reviewer pairs, p. 1448). All model–human pairs had lower JBI tau values, ranging from 0.612 to 0.706 (Correlation of reviewer pairs, p. 1448)."
source: "[[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]"
citekey: lettnerNewPeerReviewer2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/evd"
  - "paper/lettnerNewPeerReviewer2026"
  - "appraisal/construct-validity/high-risk"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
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
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "4"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.70
check_writing_rules: "numbers not on the extraction card: -0.706"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M2-H8
tripod_llm_pct: 75pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]

## Evidence

ChatGPT-4 and DeepSeek-R1 gave 169 JBI ratings of orthopedic trials and lined up more closely with each other than either did with either human reviewer (Kendall's tau: 0.787 vs. 0.612-0.706; human pair: 0.792).

> "The highest agreement was observed between CGPT and DS (τ = 0.787), followed by DS and R2 (τ = 0.706), DS and R1 (τ = 0.684), CGPT and R2 (τ = 0.627), and CGPT and R1 (τ = 0.612)."<span class="cite" data-cite="Lettner et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Lettner et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-evd-E-F8-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Risk of bias across 13 JBI RCT domains coded as Yes=0, Unclear/NA=1, No=2.
>
> **Outcome measured:** consistency: Kendall's tau (R2–R1) = 0.792 none (PDF page 4); consistency: Kendall's tau (CGPT–DS) = 0.787 none (PDF page 4); consistency: Kendall's tau (DS–R2) = 0.706 none (PDF page 4); consistency: Kendall's tau (DS–R1) = 0.684 none (PDF page 4); consistency: Kendall's tau (CGPT–R2) = 0.627 none (PDF page 4); consistency: Kendall's tau (CGPT–R1) = 0.612 none (PDF page 4).
>
> **Index test (AI system):** ChatGPT (OpenAI GPT-4, April 2025) and DeepSeek (Standard R1 2025) on full-text PDFs.

### How?

> **Reference test:** Pairwise comparisons among expert R1, novice R2, ChatGPT-4, and DeepSeek-R1.

### When?

> **Timeframe:** RCTs Jan 2023–Mar 2025; ChatGPT GPT-4 (April 2025) and DeepSeek Standard R1 (2025); assessment dates not reported.

### Who?

> **Population:** 13 orthopedic RCTs published Jan 2023–Mar 2025 (169 numerically coded domain ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lettnerNewPeerReviewer2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total coded rating observations | 169 | ratings | 3 |
| Kendall's tau R2–R1 | 0.792 | none | 4 |
| Kendall's tau CGPT–DS | 0.787 | none | 4 |
| Kendall's tau DS–R2 | 0.706 | none | 4 |
| Kendall's tau DS–R1 | 0.684 | none | 4 |
| Kendall's tau CGPT–R2 | 0.627 | none | 4 |
| Kendall's tau CGPT–R1 | 0.612 | none | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The sample was narrow|CVT V-V5 - The small sample of orthopedic randomized trials limits how well the results generalize to other medical fields.]]: The measured agreement may not generalize beyond orthopedic trials
- [[sysrev/dgraph/caveats/CVT - The reasoning setup is unclear|CVT V-V6 - The study's deep-reasoning setup may not reflect how the models perform in other configurations.]]: Agreement may differ under other model settings
- [[sysrev/dgraph/caveats/CVT - One expert is not a consensus benchmark|CVT V-V7 - The benchmark used a single expert's judgments rather than a consensus or an adjudicated reference.]]: Agreement with a single expert does not establish agreement with a panel
- [[sysrev/dgraph/caveats/CVT - The results apply to the versions tested|CVT V-V9 - The findings reflect the model versions tested and may not hold as AI systems change.]]: The agreement results may change with newer models
- [[sysrev/dgraph/caveats/CVT - The study did not test repeatability|CVT V-V10 - Each model rated each report only once, so the study could not assess run-to-run reproducibility.]]: Agreement with another rater does not establish repeatability across model runs

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]: The agreement results help compare human and model judgments


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/da81a734aff4.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/204cedb732a3.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/9bc11188070a.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0cb34fda521.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/eed3c4d5daaa.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2513396f603.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/280d8bf45b04.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ede71ce3e682.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/68d894534eda.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d3b475b7b470.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/85434c7feb8e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/62a007971e63.txt` |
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
| `aliases` | EVD - ChatGPT-4 and DeepSeek-R1 gave 169 JBI ratings of orthopedic trials and lined up more closely with each other than either did with either human reviewer (Kendall's tau: 0.787 vs. 0.612-0.706; human pair: 0.792). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares rank-order concordance (Kendall's tau) across all AI–human, AI–AI, and human–human rater pairs, answering Q1–Q4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation/CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-73aa-7af6-9c55-271131d6ad00 |
| `draftID` | E-F8 |
| `title` | Human and model pairs ranked items similarly |
| `summary` | Human and model pairs ranked items similarly. Primary finding. Kendall’s tau measures how similarly raters order items. For JBI ratings, tau was 0.792 for the human pair and 0.787 for the model pair (Correlation of reviewer pairs, p. 1448). All model–human pairs had lower JBI tau values, ranging from 0.612 to 0.706 (Correlation of reviewer pairs, p. 1448). |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.7 |
| `check_writing_rules` | numbers not on the extraction card: -0.706 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
