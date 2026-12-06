---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Models reviewing clinical trial reports generally found similar numbers of inserted errors on recent and original reports (12 of 15 within about 1 error per review; Gemini 3.8 Flash, Qwen3.8-27B and gpt-oss-120b found 1.1-1.4 fewer of 14)."
evd_tier: secondary
evd_tier_reason: "Assesses consistency of model performance between the 2004 and 2026 manuscript sets and variability across individual trials."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-d2f4-77ff-b17a-c39c6701ec90
draftID: E-F13
title: "Most models scored similarly on both sets"
summary: "Most models scored similarly on both sets. For 12 of 15 models, scores on recent reports were within about one error per review of scores on the originals (Results, p. 7). The other models found 1.1 to 1.4 fewer errors on recent reports, mostly minor ones (Results, p. 7)."
source: "[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]"
citekey: brianLargeLanguageModels2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/evd"
  - "paper/brianLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/addressed"
  - "integrity/spin/partial"
  - "task/error-detection"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/3"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "numbers not on the extraction card: -1.4"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M9-H1
tripod_llm_pct: 77pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]

## Evidence

Models reviewing clinical trial reports generally found similar numbers of inserted errors on recent and original reports (12 of 15 within about 1 error per review; Gemini 3.8 Flash, Qwen3.8-27B and gpt-oss-120b found 1.1-1.4 fewer of 14).

> "For 12 models, the result was within about one error per review of that on the original trial manuscripts; Gemini 3.8 Flash, Qwen3.8-27B and gpt-oss-120b found 1.1 to 1.4 fewer of the 14 errors on the 2026 trials, mostly minor ones."<span class="cite" data-cite="Brian et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Brian et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F13-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Cross-corpus stability and cross-manuscript variability in error detection.
>
> **Outcome measured:** consistency: Cross-corpus difference (12 of 15 models) = within about 1 errors per review (PDF page 7); consistency: Cross-corpus drop (Gemini 3.8 Flash, Qwen3.8-27B, gpt-oss-120b) = 1.1 to 1.4 errors out of 14 (PDF page 7); consistency: Across-trial variation (13 of 15 models) = < 1.7 items out of 14 (PDF page 7).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs.

### How?

> **Reference test:** Within-model performance on original 2004 manuscripts vs 2026 trials, and across the 3-trial subset.

### When?

> **Timeframe:** Original manuscripts public since 2004; 2026 trials published Feb–Oct 2026; study posted Oct 28, 2026.

### Who?

> **Population:** 3 original 2004 trial manuscripts and 58 randomized clinical trials published in 2026 (including subset of 3 trials).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Models within ~1 error across sets | 12 | models | 7 |
| Total models | 15 | models | 7 |
| Cross-corpus difference for 12 models | 1 | error per review | 7 |
| Drop on 2026 trials for 3 models | 1.1 to 1.4 | errors out of 14 | 7 |
| Total inserted error items | 14 | items | 7 |
| Models with <1.7 variation across 3 trials | 13 | models | 7 |
| Variation threshold across 3 trials | 1.7 | items out of 14 | 7 |
| Variation for Qwen3.8-27B | 2.3 | items out of 14 | 7 |
| Variation for gpt-oss-120b | 3.1 | items out of 14 | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Prior exposure remains possible|CVT V-V7 - Earlier summaries could expose models to trial findings even when the full reports appeared after their stated training cutoffs.]]: Similar detection across older and newer reports does not prove all newer trials were unfamiliar

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]: Most models had similar detection scores on the original and recent trial reports


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/89aad2a73875.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/36434d310602.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/4558130b66de.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/a6d35b3c050d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f20aed302aa8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/65531ae9f82e.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/b5cc96ef1b0f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/1d3bf15761f8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/5665d6d0f4d5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/93e6265632c4.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/9032515e9cfb.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/a9d83bb14b91.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/9f851189992f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/30f17f329238.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/093e44675bbf.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1a-e3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Models reviewing clinical trial reports generally found similar numbers of inserted errors on recent and original reports (12 of 15 within about 1 error per review; Gemini 3.8 Flash, Qwen3.8-27B and gpt-oss-120b found 1.1-1.4 fewer of 14). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Assesses consistency of model performance between the 2004 and 2026 manuscript sets and variability across individual trials. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks/CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-d2f4-77ff-b17a-c39c6701ec90 |
| `draftID` | E-F13 |
| `title` | Most models scored similarly on both sets |
| `summary` | Most models scored similarly on both sets. For 12 of 15 models, scores on recent reports were within about one error per review of scores on the originals (Results, p. 7). The other models found 1.1 to 1.4 fewer errors on recent reports, mostly minor ones (Results, p. 7). |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | numbers not on the extraction card: -1.4 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
