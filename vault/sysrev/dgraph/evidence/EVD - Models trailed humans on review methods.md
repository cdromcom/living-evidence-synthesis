---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with AMSTAR and agreed less with expert consensus than human rater 1 did (Cohen's kappa: 0.27-0.56 vs. 0.80)."
evd_tier: primary
evd_tier_reason: "Directly measures individual LLM accuracy and kappa against human consensus on AMSTAR methodological rigor assessment compared with individual human raters."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f6a-75df-ae45-fa6f110f87db
draftID: E-F2
title: "Models trailed humans on review methods"
summary: "Models trailed humans on review methods. On AMSTAR review methods, standalone models matched consensus on 53%–74% of ratings, versus 89% for the first human rater (Table 2, p. 5). AMSTAR kappa against consensus was 0.27–0.56 for models versus 0.80 for that rater (Table 2, p. 5)."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.93
check_writing_rules: "numbers not on the extraction card: -0.56, 3.5"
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

Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with AMSTAR and agreed less with expert consensus than human rater 1 did (Cohen's kappa: 0.27-0.56 vs. 0.80).

> "(1) Human Rater 1 0.80 (0.76–0.83) 1096/1232 (89%, 87%–91%)"<span class="cite" data-cite="Woelfle et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Woelfle et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F2-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets.
>
> **Outcome measured:** Agreement with human consensus measured by accuracy (agreement fraction) and Cohen's kappa.
>
> **Tools or models:** Five individual LLMs (Claude-3-Opus via page images; Claude-2, GPT-4, GPT-3.5, and Mixtral-8x22B via extracted full text) queried at temperature 0.

### How?

> **Comparison:** Human consensus of two expert raters (British pediatric surgeons), benchmarked against Human Rater 1 and Human Rater 2 alone.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024 (GPT-3.5: Aug 2023; Claude-2 and GPT-4: Sep 2023; Claude-3-Opus and Mixtral-8x22B: Apr 2024).

### Who?

> **Population:** 112 systematic reviews and meta-analyses in pediatric surgery (11 AMSTAR items; up to 1232 ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| AMSTAR publications evaluated | 112 | systematic reviews | 5 |
| AMSTAR items per publication | 11 | items | 5 |
| AMSTAR maximum total ratings | 1232 | ratings | 5 |
| Human Rater 1 AMSTAR agreement | 89 | % | 5 |
| Human Rater 1 AMSTAR Cohen's kappa | 0.80 | kappa | 5 |
| Human Rater 2 AMSTAR agreement | 89 | % | 5 |
| Claude-3-Opus AMSTAR agreement | 74 | % | 5 |
| Claude-3-Opus AMSTAR Cohen's kappa | 0.56 | kappa | 5 |
| GPT-4 AMSTAR agreement | 70 | % | 5 |
| GPT-4 AMSTAR Cohen's kappa | 0.45 | kappa | 5 |
| Claude-2 AMSTAR agreement | 63 | % | 5 |
| Claude-2 AMSTAR Cohen's kappa | 0.39 | kappa | 5 |
| Mixtral-8x22B AMSTAR agreement | 59 | % | 5 |
| Mixtral-8x22B AMSTAR Cohen's kappa | 0.34 | kappa | 5 |
| GPT-3.5 AMSTAR agreement | 53 | % | 5 |
| GPT-3.5 AMSTAR Cohen's kappa | 0.27 | kappa | 5 |

## Caveats

> [!info] Caveats applying to this evidence

#### Prompt dependence

- [[sysrev/dgraph/caveats/CVT - Prompts differed by model|CVT V-V1 - Different prompts make it hard to compare the models directly.]]

- [[sysrev/dgraph/caveats/CVT - The results apply to the tested setup|CVT V-V9 - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models.]]

#### Reference and data issues

- [[sysrev/dgraph/caveats/CVT - Public ratings could have entered training data|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]

- [[sysrev/dgraph/caveats/CVT - Consensus was not ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]

#### Tool and model coverage

- [[sysrev/dgraph/caveats/CVT - The reporting and methods tools have changed|CVT V-V5 - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2.]]

- [[sysrev/dgraph/caveats/CVT - Most models could not see images|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs alone appraise review methodology less accurately than human raters|CLM C-C1b - LLMs alone appraise review methodology less accurately than human raters.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]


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
| `aliases` | EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with AMSTAR and agreed less with expert consensus than human rater 1 did (Cohen's kappa: 0.27-0.56 vs. 0.80). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures individual LLM accuracy and kappa against human consensus on AMSTAR methodological rigor assessment compared with individual human raters. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus/QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f6a-75df-ae45-fa6f110f87db |
| `draftID` | E-F2 |
| `title` | Models trailed humans on review methods |
| `summary` | Models trailed humans on review methods. On AMSTAR review methods, standalone models matched consensus on 53%–74% of ratings, versus 89% for the first human rater (Table 2, p. 5). AMSTAR kappa against consensus was 0.27–0.56 for models versus 0.80 for that rater (Table 2, p. 5). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | numbers not on the extraction card: -0.56, 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
