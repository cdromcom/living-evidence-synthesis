---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2 ratings of 56 randomized trials from PragMeta (1 of 10 human–AI pairs)."
evd_tier: primary
evd_tier_reason: "Directly evaluates accuracy and workload-sparing potential of human–AI collaboration on PRECIS-2."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus|QUE Q-Q2 - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]"
  - "[[sysrev/dgraph/questions/QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters|QUE Q-Q8 - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f71-7d2e-bdaa-505f54e4038e
draftID: E-F10
title: "Most trial pragmatism ratings still needed review"
summary: "Most trial pragmatism ratings still needed review. The first rater with GPT-3.5 matched PRECIS-2 consensus on 86% of retained ratings, versus 75% for the rater overall (Tables 2 and 3, pp. 5 and 7). This pair deferred 71% of trial pragmatism ratings, versus 76% with GPT-4 (Table 3, p. 7). The authors found that only the second rater with GPT-3.5 significantly exceeded its human rater’s overall ..."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/prompt-engineering/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "numbers not on the extraction card: 3.5"
check_review_status: "needs JP review"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

## Evidence

GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2 ratings of 56 randomized trials from PragMeta (1 of 10 human–AI pairs).

> "Only the combination of human rater 2 with GPT-3.5 led to signiﬁcantly more accurate responses than human rater 2 alone (1 of 10 possible humaneAI pairs, Table 3, Figure 2, Supplementary Table 2, Supplementary Figures 47-51)."<span class="cite" data-cite="Woelfle et al., 2024, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F10-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 7
> **Caption:** Table 3 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table3-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets.
>
> **Outcome measured:** Agreement with human consensus (accuracy and weighted Cohen's kappa) on consistent ratings, deferring fraction, and proportion of responses spared for the second human rater.
>
> **Tools or models:** Human–AI collaboration pairing an individual human rater with each of five LLMs, accepting consistent items and deferring inconsistent items to a second human rater.

### How?

> **Comparison:** Human consensus of two independent human raters, benchmarked against Human Rater 1 or 2 alone.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024.

### Who?

> **Population:** 56 randomized controlled trials from the PragMeta database (9 PRECIS-2 domains; up to 504 ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human Rater 1 & GPT-3.5 PRECIS-2 agreement | 86 | % | 7 |
| Human Rater 1 & GPT-3.5 PRECIS-2 weighted kappa | 0.68 | kappa | 7 |
| Human Rater 1 & GPT-3.5 PRECIS-2 deferring fraction | 71 | % | 7 |
| Second human rater responses spared (PRECIS-2, GPT-3.5) | 29 | % | 8 |
| Errors per spared responses numerator (PRECIS-2, GPT-3.5) | 1 | wrong response | 8 |
| Errors per spared responses denominator (PRECIS-2, GPT-3.5) | 7 | responses spared | 8 |
| Human Rater 1 & Claude-3-Opus PRECIS-2 agreement | 83 | % | 7 |
| Human Rater 1 & Claude-3-Opus PRECIS-2 weighted kappa | 0.73 | kappa | 7 |
| Human Rater 1 & Claude-3-Opus PRECIS-2 deferring fraction | 75 | % | 7 |
| Human Rater 1 & Mixtral-8x22B PRECIS-2 agreement | 83 | % | 7 |
| Human Rater 1 & Mixtral-8x22B PRECIS-2 weighted kappa | 0.61 | kappa | 7 |
| Human Rater 1 & Mixtral-8x22B PRECIS-2 deferring fraction | 70 | % | 7 |
| Human Rater 1 & Claude-2 PRECIS-2 agreement | 80 | % | 7 |
| Human Rater 1 & Claude-2 PRECIS-2 weighted kappa | 0.56 | kappa | 7 |
| Human Rater 1 & Claude-2 PRECIS-2 deferring fraction | 75 | % | 7 |
| Human Rater 1 & GPT-4 PRECIS-2 agreement | 80 | % | 7 |
| Human Rater 1 & GPT-4 PRECIS-2 weighted kappa | 0.63 | kappa | 7 |
| Human Rater 1 & GPT-4 PRECIS-2 deferring fraction | 76 | % | 7 |
| Significantly better human–AI pairs (PRECIS-2) | 1 | pair | 8 |
| Total possible human–AI pairs (PRECIS-2) | 10 | pairs | 8 |

## Caveats

> [!info] Caveats applying to this evidence

#### Workload savings estimates

- [[sysrev/dgraph/caveats/CVT - Fewer ratings may not mean less reading|CVT V-V2 - Workload savings may be small if the second rater still needs to read items not assigned to them to understand the items they must assess.]]

- [[sysrev/dgraph/caveats/CVT - The study did not time human work|CVT V-V8 - Without measurements of the time humans spent appraising items and reaching consensus, the study could not quantify time savings.]]

#### Reference data validity

- [[sysrev/dgraph/caveats/CVT - Public ratings could have entered training data|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]

- [[sysrev/dgraph/caveats/CVT - Consensus was not ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]

#### Model comparison limits

- [[sysrev/dgraph/caveats/CVT - The trial sample favored pragmatic designs|CVT V-V4 - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.]]

- [[sysrev/dgraph/caveats/CVT - Most models could not see images|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - A human-LLM pair does not reduce workload for trial pragmatism appraisal|CLM C-C4c - A human-LLM pair does not reduce workload for trial pragmatism appraisal.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus|QUE Q-Q2 - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]
- [[sysrev/dgraph/questions/QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters|QUE Q-Q8 - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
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
| `aliases` | EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2 ratings of 56 randomized trials from PragMeta (1 of 10 human–AI pairs). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates accuracy and workload-sparing potential of human–AI collaboration on PRECIS-2. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus/QUE Q-Q2 - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care/QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]; [[sysrev/dgraph/questions/QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters/QUE Q-Q8 - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f71-7d2e-bdaa-505f54e4038e |
| `draftID` | E-F10 |
| `title` | Most trial pragmatism ratings still needed review |
| `summary` | Most trial pragmatism ratings still needed review. The first rater with GPT-3.5 matched PRECIS-2 consensus on 86% of retained ratings, versus 75% for the rater overall (Tables 2 and 3, pp. 5 and 7). This pair deferred 71% of trial pragmatism ratings, versus 76% with GPT-4 (Table 3, p. 7). The authors found that only the second rater with GPT-3.5 significantly exceeded its human rater’s overall ... |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | numbers not on the extraction card: 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
