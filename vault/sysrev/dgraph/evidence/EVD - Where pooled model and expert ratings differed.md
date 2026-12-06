---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT o3 rated trials from medical meta-analyses with RoB 2; within each model rating, experts rated trials low, some concerns, or high, respectively (high: 42%, 23%, 35%; some concerns: 76%, 17%, 7%; low: 94%, 3%, 3%)."
evd_tier: secondary
evd_tier_reason: "Failure-pattern confusion matrix showing how ChatGPT o3's RoB 2 classifications diverge from human gold-standard ratings."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do|CLM C-C4 - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5b-9367-7a64-bbdc-aed93a40895e
draftID: E-F27
title: "Where pooled model and expert ratings differed"
summary: "Where pooled model and expert ratings differed. In the pooled RoB 2 ratings, experts rated 76% of ChatGPT o3’s some-concerns calls and 42% of its high-risk calls as low (Figure 2, p. 5). Experts agreed with 94% of its low-risk calls in that pooled comparison, which is not the overall trial-level result (Figure 2, p. 5)."
source: "[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]"
citekey: nyrhiLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/nyrhiLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "5"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L4-M6-H1
tripod_llm_pct: 79pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/nyrhiLargeLanguageModels2026|Nyrhi et al. 2026]]

## Evidence

ChatGPT o3 rated trials from medical meta-analyses with RoB 2; within each model rating, experts rated trials low, some concerns, or high, respectively (high: 42%, 23%, 35%; some concerns: 76%, 17%, 7%; low: 94%, 3%, 3%).

> "Fig. 2: Pooled 3 × 3 Heat Map of ChatGPT o3 vs Gold-Standard Ratings for Risk of Bias 2."<span class="cite" data-cite="Nyrhi et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Nyrhi et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[nyrhiLargeLanguageModels2026-evd-E-F27-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** RoB 2 risk-of-bias rating concordance and discordance across Low, Some concerns, and High categories.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** ChatGPT o3 (OpenAI, May 2025 build) in base web-chat mode prompted with standardised Lai et al. prompt, full-text RCT PDFs, and available protocol PDFs.

### How?

> **Reference test:** Published human expert RoB 2 judgements from high-impact journal meta-analyses.

### When?

> **Timeframe:** Data collected March 11–May 19, 2025; ChatGPT o3 May 2025 build.

### Who?

> **Population:** 100 RCTs from six meta-analyses in The Lancet, JAMA, Annals of Internal Medicine, and BMJ across four specialties published 2023–2024.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| ChatGPT o3 High vs Gold Low | 42% | % | 5 |
| ChatGPT o3 High vs Gold Some concerns | 23% | % | 5 |
| ChatGPT o3 High vs Gold High | 35% | % | 5 |
| ChatGPT o3 Some concerns vs Gold Low | 76% | % | 5 |
| ChatGPT o3 Some concerns vs Gold Some concerns | 17% | % | 5 |
| ChatGPT o3 Some concerns vs Gold High | 7% | % | 5 |
| ChatGPT o3 Low vs Gold Low | 94% | % | 5 |
| ChatGPT o3 Low vs Gold Some concerns | 3% | % | 5 |
| ChatGPT o3 Low vs Gold High | 3% | % | 5 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do|CLM C-C4 - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do.]]: Experts often rated trials as low risk even when the model assigned a more serious rating


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/c2219ff80b0f.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/140009fa8a62.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/131b998cb59c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/a9babcdfe1de.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/ee41b3132421.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f57dbaa008ff.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/5f2510979528.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/10ac7c454ba5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/9b2045c06df8.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/ffa250d76d7a.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/ff4237355ef3.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ba0e64b81ecc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/55a3b89d0b76.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/b4d2e056beae.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 10:58 | `caption-verify-v1.md` (not in a git repository) | `responses/3e2b1c59c760.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - ChatGPT o3 rated trials from medical meta-analyses with RoB 2; within each model rating, experts rated trials low, some concerns, or high, respectively (high: 42%, 23%, 35%; some concerns: 76%, 17%, 7%; low: 94%, 3%, 3%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Failure-pattern confusion matrix showing how ChatGPT o3's RoB 2 classifications diverge from human gold-standard ratings. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do/CLM C-C4 - Overly strict LLM ratings appear to drive trial bias disagreements more than missing protocols do.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5b-9367-7a64-bbdc-aed93a40895e |
| `draftID` | E-F27 |
| `title` | Where pooled model and expert ratings differed |
| `summary` | Where pooled model and expert ratings differed. In the pooled RoB 2 ratings, experts rated 76% of ChatGPT o3’s some-concerns calls and 42% of its high-risk calls as low (Figure 2, p. 5). Experts agreed with 94% of its low-risk calls in that pooled comparison, which is not the overall trial-level result (Figure 2, p. 5). |
| `source` | [[sysrev/dgraph/source/nyrhiLargeLanguageModels2026/Nyrhi et al. 2026]] |
| `citekey` | nyrhiLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/nyrhiLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M6-H1 |
| `tripod_llm_pct` | 79pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
