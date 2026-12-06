---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o3 and o4-mini reasoned zero-shot before judging 1,515 MuSciClaims physics, chemistry, and biology claims and tied for first (F1 scores: overall 0.72 each; support 0.71 each; neutral 0.74 vs. 0.76; contradict 0.70 vs. 0.69)."
evd_tier: primary
evd_tier_reason: "Directly reports the highest overall claim verification accuracy achieved by reasoning-capable VLMs on MuSciClaims."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Most vision-language models struggle to verify scientific claims against figures without task-specific training|CLM C-C1a - Most vision-language models struggle to verify scientific claims against figures without task-specific training.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d41-0e5b-7b94-9cc7-cf8dcc1faf8a
draftID: E-F2
title: "Reasoning models tied for the lead"
summary: "Reasoning models tied for the lead. o3 and o4-mini tied at 0.72 macro F1, compared with InternVL3’s best direct-judgment score of 0.70 (Table 1, p. 6). On contradiction, o3 scored 0.70 F1 and o4-mini scored 0.69 (Table 1, p. 6)."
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
check_decision_model_score: 0.82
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

o3 and o4-mini reasoned zero-shot before judging 1,515 MuSciClaims physics, chemistry, and biology claims and tied for first (F1 scores: overall 0.72 each; support 0.71 each; neutral 0.74 vs. 0.76; contradict 0.70 vs. 0.69).

> "o3 and o4-mini, models trained to analyze and do reasoning over images, achieve the highest performance (0.72 F1)."<span class="cite" data-cite="Lal et al., 2025, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Lal et al., 2025, p. 6, Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F2-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Three-way scientific claim verification judgment (SUPPORT, NEUTRAL, CONTRADICT) against figure and caption..
>
> **Outcome measured:** accuracy: Overall macro precision = 0.73 proportion (PDF page 6); accuracy: Overall macro recall = 0.72 proportion (PDF page 6); accuracy: Overall macro F1 = 0.72 proportion (PDF page 6); accuracy: Overall macro precision = 0.75 proportion (PDF page 6); accuracy: Overall macro recall = 0.72 proportion (PDF page 6); accuracy: Overall macro F1 = 0.72 proportion (PDF page 6).
>
> **Index test (AI system):** o3-2025-04-16 and o4-mini-2025-04-16 using built-in visual reasoning in the zero-shot R→D setting..

### How?

> **Reference test:** 3-class gold labels: extracted supported claims, manually perturbed contradicted claims, and unassociated same-paper figures for neutral..

### When?

> **Timeframe:** Evaluation dates not reported; model versions dated 2025-04-16; preprint July 2025..

### Who?

> **Population:** 1,515 (claim, figure, caption) pairs from open-access Nature Physics, JACS, and Cell articles; publication years not reported..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Dataset size | 1515 | data points | 5 |
| o3 R→D Overall Precision | 0.73 | proportion | 6 |
| o3 R→D Overall Recall | 0.72 | proportion | 6 |
| o3 R→D Overall F1 | 0.72 | proportion | 6 |
| o4-mini R→D Overall Precision | 0.75 | proportion | 6 |
| o4-mini R→D Overall Recall | 0.72 | proportion | 6 |
| o4-mini R→D Overall F1 | 0.72 | proportion | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited model coverage|CVT V-V1 - The model comparison covers only 12 vision-language models.]]: The reasoning model results do not establish how untested models would perform
- [[sysrev/dgraph/caveats/CVT - No task-specific training|CVT V-V2 - The study did not test models trained specifically for claim verification.]]: The reasoning model scores do not show whether task-specific training would improve judgments
- [[sysrev/dgraph/caveats/CVT - Captions only|CVT V-V3 - Models received figure captions but no other text from the research reports.]]: Reasoning models could not draw on methods or other details outside the captions
- [[sysrev/dgraph/caveats/CVT - English only|CVT V-V5 - The benchmark used only English-language research reports.]]: The reasoning model results do not show how well those models handle non-English claims and captions
- [[sysrev/dgraph/caveats/CVT - Annotation expertise|CVT V-V7 - Graduate students with limited domain knowledge created the contradicted claims used as reference labels.]]: Reasoning models were scored against edited claims that were not created by specialists in each field

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Most vision-language models struggle to verify scientific claims against figures without task-specific training|CLM C-C1a - Most vision-language models struggle to verify scientific claims against figures without task-specific training.]]: Reasoning model scores add evidence about what models can do without task-specific training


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
| `aliases` | EVD - o3 and o4-mini reasoned zero-shot before judging 1,515 MuSciClaims physics, chemistry, and biology claims and tied for first (F1 scores: overall 0.72 each; support 0.71 each; neutral 0.74 vs. 0.76; contradict 0.70 vs. 0.69). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly reports the highest overall claim verification accuracy achieved by reasoning-capable VLMs on MuSciClaims. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Most vision-language models struggle to verify scientific claims against figures without task-specific training/CLM C-C1a - Most vision-language models struggle to verify scientific claims against figures without task-specific training.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d41-0e5b-7b94-9cc7-cf8dcc1faf8a |
| `draftID` | E-F2 |
| `title` | Reasoning models tied for the lead |
| `summary` | Reasoning models tied for the lead. o3 and o4-mini tied at 0.72 macro F1, compared with InternVL3’s best direct-judgment score of 0.70 (Table 1, p. 6). On contradiction, o3 scored 0.70 F1 and o4-mini scored 0.69 (Table 1, p. 6). |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
