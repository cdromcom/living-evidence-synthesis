---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs trace claims to their supporting evidence in research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-e4a1-7f67-bf08-8ec21dec7d3a
draftID: Q-Q1
title: "How well can LLMs trace claims to their supporting evidence in research reports?"
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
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
page: "2355"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
summary: "How well can LLMs trace claims to their supporting evidence in research reports?"
que_tier: primary
que_tier_reason: "Measures how well LLMs trace claims to supporting evidence in research reports. This is an AI judgement of claim validity in scholarly outputs (P: research outputs, I: LLMs, D: verifying claims), and accuracy against a reference would fill the O cell. It concerns the AI's own performance, not the setting, so it is primary."
answers_RQ: "P, I, D, O"
taskType: "Claim verification and conclusion judging"
---

## Question

How well can LLMs trace claims to their supporting evidence in research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "To address this gap, we introduce CLAIM-BENCH, a new benchmark designed to jointly evaluate three critical skills in claim-evidence reasoning: claim extraction, evidence extraction, and claim-evidence link validation."<span class="cite" data-cite="Javaji et al., 2025, p. 2355, Abstract">1</span>

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence|CLM C-C3b - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.]]: The claim distinguishes model groups by the stability of their claim tracing performance
    - [[sysrev/dgraph/evidence/EVD - Higher recall often came with lower precision|EVD E-F3 · Higher recall often came with lower precision]] (supports): The link reasoning comparison helps show how performance varies across models
    - [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]] (refutes): The strategy comparison bears on whether retrieval performance holds up across prompting methods
    - [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]] (supports): The cross-model results support the comparison of performance stability

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence|CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]: Finding the stated claim is one part of tracing it to supporting evidence
    - [[sysrev/dgraph/evidence/EVD - Claude had the highest claim F1|EVD E-F1 · Claude had the highest claim F1]] (supports): The claim extraction results show how precisely models identify explicit claims
    - [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]] (supports): The evidence extraction results supply the comparison with finding supporting passages

- [[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence|CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]]: Incorrect evidence selections limit how reliably models trace claims to their support
    - [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]] (supports): The evidence extraction results show the trade-off between coverage and correct selections
    - [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]] (supports): Sentence gaps show how far models reach when selecting supporting passages

- [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]: The speed and quality trade-off helps explain what different prompting strategies deliver when tracing claims
    - [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]] (supports): The strategy comparison shows how prompting changes the evidence models recover
    - [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]] (supports): The model and strategy comparison supplies performance results to read alongside runtime
    - [[sysrev/dgraph/evidence/EVD - Single-Pass usually took less time|EVD E-F11 · Single-Pass usually took less time]] (supports): The runtime comparison shows the speed differences behind the trade-off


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
| `aliases` | QUE - How well can LLMs trace claims to their supporting evidence in research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-e4a1-7f67-bf08-8ec21dec7d3a |
| `draftID` | Q-Q1 |
| `title` | How well can LLMs trace claims to their supporting evidence in research reports? |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 2355 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `summary` | How well can LLMs trace claims to their supporting evidence in research reports? |
| `que_tier` | primary |
| `que_tier_reason` | Measures how well LLMs trace claims to supporting evidence in research reports. This is an AI judgement of claim validity in scholarly outputs (P: research outputs, I: LLMs, D: verifying claims), and accuracy against a reference would fill the O cell. It concerns the AI's own performance, not the setting, so it is primary. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Claim verification and conclusion judging |

</details>
