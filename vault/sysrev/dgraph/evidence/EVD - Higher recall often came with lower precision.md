---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Closed-source models balanced finding more claims and evidence with avoiding extra passages better than open-source models on AI and machine learning research reports (most F1 scores below 0.7)."
evd_tier: primary
evd_tier_reason: "Characterizes precision-recall trade-offs across prompting strategies and open- vs closed-source LLMs (Q1, Q2)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim|CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]"
  - "[[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-dc79-75a5-b1a2-701c42eaec4f
draftID: E-F3
title: "Higher recall often came with lower precision"
summary: "Higher recall often came with lower precision. Primary result. The authors described proprietary models as generally balancing precision and recall better than open-source models. Most plotted claim and evidence extraction results against human annotations were below an F1 of 0.7 (Figure 3, p. 2360)."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.81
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

Closed-source models balanced finding more claims and evidence with avoiding extra passages better than open-source models on AI and machine learning research reports (most F1 scores below 0.7).

> "Comparing the precision-recall tradeoff trends between open- and closed-source models, we see that closed-source models balance precision and recall better."<span class="cite" data-cite="Javaji et al., 2025, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Javaji et al., 2025, p. 5, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Figure 3, p. 6
> **Caption:** Figure 3 of Javaji et al. 2025, the table that the numbers come from.
>
> ![[javajiCanAIValidate2025-src-figure3-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Precision-recall trade-off in claim and evidence extraction..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Three closed-source LLMs (GPT-4-Turbo, Claude-3-5-sonnet-20241022, Gemini-Exp_1114/Gemini-1.0-pro) and three open-source LLMs (Llama-3.1-Nemotron-70B-Instruct-HF, Ministral-8B-Instruct-2410, Phi-3.5-MoE-instruct) across three prompting strategies..

### How?

> **Reference test:** Human expert annotations of claims and evidence passages..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025; exact evaluation dates Not reported..

### Who?

> **Population:** 100 full-length, non-math-intensive AI/ML research papers under 20 pages from 2024..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| F1 ceiling for most model-strategy results | <0.7 | proportion | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: Link validation may be harder in reports that rely more heavily on mathematical arguments
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The link reasoning results do not test architectures built for that task

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim|CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]: The link reasoning results bear directly on whether the proposed links are valid
- [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]: The link reasoning comparison helps show how performance varies across models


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
| `aliases` | EVD - Closed-source models balanced finding more claims and evidence with avoiding extra passages better than open-source models on AI and machine learning research reports (most F1 scores below 0.7). |
| `evd_tier` | primary |
| `evd_tier_reason` | Characterizes precision-recall trade-offs across prompting strategies and open- vs closed-source LLMs (Q1, Q2). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim/CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]; [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence/CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-dc79-75a5-b1a2-701c42eaec4f |
| `draftID` | E-F3 |
| `title` | Higher recall often came with lower precision |
| `summary` | Higher recall often came with lower precision. Primary result. The authors described proprietary models as generally balancing precision and recall better than open-source models. Most plotted claim and evidence extraction results against human annotations were below an F1 of 0.7 (Figure 3, p. 2360). |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
