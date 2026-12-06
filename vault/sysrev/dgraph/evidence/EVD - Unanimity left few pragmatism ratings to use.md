---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized trials from PragMeta when all 9 ratings matched vs. 5 (weighted Cohen's kappa: 0.49 vs. 0.11; deferred: 88% vs. 18%)."
evd_tier: primary
evd_tier_reason: "Directly tests whether combining multiple LLMs via consistency thresholds increases PRECIS-2 pragmatism appraisal accuracy and at what deferring cost."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]"
  - "[[sysrev/dgraph/questions/QUE - Does combining multiple LLMs improve accuracy in evidence appraisal|QUE Q-Q7 - Does combining multiple LLMs improve accuracy in evidence appraisal]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f6f-796f-b214-50882a0a88c2
draftID: E-F7
title: "Unanimity left few pragmatism ratings to use"
summary: "Unanimity left few pragmatism ratings to use. Requiring nine matching ratings instead of five raised retained PRECIS-2 trial pragmatism agreement with consensus from 64% to 79% (Table 3, p. 7). The table shows PRECIS-2 deferral rising from 18% to 88% (Table 3, p. 7). The results prose instead gives 29% as the lower figure (Section 3.1.3, p. 7)."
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
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.88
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

Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized trials from PragMeta when all 9 ratings matched vs. 5 (weighted Cohen's kappa: 0.49 vs. 0.11; deferred: 88% vs. 18%).

> "(3) Combined LLMs (consistent in 9/9) 0.49 (0.20–0.73) 49/62 (79%, 67%–89%) 442/504 (88%, 84%–91%)"<span class="cite" data-cite="Woelfle et al., 2024, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Woelfle et al., 2024, p. 7, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 7
> **Caption:** Table 3 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table3-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets.
>
> **Outcome measured:** Agreement with human consensus (accuracy and weighted Cohen's kappa) on nondeferred ratings and deferring fraction.
>
> **Tools or models:** Consistency ensemble of 9 LLM assessments (2 × Claude-3-Opus, 2 × Claude-2, 1 × GPT-4, 2 × GPT-3.5, 2 × Mixtral-8x22B) across consistency thresholds from 5/9 to 9/9.

### How?

> **Comparison:** Human consensus of two independent human raters, benchmarked against Human Rater 1 alone.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024.

### Who?

> **Population:** 56 randomized controlled trials from the PragMeta database (9 PRECIS-2 domains; up to 504 ratings).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| PRECIS-2 5/9 threshold | 5/9 | consistent assessments | 7 |
| PRECIS-2 5/9 agreement | 64 | % | 7 |
| PRECIS-2 5/9 weighted kappa | 0.11 | kappa | 7 |
| PRECIS-2 5/9 deferring fraction | 18 | % | 7 |
| PRECIS-2 6/9 threshold | 6/9 | consistent assessments | 7 |
| PRECIS-2 6/9 agreement | 69 | % | 7 |
| PRECIS-2 6/9 weighted kappa | 0.17 | kappa | 7 |
| PRECIS-2 6/9 deferring fraction | 53 | % | 7 |
| PRECIS-2 7/9 threshold | 7/9 | consistent assessments | 7 |
| PRECIS-2 7/9 agreement | 71 | % | 7 |
| PRECIS-2 7/9 weighted kappa | 0.22 | kappa | 7 |
| PRECIS-2 7/9 deferring fraction | 68 | % | 7 |
| PRECIS-2 8/9 threshold | 8/9 | consistent assessments | 7 |
| PRECIS-2 8/9 agreement | 75 | % | 7 |
| PRECIS-2 8/9 weighted kappa | 0.32 | kappa | 7 |
| PRECIS-2 8/9 deferring fraction | 79 | % | 7 |
| PRECIS-2 9/9 threshold | 9/9 | consistent assessments | 7 |
| PRECIS-2 9/9 agreement | 79 | % | 7 |
| PRECIS-2 9/9 weighted kappa | 0.49 | kappa | 7 |
| PRECIS-2 9/9 deferring fraction | 88 | % | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Public ratings could have entered training data|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]
- [[sysrev/dgraph/caveats/CVT - The trial sample favored pragmatic designs|CVT V-V4 - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.]]
- [[sysrev/dgraph/caveats/CVT - Most models could not see images|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]
- [[sysrev/dgraph/caveats/CVT - Consensus was not ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]
- [[sysrev/dgraph/caveats/CVT - The results apply to the tested setup|CVT V-V9 - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Combined LLM ratings match human accuracy only when most items are deferred to humans|CLM C-C3 - Combined LLM ratings match human accuracy only when most items are deferred to humans.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]
- [[sysrev/dgraph/questions/QUE - Does combining multiple LLMs improve accuracy in evidence appraisal|QUE Q-Q7 - Does combining multiple LLMs improve accuracy in evidence appraisal]]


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
| `aliases` | EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized trials from PragMeta when all 9 ratings matched vs. 5 (weighted Cohen's kappa: 0.49 vs. 0.11; deferred: 88% vs. 18%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly tests whether combining multiple LLMs via consistency thresholds increases PRECIS-2 pragmatism appraisal accuracy and at what deferring cost. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus/QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care/QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]; [[sysrev/dgraph/questions/QUE - Does combining multiple LLMs improve accuracy in evidence appraisal/QUE Q-Q7 - Does combining multiple LLMs improve accuracy in evidence appraisal]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f6f-796f-b214-50882a0a88c2 |
| `draftID` | E-F7 |
| `title` | Unanimity left few pragmatism ratings to use |
| `summary` | Unanimity left few pragmatism ratings to use. Requiring nine matching ratings instead of five raised retained PRECIS-2 trial pragmatism agreement with consensus from 64% to 79% (Table 3, p. 7). The table shows PRECIS-2 deferral rising from 18% to 88% (Table 3, p. 7). The results prose instead gives 29% as the lower figure (Section 3.1.3, p. 7). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | numbers not on the extraction card: 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
