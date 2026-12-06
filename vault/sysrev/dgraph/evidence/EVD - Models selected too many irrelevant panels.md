---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Sonnet, 4o, InternVL3, and 4o-mini picked relevant figure panels for 918 MuSciClaims biology claims; Sonnet matched the gold panel labels best (F1 scores: 0.70 vs. 0.61, 0.55, 0.50)."
evd_tier: primary
evd_tier_reason: "Directly measures the Evidence Localization diagnostic capability asked in Q2 and Q4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim|CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d41-88aa-78e6-875e-1e389f4905fb
draftID: E-F8
title: "Models selected too many irrelevant panels"
summary: "Models selected too many irrelevant panels. Against the reference panel labels, Sonnet led with panel selection F1 of 0.70, followed by GPT-4o at 0.61, InternVL3 at 0.55, and GPT-4o-mini at 0.50 (Table 3, p. 7). For every model, panel selection precision was lower than recall (Table 3, p. 7). The full extracted comparison is not yet confirmed by a human."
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
  - "task/other"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M8-H3
tripod_llm_pct: 64pct
taskType: "Other"
---

## Source

[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]

## Evidence

Sonnet, 4o, InternVL3, and 4o-mini picked relevant figure panels for 918 MuSciClaims biology claims; Sonnet matched the gold panel labels best (F1 scores: 0.70 vs. 0.61, 0.55, 0.50).

> "Sonnet 0.62 0.80 0.70"<span class="cite" data-cite="Lal et al., 2025, p. 7, Diagnostics Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Lal et al., 2025, p. 7, Diagnostics Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F8-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Correct identification of relevant sub-panels within multi-panel scientific figures..
>
> **Outcome measured:** accuracy: Panel localization precision (Sonnet) = 0.62 proportion (PDF page 7); accuracy: Panel localization recall (Sonnet) = 0.80 proportion (PDF page 7); accuracy: Panel localization F1 (Sonnet) = 0.70 proportion (PDF page 7); accuracy: Panel localization precision (4o) = 0.53 proportion (PDF page 7); accuracy: Panel localization recall (4o) = 0.70 proportion (PDF page 7); accuracy: Panel localization F1 (4o) = 0.61 proportion (PDF page 7); accuracy: Panel localization precision (InternVL3) = 0.46 proportion (PDF page 7); accuracy: Panel localization recall (InternVL3) = 0.68 proportion (PDF page 7); accuracy: Panel localization F1 (InternVL3) = 0.55 proportion (PDF page 7); accuracy: Panel localization precision (4o-mini) = 0.37 proportion (PDF page 7); accuracy: Panel localization recall (4o-mini) = 0.77 proportion (PDF page 7); accuracy: Panel localization F1 (4o-mini) = 0.50 proportion (PDF page 7).
>
> **Index test (AI system):** 4o-mini, 4o, Sonnet, and InternVL3 prompted to list relevant figure panel names (I→R→D)..

### How?

> **Reference test:** Automatically extracted gold panel annotations indicating relevant figure panels for each claim..

### When?

> **Timeframe:** Evaluation dates not reported; 4o-mini (2024-07-18), Sonnet (20241022), 4o (2024-11-20), InternVL3 date not reported; preprint July 2025..

### Who?

> **Population:** 918 Biology (claim, figure, caption) pairs from Cell articles in MuSciClaims..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sonnet localization precision | 0.62 | proportion | 7 |
| Sonnet localization recall | 0.80 | proportion | 7 |
| Sonnet localization F1 | 0.70 | proportion | 7 |
| 4o localization precision | 0.53 | proportion | 7 |
| 4o localization recall | 0.70 | proportion | 7 |
| 4o localization F1 | 0.61 | proportion | 7 |
| InternVL3 localization precision | 0.46 | proportion | 7 |
| InternVL3 localization recall | 0.68 | proportion | 7 |
| InternVL3 localization F1 | 0.55 | proportion | 7 |
| 4o-mini localization precision | 0.37 | proportion | 7 |
| 4o-mini localization recall | 0.77 | proportion | 7 |
| 4o-mini localization F1 | 0.50 | proportion | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow diagnostic coverage|CVT V-V6 - High API costs kept o3 and o4-mini out of the full diagnostic suite.]]: The localization diagnostic cannot be assumed to apply to models that did not complete the suite

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim|CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]]: The localization diagnostic tests how panel selection affects claim verification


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
| `aliases` | EVD - Sonnet, 4o, InternVL3, and 4o-mini picked relevant figure panels for 918 MuSciClaims biology claims; Sonnet matched the gold panel labels best (F1 scores: 0.70 vs. 0.61, 0.55, 0.50). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures the Evidence Localization diagnostic capability asked in Q2 and Q4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim/CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d41-88aa-78e6-875e-1e389f4905fb |
| `draftID` | E-F8 |
| `title` | Models selected too many irrelevant panels |
| `summary` | Models selected too many irrelevant panels. Against the reference panel labels, Sonnet led with panel selection F1 of 0.70, followed by GPT-4o at 0.61, InternVL3 at 0.55, and GPT-4o-mini at 0.50 (Table 3, p. 7). For every model, panel selection precision was lower than recall (Table 3, p. 7). The full extracted comparison is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/other |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Other |

</details>
