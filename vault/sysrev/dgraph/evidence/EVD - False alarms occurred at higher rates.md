---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini 3.1 Pro, GPT-5 and the other models using basic prompts mislabeled non-causal conclusions more often than they missed causal ones in multidisciplinary abstracts (false-positive rate: 29.2-51.5% vs. missed rate: 6.5-14.9%)."
evd_tier: primary
evd_tier_reason: "Quantifies the systematic false-positive bias versus false-negative missed rate across all eight LLMs under Basic prompting."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions|CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]"
  - "[[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]"
  - "[[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels|CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-edfe-7f8a-b2ca-ae10de93f575
draftID: E-F7
title: "False alarms occurred at higher rates"
summary: "False alarms occurred at higher rates. Primary, not yet confirmed by a human. With Basic, models mislabeled 29.2–51.5% of author-labeled non-causal abstracts as causal, compared with misses on 6.5–14.9% of causal abstracts (Table 2, p. 12597). GPT-5 had both the highest false-positive rate, 51.5%, and the lowest missed rate, 6.5% (Table 2, p. 12597)."
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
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
page: "5"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.81
check_writing_rules: "numbers not on the extraction card: -14.9, -51.5"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

## Evidence

Gemini 3.1 Pro, GPT-5 and the other models using basic prompts mislabeled non-causal conclusions more often than they missed causal ones in multidisciplinary abstracts (false-positive rate: 29.2-51.5% vs. missed rate: 6.5-14.9%).

> "The false-positive rate is also high, ranging from 29.2% for Gemini (95% CI [23.7%, 34.5%]) to 51.5% for GPT-5 (95% CI [45.8%, 57.5%])."<span class="cite" data-cite="Ko et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Ko et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Ko et al. 2026, the table that the numbers come from.
>
> ![[koCanLLMsReliably2026-src-table2-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** False-positive causal predictions on non-causal abstracts and missed causal predictions on causal abstracts..
>
> **Outcome measured:** accuracy: False-positive rate = 29.2 % (PDF page 6); accuracy: False-positive rate = 31.9 % (PDF page 6); accuracy: False-positive rate = 44.5 % (PDF page 6); accuracy: False-positive rate = 51.5 % (PDF page 6); accuracy: Missed rate = 6.5 % (PDF page 6); accuracy: Missed rate = 14.9 % (PDF page 6).
>
> **Index test (AI system):** Eight frontier LLMs under Basic prompting in the end-to-end pipeline..

### How?

> **Reference test:** Consensus causal vs non-causal labels manually annotated by two authors..

### When?

> **Timeframe:** Inference conducted 2026-05-13 to 2026-05-26; model versions per Table B.4..

### Who?

> **Population:** 1,000 scientific abstracts spanning 20 disciplines (740 causal, 260 non-causal)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koCanLLMsReliably2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of LLMs | 8 | models | 5 |
| Gemini 3.1 Pro Basic FPR | 29.2 | % | 6 |
| GPT-4o Basic FPR | 31.9 | % | 6 |
| Claude Sonnet 4.5 Basic FPR | 44.5 | % | 6 |
| GPT-5 Basic FPR | 51.5 | % | 6 |
| GPT-5 Basic missed rate | 6.5 | % | 6 |
| GPT-4o Basic missed rate | 14.9 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The study tested abstracts, not full reports|CVT V-V1 - Testing only abstracts left causal reasoning elsewhere in full research reports unevaluated.]]: Abstract-only false-positive rates may not carry over to judgments informed by full reports
- [[sysrev/dgraph/caveats/CVT - Binary labels flatten differences in causal language|CVT V-V2 - Binary reference labels forced graded scientific claims into causal or non-causal categories.]]: A false positive can be a claim that suggests causation but does not meet the binary standard
- [[sysrev/dgraph/caveats/CVT - Hosted models can change|CVT V-V3 - Uncontrolled updates to hosted models limited reproducibility across API versions.]]: False-positive rates may not reproduce on later API versions
- [[sysrev/dgraph/caveats/CVT - Scoring left out refused biomedical abstracts|CVT V-V4 - Excluding biomedical abstracts that Claude Opus 4.6 refused made its scores conditional on API coverage.]]: The false-positive rate describes scored abstracts only, not every abstract submitted

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions|CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]: False-positive rates across models show that overcalling causality is not confined to one model
- [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]: Repeated false causal labels show that the boundary is difficult for different models
- [[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels|CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]]: False-positive rates provide the error measure that can diverge from overall model performance
- [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings|CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]]: False causal labels across models explain why screening results need verification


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
| `aliases` | EVD - Gemini 3.1 Pro, GPT-5 and the other models using basic prompts mislabeled non-causal conclusions more often than they missed causal ones in multidisciplinary abstracts (false-positive rate: 29.2-51.5% vs. missed rate: 6.5-14.9%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Quantifies the systematic false-positive bias versus false-negative missed rate across all eight LLMs under Basic prompting. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions/CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]; [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation/CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]; [[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels/CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]]; [[sysrev/dgraph/claims/CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings/CLM C-C5 - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-edfe-7f8a-b2ca-ae10de93f575 |
| `draftID` | E-F7 |
| `title` | False alarms occurred at higher rates |
| `summary` | False alarms occurred at higher rates. Primary, not yet confirmed by a human. With Basic, models mislabeled 29.2–51.5% of author-labeled non-causal abstracts as causal, compared with misses on 6.5–14.9% of causal abstracts (Table 2, p. 12597). GPT-5 had both the highest false-positive rate, 51.5%, and the lowest missed rate, 6.5% (Table 2, p. 12597). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | numbers not on the extraction card: -14.9, -51.5 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
