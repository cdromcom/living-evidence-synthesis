---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 and DeepSeek-R1 appraised 13 orthopedic trials from KSSTA and the Journal of Experimental Orthopaedics with the JBI checklist and agreed with both human raters least on Q13, Q7 and Q3 (38.5%, 46.2% and 53.8%, respectively)."
evd_tier: primary
evd_tier_reason: "Directly identifies the JBI domains with low or moderate four-rater agreement across AI and human assessors, answering Q1–Q4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias|CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-70d8-7b9b-af02-7e528dd60b6e
draftID: E-F2
title: "Trial design drew the least agreement"
summary: "Trial design drew the least agreement. Primary finding. All four raters matched least often on JBI trial design adequacy, Q13, at 38.46% (Table 2, p. 1448). Four-rater JBI agreement was also low on Q7 at 46.15% and baseline comparability, Q3, at 53.80% (Table 2, p. 1448)."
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
page: "3"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.81
check_writing_rules: "flagged: caps_ok"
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

ChatGPT-4 and DeepSeek-R1 appraised 13 orthopedic trials from KSSTA and the Journal of Experimental Orthopaedics with the JBI checklist and agreed with both human raters least on Q13, Q7 and Q3 (38.5%, 46.2% and 53.8%, respectively).

> "In contrast, the lowest levels of agreement were observed for Q13 (trial design adequacy; 38.5%), Q7 (blinding of outcome assessors; 46.2%), and Q3 (baseline comparability; 53.8%)."<span class="cite" data-cite="Lettner et al., 2026, p. 3, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Lettner et al., 2026, p. 3, Results, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-evd-E-F2-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 4
> **Caption:** Table 2 of Lettner et al. 2026, the table that the numbers come from.
>
> ![[lettnerNewPeerReviewer2026-src-table2-p4.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Risk of bias in JBI RCT checklist domains Q2, Q3, Q4, Q5, Q7, Q11, and Q13.
>
> **Outcome measured:** consistency: Four-rater exact agreement (Q13) = 38.46 % (PDF page 4); consistency: Four-rater exact agreement (Q7) = 46.15 % (PDF page 4); consistency: Four-rater exact agreement (Q3) = 53.80 % (PDF page 4); consistency: Four-rater exact agreement (Q2) = 61.50 % (PDF page 4); consistency: Four-rater exact agreement (Q4) = 69.20 % (PDF page 4); consistency: Four-rater exact agreement (Q5) = 69.20 % (PDF page 4); consistency: Four-rater exact agreement (Q11) = 69.20 % (PDF page 4).
>
> **Index test (AI system):** ChatGPT (OpenAI GPT-4, April 2025) with Chain-of-Thought and DeepSeek (Standard R1 2025) with DeepThink on full-text PDFs.

### How?

> **Reference test:** Exact agreement across all four raters (expert R1, novice R2, ChatGPT-4, DeepSeek-R1).

### When?

> **Timeframe:** RCTs Jan 2023–Mar 2025; ChatGPT GPT-4 (April 2025) and DeepSeek Standard R1 (2025); assessment dates not reported.

### Who?

> **Population:** 13 orthopedic RCTs published Jan 2023–Mar 2025 in KSSTA (n=10) and Journal of Experimental Orthopaedics (n=3).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lettnerNewPeerReviewer2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total RCTs assessed per domain | 13 | trials | 4 |
| Q13 agreed assessments | 5 | trials | 4 |
| Q13 four-rater agreement | 38.46 | % | 4 |
| Q7 agreed assessments | 6 | trials | 4 |
| Q7 four-rater agreement | 46.15 | % | 4 |
| Q3 agreed assessments | 7 | trials | 4 |
| Q3 four-rater agreement | 53.80 | % | 4 |
| Q2 agreed assessments | 8 | trials | 4 |
| Q2 four-rater agreement | 61.50 | % | 4 |
| Q4 agreed assessments | 9 | trials | 4 |
| Q4 four-rater agreement | 69.20 | % | 4 |
| Q5 agreed assessments | 9 | trials | 4 |
| Q5 four-rater agreement | 69.20 | % | 4 |
| Q11 agreed assessments | 9 | trials | 4 |
| Q11 four-rater agreement | 69.20 | % | 4 |

## Caveats

> [!info] Caveats applying to this evidence

#### Model appraisal errors

- [[sysrev/dgraph/caveats/CVT - Whole-trial ratings can miss outcome differences|CVT V-V1 - Both models tended to judge risk of bias for whole trials rather than for individual outcomes as the revised checklist required.]]: Whole-trial judgments can miss distinctions that interpretive criteria require

- [[sysrev/dgraph/caveats/CVT - Evidence scattered across reports was harder to use|CVT V-V2 - The models sometimes missed or misread trial methods described indirectly or scattered across the report.]]: Missed details limit interpretation of performance on criteria that require reading across the report

#### Limited generalizability

- [[sysrev/dgraph/caveats/CVT - The sample was narrow|CVT V-V5 - The small sample of orthopedic randomized trials limits how well the results generalize to other medical fields.]]: Criteria that were difficult in orthopedic reports may not be the same ones that are difficult elsewhere

- [[sysrev/dgraph/caveats/CVT - The reasoning setup is unclear|CVT V-V6 - The study's deep-reasoning setup may not reflect how the models perform in other configurations.]]: Performance on interpretive criteria may differ under another reasoning setup

- [[sysrev/dgraph/caveats/CVT - The results apply to the versions tested|CVT V-V9 - The findings reflect the model versions tested and may not hold as AI systems change.]]: Other versions may struggle with different interpretive criteria

#### Unmeasured outcomes

- [[sysrev/dgraph/caveats/CVT - The study did not measure workflow effects|CVT V-V8 - The study did not measure workflow outcomes such as appraisal time, resource use or user satisfaction.]]: The study did not measure the work needed to resolve interpretive disagreements

- [[sysrev/dgraph/caveats/CVT - The study did not test repeatability|CVT V-V10 - Each model rated each report only once, so the study could not assess run-to-run reproducibility.]]: The study cannot establish whether disagreements recur on another run

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias|CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]: The finding identifies appraisal criteria where models struggled with interpretation
- [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments|CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]]: Difficulty with interpretive criteria supports keeping those judgments with human reviewers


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
| `aliases` | EVD - ChatGPT-4 and DeepSeek-R1 appraised 13 orthopedic trials from KSSTA and the Journal of Experimental Orthopaedics with the JBI checklist and agreed with both human raters least on Q13, Q7 and Q3 (38.5%, 46.2% and 53.8%, respectively). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly identifies the JBI domains with low or moderate four-rater agreement across AI and human assessors, answering Q1–Q4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias/CLM C-C2 - LLMs can reverse expert judgments, casting doubt on standalone appraisal of risk of bias.]]; [[sysrev/dgraph/claims/CLM - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments/CLM C-C5 - LLMs may complement human appraisal by screening objective criteria while reviewers make interpretive judgments.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-70d8-7b9b-af02-7e528dd60b6e |
| `draftID` | E-F2 |
| `title` | Trial design drew the least agreement |
| `summary` | Trial design drew the least agreement. Primary finding. All four raters matched least often on JBI trial design adequacy, Q13, at 38.46% (Table 2, p. 1448). Four-rater JBI agreement was also low on Q7 at 46.15% and baseline comparability, Q3, at 53.80% (Table 2, p. 1448). |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 3 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
