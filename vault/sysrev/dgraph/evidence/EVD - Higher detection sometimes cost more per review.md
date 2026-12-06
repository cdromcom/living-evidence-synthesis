---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Across 12 models checking clinical trial reports for inserted errors, gpt-oss-120b cost the least per review and Opus 5.5 the most at list prices, while GPT-6 Luna cost the least per score point (0.005-2.24 USD per review; under 0.001-0.17 USD per point)."
evd_tier: secondary
evd_tier_reason: "Reports token usage, estimated API cost per review, and cost-effectiveness per detected error across models."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-d959-761c-a9ec-ce597124acbf
draftID: E-F20
title: "Higher detection sometimes cost more per review"
summary: "Higher detection sometimes cost more per review. On the 3-report subset, GPT-6 Luna scored 11.2 out of 14 for under $0.03 per review at list prices (Results, p. 12). Opus 5.5 scored 13.0 out of 14 at an estimated $2.24 per review on the same subset (Results, p. 12)."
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
page: "12"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.83
check_writing_rules: "flagged: length_ok; numbers not on the extraction card: -0.17, -2.24"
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

Across 12 models checking clinical trial reports for inserted errors, gpt-oss-120b cost the least per review and Opus 5.5 the most at list prices, while GPT-6 Luna cost the least per score point (0.005-2.24 USD per review; under 0.001-0.17 USD per point).

> "We estimated the cost of a review at the developers' list prices from the text the model read (about 10,000 tokens) and its total output, including reasoning tokens, which ranged from 6,000 tokens (gpt-oss-120b) to 110,000 (Opus 5.5) among the 12 models whose token counts were recorded. A review cost an estimated $0.005 (gpt-oss-120b) to $2.24 (Opus 5.5) (Supplementary Table 4, Supplementary Fig. 7a)."<span class="cite" data-cite="Brian et al., 2026, p. 12, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Brian et al., 2026, p. 12, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F20-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Cost per review and cost per detected error point.
>
> **Outcome measured:** cost: Estimated cost per review (range) = 0.005 to 2.24 USD (PDF page 12); cost: Total output tokens including reasoning (range) = 6,000 to 110,000 tokens (PDF page 12); cost: Cost per score point (range) = < 0.001 to 0.17 USD (PDF page 12).
>
> **Index test (AI system):** 12 LLMs with recorded token counts evaluated at developers' list prices (gpt-oss-120b, GPT-6 Luna, DeepSeek V4 Pro, GPT-6.1 Sol, Opus 5, Fable 5, Opus 5.5, etc.).

### How?

> **Reference test:** Cross-model comparison of estimated API cost vs total error-detection score out of 14.

### When?

> **Timeframe:** Study posted Oct 28, 2026; developer list prices at time of study.

### Who?

> **Population:** Subset of 3 randomized clinical trials published in 2026 (~10,000 input tokens per manuscript).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Models with recorded token counts | 12 | models | 12 |
| Approximate input tokens read | 10,000 | tokens | 12 |
| Lowest output tokens (gpt-oss-120b) | 6,000 | tokens | 12 |
| Highest output tokens (Opus 5.5) | 110,000 | tokens | 12 |
| Lowest estimated cost per review (gpt-oss-120b) | 0.005 | USD | 12 |
| Highest estimated cost per review (Opus 5.5) | 2.24 | USD | 12 |
| Lowest cost per score point (GPT-6 Luna) | < 0.001 | USD | 10 |
| Highest cost per score point (Opus 5.5) | 0.17 | USD | 12 |
| GPT-6 Luna errors found (3 trials) | 11.2 | errors out of 14 | 12 |
| DeepSeek V4 Pro errors found (3 trials) | 10.0 | errors out of 14 | 12 |
| Cost for GPT-6 Luna and DeepSeek V4 Pro | < 0.03 | USD | 12 |
| GPT-6.1 Sol errors found (3 trials) | 12.1 | errors out of 14 | 12 |
| Cost for GPT-6.1 Sol | 0.10 | USD | 12 |
| Opus 5, Fable 5, Opus 5.5 errors found (3 trials) | 12.6 to 13.0 | errors out of 14 | 12 |
| Cost for Opus 5, Fable 5, Opus 5.5 | 0.79 to 2.24 | USD | 12 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]: Low estimated costs for some models make a supplementary check practical to run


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
| `aliases` | EVD - Across 12 models checking clinical trial reports for inserted errors, gpt-oss-120b cost the least per review and Opus 5.5 the most at list prices, while GPT-6 Luna cost the least per score point (0.005-2.24 USD per review; under 0.001-0.17 USD per point). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reports token usage, estimated API cost per review, and cost-effectiveness per detected error across models. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports/CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-d959-761c-a9ec-ce597124acbf |
| `draftID` | E-F20 |
| `title` | Higher detection sometimes cost more per review |
| `summary` | Higher detection sometimes cost more per review. On the 3-report subset, GPT-6 Luna scored 11.2 out of 14 for under $0.03 per review at list prices (Results, p. 12). Opus 5.5 scored 13.0 out of 14 at an estimated $2.24 per review on the same subset (Results, p. 12). |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 12 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | flagged: length_ok; numbers not on the extraction card: -0.17, -2.24 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
