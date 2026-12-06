---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Novice reviewer R2 appraised 13 orthopedic randomized trials with the revised JBI checklist and provided a human benchmark by differing from expert R1 (mean deviation: 10.66%; domain range: 0-23.10%)."
evd_tier: secondary
evd_tier_reason: "Provides the human-comparator deviation benchmark (novice R2 vs expert R1) needed to interpret AI deviation rates in F3 and F4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-76c5-72a5-bb3b-d76ab018bb25
draftID: E-F5
title: "The less experienced reviewer differed less often"
summary: "The less experienced reviewer differed less often. Secondary finding. The less experienced reviewer’s mean JBI deviation from the expert was 10.66%, compared with 17.77% for ChatGPT and 17.18% for DeepSeek (Table 3, p. 1448). That reviewer’s highest JBI deviation from the expert was 23.10%, on both allocation concealment and trial design adequacy (Table 3, p. 1448)."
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
check_decision_model_score: 0.79
check_writing_rules: "numbers not on the extraction card: -23.10"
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

Novice reviewer R2 appraised 13 orthopedic randomized trials with the revised JBI checklist and provided a human benchmark by differing from expert R1 (mean deviation: 10.66%; domain range: 0-23.10%).

> "Overall, the mean deviation between R2 and R1 was 10.7%."<span class="cite" data-cite="Lettner et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Lettner et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-evd-E-F5-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 4
> **Caption:** Table 3 of Lettner et al. 2026, the table that the numbers come from.
>
> ![[lettnerNewPeerReviewer2026-src-table3-p4.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Risk of bias across 13 domains of the revised 2023 JBI Critical Appraisal Checklist for RCTs.
>
> **Outcome measured:** accuracy: Mean deviation rate from R1 (overall) = 10.66 % (PDF page 4); accuracy: Deviation rate from R1 (Q1) = 15.40 % (PDF page 4); accuracy: Deviation rate from R1 (Q2) = 23.10 % (PDF page 4); accuracy: Deviation rate from R1 (Q3) = 15.40 % (PDF page 4); accuracy: Deviation rate from R1 (Q4) = 7.70 % (PDF page 4); accuracy: Deviation rate from R1 (Q5) = 15.40 % (PDF page 4); accuracy: Deviation rate from R1 (Q6) = 7.70 % (PDF page 4); accuracy: Deviation rate from R1 (Q7) = 15.40 % (PDF page 4); accuracy: Deviation rate from R1 (Q8) = 0.00 % (PDF page 4); accuracy: Deviation rate from R1 (Q9) = 0.00 % (PDF page 4); accuracy: Deviation rate from R1 (Q10) = 0.00 % (PDF page 4); accuracy: Deviation rate from R1 (Q11) = 15.40 % (PDF page 4); accuracy: Deviation rate from R1 (Q12) = 0.00 % (PDF page 4); accuracy: Deviation rate from R1 (Q13) = 23.10 % (PDF page 4).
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
| Cases per domain | 13 | trials | 4 |
| R2 mean deviation rate from R1 | 10.66 | % | 4 |
| R2 Q1 deviations | 2 | trials | 4 |
| R2 Q1 deviation rate | 15.40 | % | 4 |
| R2 Q2 deviations | 3 | trials | 4 |
| R2 Q2 deviation rate | 23.10 | % | 4 |
| R2 Q3 deviations | 2 | trials | 4 |
| R2 Q3 deviation rate | 15.40 | % | 4 |
| R2 Q4 deviations | 1 | trials | 4 |
| R2 Q4 deviation rate | 7.70 | % | 4 |
| R2 Q5 deviations | 2 | trials | 4 |
| R2 Q5 deviation rate | 15.40 | % | 4 |
| R2 Q6 deviations | 1 | trials | 4 |
| R2 Q6 deviation rate | 7.70 | % | 4 |
| R2 Q7 deviations | 2 | trials | 4 |
| R2 Q7 deviation rate | 15.40 | % | 4 |
| R2 Q8 deviations | 0 | trials | 4 |
| R2 Q8 deviation rate | 0.00 | % | 4 |
| R2 Q9 deviations | 0 | trials | 4 |
| R2 Q9 deviation rate | 0.00 | % | 4 |
| R2 Q10 deviations | 0 | trials | 4 |
| R2 Q10 deviation rate | 0.00 | % | 4 |
| R2 Q11 deviations | 2 | trials | 4 |
| R2 Q11 deviation rate | 15.40 | % | 4 |
| R2 Q12 deviations | 0 | trials | 4 |
| R2 Q12 deviation rate | 0.00 | % | 4 |
| R2 Q13 deviations | 3 | trials | 4 |
| R2 Q13 deviation rate | 23.10 | % | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The sample was narrow|CVT V-V5 - The small sample of orthopedic randomized trials limits how well the results generalize to other medical fields.]]: The novice reviewer's deviation rate may not carry over to trials in other fields
- [[sysrev/dgraph/caveats/CVT - One expert is not a consensus benchmark|CVT V-V7 - The benchmark used a single expert's judgments rather than a consensus or an adjudicated reference.]]: The novice's deviations may reflect reasonable differences in judgment

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation|CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]: The novice reviewer's deviation rate gives the model error rates a human benchmark
- [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]: The novice reviewer's closer match to the expert supports retaining a human role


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
| `aliases` | EVD - Novice reviewer R2 appraised 13 orthopedic randomized trials with the revised JBI checklist and provided a human benchmark by differing from expert R1 (mean deviation: 10.66%; domain range: 0-23.10%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides the human-comparator deviation benchmark (novice R2 vs expert R1) needed to interpret AI deviation rates in F3 and F4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation/CLM C-C3 - Moderately trained human reviewers may outperform LLMs when risk-of-bias judgments require interpretation.]]; [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments/CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-76c5-72a5-bb3b-d76ab018bb25 |
| `draftID` | E-F5 |
| `title` | The less experienced reviewer differed less often |
| `summary` | The less experienced reviewer differed less often. Secondary finding. The less experienced reviewer’s mean JBI deviation from the expert was 10.66%, compared with 17.77% for ChatGPT and 17.18% for DeepSeek (Table 3, p. 1448). That reviewer’s highest JBI deviation from the expert was 23.10%, on both allocation concealment and trial design adequacy (Table 3, p. 1448). |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | numbers not on the extraction card: -23.10 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
