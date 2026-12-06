---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini 3.1 Pro, GPT-5 and the other models with basic prompting scored higher on causal than non-causal conclusions in multidisciplinary abstracts labeled by two authors (F1 score: 0.867-0.901 causal vs. 0.581-0.715 non-causal)."
evd_tier: primary
evd_tier_reason: "Reveals class-level performance asymmetry between causal and non-causal conclusions across all eight LLMs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions|CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]"
  - "[[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-ed1d-73bf-98fe-ee86c273851d
draftID: E-F6
title: "Models scored higher on causal conclusions"
summary: "Models scored higher on causal conclusions. Primary, not yet confirmed by a human. For every model using Basic, F1 was higher for causal than non-causal labels against author judgments: 0.867–0.901 versus 0.581–0.715 (Table 2, p. 12597). Gemini 3.1 Pro had the smallest class gap, 0.186, and GPT-5 had the largest, 0.303 (Section 4.2, p. 12596)."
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
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "numbers not on the extraction card: -0.715, -0.901"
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

Gemini 3.1 Pro, GPT-5 and the other models with basic prompting scored higher on causal than non-causal conclusions in multidisciplinary abstracts labeled by two authors (F1 score: 0.867-0.901 causal vs. 0.581-0.715 non-causal).

> "GPT-5 0.884 0.581 51.5 6.5 −0.002 −15.0 −0.007 +1.9 −0.014 +8.1 7.5"<span class="cite" data-cite="Ko et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Ko et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[koCanLLMsReliably2026-evd-E-F6-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Ko et al. 2026, the table that the numbers come from.
>
> ![[koCanLLMsReliably2026-src-table2-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Per-class causal and non-causal conclusion identification..
>
> **Outcome measured:** accuracy: Causal F1 (min) = 0.867 proportion (PDF page 6); accuracy: Causal F1 (max) = 0.901 proportion (PDF page 6); accuracy: Non-causal F1 (min) = 0.581 proportion (PDF page 6); accuracy: Non-causal F1 (max) = 0.715 proportion (PDF page 6).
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
| Number of LLMs | 8 | models | 4 |
| Minimum causal F1 (GPT-4o, GPT-4o mini) | 0.867 | proportion | 6 |
| Maximum causal F1 (Gemini 3.1 Pro) | 0.901 | proportion | 6 |
| Minimum non-causal F1 (GPT-5) | 0.581 | proportion | 6 |
| Maximum non-causal F1 (Gemini 3.1 Pro) | 0.715 | proportion | 6 |
| Minimum causal-minus-non-causal F1 gap (Gemini 3.1 Pro) | 0.186 | proportion | 5 |
| Maximum causal-minus-non-causal F1 gap (GPT-5) | 0.303 | proportion | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The study tested abstracts, not full reports|CVT V-V1 - Testing only abstracts left causal reasoning elsewhere in full research reports unevaluated.]]: The observed error pattern may change when models see causal reasoning elsewhere in a report
- [[sysrev/dgraph/caveats/CVT - Binary labels flatten differences in causal language|CVT V-V2 - Binary reference labels forced graded scientific claims into causal or non-causal categories.]]: A counted error can reflect a borderline claim that the labels force into one class
- [[sysrev/dgraph/caveats/CVT - Hosted models can change|CVT V-V3 - Uncontrolled updates to hosted models limited reproducibility across API versions.]]: The balance between kinds of classification errors may change after updates
- [[sysrev/dgraph/caveats/CVT - Scoring left out refused biomedical abstracts|CVT V-V4 - Excluding biomedical abstracts that Claude Opus 4.6 refused made its scores conditional on API coverage.]]: The error breakdown does not include biomedical abstracts that the API refused

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions|CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]: Comparing errors on causal and non-causal conclusions shows which kind of mistake is more common
- [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation|CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]]: Uneven errors across the labels show that models have more trouble recognizing non-causal conclusions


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
| `aliases` | EVD - Gemini 3.1 Pro, GPT-5 and the other models with basic prompting scored higher on causal than non-causal conclusions in multidisciplinary abstracts labeled by two authors (F1 score: 0.867-0.901 causal vs. 0.581-0.715 non-causal). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reveals class-level performance asymmetry between causal and non-causal conclusions across all eight LLMs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions/CLM C-C1 - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.]]; [[sysrev/dgraph/claims/CLM - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation/CLM C-C3 - A binary causal label misses distinctions between clear causal claims and language that merely suggests causation.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-ed1d-73bf-98fe-ee86c273851d |
| `draftID` | E-F6 |
| `title` | Models scored higher on causal conclusions |
| `summary` | Models scored higher on causal conclusions. Primary, not yet confirmed by a human. For every model using Basic, F1 was higher for causal than non-causal labels against author judgments: 0.867–0.901 versus 0.581–0.715 (Table 2, p. 12597). Gemini 3.1 Pro had the smallest class gap, 0.186, and GPT-5 had the largest, 0.303 (Section 4.2, p. 12596). |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | numbers not on the extraction card: -0.715, -0.901 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `taskType` | Claim verification and conclusion judging |

</details>
