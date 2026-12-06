---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 4o-mini, 4o, and Sonnet zero-shot checking MuSciClaims biology claims scored similarly after merging neutral and contradict into nonsupport (binary F1 score: 0.37-0.71; Sonnet after reasoning: 0.68 support, 0.72 nonsupport)."
evd_tier: secondary
evd_tier_reason: "Task-formulation sensitivity analysis merging CONTRADICT and NEUTRAL into NONSUPPORT, supporting F1 and F3."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence|CLM C-C2 - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d42-bd45-7990-a7b4-0d7f6db58a09
draftID: E-F16
title: "Merging labels did not eliminate missed cases"
summary: "Merging labels did not eliminate missed cases. With reasoning first, Sonnet scored 0.71 macro F1 when neutral and contradict were merged, compared with 0.70 on the original biology task (Table 10, p. 19; Table 9, p. 19). In the merged task, Sonnet recalled 0.58 of nonsupport cases versus 0.95 of support cases (Table 10, p. 19). The full extracted comparison is not yet confirmed by a human."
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
page: "19"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.46
check_writing_rules: "numbers not on the extraction card: -0.71"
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

4o-mini, 4o, and Sonnet zero-shot checking MuSciClaims biology claims scored similarly after merging neutral and contradict into nonsupport (binary F1 score: 0.37-0.71; Sonnet after reasoning: 0.68 support, 0.72 nonsupport).

> "R→D 0.53 0.95 0.68 0.96 0.58 0.72 0.82 0.70 0.71"<span class="cite" data-cite="Lal et al., 2025, p. 19, Appendix E.3">1</span>

> [!grounding]- Grounding screenshot: quote, p. 19
> **Caption:** The quote from Lal et al., 2025, p. 19, Appendix E.3, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F16-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Coarse-grained binary scientific claim verification (SUPPORT vs. NONSUPPORT)..
>
> **Outcome measured:** accuracy: Overall macro F1 (4o-mini D, 2-class) = 0.47 proportion (PDF page 19); accuracy: Overall macro F1 (4o-mini R→D, 2-class) = 0.51 proportion (PDF page 19); accuracy: Overall macro F1 (4o-mini I→R→D, 2-class) = 0.37 proportion (PDF page 19); accuracy: Overall macro F1 (4o D, 2-class) = 0.50 proportion (PDF page 19); accuracy: Overall macro F1 (4o R→D, 2-class) = 0.56 proportion (PDF page 19); accuracy: Overall macro F1 (4o I→R→D, 2-class) = 0.45 proportion (PDF page 19); accuracy: Overall macro F1 (Sonnet D, 2-class) = 0.70 proportion (PDF page 19); accuracy: Overall macro F1 (Sonnet R→D, 2-class) = 0.71 proportion (PDF page 19); accuracy: Overall macro F1 (Sonnet I→R→D, 2-class) = 0.68 proportion (PDF page 19).
>
> **Index test (AI system):** 4o-mini, 4o, and Sonnet in D, R→D, and I→R→D zero-shot settings..

### How?

> **Reference test:** Binary gold labels formed by merging CONTRADICT and NEUTRAL into NONSUPPORT versus SUPPORT..

### When?

> **Timeframe:** Evaluation dates not reported; 4o-mini (2024-07-18), Sonnet (20241022), 4o (2024-11-20); preprint July 2025..

### Who?

> **Population:** 918 Biology (claim, figure, caption) pairs from Cell articles in MuSciClaims..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Two-class label count | 2 | classes | 16 |
| Three-class label count | 3 | classes | 16 |
| 4o-mini D 2-class Overall F1 | 0.47 | proportion | 19 |
| 4o-mini R→D 2-class Overall F1 | 0.51 | proportion | 19 |
| 4o-mini I→R→D 2-class Overall F1 | 0.37 | proportion | 19 |
| 4o D 2-class Overall F1 | 0.50 | proportion | 19 |
| 4o R→D 2-class Overall F1 | 0.56 | proportion | 19 |
| 4o I→R→D 2-class Overall F1 | 0.45 | proportion | 19 |
| Sonnet D 2-class Overall F1 | 0.70 | proportion | 19 |
| Sonnet R→D 2-class Overall F1 | 0.71 | proportion | 19 |
| Sonnet I→R→D 2-class Overall F1 | 0.68 | proportion | 19 |
| Minimum NONSUPPORT precision (4o-mini D, R→D) | 0.89 | proportion | 19 |
| Maximum NONSUPPORT precision (4o I→R→D) | 0.97 | proportion | 19 |
| Minimum NONSUPPORT recall (4o-mini I→R→D) | 0.18 | proportion | 19 |
| Maximum NONSUPPORT recall (Sonnet R→D) | 0.58 | proportion | 19 |

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence|CLM C-C2 - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence.]]: Models still miss many unsupported biology claims after neutral and contradict are merged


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
| `aliases` | EVD - 4o-mini, 4o, and Sonnet zero-shot checking MuSciClaims biology claims scored similarly after merging neutral and contradict into nonsupport (binary F1 score: 0.37-0.71; Sonnet after reasoning: 0.68 support, 0.72 nonsupport). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Task-formulation sensitivity analysis merging CONTRADICT and NEUTRAL into NONSUPPORT, supporting F1 and F3. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence/CLM C-C2 - Vision-language models recognize supporting figure evidence more easily than contradicting or unrelated evidence.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d42-bd45-7990-a7b4-0d7f6db58a09 |
| `draftID` | E-F16 |
| `title` | Merging labels did not eliminate missed cases |
| `summary` | Merging labels did not eliminate missed cases. With reasoning first, Sonnet scored 0.71 macro F1 when neutral and contradict were merged, compared with 0.70 on the original biology task (Table 10, p. 19; Table 9, p. 19). In the merged task, Sonnet recalled 0.58 of nonsupport cases versus 0.95 of support cases (Table 10, p. 19). The full extracted comparison is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 19 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.46 |
| `check_writing_rules` | numbers not on the extraction card: -0.71 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
