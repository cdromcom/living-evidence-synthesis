---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT 5 nearly tied Grok 4 for the top spot but led it in the top 10 when locating inserted errors in 713 ICML 2025 machine learning paper-error pairs (adjusted log-odds: 0.83 vs. 0.82 at top 1; 2.76 vs. 1.98 at top 10)."
evd_tier: primary
evd_tier_reason: "Directly answers how models rank errors across retrieval depths k=1, 3, 6, and 10."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Frontier LLMs differ in how accurately they find errors that undermine research claims|CLM C-C2 - Frontier LLMs differ in how accurately they find errors that undermine research claims.]]"
  - "[[sysrev/dgraph/claims/CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages|CLM C-C3a - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.]]"
  - "[[sysrev/dgraph/claims/CLM - An LLM that does better with longer lists can lose its advantage when reviewers check fewer passages|CLM C-C3b - An LLM that does better with longer lists can lose its advantage when reviewers check fewer passages.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d37-3c80-704c-8f43-91ad8abedce9
draftID: E-F4
title: "The leading models changed with list length"
summary: "The leading models changed with list length. Primary finding. For the first passage, adjusted scores were 0.83 for GPT 5, 0.82 for Grok 4, and 0.38 for DeepSeek Reasoner v3.1 (Table 6, p. 15). At the ten-passage cutoff, GPT 5 scored 2.76, DeepSeek Reasoner v3.1 scored 2.56, and Grok 4 scored 1.98 (Table 6, p. 15)."
source: "[[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]"
citekey: xiFLAWSBenchmarkError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/evd"
  - "paper/xiFLAWSBenchmarkError2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/error-detection"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/high"
page: "15"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.83
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 76pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]

## Evidence

GPT 5 nearly tied Grok 4 for the top spot but led it in the top 10 when locating inserted errors in 713 ICML 2025 machine learning paper-error pairs (adjusted log-odds: 0.83 vs. 0.82 at top 1; 2.76 vs. 1.98 at top 10).

