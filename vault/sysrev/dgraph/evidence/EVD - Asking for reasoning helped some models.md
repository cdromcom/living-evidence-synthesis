---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - On MuSciClaims, zero-shot reasoning before judging improved claim verification over direct judgments for closed-source models and Llava-Next but hurt the other open-source models (F1 score gains: 0.02-0.04 and 0.05; losses: 0.04-0.15)."
evd_tier: secondary
evd_tier_reason: "Measures prompting sensitivity to chain-of-thought reasoning before judging (R→D vs. D), qualifying F1 and F2."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Asking vision-language models to reason before verifying scientific claims yields at best modest gains|CLM C-C1b - Asking vision-language models to reason before verifying scientific claims yields at best modest gains.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d42-03ce-7ede-a2d2-cdddcbff930f
draftID: E-F4
title: "Asking for reasoning helped some models"
summary: "Asking for reasoning helped some models. Reasoning prompts raised macro F1 from 0.51 to 0.55 for GPT-4o and from 0.33 to 0.38 for Llava-Next (Table 1, p. 6). They lowered InternVL3’s score from 0.70 to 0.55 (Table 1, p. 6). The full extracted comparison is not yet confirmed by a human."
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
check_decision_model_score: 0.70
check_writing_rules: "numbers not on the extraction card: -0.15"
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

On MuSciClaims, zero-shot reasoning before judging improved claim verification over direct judgments for closed-source models and Llava-Next but hurt the other open-source models (F1 score gains: 0.02-0.04 and 0.05; losses: 0.04-0.15).

> "Results show that reasoning leads to improvements (∼0.02-0.04) for closed-source models and Llava-Next, but the gains are rather small."<span class="cite" data-cite="Lal et al., 2025, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Lal et al., 2025, p. 6, Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Effect of zero-shot chain-of-thought prompting on scientific claim verification accuracy..
>
> **Outcome measured:** accuracy: Overall macro F1 (R→D) = 0.47 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.55 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.66 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.38 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.39 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.34 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.35 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.50 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.44 proportion (PDF page 6); accuracy: Overall macro F1 (R→D) = 0.55 proportion (PDF page 6).
>
> **Index test (AI system):** 10 VLMs (3 closed-source, 7 open-source) prompted for step-by-step reasoning before decision (R→D) versus direct decision (D)..

### How?

> **Reference test:** 3-class gold claim verification labels (SUPPORT, NEUTRAL, CONTRADICT)..

### When?

> **Timeframe:** Evaluation dates not reported; dated models span 2024-07-18 to 2024-11-20; preprint July 2025..

### Who?

> **Population:** 1,515 (claim, figure, caption) pairs from Physics, Chemistry, and Biology articles in MuSciClaims..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Min closed-source F1 gain (Sonnet) | 0.02 | proportion | 6 |
| Max closed-source F1 gain (4o-mini, 4o) | 0.04 | proportion | 6 |
| 4o-mini D F1 | 0.43 | proportion | 6 |
| 4o-mini R→D F1 | 0.47 | proportion | 6 |
| 4o D F1 | 0.51 | proportion | 6 |
| 4o R→D F1 | 0.55 | proportion | 6 |
| Sonnet D F1 | 0.64 | proportion | 6 |
| Sonnet R→D F1 | 0.66 | proportion | 6 |
| Llava-Next F1 gain | 0.05 | proportion | 18 |
| Llava-Next D F1 | 0.33 | proportion | 6 |
| Llava-Next R→D F1 | 0.38 | proportion | 6 |
| Count of open-source models dropping in R→D | 6 | models | 6 |
| Min open-source F1 drop (Molmo) | 0.04 | proportion | 6 |
| Max open-source F1 drop (InternVL3) | 0.15 | proportion | 6 |
| Molmo D F1 | 0.43 | proportion | 6 |
| Molmo R→D F1 | 0.39 | proportion | 6 |
| Phi-4 D F1 | 0.43 | proportion | 6 |
| Phi-4 R→D F1 | 0.34 | proportion | 6 |
| Llama-3.2 D F1 | 0.45 | proportion | 6 |
| Llama-3.2 R→D F1 | 0.35 | proportion | 6 |
| Qwen2.5 D F1 | 0.63 | proportion | 6 |
| Qwen2.5 R→D F1 | 0.50 | proportion | 6 |
| DeepSeek D F1 | 0.58 | proportion | 6 |
| DeepSeek R→D F1 | 0.44 | proportion | 6 |
| InternVL3 D F1 | 0.70 | proportion | 6 |
| InternVL3 R→D F1 | 0.55 | proportion | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited model coverage|CVT V-V1 - The model comparison covers only 12 vision-language models.]]: The mix of gains and losses with reasoning prompts may differ for untested models
- [[sysrev/dgraph/caveats/CVT - Limited review of model reasoning|CVT V-V4 - The study could not review model reasoning at scale because that requires expertise in narrow scientific subfields.]]: Changes in verification scores are not backed by a large-scale assessment of the reasoning itself

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Asking vision-language models to reason before verifying scientific claims yields at best modest gains|CLM C-C1b - Asking vision-language models to reason before verifying scientific claims yields at best modest gains.]]: Reasoning prompts yielded small gains for some models and lower scores for others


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
| `aliases` | EVD - On MuSciClaims, zero-shot reasoning before judging improved claim verification over direct judgments for closed-source models and Llava-Next but hurt the other open-source models (F1 score gains: 0.02-0.04 and 0.05; losses: 0.04-0.15). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Measures prompting sensitivity to chain-of-thought reasoning before judging (R→D vs. D), qualifying F1 and F2. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Asking vision-language models to reason before verifying scientific claims yields at best modest gains/CLM C-C1b - Asking vision-language models to reason before verifying scientific claims yields at best modest gains.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d42-03ce-7ede-a2d2-cdddcbff930f |
| `draftID` | E-F4 |
| `title` | Asking for reasoning helped some models |
| `summary` | Asking for reasoning helped some models. Reasoning prompts raised macro F1 from 0.51 to 0.55 for GPT-4o and from 0.33 to 0.38 for Llava-Next (Table 1, p. 6). They lowered InternVL3’s score from 0.70 to 0.55 (Table 1, p. 6). The full extracted comparison is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.7 |
| `check_writing_rules` | numbers not on the extraction card: -0.15 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Claim verification and conclusion judging |

</details>
