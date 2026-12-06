---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3.5 and LLaMA-70B linked far-apart claims and evidence in AI and machine learning research reports (One-by-One maxima: 2230 and 2228 sentences; human median: 82 sentences)."
evd_tier: primary
evd_tier_reason: "Directly evaluates long-range claim–evidence linking distance (sentence_gap) relative to the human baseline (Q1, Q4)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports|CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence|CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-ddd3-7bbe-a464-5e89e5071ec8
draftID: E-F4
title: "Some model links spanned long distances"
summary: "Some model links spanned long distances. Primary result. With One-by-One prompting, Claude and LLaMA reached maximum claim-to-evidence gaps of 2230 and 2228 sentences, respectively (Figure 8, p. 2379). The median gap for human annotations was 82.0 sentences (Figure 4, p. 2360). The model maxima and human median describe different parts of the distribution, and distance alone does not establish ..."
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/javajiCanAIValidate2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "25"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.94
check_writing_rules: "numbers not on the extraction card: 82"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

## Evidence

Claude 3.5 and LLaMA-70B linked far-apart claims and evidence in AI and machine learning research reports (One-by-One maxima: 2230 and 2228 sentences; human median: 82 sentences).

> "Larger counts and wider gaps (e.g., Claude and LLaMA exceeding 2,200-sentence links in One-by-One) reflect broader retrieval, whereas smaller models such as Ministral keep distances short and variance low."<span class="cite" data-cite="Javaji et al., 2025, p. 25, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 25
> **Caption:** The quote from Javaji et al., 2025, p. 25, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F4-quote.png]]


> [!grounding]- Grounding screenshot: Figure 8, p. 25
> **Caption:** Figure 8 of Javaji et al. 2025, the table that the numbers come from.
>
> ![[javajiCanAIValidate2025-src-figure8-p25.png]]


> [!grounding]- Grounding screenshot: Figure 4, p. 6
> **Caption:** Figure 4 of Javaji et al. 2025, the table that the numbers come from.
>
> ![[javajiCanAIValidate2025-src-figure4-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Long-range sentence distance (sentence_gap) between retrieved claims and linked evidence..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Six LLMs (GPT-4-Turbo, Claude 3.5, Gemini-Exp_1114, LLaMA-70B, Ministral-8B, Phi-3.5-MoE) under Three-Pass, Single-Pass, and One-by-One prompting..

### How?

> **Reference test:** Human expert claim–evidence pair sentence distances (median 82.0, IQR 40.0–130.0)..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025; exact evaluation dates Not reported..

### Who?

> **Population:** 100 full-length, non-math-intensive AI/ML research papers under 20 pages from 2024..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human baseline median sentence distance | 82.0 | sentences | 6 |
| Human baseline IQR lower bound | 40.0 | sentences | 6 |
| Human baseline IQR upper bound | 130.0 | sentences | 6 |
| GPT 3-pass sentence_gap Mean | 93.8 | sentences | 25 |
| GPT 3-pass sentence_gap Max | 696 | sentences | 25 |
| GPT 1-pass sentence_gap Mean | 98.5 | sentences | 7 |
| GPT 1-pass sentence_gap Max | 658 | sentences | 5 |
| GPT 1-by-1 sentence_gap Mean | 90.2 | sentences | 25 |
| GPT 1-by-1 sentence_gap Max | 708 | sentences | 25 |
| Claude 3-pass sentence_gap Mean | 122.2 | sentences | 25 |
| Claude 3-pass sentence_gap Max | 2226 | sentences | 25 |
| Claude 1-pass sentence_gap Mean | 90.7 | sentences | 25 |
| Claude 1-pass sentence_gap Max | 2222 | sentences | 25 |
| Claude 1-by-1 sentence_gap Mean | 119.4 | sentences | 25 |
| Claude 1-by-1 sentence_gap Max | 2230 | sentences | 25 |
| Gemini 3-pass sentence_gap Mean | 107.4 | sentences | 25 |
| Gemini 3-pass sentence_gap Max | 720 | sentences | 25 |
| Gemini 1-pass sentence_gap Mean | 72.8 | sentences | 25 |
| Gemini 1-pass sentence_gap Max | 710 | sentences | 25 |
| LLaMA 3-pass sentence_gap Mean | 98.1 | sentences | 25 |
| LLaMA 3-pass sentence_gap Max | 2226 | sentences | 25 |
| LLaMA 1-pass sentence_gap Mean | 109.1 | sentences | 25 |
| LLaMA 1-pass sentence_gap Max | 2228 | sentences | 25 |
| LLaMA 1-by-1 sentence_gap Mean | 95.1 | sentences | 7 |
| LLaMA 1-by-1 sentence_gap Max | 2228 | sentences | 25 |
| Ministral 3-pass sentence_gap Mean | 75.9 | sentences | 7 |
| Ministral 3-pass sentence_gap Max | 357 | sentences | 3 |
| Ministral 1-pass sentence_gap Mean | 64.2 | sentences | 7 |
| Ministral 1-pass sentence_gap Max | 632 | sentences | 25 |
| Phi 3-pass sentence_gap Mean | 130.6 | sentences | 8 |
| Phi 3-pass sentence_gap Max | 2282 | sentences | 25 |
| Phi 1-pass sentence_gap Mean | 121.4 | sentences | 25 |
| Phi 1-pass sentence_gap Max | 2232 | sentences | 25 |
| Phi 1-by-1 sentence_gap Mean | 105.9 | sentences | 25 |
| Phi 1-by-1 sentence_gap Max | 579 | sentences | 25 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: Short reports do not show how far models can trace evidence in much longer documents
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The observed evidence distances do not establish what specialized architectures could reach
- [[sysrev/dgraph/caveats/CVT - Human evidence labels varied|CVT V-V3 - Human raters often marked different supporting sentences, making the evidence reference less reliable.]]: Different valid supporting passages can produce different distances from the same claim
- [[sysrev/dgraph/caveats/CVT - Incomplete sentence-distance comparison|CVT V-V6 - The sentence distance analysis omitted One-by-One prompting for Gemini and Ministral.]]: The missing runs leave the distance comparison incomplete for One-by-One prompting

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports|CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]: The distance analysis shows how far models reach to find supporting evidence
- [[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence|CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]]: Sentence gaps show how far models reach when selecting supporting passages


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/9ce43f403ef1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/a07d083d6d94.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/c7a5d5059ed5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f03a6dc1af14.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/9de2c272e245.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/adc82e67262f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/95688a947f58.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/254cbd7c7d0e.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f0d0c6b3f4d1.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/cdad42839ed4.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/a729973bae22.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/21411dd23e17.txt` |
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
| `aliases` | EVD - Claude 3.5 and LLaMA-70B linked far-apart claims and evidence in AI and machine learning research reports (One-by-One maxima: 2230 and 2228 sentences; human median: 82 sentences). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates long-range claim–evidence linking distance (sentence_gap) relative to the human baseline (Q1, Q4). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports/CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]; [[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence/CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-ddd3-7bbe-a464-5e89e5071ec8 |
| `draftID` | E-F4 |
| `title` | Some model links spanned long distances |
| `summary` | Some model links spanned long distances. Primary result. With One-by-One prompting, Claude and LLaMA reached maximum claim-to-evidence gaps of 2230 and 2228 sentences, respectively (Figure 8, p. 2379). The median gap for human annotations was 82.0 sentences (Figure 4, p. 2360). The model maxima and human median describe different parts of the distribution, and distance alone does not establish ... |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 25 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.94 |
| `check_writing_rules` | numbers not on the extraction card: 82 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
