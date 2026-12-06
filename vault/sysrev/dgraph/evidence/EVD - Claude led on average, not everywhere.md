---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric surgery systematic reviews and 56 PragMeta trials (mean accuracy: 63% vs. 57-59%; mean Cohen's kappa: 0.40 vs. 0.24-0.31)."
evd_tier: primary
evd_tier_reason: "Summarizes overall individual LLM ranking across all three evidence appraisal tools of varying complexity."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f6c-7fc3-b7fa-026028e3004b
draftID: E-F4
title: "Claude led on average, not everywhere"
summary: "Claude led on average, not everywhere. Across PRISMA reporting, AMSTAR methods, and PRECIS-2 pragmatism, Claude-3-Opus averaged 63% agreement with consensus versus 57%–59% for the other models (Section 3.1.2, p. 6). On PRECIS-2 trial pragmatism, GPT-3.5 matched consensus more often than Claude-3-Opus, 55% versus 45% (Table 2, p. 5)."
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
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.88
check_writing_rules: "numbers not on the extraction card: -0.31, -59, 3.5"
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

Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric surgery systematic reviews and 56 PragMeta trials (mean accuracy: 63% vs. 57-59%; mean Cohen's kappa: 0.40 vs. 0.24-0.31).

> "The best average accuracy was achieved by Claude-3-Opus (63%), followed by Claude-2 (59%), GPT-4 (59%), Mixtral-8x22B (57%), and GPT-3.5 (57%)."<span class="cite" data-cite="Woelfle et al., 2024, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Woelfle et al., 2024, p. 6, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F4-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets.
>
> **Outcome measured:** Average accuracy and average Cohen's kappa across the three tools.
>
> **Tools or models:** Five individual LLMs (Claude-3-Opus, Claude-2, GPT-4, Mixtral-8x22B, GPT-3.5).

### How?

> **Comparison:** Human consensus across the three tools, compared among the five LLMs.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024.

### Who?

> **Population:** 112 systematic reviews in pediatric surgery (PRISMA and AMSTAR) and 56 RCTs from PragMeta (PRECIS-2).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Claude-3-Opus average accuracy | 63 | % | 6 |
| Claude-3-Opus average kappa | 0.40 | kappa | 7 |
| Claude-2 average accuracy | 59 | % | 6 |
| Claude-2 average kappa | 0.30 | kappa | 7 |
| GPT-4 average accuracy | 59 | % | 6 |
| GPT-4 average kappa | 0.31 | kappa | 7 |
| Mixtral-8x22B average accuracy | 57 | % | 6 |
| Mixtral-8x22B average kappa | 0.27 | kappa | 7 |
| GPT-3.5 average accuracy | 57 | % | 6 |
| GPT-3.5 average kappa | 0.24 | kappa | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Prompts differed by model|CVT V-V1 - Different prompts make it hard to compare the models directly.]]
- [[sysrev/dgraph/caveats/CVT - Public ratings could have entered training data|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]
- [[sysrev/dgraph/caveats/CVT - Most models could not see images|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]
- [[sysrev/dgraph/caveats/CVT - Consensus was not ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Page-image input gives LLMs only a modest advantage in evidence appraisal|CLM C-C5 - Page-image input gives LLMs only a modest advantage in evidence appraisal.]]
- [[sysrev/dgraph/claims/CLM - Newer and larger LLMs do not always appraise evidence more accurately than older or smaller models|CLM C-C2 - Newer and larger LLMs do not always appraise evidence more accurately than older or smaller models.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]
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
| `aliases` | EVD - Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric surgery systematic reviews and 56 PragMeta trials (mean accuracy: 63% vs. 57-59%; mean Cohen's kappa: 0.40 vs. 0.24-0.31). |
| `evd_tier` | primary |
| `evd_tier_reason` | Summarizes overall individual LLM ranking across all three evidence appraisal tools of varying complexity. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus/QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care/QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f6c-7fc3-b7fa-026028e3004b |
| `draftID` | E-F4 |
| `title` | Claude led on average, not everywhere |
| `summary` | Claude led on average, not everywhere. Across PRISMA reporting, AMSTAR methods, and PRECIS-2 pragmatism, Claude-3-Opus averaged 63% agreement with consensus versus 57%–59% for the other models (Section 3.1.2, p. 6). On PRECIS-2 trial pragmatism, GPT-3.5 matched consensus more often than Claude-3-Opus, 55% versus 45% (Table 2, p. 5). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | numbers not on the extraction card: -0.31, -59, 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
