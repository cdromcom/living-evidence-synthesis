---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 and DeepSeek-R1 appraised orthopedic trials with the JBI checklist and reversed the expert's yes or no judgments more often than the novice did across 169 ratings (8.9% and 7.7% vs. 2.4%)."
evd_tier: primary
evd_tier_reason: "Directly compares the rate of severe errors (complete Yes/No decision reversals) for AI models versus a novice human rater against expert R1, answering Q1–Q4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias|CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]"
  - "[[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-751f-7d8e-8e60-159fb02aaee5
draftID: E-F10
title: "Models more often gave the opposite answer"
summary: "Models more often gave the opposite answer. Primary finding. JBI Yes-to-No or No-to-Yes reversals relative to the expert occurred on 15 of 169 items for ChatGPT and 13 for DeepSeek (Magnitude of discrepancies, p. 2). The less experienced reviewer reversed the expert’s JBI judgment on 4 of 169 items (Magnitude of discrepancies, p. 2)."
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
check_decision_model_score: 0.93
check_writing_rules: "pass"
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

ChatGPT-4 and DeepSeek-R1 appraised orthopedic trials with the JBI checklist and reversed the expert's yes or no judgments more often than the novice did across 169 ratings (8.9% and 7.7% vs. 2.4%).

> "In contrast, CGPT exhibited 15 “binary flips” (8.9%) and DS 13 (7.7%) relative to R1 (Table 6)."<span class="cite" data-cite="Lettner et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Lettner et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Extreme risk-of-bias discordance ('binary flips' between Yes [0] and No [2]).
>
> **Outcome measured:** accuracy: Binary flip rate relative to R1 (CGPT) = 8.9 % (PDF page 5); accuracy: Binary flip rate relative to R1 (DS) = 7.7 % (PDF page 5); accuracy: Binary flip rate relative to R1 (R2) = 2.4 % (PDF page 5).
>
> **Index test (AI system):** ChatGPT (OpenAI GPT-4, April 2025), DeepSeek (Standard R1 2025), and novice human reviewer R2.

### How?

> **Reference test:** Experienced human orthopedic reviewer R1 (>60 completed peer reviews) using revised 2023 JBI RCT checklist.

### When?

> **Timeframe:** RCTs Jan 2023–Mar 2025; ChatGPT GPT-4 (April 2025) and DeepSeek Standard R1 (2025); assessment dates not reported.

### Who?

> **Population:** 13 orthopedic RCTs published Jan 2023–Mar 2025 (169 domain ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lettnerNewPeerReviewer2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total rated items | 169 | ratings | 5 |
| CGPT total binary flips | 15 | ratings | 5 |
| CGPT binary flip rate | 8.9 | % | 5 |
| CGPT 0→2 shifts from R1 | 10 | ratings | 5 |
| CGPT 2→0 shifts from R1 | 5 | ratings | 5 |
| DS total binary flips | 13 | ratings | 5 |
| DS binary flip rate | 7.7 | % | 5 |
| DS 0→2 shifts from R1 | 9 | ratings | 5 |
| DS 2→0 shifts from R1 | 4 | ratings | 5 |
| R2 total binary flips | 4 | ratings | 5 |
| R2 binary flip rate | 2.4 | % | 5 |
| R2 0→2 shifts from R1 | 4 | ratings | 5 |
| R2 2→0 shifts from R1 | 0 | ratings | 5 |

## Caveats

> [!info] Caveats applying to this evidence

#### Model appraisal errors

- [[sysrev/dgraph/caveats/CVT - Whole-trial ratings can miss outcome differences|CVT V-V1 - Both models tended to judge risk of bias for whole trials rather than for individual outcomes as the revised checklist required.]]: Some reversals may reflect models and the expert judging risk at different levels

- [[sysrev/dgraph/caveats/CVT - Evidence scattered across reports was harder to use|CVT V-V2 - The models sometimes missed or misread trial methods described indirectly or scattered across the report.]]: Missing contextual evidence can lead a model to make the opposite judgment from the expert

#### Transparency and oversight

- [[sysrev/dgraph/caveats/CVT - Matching ratings can be hard to audit|CVT V-V3 - The models' underlying reasoning was often inaccessible, making individual risk-of-bias judgments hard to audit.]]: The direction of a reversal does not reveal why the model made it

- [[sysrev/dgraph/caveats/CVT - Reviewers may accept model ratings without checking|CVT V-V4 - Reviewers may accept AI risk-of-bias judgments without checking them against expert judgment.]]: Without checking model outputs, users may accept judgments that reverse the expert's rating

- [[sysrev/dgraph/caveats/CVT - Naming the right checklist is not enough|CVT V-V11 - The models' claims that they used the revised checklist did not verify that they applied it correctly.]]: A claimed use of the checklist does not rule out misapplication as a source of reversals

#### Limited generalizability

- [[sysrev/dgraph/caveats/CVT - The sample was narrow|CVT V-V5 - The small sample of orthopedic randomized trials limits how well the results generalize to other medical fields.]]: The frequency of reversed judgments may differ in other trial literature

- [[sysrev/dgraph/caveats/CVT - The reasoning setup is unclear|CVT V-V6 - The study's deep-reasoning setup may not reflect how the models perform in other configurations.]]: Reversal counts may change with the reasoning setup

- [[sysrev/dgraph/caveats/CVT - The results apply to the versions tested|CVT V-V9 - The findings reflect the model versions tested and may not hold as AI systems change.]]: The reversal pattern may change as models are updated

#### Study design gaps

- [[sysrev/dgraph/caveats/CVT - One expert is not a consensus benchmark|CVT V-V7 - The benchmark used a single expert's judgments rather than a consensus or an adjudicated reference.]]: A reversal shows an opposite judgment from one expert, not a confirmed error

- [[sysrev/dgraph/caveats/CVT - The study did not measure workflow effects|CVT V-V8 - The study did not measure workflow outcomes such as appraisal time, resource use or user satisfaction.]]: The reversal counts do not show the effort required to check and correct those judgments

- [[sysrev/dgraph/caveats/CVT - The study did not test repeatability|CVT V-V10 - Each model rated each report only once, so the study could not assess run-to-run reproducibility.]]: The study did not test whether the same judgments would reverse on a repeat run

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias|CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]: The finding counts outright reversals of the expert's yes and no judgments
- [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]: The reversal counts compare how often models and the novice reached the opposite judgment from the expert
- [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]: Outright reversals of expert judgments support retaining human oversight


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
| `aliases` | EVD - ChatGPT-4 and DeepSeek-R1 appraised orthopedic trials with the JBI checklist and reversed the expert's yes or no judgments more often than the novice did across 169 ratings (8.9% and 7.7% vs. 2.4%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares the rate of severe errors (complete Yes/No decision reversals) for AI models versus a novice human rater against expert R1, answering Q1–Q4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias/CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]; [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation/CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]; [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments/CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-751f-7d8e-8e60-159fb02aaee5 |
| `draftID` | E-F10 |
| `title` | Models more often gave the opposite answer |
| `summary` | Models more often gave the opposite answer. Primary finding. JBI Yes-to-No or No-to-Yes reversals relative to the expert occurred on 15 of 169 items for ChatGPT and 13 for DeepSeek (Magnitude of discrepancies, p. 2). The less experienced reviewer reversed the expert’s JBI judgment on 4 of 169 items (Magnitude of discrepancies, p. 2). |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
