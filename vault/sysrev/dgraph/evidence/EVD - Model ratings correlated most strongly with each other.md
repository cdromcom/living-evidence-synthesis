---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 and DeepSeek-R1 gave 169 JBI ratings of orthopedic trials, and their ratings correlated more strongly with each other than any pair involving a human reviewer (Pearson's r: 0.91 vs. 0.64-0.76 for mixed pairs and 0.89 for humans)."
evd_tier: primary
evd_tier_reason: "Directly compares linear association (Pearson's r) across all AI–human, AI–AI, and human–human rater pairs, answering Q1–Q4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-7505-7e12-b19b-b0a83d26beda
draftID: E-F9
title: "Model ratings correlated most strongly with each other"
summary: "Model ratings correlated most strongly with each other. Primary finding. Pearson’s r measures linear association, not exact agreement. For coded JBI ratings, Pearson’s r was 0.91 between models and 0.89 between humans (Table 5, p. 2). For model–human pairs, Pearson’s r on coded JBI ratings ranged from 0.64 to 0.76 (Table 5, p. 2)."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.88
check_writing_rules: "numbers not on the extraction card: -0.76"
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

ChatGPT-4 and DeepSeek-R1 gave 169 JBI ratings of orthopedic trials, and their ratings correlated more strongly with each other than any pair involving a human reviewer (Pearson's r: 0.91 vs. 0.64-0.76 for mixed pairs and 0.89 for humans).

> "0.91 0.67 0.64 0.76 0.68 0.89"<span class="cite" data-cite="Lettner et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Lettner et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Table 5, p. 5
> **Caption:** Table 5 of Lettner et al. 2026, the table that the numbers come from.
>
> ![[lettnerNewPeerReviewer2026-src-table5-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Risk of bias across 13 JBI RCT domains coded as Yes=0, Unclear/NA=1, No=2.
>
> **Outcome measured:** consistency: Pearson's r (CGPT–DS) = 0.91 none (PDF page 5); consistency: Pearson's r (R2–R1) = 0.89 none (PDF page 5); consistency: Pearson's r (DS–R2) = 0.76 none (PDF page 5); consistency: Pearson's r (DS–R1) = 0.68 none (PDF page 5); consistency: Pearson's r (CGPT–R2) = 0.67 none (PDF page 5); consistency: Pearson's r (CGPT–R1) = 0.64 none (PDF page 5).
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
| Pearson's r CGPT–DS | 0.91 | none | 5 |
| Pearson's r R2–R1 | 0.89 | none | 5 |
| Pearson's r DS–R2 | 0.76 | none | 5 |
| Pearson's r DS–R1 | 0.68 | none | 5 |
| Pearson's r CGPT–R2 | 0.67 | none | 5 |
| Pearson's r CGPT–R1 | 0.64 | none | 5 |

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
| `aliases` | EVD - ChatGPT-4 and DeepSeek-R1 gave 169 JBI ratings of orthopedic trials, and their ratings correlated more strongly with each other than any pair involving a human reviewer (Pearson's r: 0.91 vs. 0.64-0.76 for mixed pairs and 0.89 for humans). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares linear association (Pearson's r) across all AI–human, AI–AI, and human–human rater pairs, answering Q1–Q4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation/CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-7505-7e12-b19b-b0a83d26beda |
| `draftID` | E-F9 |
| `title` | Model ratings correlated most strongly with each other |
| `summary` | Model ratings correlated most strongly with each other. Primary finding. Pearson’s r measures linear association, not exact agreement. For coded JBI ratings, Pearson’s r was 0.91 between models and 0.89 between humans (Table 5, p. 2). For model–human pairs, Pearson’s r on coded JBI ratings ranged from 0.64 to 0.76 (Table 5, p. 2). |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | numbers not on the extraction card: -0.76 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
