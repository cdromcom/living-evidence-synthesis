---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 4o-mini, GPT-4o, Sonnet, and InternVL3 checked 101 MuSciClaims biology items with higher F1 scores using correct panel names than without hints; cropping to the right panel helped more except for Sonnet, whose score dipped slightly."
evd_tier: secondary
evd_tier_reason: "Oracle hint ablation showing that better panel localization improves claim verification, qualifying F7 and F8."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim|CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d42-4187-7285-b692-dddd57a72aeb
draftID: E-F9
title: "Correct panel hints improved claim judgments"
summary: "Correct panel hints improved claim judgments. On a sample of 101 biology items, giving the correct panel names improved verification compared with asking models to locate panels themselves (Figure 2, p. 7). Showing only the relevant panels generally helped more, although Sonnet’s plotted score appears slightly lower than with panel names (Figure 2, p. 7)."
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
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.45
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

4o-mini, GPT-4o, Sonnet, and InternVL3 checked 101 MuSciClaims biology items with higher F1 scores using correct panel names than without hints; cropping to the right panel helped more except for Sonnet, whose score dipped slightly.

> "However, when given the relevant panels as a textual hint (TH→R→D), they fare much better. They improve even further when only given the relevant panel(s) of the figure (VH→R→D) as input, thus removing panel localization errors."<span class="cite" data-cite="Lal et al., 2025, p. 8, Diagnostics Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Lal et al., 2025, p. 8, Diagnostics Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Figure 2, p. 7
> **Caption:** Figure 2 of Lal et al. 2025, the table that the numbers come from.
>
> ![[lalMuSciClaimsMultimodalScientific2025-src-figure2-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Potential claim verification gain from oracle visual evidence localization..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** 4o-mini, GPT-4o, Sonnet, and InternVL3 given textual panel hints (TH→R→D) or cropped visual panel hints (VH→R→D)..

### How?

> **Reference test:** 3-class gold claim verification labels (SUPPORT, NEUTRAL, CONTRADICT), compared against unhinted R→D and I→R→D..

### When?

> **Timeframe:** Evaluation dates not reported; 4o-mini (2024-07-18), Sonnet (20241022), 4o (2024-11-20), InternVL3 date not reported; preprint July 2025..

### Who?

> **Population:** Randomly sampled class-balanced subset of 101 Biology (claim, figure, caption) pairs from MuSciClaims..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sampled subset size | 101 | data points | 7 |
| Number of models tested | 4 | models | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow diagnostic coverage|CVT V-V6 - High API costs kept o3 and o4-mini out of the full diagnostic suite.]]: The panel hint experiment does not show whether o3 or o4-mini would benefit from the same hints

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim|CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]]: Models judged claims better when given the correct panel names than when left to find the panels themselves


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
| `aliases` | EVD - 4o-mini, GPT-4o, Sonnet, and InternVL3 checked 101 MuSciClaims biology items with higher F1 scores using correct panel names than without hints; cropping to the right panel helped more except for Sonnet, whose score dipped slightly. |
| `evd_tier` | secondary |
| `evd_tier_reason` | Oracle hint ablation showing that better panel localization improves claim verification, qualifying F7 and F8. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models often miss the figure panel they need to verify a scientific claim/CLM C-C3 - Vision-language models often miss the figure panel they need to verify a scientific claim.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d42-4187-7285-b692-dddd57a72aeb |
| `draftID` | E-F9 |
| `title` | Correct panel hints improved claim judgments |
| `summary` | Correct panel hints improved claim judgments. On a sample of 101 biology items, giving the correct panel names improved verification compared with asking models to locate panels themselves (Figure 2, p. 7). Showing only the relevant panels generally helped more, although Sonnet’s plotted score appears slightly lower than with panel names (Figure 2, p. 7). |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.45 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
