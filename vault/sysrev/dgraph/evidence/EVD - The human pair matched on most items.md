---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Novice reviewer R2 and expert R1 appraised 13 orthopedic randomized trials with the revised JBI checklist and set a human benchmark for agreement (89.34% overall; 151 of 169 ratings; domain range: 76.90-100%)."
evd_tier: secondary
evd_tier_reason: "Reports inter-rater agreement between the two human reviewers (R1 and R2), contextualizing AI–human and inter-model agreement in F3, F4, and F6."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-7817-7dd2-a750-27dd4bdbc7f2
draftID: E-F7
title: "The human pair matched on most items"
summary: "The human pair matched on most items. Secondary finding. The experienced and less experienced reviewers gave identical JBI ratings on 151 of 169 items, or 89.34% (Table 4, p. 2). Their JBI ratings matched on every item for Q8, Q9, Q10, and Q12 (Table 4, p. 2)."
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
check_decision_model_score: 0.86
check_writing_rules: "numbers not on the extraction card: -100"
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

Novice reviewer R2 and expert R1 appraised 13 orthopedic randomized trials with the revised JBI checklist and set a human benchmark for agreement (89.34% overall; 151 of 169 ratings; domain range: 76.90-100%).

> "Agreement between the human reviewers (R1 and R2) was also high (89.3%), with perfect concordance observed for Q8–Q10 and Q12 (100%; Table 4)."<span class="cite" data-cite="Lettner et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Lettner et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 5
> **Caption:** Table 4 of Lettner et al. 2026, the table that the numbers come from.
>
> ![[lettnerNewPeerReviewer2026-src-table4-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Risk of bias across 13 domains of the revised 2023 JBI Critical Appraisal Checklist for RCTs.
>
> **Outcome measured:** consistency: Pairwise agreement R2 vs R1 (overall) = 89.34 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q1) = 84.60 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q2) = 76.90 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q3) = 84.60 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q4) = 92.30 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q5) = 84.60 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q6) = 92.30 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q7) = 84.60 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q8) = 100 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q9) = 100 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q10) = 100 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q11) = 84.60 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q12) = 100 % (PDF page 5); consistency: Pairwise agreement R2 vs R1 (Q13) = 76.90 % (PDF page 5).
>
> **Index test (AI system):** Novice human reviewer R2 (<20 completed peer reviews) using revised 2023 JBI RCT checklist.

### How?

> **Reference test:** Experienced human orthopedic reviewer R1 (>60 completed peer reviews) using revised 2023 JBI RCT checklist.

### When?

> **Timeframe:** RCTs Jan 2023–Mar 2025; assessment dates not reported.

### Who?

> **Population:** 13 orthopedic RCTs published Jan 2023–Mar 2025 (169 domain ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lettnerNewPeerReviewer2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| R2–R1 overall agreed items | 151 | ratings | 5 |
| Total rated items | 169 | ratings | 5 |
| R2–R1 overall agreement | 89.34 | % | 5 |
| Trials per domain | 13 | trials | 5 |
| R2–R1 Q1 agreed | 11 | trials | 5 |
| R2–R1 Q1 agreement | 84.60 | % | 5 |
| R2–R1 Q2 agreed | 10 | trials | 5 |
| R2–R1 Q2 agreement | 76.90 | % | 5 |
| R2–R1 Q3 agreed | 11 | trials | 5 |
| R2–R1 Q3 agreement | 84.60 | % | 5 |
| R2–R1 Q4 agreed | 12 | trials | 5 |
| R2–R1 Q4 agreement | 92.30 | % | 5 |
| R2–R1 Q5 agreed | 11 | trials | 5 |
| R2–R1 Q5 agreement | 84.60 | % | 5 |
| R2–R1 Q6 agreed | 12 | trials | 5 |
| R2–R1 Q6 agreement | 92.30 | % | 5 |
| R2–R1 Q7 agreed | 11 | trials | 5 |
| R2–R1 Q7 agreement | 84.60 | % | 5 |
| R2–R1 Q8 agreed | 13 | trials | 5 |
| R2–R1 Q8 agreement | 100 | % | 5 |
| R2–R1 Q9 agreed | 13 | trials | 5 |
| R2–R1 Q9 agreement | 100 | % | 5 |
| R2–R1 Q10 agreed | 13 | trials | 5 |
| R2–R1 Q10 agreement | 100 | % | 5 |
| R2–R1 Q11 agreed | 11 | trials | 5 |
| R2–R1 Q11 agreement | 84.60 | % | 5 |
| R2–R1 Q12 agreed | 13 | trials | 5 |
| R2–R1 Q12 agreement | 100 | % | 5 |
| R2–R1 Q13 agreed | 10 | trials | 5 |
| R2–R1 Q13 agreement | 76.90 | % | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The sample was narrow|CVT V-V5 - The small sample of orthopedic randomized trials limits how well the results generalize to other medical fields.]]: The human reviewers' agreement may differ in other disciplines
- [[sysrev/dgraph/caveats/CVT - One expert is not a consensus benchmark|CVT V-V7 - The benchmark used a single expert's judgments rather than a consensus or an adjudicated reference.]]: Human agreement is based on one reviewer pair rather than a consensus standard

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]: Agreement between the human reviewers gives the model results a human benchmark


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
| `aliases` | EVD - Novice reviewer R2 and expert R1 appraised 13 orthopedic randomized trials with the revised JBI checklist and set a human benchmark for agreement (89.34% overall; 151 of 169 ratings; domain range: 76.90-100%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reports inter-rater agreement between the two human reviewers (R1 and R2), contextualizing AI–human and inter-model agreement in F3, F4, and F6. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation/CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-7817-7dd2-a750-27dd4bdbc7f2 |
| `draftID` | E-F7 |
| `title` | The human pair matched on most items |
| `summary` | The human pair matched on most items. Secondary finding. The experienced and less experienced reviewers gave identical JBI ratings on 151 of 169 items, or 89.34% (Table 4, p. 2). Their JBI ratings matched on every item for Q8, Q9, Q10, and Q12 (Table 4, p. 2). |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.86 |
| `check_writing_rules` | numbers not on the extraction card: -100 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
