---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and agreed less with consensus than human rater 1 did (weighted Cohen's kappa: 0.01-0.12 vs. 0.57)."
evd_tier: primary
evd_tier_reason: "Directly measures individual LLM accuracy and weighted kappa against human consensus on PRECIS-2 clinical trial pragmatism compared with individual human raters."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f6b-7978-91bd-a94542a98b47
draftID: E-F3
title: "Models struggled most with trial pragmatism"
summary: "Models struggled most with trial pragmatism. On PRECIS-2 trial pragmatism, standalone models matched consensus on 38%–55% of ratings, versus 75% for the first human rater (Table 2, p. 5). PRECIS-2 weighted kappa against consensus was 0.01–0.12 for models versus 0.57 for that rater (Table 2, p. 5)."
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
check_decision_model_score: 0.80
check_writing_rules: "numbers not on the extraction card: -0.12, 3.5"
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

Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and agreed less with consensus than human rater 1 did (weighted Cohen's kappa: 0.01-0.12 vs. 0.57).

> "(1) Human Rater 1 0.57 (0.48–0.65) 379/504 (75%, 70%–80%)"<span class="cite" data-cite="Woelfle et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Woelfle et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets.
>
> **Outcome measured:** Agreement with human consensus measured by accuracy (after pooling ordinal ratings 1/2 and 4/5) and weighted Cohen's kappa.
>
> **Tools or models:** Five individual LLMs (Claude-3-Opus via page images; Claude-2, GPT-4, GPT-3.5, and Mixtral-8x22B via extracted full text) queried at temperature 0.

### How?

> **Comparison:** Human consensus of two independent human raters, benchmarked against Human Rater 1 and Human Rater 2 alone.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024 (GPT-3.5: Aug 2023; Claude-2 and GPT-4: Sep 2023; Claude-3-Opus and Mixtral-8x22B: Apr 2024).

### Who?

> **Population:** 56 randomized controlled trials from the PragMeta database (9 PRECIS-2 domains; up to 504 ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| PRECIS-2 publications evaluated | 56 | RCTs | 5 |
| PRECIS-2 domains per publication | 9 | domains | 5 |
| PRECIS-2 maximum total ratings | 504 | ratings | 5 |
| Human Rater 1 PRECIS-2 agreement | 75 | % | 5 |
| Human Rater 1 PRECIS-2 weighted kappa | 0.57 | kappa | 5 |
| Human Rater 2 PRECIS-2 agreement | 73 | % | 6 |
| GPT-3.5 PRECIS-2 agreement | 55 | % | 5 |
| GPT-3.5 PRECIS-2 weighted kappa | 0.04 | kappa | 5 |
| Mixtral-8x22B PRECIS-2 agreement | 48 | % | 5 |
| Mixtral-8x22B PRECIS-2 weighted kappa | 0.05 | kappa | 5 |
| Claude-3-Opus PRECIS-2 agreement | 45 | % | 5 |
| Claude-3-Opus PRECIS-2 weighted kappa | 0.12 | kappa | 5 |
| Claude-2 PRECIS-2 agreement | 44 | % | 5 |
| Claude-2 PRECIS-2 weighted kappa | 0.01 | kappa | 5 |
| GPT-4 PRECIS-2 agreement | 38 | % | 5 |
| GPT-4 PRECIS-2 weighted kappa | 0.02 | kappa | 5 |

## Caveats

> [!info] Caveats applying to this evidence

#### Prompt and model differences

- [[sysrev/dgraph/caveats/CVT - Prompts differed by model|CVT V-V1 - Different prompts make it hard to compare the models directly.]]

- [[sysrev/dgraph/caveats/CVT - Most models could not see images|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]

- [[sysrev/dgraph/caveats/CVT - The results apply to the tested setup|CVT V-V9 - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models.]]

#### Dataset and reference limits

- [[sysrev/dgraph/caveats/CVT - Public ratings could have entered training data|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]

- [[sysrev/dgraph/caveats/CVT - The trial sample favored pragmatic designs|CVT V-V4 - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.]]

- [[sysrev/dgraph/caveats/CVT - Consensus was not ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs alone are too inaccurate to appraise trial pragmatism|CLM C-C1c - LLMs alone are too inaccurate to appraise trial pragmatism.]]
- [[sysrev/dgraph/claims/CLM - Newer and larger LLMs do not always appraise evidence more accurately than older or smaller models|CLM C-C2 - Newer and larger LLMs do not always appraise evidence more accurately than older or smaller models.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]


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
| `aliases` | EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and agreed less with consensus than human rater 1 did (weighted Cohen's kappa: 0.01-0.12 vs. 0.57). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures individual LLM accuracy and weighted kappa against human consensus on PRECIS-2 clinical trial pragmatism compared with individual human raters. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus/QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care/QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f6b-7978-91bd-a94542a98b47 |
| `draftID` | E-F3 |
| `title` | Models struggled most with trial pragmatism |
| `summary` | Models struggled most with trial pragmatism. On PRECIS-2 trial pragmatism, standalone models matched consensus on 38%–55% of ratings, versus 75% for the first human rater (Table 2, p. 5). PRECIS-2 weighted kappa against consensus was 0.01–0.12 for models versus 0.57 for that rater (Table 2, p. 5). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.8 |
| `check_writing_rules` | numbers not on the extraction card: -0.12, 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
