---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-o3-mini and gpt-4o-mini checked 20 SPIRIT-CONSORT-TM trial reports for CONSORT: zero-shot was non-inferior to few-shot; no retrieval beat BM25S and hybrid and matched contextual for gpt-o3-mini, with no accuracy gap for gpt-4o-mini."
evd_tier: secondary
evd_tier_reason: "Prompt and RAG method sensitivity analysis on the validation split that informed selection of the zero-shot, no-retrieval AutoReporter configuration."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines|CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]"
  - "[[sysrev/dgraph/claims/CLM - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it|CLM C-C1b - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-1461-7391-939c-7e1c3001d835
draftID: E-F1
title: "Secondary: Retrieval did not improve CONSORT validation"
summary: "Secondary: Retrieval did not improve CONSORT validation. For o3-mini, no retrieval beat BM25S and hybrid retrieval and was comparable to contextual retrieval on CONSORT accuracy. GPT-4o-mini showed no accuracy differences across retrieval options. The authors reported that prompts without examples were not worse than prompts with examples for either model."
source: "[[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]"
citekey: chenAutoReporterDevelopmentArtificial2025
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/chenAutoReporterDevelopmentArtificial2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "4"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.65
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 60pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]

## Evidence

gpt-o3-mini and gpt-4o-mini checked 20 SPIRIT-CONSORT-TM trial reports for CONSORT: zero-shot was non-inferior to few-shot; no retrieval beat BM25S and hybrid and matched contextual for gpt-o3-mini, with no accuracy gap for gpt-4o-mini.

> "For the reasoning LLM, no retrieval outperformed BM25S and hybrid retrieval but was comparable to contextual retrieval (Figure 1B), whereas the generalist LLM showed no differences in accuracy (Figure 1C)."<span class="cite" data-cite="Chen et al., 2025, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Chen et al., 2025, p. 4, Results, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level adherence to CONSORT reporting guideline items.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** gpt-o3-mini and gpt-4o-mini with zero-shot or few-shot prompts and 4 RAG modes (no retrieval, contextual, BM25S, hybrid).

### How?

> **Reference test:** Human reporting adherence ratings on 83 SPIRIT/CONSORT items in SPIRIT-CONSORT-TM.

### When?

> **Timeframe:** Study dates and API snapshot versions not reported; preprint posted April 2025.

### Who?

> **Population:** 20 English RCT reports from SPIRIT-CONSORT-TM CONSORT Validate split.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| CONSORT Validate sample size | 20 | articles | 4 |
| Number of prompt and RAG combinations evaluated | 8 | combinations | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Specialized fields may need different methods|CVT V-V2 - Zero-shot checks rely on the model's biomedical language knowledge, so retrieval or fine-tuning may still help in specialized fields.]]: The CONSORT retrieval comparison does not rule out gains from retrieval in specialized fields

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines|CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]: Zero-shot prompting was non-inferior to few-shot prompting on the CONSORT validation set
- [[sysrev/dgraph/claims/CLM - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it|CLM C-C1b - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it.]]: No retrieval beat BM25S and hybrid retrieval and was comparable to contextual retrieval for the reasoning model


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/a4f8c7e2ae18.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/5cac9bf73890.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/6675711c9fe6.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/00f683a4372c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/40ca4a8c3449.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/b6a5f2dba9a8.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-12-06 07:52 | `draft-nodes-v6.md` (not in a git repository) | `responses/14922d1d56d9.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/d2d84554f866.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/dcab4bae45db.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/46d9385d6e98.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/400e64ca1b2b.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/8ed9d27ec0a8.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - gpt-o3-mini and gpt-4o-mini checked 20 SPIRIT-CONSORT-TM trial reports for CONSORT: zero-shot was non-inferior to few-shot; no retrieval beat BM25S and hybrid and matched contextual for gpt-o3-mini, with no accuracy gap for gpt-4o-mini. |
| `evd_tier` | secondary |
| `evd_tier_reason` | Prompt and RAG method sensitivity analysis on the validation split that informed selection of the zero-shot, no-retrieval AutoReporter configuration. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines/CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]; [[sysrev/dgraph/claims/CLM - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it/CLM C-C1b - Reasoning LLMs can check reporting adherence as accurately without retrieval as with it.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-1461-7391-939c-7e1c3001d835 |
| `draftID` | E-F1 |
| `title` | Secondary: Retrieval did not improve CONSORT validation |
| `summary` | Secondary: Retrieval did not improve CONSORT validation. For o3-mini, no retrieval beat BM25S and hybrid retrieval and was comparable to contextual retrieval on CONSORT accuracy. GPT-4o-mini showed no accuracy differences across retrieval options. The authors reported that prompts without examples were not worse than prompts with examples for either model. |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.65 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
