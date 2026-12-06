---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claim verifiers scored lower when their own picks left the human annotation pool (F1 score: VERT5ERINI 36.4 to 30.5; PARAGRAPHJOINT 50.3 to 42.3; MULTIVERS10 51.3 to 43.7; MULTIVERS 52.4 to 51.6; ARSJoint 41.4, never pooled)."
evd_tier: secondary
evd_tier_reason: "Quantifies pooling inclusion bias on measured F1 scores, enabling fair comparison with unpooled models like ARSJOINT."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test|CLM C-C4 - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps|CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d47-6d2c-79b1-b748-b074874f83a0
draftID: E-F13
title: "Models scored lower without their own contributions"
summary: "Models scored lower without their own contributions. Secondary result. Removing each model’s own picks lowered verification F1 from 36.4 to 30.5 for VerT5erini and from 50.3 to 42.3 for ParagraphJoint (Table 6, p. 2). MultiVerS10 fell from 51.3 to 43.7, while MultiVerS changed from 52.4 to 51.6 (Table 6, p. 2). ARSJoint scored 41.4 and had no included-pool score (Table 6, p. 2)."
source: "[[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]"
citekey: waddenSciFactOpenTowardsOpenDomain2022
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/waddenSciFactOpenTowardsOpenDomain2022"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.88
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 66pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]

## Evidence

Claim verifiers scored lower when their own picks left the human annotation pool (F1 score: VERT5ERINI 36.4 to 30.5; PARAGRAPHJOINT 50.3 to 42.3; MULTIVERS10 51.3 to 43.7; MULTIVERS 52.4 to 51.6; ARSJoint 41.4, never pooled).

> "VERT5ERINI 36.4 30.5 -16.3"<span class="cite" data-cite="Wadden et al., 2022, p. 8, Dataset reliability">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Wadden et al., 2022, p. 8, Dataset reliability, highlighted on the page.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-evd-E-F13-quote.png]]


> [!grounding]- Grounding screenshot: Table 6, p. 8
> **Caption:** Table 6 of Wadden et al. 2022, the table that the numbers come from.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-src-table6-p8.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Abstract-level F1 sensitivity to a model's inclusion in pooled data collection.
>
> **Outcome measured:** accuracy: F1 (Included: VERT5ERINI) = 36.4 % (PDF page 8); accuracy: F1 (Excluded: VERT5ERINI) = 30.5 % (PDF page 8); accuracy: F1 % Change when excluded (VERT5ERINI) = -16.3 % (PDF page 8); accuracy: F1 (Included: PARAGRAPHJOINT) = 50.3 % (PDF page 8); accuracy: F1 (Excluded: PARAGRAPHJOINT) = 42.3 % (PDF page 8); accuracy: F1 % Change when excluded (PARAGRAPHJOINT) = -15.9 % (PDF page 8); accuracy: F1 (Included: MULTIVERS) = 52.4 % (PDF page 8); accuracy: F1 (Excluded: MULTIVERS) = 51.6 % (PDF page 8); accuracy: F1 % Change when excluded (MULTIVERS) = -1.5 % (PDF page 8); accuracy: F1 (Included: MULTIVERS10) = 51.3 % (PDF page 8); accuracy: F1 (Excluded: MULTIVERS10) = 43.7 % (PDF page 8); accuracy: F1 % Change when excluded (MULTIVERS10) = -14.7 % (PDF page 8); accuracy: F1 (Excluded: ARSJoint) = 41.4 % (PDF page 8).
>
> **Index test (AI system):** VERT5ERINI, PARAGRAPHJOINT, MULTIVERS, MULTIVERS10, and ARSJOINT.

### How?

> **Reference test:** SCIFACT-OPEN full pool vs. leave-one-system-out annotation pools.

### When?

> **Timeframe:** Models published 2021-2022; annotation began early summer 2021; paper Oct 2022.

### Who?

> **Population:** 279 claims in SCIFACT-OPEN evaluated on leave-one-system-out annotation pools.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| VERT5ERINI Included F1 | 36.4 | % | 8 |
| VERT5ERINI Excluded F1 | 30.5 | % | 8 |
| VERT5ERINI % Change | -16.3 | % | 8 |
| PARAGRAPHJOINT Included F1 | 50.3 | % | 8 |
| PARAGRAPHJOINT Excluded F1 | 42.3 | % | 8 |
| PARAGRAPHJOINT % Change | -15.9 | % | 8 |
| MULTIVERS Included F1 | 52.4 | % | 8 |
| MULTIVERS Excluded F1 | 51.6 | % | 8 |
| MULTIVERS % Change | -1.5 | % | 8 |
| MULTIVERS10 Included F1 | 51.3 | % | 8 |
| MULTIVERS10 Excluded F1 | 43.7 | % | 8 |
| MULTIVERS10 % Change | -14.7 | % | 8 |
| ARSJoint Excluded F1 | 41.4 | % | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The evidence reference may miss relevant abstracts|CVT V-V1 - Pooling predictions from fewer systems than typical TREC evaluations may leave the human evidence reference incomplete.]]: Removing one contributor from a small pool can leave some of that model's valid evidence unlabeled
- [[sysrev/dgraph/caveats/CVT - ARSJoint did not help build the reference|CVT V-V4 - ARSJOINT did not contribute predictions to the human annotation pool, so its scores are not directly comparable to pooled models' scores.]]: ARSJOINT has no included-pool score, so its score cannot show an effect of exclusion

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test|CLM C-C4 - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test.]]: Scores fell when the pool excluded a model's own predictions, showing the advantage of contributing to the reference

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps|CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]]: The exclusion test shows how much pool membership can affect the observed gaps between models


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/4c2fdc9ae620.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/f243a4154e18.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:12 | `adjudicate-v2.md` (not in a git repository) | `responses/f3243fa6196e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/18224c1f3bed.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b9164c32dc59.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/304a120d15e5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:53 | `evd-fix-v1.md` (not in a git repository) | `responses/5477c45a2ba6.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/787e6fd897ea.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/82087a05788c.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/284c5f39d6ba.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/46d631ea505c.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/0d7c9528bb26.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:42 | `caption-verify-v1.md` (not in a git repository) | `responses/5941bdb8cc56.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Claim verifiers scored lower when their own picks left the human annotation pool (F1 score: VERT5ERINI 36.4 to 30.5; PARAGRAPHJOINT 50.3 to 42.3; MULTIVERS10 51.3 to 43.7; MULTIVERS 52.4 to 51.6; ARSJoint 41.4, never pooled). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies pooling inclusion bias on measured F1 scores, enabling fair comparison with unpooled models like ARSJOINT. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test/CLM C-C4 - New and existing claim verifiers are more fairly compared when neither contributes evidence to its own test.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps/CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d47-6d2c-79b1-b748-b074874f83a0 |
| `draftID` | E-F13 |
| `title` | Models scored lower without their own contributions |
| `summary` | Models scored lower without their own contributions. Secondary result. Removing each model’s own picks lowered verification F1 from 36.4 to 30.5 for VerT5erini and from 50.3 to 42.3 for ParagraphJoint (Table 6, p. 2). MultiVerS10 fell from 51.3 to 43.7, while MultiVerS changed from 52.4 to 51.6 (Table 6, p. 2). ARSJoint scored 41.4 and had no included-pool score (Table 6, p. 2). |
| `source` | [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022/Wadden et al. 2022]] |
| `citekey` | waddenSciFactOpenTowardsOpenDomain2022 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenSciFactOpenTowardsOpenDomain2022; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 66pct |
| `taskType` | Claim verification and conclusion judging |

</details>
