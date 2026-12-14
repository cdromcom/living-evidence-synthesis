---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How reliably can LLMs identify causal conclusions in research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f5c4-755c-90ec-25b30acb875c
draftID: Q-Q2
title: "How reliably can LLMs identify causal conclusions in research reports?"
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
  - "paper/koCanLLMsReliably2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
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
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "12592"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
summary: "How reliably can LLMs identify causal conclusions in research reports?"
que_tier: primary
que_tier_reason: "Measures how reliably LLMs identify causal conclusions, meaning consistency and agreement. This fills O (consistency) for I on research outputs. It carries the same D caveat as Q1."
answers_RQ: "P, I, O"
taskType: "Claim verification and conclusion judging"
---

## Question

How reliably can LLMs identify causal conclusions in research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "In this work, we present an extensive evaluation of state-of-the-art LLMs for identifying causal conclusions in scientific literature, providing practical insights for scientists seeking to use LLMs for scientific discovery and for AI researchers developing causal reasoning systems."<span class="cite" data-cite="Ko et al., 2026, p. 12592, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12592
> **Caption:** The quote from Ko et al., 2026, p. 12592, Introduction, highlighted on the page.
>
> ![[koCanLLMsReliably2026-que-Q-Q2-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded.

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions|CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]: The tendency to overcall causality limits how reliably models can identify causal conclusions
    - [[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions|EVD E-F6 · Models scored higher on causal conclusions]] (supports): Comparing errors on causal and non-causal conclusions shows which kind of mistake is more common
    - [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]] (supports): False-positive rates across models show that overcalling causality is not confined to one model

- [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]: The claim explains why identifying causal conclusions is harder than assigning a binary label suggests
    - [[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions|EVD E-F6 · Models scored higher on causal conclusions]] (supports): Uneven errors across the labels show that models have more trouble recognizing non-causal conclusions
    - [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]] (supports): Repeated false causal labels show that the boundary is difficult for different models
    - [[sysrev/dgraph/evidence/EVD - Few-shot prompting corrected some persistent false positives|EVD E-F18 · Few-shot prompting corrected some persistent false positives]] (supports): Some non-causal conclusions still received causal labels after the extraction step was removed
    - [[sysrev/dgraph/evidence/EVD - Human annotators did not always agree|EVD E-F22 · Human annotators did not always agree]] (supports): Human disagreement before adjudication also shows that the binary boundary is not always clear

- [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]: The claim distinguishes first-pass screening from reliable standalone judgment
    - [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]] (supports): False causal labels across models explain why screening results need verification
    - [[sysrev/dgraph/evidence/EVD - Self-refinement changed performance in opposite directions|EVD E-F10 · Self-refinement changed performance in opposite directions]] (supports): The trade-off between missed and false causal labels limits what a screening setup can establish
    - [[sysrev/dgraph/evidence/EVD - Few-shot prompting corrected some persistent false positives|EVD E-F18 · Few-shot prompting corrected some persistent false positives]] (supports): Persistent false positives show that changing the prompt does not eliminate the need for verification
    - [[sysrev/dgraph/evidence/EVD - Removing extraction did not remove false alarms|EVD E-F19 · Removing extraction did not remove false alarms]] (supports): Direct classification still produced false positives, so removing extraction did not remove the need for verification


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/b71f3ae0700b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/d08cc772d965.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ed6752137920.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0d631c6a5f6d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2db67a1b23c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/835944e736f7.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/074b8c7b8e70.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/c849d7d73a58.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f55c53a26127.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/e73a8de6c924.txt` |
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
| `aliases` | QUE - How reliably can LLMs identify causal conclusions in research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f5c4-755c-90ec-25b30acb875c |
| `draftID` | Q-Q2 |
| `title` | How reliably can LLMs identify causal conclusions in research reports? |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 12592 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `summary` | How reliably can LLMs identify causal conclusions in research reports? |
| `que_tier` | primary |
| `que_tier_reason` | Measures how reliably LLMs identify causal conclusions, meaning consistency and agreement. This fills O (consistency) for I on research outputs. It carries the same D caveat as Q1. |
| `answers_RQ` | P, I, O |
| `taskType` | Claim verification and conclusion judging |

</details>
