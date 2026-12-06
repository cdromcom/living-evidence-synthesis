---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT 5 beat DeepSeek Reasoner v3.1 at locating inserted errors in the top 10 but lost in the top 3 on 115 paper-error pairs from 100 computer science research reports outside machine learning (accuracy: 46.3% vs. 27.8%; 17.9% vs. 23.5%)."
evd_tier: primary
evd_tier_reason: "Tests whether LLM error identification rankings and accuracy generalize to non-machine learning computer science papers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs appear to struggle to find scientific errors in computer science outside machine learning too|CLM C-C5 - LLMs appear to struggle to find scientific errors in computer science outside machine learning too.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d37-4032-762f-9ef4-c1c7bb5fcbb7
draftID: E-F11
title: "Outside machine learning, the short-list leader changed"
summary: "Outside machine learning, the short-list leader changed. Primary finding. Across 115 report-error pairs, GPT 5 led DeepSeek Reasoner v3.1 at the ten-passage cutoff, 46.3% versus 27.8% (Table 21 and Appendix G, p. 36). At the three-passage cutoff, DeepSeek Reasoner v3.1 scored 23.5% and Grok 4 scored 19.1%, both ahead of GPT 5 at 17.9% (Table 21, p. 36)."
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
page: "36"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "pass"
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

GPT 5 beat DeepSeek Reasoner v3.1 at locating inserted errors in the top 10 but lost in the top 3 on 115 paper-error pairs from 100 computer science research reports outside machine learning (accuracy: 46.3% vs. 27.8%; 17.9% vs. 23.5%).

> "GPT 5 17.9% 46.3%"<span class="cite" data-cite="Xi et al., 2026, p. 36, Appendix G">1</span>

> [!grounding]- Grounding screenshot: quote, p. 36
> **Caption:** The quote from Xi et al., 2026, p. 36, Appendix G, highlighted on the page.
>
> ![[xiFLAWSBenchmarkError2026-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Claim-invalidating errors in non-ML computer science papers.
>
> **Outcome measured:** accuracy: Top-10 accuracy (non-ML CS) = 46.3 % (PDF page 36); accuracy: Top-10 accuracy (non-ML CS) = 27.8 % (PDF page 36); accuracy: Top-10 accuracy (non-ML CS) = 27.0 % (PDF page 36); accuracy: Top-10 accuracy (non-ML CS) = 21.7 % (PDF page 36); accuracy: Top-10 accuracy (non-ML CS) = 14.6 % (PDF page 36); accuracy: Top-3 accuracy (non-ML CS) = 23.5 % (PDF page 36); accuracy: Top-3 accuracy (non-ML CS) = 19.1 % (PDF page 36); accuracy: Top-3 accuracy (non-ML CS) = 17.9 % (PDF page 36).
>
> **Index test (AI system):** GPT 5, DeepSeek Reasoner v3.1, Grok 4, Claude Sonnet 4.5, and Gemini 2.5 Pro.

### How?

> **Reference test:** Synthetic claim-invalidating errors inserted by Gemini 2.5 Pro (67) and GPT 5 (48).

### When?

> **Timeframe:** Non-ML CS papers drawn from Jan 2024 onward; model cutoffs Jul 2024 to Mar 2025.

### Who?

> **Population:** 115 paper-error pairs from 100 papers across 5 non-ML CS conferences (ASPLOS, CCS, ICSE, PLDI, IEEE S&P).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Non-ML extension errors | 115 | count | 36 |
| Initial non-ML papers | 100 | count | 36 |
| Gemini 2.5 Pro-inserted non-ML pairs | 67 | count | 36 |
| GPT 5-inserted non-ML pairs | 48 | count | 36 |
| Top-k threshold | 10 | count | 36 |
| GPT 5 accuracy @k=10 | 46.3 | % | 36 |
| DeepSeek Reasoner v3.1 accuracy @k=10 | 27.8 | % | 36 |
| Grok 4 accuracy @k=10 | 27.0 | % | 36 |
| Claude Sonnet 4.5 accuracy @k=10 | 21.7 | % | 36 |
| Gemini 2.5 Pro accuracy @k=10 | 14.6 | % | 36 |
| Top-k threshold | 3 | count | 36 |
| DeepSeek Reasoner v3.1 accuracy @k=3 | 23.5 | % | 36 |
| Grok 4 accuracy @k=3 | 19.1 | % | 36 |
| GPT 5 accuracy @k=3 | 17.9 | % | 36 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Evidence beyond machine learning is preliminary|CVT V-V4 - The main benchmark draws only on ICML 2025 reports, so evidence about other fields is limited.]]: The non-ML extension provides only preliminary evidence beyond the main benchmark's field

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs appear to struggle to find scientific errors in computer science outside machine learning too|CLM C-C5 - LLMs appear to struggle to find scientific errors in computer science outside machine learning too.]]: The preliminary extension found low detection performance on non-ML computer science reports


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
| `aliases` | EVD - GPT 5 beat DeepSeek Reasoner v3.1 at locating inserted errors in the top 10 but lost in the top 3 on 115 paper-error pairs from 100 computer science research reports outside machine learning (accuracy: 46.3% vs. 27.8%; 17.9% vs. 23.5%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Tests whether LLM error identification rankings and accuracy generalize to non-machine learning computer science papers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs appear to struggle to find scientific errors in computer science outside machine learning too/CLM C-C5 - LLMs appear to struggle to find scientific errors in computer science outside machine learning too.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d37-4032-762f-9ef4-c1c7bb5fcbb7 |
| `draftID` | E-F11 |
| `title` | Outside machine learning, the short-list leader changed |
| `summary` | Outside machine learning, the short-list leader changed. Primary finding. Across 115 report-error pairs, GPT 5 led DeepSeek Reasoner v3.1 at the ten-passage cutoff, 46.3% versus 27.8% (Table 21 and Appendix G, p. 36). At the three-passage cutoff, DeepSeek Reasoner v3.1 scored 23.5% and Grok 4 scored 19.1%, both ahead of GPT 5 at 17.9% (Table 21, p. 36). |
| `source` | [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026/Xi et al. 2026]] |
| `citekey` | xiFLAWSBenchmarkError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/xiFLAWSBenchmarkError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 36 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Error detection |

</details>
