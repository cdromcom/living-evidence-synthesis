---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke GAR predicted acceptance of 1,000 machine learning research reports per conference less accurately without memory than with it (fixed-cutoff F1 score for NeurIPS, ICLR 22 and ICLR 23: 0.54, 0.58 and 0.54 vs. 0.62, 0.67 and 0.69)."
evd_tier: secondary
evd_tier_reason: "Ablation study evaluating the contribution of the memory module to GAR's acceptance prediction accuracy."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction|EVD E-F4 · A fixed cutoff improved acceptance prediction]]"
  - "[[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric|EVD E-F5 · The NeurIPS result depended on the metric]]"
  - "[[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]"
  - "[[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores|EVD E-F7 · The cutoff raised ICLR acceptance scores]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-21b1-71c0-ba80-5a7a96074d55
draftID: E-F9
title: "Removing memory reduced acceptance prediction performance"
summary: "Removing memory reduced acceptance prediction performance. For cutoff GAR without memory, acceptance F1 was 0.54 at NeurIPS, 0.58 at ICLR 2022, and 0.54 at ICLR 2023 (Table 4, p. 12). With memory, the corresponding acceptance F1 scores were 0.62, 0.67, and 0.69 (Table 4, p. 12)."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/score-and-decision-prediction"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "12"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.75
check_writing_rules: "pass"
check_review_status: "questions linked through its parent evidence"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
taskType: "Score and decision prediction"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Evidence

Bespoke GAR predicted acceptance of 1,000 machine learning research reports per conference less accurately without memory than with it (fixed-cutoff F1 score for NeurIPS, ICLR 22 and ICLR 23: 0.54, 0.58 and 0.54 vs. 0.62, 0.67 and 0.69).

> "GAR> (w/o memory) 0.59±0.04 0.54±0.05 0.65±0.04 0.58±0.06 0.64±0.05 0.54±0.05"<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 12, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 12, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 12
> **Caption:** Table 4 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table4-p12.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Ablation study within retrospective acceptance prediction benchmark.
>
> **Outcome measured:** Balanced Accuracy and F1 score for acceptance prediction.
>
> **Tools or models:** GAR and GAR> without the memory module.

### How?

> **Comparison:** Full GAR and GAR> with the memory module.

### When?

> **Timeframe:** Submissions from ICLR 2022, ICLR 2023, and NeurIPS 2023.

### Who?

> **Population:** 3,000 papers (1,000 each from NeurIPS 23, ICLR 22, and ICLR 23).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size per dataset | 1,000 | papers | 12 |
| GAR> (w/o memory) NeurIPS Balanced Acc | 0.59±0.04 | Balanced Accuracy | 12 |
| GAR> (w/o memory) NeurIPS F1 | 0.54±0.05 | F1 score | 12 |
| GAR> (w/o memory) ICLR 22 Balanced Acc | 0.65±0.04 | Balanced Accuracy | 12 |
| GAR> (w/o memory) ICLR 22 F1 | 0.58±0.06 | F1 score | 12 |
| GAR> (w/o memory) ICLR 23 Balanced Acc | 0.64±0.05 | Balanced Accuracy | 12 |
| GAR> (w/o memory) ICLR 23 F1 | 0.54±0.05 | F1 score | 12 |
| Full GAR> NeurIPS Balanced Acc | 0.68±0.05 | Balanced Accuracy | 12 |
| Full GAR> NeurIPS F1 | 0.62±0.05 | F1 score | 12 |
| Full GAR> ICLR 22 Balanced Acc | 0.71±0.04 | Balanced Accuracy | 12 |
| Full GAR> ICLR 22 F1 | 0.67±0.06 | F1 score | 12 |
| Full GAR> ICLR 23 Balanced Acc | 0.70±0.05 | Balanced Accuracy | 12 |
| Full GAR> ICLR 23 F1 | 0.69±0.05 | F1 score | 12 |
| GAR (w/o memory) NeurIPS Balanced Acc | 0.54±0.04 | Balanced Accuracy | 12 |
| GAR (w/o memory) NeurIPS F1 | 0.54±0.06 | F1 score | 12 |
| GAR (w/o memory) ICLR 22 Balanced Acc | 0.61±0.05 | Balanced Accuracy | 12 |
| GAR (w/o memory) ICLR 22 F1 | 0.53±0.04 | F1 score | 12 |
| GAR (w/o memory) ICLR 23 Balanced Acc | 0.61±0.05 | Balanced Accuracy | 12 |
| GAR (w/o memory) ICLR 23 F1 | 0.52±0.06 | F1 score | 12 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Memory covers a limited set of reports|CVT V-V4 - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers can draw on.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Bespoke GAR predicted acceptance of 1,000 machine learning research reports per conference less accurately without memory than with it (fixed-cutoff F1 score for NeurIPS, ICLR 22 and ICLR 23: 0.54, 0.58 and 0.54 vs. 0.62, 0.67 and 0.69). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Ablation study evaluating the contribution of the memory module to GAR's acceptance prediction accuracy. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports/QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction/EVD E-F4 · A fixed cutoff improved acceptance prediction]]; [[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric/EVD E-F5 · The NeurIPS result depended on the metric]]; [[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics/EVD E-F6 · Cutoff GAR led on both ICLR metrics]]; [[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores/EVD E-F7 · The cutoff raised ICLR acceptance scores]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-21b1-71c0-ba80-5a7a96074d55 |
| `draftID` | E-F9 |
| `title` | Removing memory reduced acceptance prediction performance |
| `summary` | Removing memory reduced acceptance prediction performance. For cutoff GAR without memory, acceptance F1 was 0.54 at NeurIPS, 0.58 at ICLR 2022, and 0.54 at ICLR 2023 (Table 4, p. 12). With memory, the corresponding acceptance F1 scores were 0.62, 0.67, and 0.69 (Table 4, p. 12). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 12 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.75 |
| `check_writing_rules` | pass |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Score and decision prediction |

</details>
