---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 4o-mini, 4o, Sonnet, and InternVL3 judged 918 MuSciClaims biology claims; picking panels before reasoning lowered F1 scores for the first two but not the others (full figure vs. panel first: 0.46 vs. 0.40; 0.56 vs. 0.47; 0.70 each; 0.58 each)."
evd_tier: primary
evd_tier_reason: "Directly answers diagnostic questions Q2 and Q4 on how panel localization affects claim verification."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim|CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d41-4b59-7ee3-a6b9-a18406634546
draftID: E-F7
title: "Picking panels first did not help"
summary: "Picking panels first did not help. On biology claims, asking models to select panels before judging lowered verification F1 from 0.46 to 0.40 for GPT-4o-mini and from 0.56 to 0.47 for GPT-4o (Table 2, p. 7). Sonnet stayed at 0.70 and InternVL3 at 0.58 (Table 2, p. 7). The full extracted comparison is not yet confirmed by a human."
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
page: "7"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.90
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

4o-mini, 4o, Sonnet, and InternVL3 judged 918 MuSciClaims biology claims; picking panels before reasoning lowered F1 scores for the first two but not the others (full figure vs. panel first: 0.46 vs. 0.40; 0.56 vs. 0.47; 0.70 each; 0.58 each).

> "Model performance deteriorates when localizing before reasoning (I→R→D) as compared to reasoning over the entire figure (R→D)."<span class="cite" data-cite="Lal et al., 2025, p. 7, Diagnostics Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Lal et al., 2025, p. 7, Diagnostics Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F7-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Impact of model-generated visual evidence localization on claim verification accuracy..
>
> **Outcome measured:** accuracy: Claim verification F1 (4o-mini R→D) = 0.46 proportion (PDF page 7); accuracy: Claim verification F1 (4o-mini I→R→D) = 0.40 proportion (PDF page 7); accuracy: Claim verification F1 (4o R→D) = 0.56 proportion (PDF page 7); accuracy: Claim verification F1 (4o I→R→D) = 0.47 proportion (PDF page 7); accuracy: Claim verification F1 (Sonnet R→D) = 0.70 proportion (PDF page 7); accuracy: Claim verification F1 (Sonnet I→R→D) = 0.70 proportion (PDF page 7); accuracy: Claim verification F1 (InternVL3 R→D) = 0.58 proportion (PDF page 7); accuracy: Claim verification F1 (InternVL3 I→R→D) = 0.58 proportion (PDF page 7).
>
> **Index test (AI system):** 4o-mini, 4o, Sonnet, and InternVL3 prompted to identify panels then reason and decide (I→R→D) versus full-figure R→D..

### How?

> **Reference test:** 3-class gold claim verification labels (SUPPORT, NEUTRAL, CONTRADICT)..

### When?

> **Timeframe:** Evaluation dates not reported; 4o-mini (2024-07-18), Sonnet (20241022), 4o (2024-11-20), InternVL3 date not reported; preprint July 2025..

### Who?

> **Population:** 918 Biology (claim, figure, caption) pairs from Cell articles in MuSciClaims..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Biology subset size | 918 | data points | 5 |
| 4o-mini R→D F1 | 0.46 | proportion | 7 |
| 4o-mini I→R→D F1 | 0.40 | proportion | 7 |
| 4o R→D F1 | 0.56 | proportion | 7 |
| 4o I→R→D F1 | 0.47 | proportion | 7 |
| Sonnet R→D F1 | 0.70 | proportion | 7 |
| Sonnet I→R→D F1 | 0.70 | proportion | 7 |
| InternVL3 R→D F1 | 0.58 | proportion | 7 |
| InternVL3 I→R→D F1 | 0.58 | proportion | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow diagnostic coverage|CVT V-V6 - High API costs kept o3 and o4-mini out of the full diagnostic suite.]]: The panel identification results do not establish how the omitted models locate evidence

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim|CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]]: The panel identification results test whether models can find the evidence they need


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
| `aliases` | EVD - 4o-mini, 4o, Sonnet, and InternVL3 judged 918 MuSciClaims biology claims; picking panels before reasoning lowered F1 scores for the first two but not the others (full figure vs. panel first: 0.46 vs. 0.40; 0.56 vs. 0.47; 0.70 each; 0.58 each). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers diagnostic questions Q2 and Q4 on how panel localization affects claim verification. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim/CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d41-4b59-7ee3-a6b9-a18406634546 |
| `draftID` | E-F7 |
| `title` | Picking panels first did not help |
| `summary` | Picking panels first did not help. On biology claims, asking models to select panels before judging lowered verification F1 from 0.46 to 0.40 for GPT-4o-mini and from 0.56 to 0.47 for GPT-4o (Table 2, p. 7). Sonnet stayed at 0.70 and InternVL3 at 0.58 (Table 2, p. 7). The full extracted comparison is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
