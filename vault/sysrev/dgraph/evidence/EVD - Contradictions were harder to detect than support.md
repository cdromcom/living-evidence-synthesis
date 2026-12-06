---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Llava-Next and InternVL3 judged 1,515 MuSciClaims physics, chemistry, and biology claims zero-shot without reasoning; Llava-Next fared worst on contradictions (F1 scores: overall 0.33 vs. 0.70; support 0.53 vs. 0.70; contradict 0.01 vs. 0.67)."
evd_tier: primary
evd_tier_reason: "Directly characterizes per-class verification performance and bias toward SUPPORT across all evaluated VLMs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence|CLM C-C2 - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d41-0e6c-7c30-a886-1d0f5a4ffe32
draftID: E-F3
title: "Contradictions were harder to detect than support"
summary: "Contradictions were harder to detect than support. With direct judgments, Llava-Next scored 0.01 F1 on contradiction versus 0.53 on support (Table 1, p. 6). InternVL3 showed a smaller gap, scoring 0.67 on contradiction versus 0.70 on support (Table 1, p. 6)."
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
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.23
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

Llava-Next and InternVL3 judged 1,515 MuSciClaims physics, chemistry, and biology claims zero-shot without reasoning; Llava-Next fared worst on contradictions (F1 scores: overall 0.33 vs. 0.70; support 0.53 vs. 0.70; contradict 0.01 vs. 0.67).

> "Llava-Next D 0.37 0.92 0.53 0.68 0.33 0.44 1.00 0.00 0.01 0.68 0.42 0.33"<span class="cite" data-cite="Lal et al., 2025, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Lal et al., 2025, p. 6, Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Per-class discrimination between supported, neutral, and contradicted scientific claims..
>
> **Outcome measured:** accuracy: SUPPORT recall (range across 9/10 D models) = 0.70-0.93 proportion (PDF page 6); accuracy: SUPPORT precision (range across D models) = 0.37-0.62 proportion (PDF page 6); accuracy: CONTRADICT recall (Llava-Next D) = 0.00 proportion (PDF page 6); accuracy: CONTRADICT recall (InternVL3 D) = 0.64 proportion (PDF page 6); accuracy: CONTRADICT recall (o3 R→D) = 0.61 proportion (PDF page 6); accuracy: CONTRADICT precision (o3 R→D) = 0.82 proportion (PDF page 6); accuracy: CONTRADICT recall (o4-mini R→D) = 0.57 proportion (PDF page 6); accuracy: CONTRADICT precision (o4-mini R→D) = 0.88 proportion (PDF page 6).
>
> **Index test (AI system):** 12 VLMs (5 closed-source, 7 open-source) evaluated zero-shot in D and R→D settings..

### How?

> **Reference test:** 3-class gold labels (SUPPORT, NEUTRAL, CONTRADICT) derived from published claims, manual perturbations, and unassociated figures..

### When?

> **Timeframe:** Evaluation dates not reported; dated models span 2024-07-18 to 2025-04-16; preprint July 2025..

### Who?

> **Population:** 1,515 (claim, figure, caption) pairs equally balanced across SUPPORT, NEUTRAL, and CONTRADICT from Physics, Chemistry, and Biology..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Minimum SUPPORT recall among 9/10 D models (Phi-4 D) | 0.70 | proportion | 6 |
| Maximum SUPPORT recall among D models (4o D) | 0.93 | proportion | 6 |
| SUPPORT recall range across 9/10 D models | 0.70-0.93 | proportion | 6 |
| Minimum SUPPORT precision among D models (Llava-Next D) | 0.37 | proportion | 6 |
| Maximum SUPPORT precision among D models (InternVL3 D) | 0.62 | proportion | 6 |
| SUPPORT precision range across D models | 0.37-0.62 | proportion | 6 |
| Count of D models with SUPPORT recall >= 0.70 | 9 | models | 6 |
| Total D models evaluated | 10 | models | 6 |
| DeepSeek D SUPPORT recall | 0.43 | proportion | 6 |
| Llava-Next D CONTRADICT recall | 0.00 | proportion | 6 |
| InternVL3 D CONTRADICT recall | 0.64 | proportion | 6 |
| o3 R→D CONTRADICT recall | 0.61 | proportion | 6 |
| o3 R→D CONTRADICT precision | 0.82 | proportion | 6 |
| o4-mini R→D CONTRADICT recall | 0.57 | proportion | 6 |
| o4-mini R→D CONTRADICT precision | 0.88 | proportion | 6 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence|CLM C-C2 - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence.]]: Class-level results compare recognition of support with recognition of contradiction and neutral evidence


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
| `aliases` | EVD - Llava-Next and InternVL3 judged 1,515 MuSciClaims physics, chemistry, and biology claims zero-shot without reasoning; Llava-Next fared worst on contradictions (F1 scores: overall 0.33 vs. 0.70; support 0.53 vs. 0.70; contradict 0.01 vs. 0.67). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly characterizes per-class verification performance and bias toward SUPPORT across all evaluated VLMs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence/CLM C-C2 - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d41-0e6c-7c30-a886-1d0f5a4ffe32 |
| `draftID` | E-F3 |
| `title` | Contradictions were harder to detect than support |
| `summary` | Contradictions were harder to detect than support. With direct judgments, Llava-Next scored 0.01 F1 on contradiction versus 0.53 on support (Table 1, p. 6). InternVL3 showed a smaller gap, scoring 0.67 on contradiction versus 0.70 on support (Table 1, p. 6). |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.23 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
