---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - LLaMA-70B and Claude 3.5 retrieved more claim and evidence pairs from AI and machine learning research reports with One-by-One than with Single-Pass, but Claude 3.5 retrieved fewer with Three-Pass (659 vs. 145; 639 vs. 250; 174 vs. 250)."
evd_tier: primary
evd_tier_reason: "Evaluates how task-decomposing prompting strategies change claim–evidence pair retrieval volume across models (Q1, Q4)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports|CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]"
  - "[[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-df32-779b-a6b1-23418879ccce
draftID: E-F5
title: "One-by-One produced more pairs than Single-Pass"
summary: "One-by-One produced more pairs than Single-Pass. Primary result. The pair count rose from 145 to 659 for LLaMA and from 250 to 639 for Claude (Figure 8, p. 2379). Three-Pass produced fewer pairs than Single-Pass for Claude, at 174 versus 250 (Figure 8, p. 2379). These counts do not show how often the evidence justified the claim."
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
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "pass"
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

LLaMA-70B and Claude 3.5 retrieved more claim and evidence pairs from AI and machine learning research reports with One-by-One than with Single-Pass, but Claude 3.5 retrieved fewer with Three-Pass (659 vs. 145; 639 vs. 250; 174 vs. 250).

> "Claude and LLaMA produce the highest counts (639 and 659 pairs, respectively), with substantial gaps (Claude: 119.4, LLaMA: 95.1) and high SD (Claude: 183.5, LLaMA: 185.0)."<span class="cite" data-cite="Javaji et al., 2025, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Javaji et al., 2025, p. 7, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F5-quote.png]]


> [!grounding]- Grounding screenshot: Figure 8, p. 25
> **Caption:** Figure 8 of Javaji et al. 2025, the table that the numbers come from.
>
> ![[javajiCanAIValidate2025-src-figure8-p25.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Number of matched claim–evidence pairs retrieved per model and prompting strategy..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Three prompting strategies (Single-Pass, Three-Pass, One-by-One) across six LLMs (GPT-4-Turbo, Claude 3.5, Gemini-Exp_1114, LLaMA-70B, Ministral-8B, Phi-3.5-MoE)..

### How?

> **Reference test:** Baseline Single-Pass prompting on the same models and dataset..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025; exact evaluation dates Not reported..

### Who?

> **Population:** 100 full-length, non-math-intensive AI/ML research papers under 20 pages from 2024..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Abstract iterative prompting pair boost | >4x | multiplier | 1 |
| GPT 3-pass pair count | 203 | pairs | 24 |
| GPT 1-pass pair count | 152 | pairs | 7 |
| GPT 1-by-1 pair count | 396 | pairs | 25 |
| Claude 3-pass pair count | 174 | pairs | 7 |
| Claude 1-pass pair count | 250 | pairs | 7 |
| Claude 1-by-1 pair count | 639 | pairs | 7 |
| Gemini 3-pass pair count | 84 | pairs | 7 |
| Gemini 1-pass pair count | 194 | pairs | 11 |
| LLaMA 3-pass pair count | 183 | pairs | 7 |
| LLaMA 1-pass pair count | 145 | pairs | 25 |
| LLaMA 1-by-1 pair count | 659 | pairs | 7 |
| Ministral 3-pass pair count | 38 | pairs | 25 |
| Ministral 1-pass pair count | 166 | pairs | 7 |
| Phi 3-pass pair count | 279 | pairs | 7 |
| Phi 1-pass pair count | 294 | pairs | 25 |
| Phi 1-by-1 pair count | 347 | pairs | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: The strategy comparison may not transfer to longer or more math-intensive reports
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: Prompting strategies may behave differently on architectures designed for long reports
- [[sysrev/dgraph/caveats/CVT - Human evidence labels varied|CVT V-V3 - Human raters often marked different supporting sentences, making the evidence reference less reliable.]]: Some apparent strategy differences may depend on which valid passage humans marked
- [[sysrev/dgraph/caveats/CVT - Incomplete sentence-distance comparison|CVT V-V6 - The sentence distance analysis omitted One-by-One prompting for Gemini and Ministral.]]: The distance analysis cannot compare every model under the same set of strategies

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports|CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]: The prompting comparison bears on whether a single pass can recover distant support
- [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]: The strategy comparison shows how prompting changes the evidence models recover

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]: The strategy comparison bears on whether retrieval performance holds up across prompting methods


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
| `aliases` | EVD - LLaMA-70B and Claude 3.5 retrieved more claim and evidence pairs from AI and machine learning research reports with One-by-One than with Single-Pass, but Claude 3.5 retrieved fewer with Three-Pass (659 vs. 145; 639 vs. 250; 174 vs. 250). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates how task-decomposing prompting strategies change claim–evidence pair retrieval volume across models (Q1, Q4). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports/CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]; [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence/CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence/CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-df32-779b-a6b1-23418879ccce |
| `draftID` | E-F5 |
| `title` | One-by-One produced more pairs than Single-Pass |
| `summary` | One-by-One produced more pairs than Single-Pass. Primary result. The pair count rose from 145 to 659 for LLaMA and from 250 to 639 for Claude (Figure 8, p. 2379). Three-Pass produced fewer pairs than Single-Pass for Claude, at 174 versus 250 (Figure 8, p. 2379). These counts do not show how often the evidence justified the claim. |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
