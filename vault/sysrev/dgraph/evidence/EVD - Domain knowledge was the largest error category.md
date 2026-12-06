---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o3's 100 sampled errors from zero-shot MuSciClaims verification were most often due to lack of domain expertise (27% vs. 23% each for visual understanding and perception, 17% for combining figure and caption information, and 10% other)."
evd_tier: secondary
evd_tier_reason: "Qualitative failure analysis explaining why the top-performing model (o3) errs on MuSciClaims, supporting F2."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models struggle to combine figures and captions when verifying scientific claims|CLM C-C4 - Vision-language models struggle to combine figures and captions when verifying scientific claims.]]"
  - "[[sysrev/dgraph/claims/CLM - Vision-language models can misread basic features of figures used to support scientific claims|CLM C-C5 - Vision-language models can misread basic features of figures used to support scientific claims.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d42-7f5d-72f9-a6e2-c449abaac321
draftID: E-F14
title: "Domain knowledge was the largest error category"
summary: "Domain knowledge was the largest error category. Among 100 sampled o3 verification errors, the authors attributed 27% to domain expertise, compared with 23% each to visual understanding and visual perception (Appendix F, p. 17). They attributed 17% to combining figure and caption information and 10% to other causes (Appendix F, p. 17). The full extracted comparison is not yet confirmed by a human."
source: "[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]"
citekey: lalMuSciClaimsMultimodalScientific2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/lalMuSciClaimsMultimodalScientific2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "17"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.71
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M8-H3
tripod_llm_pct: 64pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]

## Evidence

o3's 100 sampled errors from zero-shot MuSciClaims verification were most often due to lack of domain expertise (27% vs. 23% each for visual understanding and perception, 17% for combining figure and caption information, and 10% other).

> "1. Domain Expertise (27%) - Models lack domain expertise, knowledge of related work and common practices of representing data specific to the scientific field."<span class="cite" data-cite="Lal et al., 2025, p. 17, Appendix F">1</span>

> [!grounding]- Grounding screenshot: quote, p. 17
> **Caption:** The quote from Lal et al., 2025, p. 17, Appendix F, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Root causes of claim verification errors in multimodal scientific reasoning..
>
> **Outcome measured:** accuracy: Error share: Domain Expertise = 27 % (PDF page 17); accuracy: Error share: Visual Understanding = 23 % (PDF page 17); accuracy: Error share: Visual Perception = 23 % (PDF page 17); accuracy: Error share: Cross Modal Aggregation = 17 % (PDF page 17); accuracy: Error share: Others = 10 % (PDF page 17).
>
> **Index test (AI system):** o3-2025-04-16 in the zero-shot R→D setting..

### How?

> **Reference test:** Manual qualitative categorization of model reasoning errors..

### When?

> **Timeframe:** Evaluation dates not reported; model version 2025-04-16; preprint July 2025..

### Who?

> **Population:** Random sample of 100 misclassified MuSciClaims items from o3 (R→D) across the benchmark..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sampled error count | 100 | errors | 17 |
| Domain Expertise error share | 27 | % | 17 |
| Visual Understanding error share | 23 | % | 17 |
| Visual Perception error share | 23 | % | 17 |
| Cross Modal Aggregation error share | 17 | % | 17 |
| Others error share | 10 | % | 17 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited review of model reasoning|CVT V-V4 - The study could not review model reasoning at scale because that requires expertise in narrow scientific subfields.]]: The sampled error categories were not checked in a large-scale review of model reasoning

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models struggle to combine figures and captions when verifying scientific claims|CLM C-C4 - Vision-language models struggle to combine figures and captions when verifying scientific claims.]]: The error review found judgments that went wrong because the model gave too much weight to the figure or caption
- [[sysrev/dgraph/claims/CLM - Vision-language models can misread basic features of figures used to support scientific claims|CLM C-C5 - Vision-language models can misread basic features of figures used to support scientific claims.]]: The error review found failures to perceive or understand visual information


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/724ad9673dc7.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/e2da2bed71b6.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/83453a4486c3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/461135f257d4.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/2ea7e14d9f3a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d5f55b75ed4f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/8c8169859ec2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/40850767b64a.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/5795559bc266.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/748bdefda8e7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/7d4375c1d395.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/4eba3c411bab.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/b0c9c2d03236.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:48 | `caption-verify-v1.md` (not in a git repository) | `responses/3db6dc172ffb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - o3's 100 sampled errors from zero-shot MuSciClaims verification were most often due to lack of domain expertise (27% vs. 23% each for visual understanding and perception, 17% for combining figure and caption information, and 10% other). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Qualitative failure analysis explaining why the top-performing model (o3) errs on MuSciClaims, supporting F2. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models struggle to combine figures and captions when verifying scientific claims/CLM C-C4 - Vision-language models struggle to combine figures and captions when verifying scientific claims.]]; [[sysrev/dgraph/claims/CLM - Vision-language models can misread basic features of figures used to support scientific claims/CLM C-C5 - Vision-language models can misread basic features of figures used to support scientific claims.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d42-7f5d-72f9-a6e2-c449abaac321 |
| `draftID` | E-F14 |
| `title` | Domain knowledge was the largest error category |
| `summary` | Domain knowledge was the largest error category. Among 100 sampled o3 verification errors, the authors attributed 27% to domain expertise, compared with 23% each to visual understanding and visual perception (Appendix F, p. 17). They attributed 17% to combining figure and caption information and 10% to other causes (Appendix F, p. 17). The full extracted comparison is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 17 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.71 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