> "GPT 5 0.83(±0.24) 1.73(±0.17) 2.33(±0.14) 2.76(±0.14)"<span class="cite" data-cite="Xi et al., 2026, p. 15, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Xi et al., 2026, p. 15, Results, highlighted on the page.
>
> ![[xiFLAWSBenchmarkError2026-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Error identification capability at specific top-k cutoffs (k=1, 3, 6, 10).
>
> **Outcome measured:** accuracy: Logistic regression coefficient β_{j,1} = 0.83 log-odds (PDF page 15); accuracy: Logistic regression coefficient β_{j,1} = 0.82 log-odds (PDF page 15); accuracy: Logistic regression coefficient β_{j,10} = 2.76 log-odds (PDF page 15); accuracy: Logistic regression coefficient β_{j,10} = 2.56 log-odds (PDF page 15); accuracy: Logistic regression coefficient β_{j,10} = 1.98 log-odds (PDF page 15); accuracy: Logistic regression coefficient β_{j,10} = 1.87 log-odds (PDF page 15); accuracy: Logistic regression coefficient β_{j,10} = 1.64 log-odds (PDF page 15).
>
> **Index test (AI system):** GPT 5, Grok 4, DeepSeek Reasoner v3.1, Claude Sonnet 4.5, and Gemini 2.5 Pro.

### How?

> **Reference test:** Synthetic claim-invalidating errors inserted by Gemini 2.5 Pro and GPT 5.

### When?

> **Timeframe:** ICML 2025 papers (downloaded Oct 9, 2025); model cutoffs Jul 2024 to Mar 2025.

### Who?

> **Population:** 713 ICML 2025 paper-error pairs excluding same-model insertion-identification pairs.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| k cutoff | 1 | count | 15 |
| GPT 5 β_{j,1} | 0.83 | log-odds | 15 |
| GPT 5 β_{j,1} SE | 0.24 | log-odds | 15 |
| Grok 4 β_{j,1} | 0.82 | log-odds | 15 |
| Grok 4 β_{j,1} SE | 0.21 | log-odds | 15 |
| k cutoff | 10 | count | 15 |
| GPT 5 β_{j,10} | 2.76 | log-odds | 15 |
| GPT 5 β_{j,10} SE | 0.14 | log-odds | 15 |
| DeepSeek Reasoner v3.1 β_{j,10} | 2.56 | log-odds | 15 |
| DeepSeek Reasoner v3.1 β_{j,10} SE | 0.12 | log-odds | 15 |
| Grok 4 β_{j,10} | 1.98 | log-odds | 15 |
| Grok 4 β_{j,10} SE | 0.13 | log-odds | 15 |
| Claude Sonnet 4.5 β_{j,10} | 1.87 | log-odds | 15 |
| Claude Sonnet 4.5 β_{j,10} SE | 0.10 | log-odds | 15 |
| Gemini 2.5 Pro β_{j,10} | 1.64 | log-odds | 15 |
| Gemini 2.5 Pro β_{j,10} SE | 0.21 | log-odds | 15 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Not every inserted error was verifiable|CVT V-V1 - Some inserted errors cannot be identified from the research report alone, even though the benchmark requires this.]]: A longer candidate list cannot make an error verifiable from the report alone
- [[sysrev/dgraph/caveats/CVT - Prior exposure can affect future scores|CVT V-V2 - A fixed benchmark can enter newer models' training data, so future scores may reflect prior exposure.]]: Prior exposure could change where the target appears in a model's candidate list

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Frontier LLMs differ in how accurately they find errors that undermine research claims|CLM C-C2 - Frontier LLMs differ in how accurately they find errors that undermine research claims.]]: The comparison across candidate cutoffs showed how model performance varied with list length
- [[sysrev/dgraph/claims/CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages|CLM C-C3a - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.]]: Detection improved for some models as more ranked candidates were considered
- [[sysrev/dgraph/claims/CLM - An LLM that does better with longer lists can lose its advantage when reviewers check fewer passages|CLM C-C3b - An LLM that does better with longer lists can lose its advantage when reviewers check fewer passages.]]: The cutoff comparison showed why a model that benefits from longer lists need not lead when fewer passages are checked


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/c9b4f548b506.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/406d972942e6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/73c93de28480.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/c4eae395a0e4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/0e5962e1e3f8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/148c419afacd.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/54fe14e207ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/135342d03829.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/0ecd36da08db.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/afc94083b2c8.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/5976ee72b5b4.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/ebb4cbd67e18.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:46 | `caption-verify-v1.md` (not in a git repository) | `responses/292cc415ffcd.txt` |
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
| `aliases` | EVD - GPT 5 nearly tied Grok 4 for the top spot but led it in the top 10 when locating inserted errors in 713 ICML 2025 machine learning paper-error pairs (adjusted log-odds: 0.83 vs. 0.82 at top 1; 2.76 vs. 1.98 at top 10). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers how models rank errors across retrieval depths k=1, 3, 6, and 10. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Frontier LLMs differ in how accurately they find errors that undermine research claims/CLM C-C2 - Frontier LLMs differ in how accurately they find errors that undermine research claims.]]; [[sysrev/dgraph/claims/CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages/CLM C-C3a - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.]]; [[sysrev/dgraph/claims/CLM - An LLM that does better with longer lists can lose its advantage when reviewers check fewer passages/CLM C-C3b - An LLM that does better with longer lists can lose its advantage when reviewers check fewer passages.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d37-3c80-704c-8f43-91ad8abedce9 |
| `draftID` | E-F4 |
| `title` | The leading models changed with list length |
| `summary` | The leading models changed with list length. Primary finding. For the first passage, adjusted scores were 0.83 for GPT 5, 0.82 for Grok 4, and 0.38 for DeepSeek Reasoner v3.1 (Table 6, p. 15). At the ten-passage cutoff, GPT 5 scored 2.76, DeepSeek Reasoner v3.1 scored 2.56, and Grok 4 scored 1.98 (Table 6, p. 15). |
| `source` | [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026/Xi et al. 2026]] |
| `citekey` | xiFLAWSBenchmarkError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/xiFLAWSBenchmarkError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 15 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Error detection |

</details>
