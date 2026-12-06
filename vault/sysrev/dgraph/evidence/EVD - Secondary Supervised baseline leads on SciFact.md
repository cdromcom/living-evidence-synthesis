---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - MultiVerS, fine-tuned on manually curated claims, scored highest among the models tested on biomedical claim verification against the SciFact leaderboard labels (F1 score = 72.5)."
evd_tier: secondary
evd_tier_reason: "Provides the supervised finetuned comparator on SciFact to benchmark zero- and few-shot LLM performance."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims|CLM C-C1 - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-de84-739b-961d-409d504c043a
draftID: E-F12
title: "Secondary: Supervised baseline leads on SciFact"
summary: "Secondary: Supervised baseline leads on SciFact. MultiVerS scored 72.5 F1, compared with 71.7 for GPT-4 with citation examples and 72.2 with expert-written examples (Table 3, p. 272). The ranking flagged in the automated check is not yet confirmed by a human."
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/alvarezZeroShotScientificClaim2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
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
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "4"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.79
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

## Evidence

MultiVerS, fine-tuned on manually curated claims, scored highest among the models tested on biomedical claim verification against the SciFact leaderboard labels (F1 score = 72.5).

> "MultiVerS Trained on claims 72.5"<span class="cite" data-cite="Alvarez et al., 2024, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Alvarez et al., 2024, p. 4, Results, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-evd-E-F12-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Three-way abstract-level scientific claim verification (SUPPORTS, CONTRADICTS, NOT_ENOUGH_INFO).
>
> **Outcome measured:** accuracy: F1 = 72.5 points (0-100) (PDF page 4).
>
> **Index test (AI system):** MultiVerS (Longformer-based supervised model trained on FEVER and weak supervision, fine-tuned on SciFact claims).

### How?

> **Reference test:** SciFact public leaderboard gold claim-evidence veracity labels.

### When?

> **Timeframe:** Experiment dates not reported; MultiVerS (Wadden et al., 2022), SciFact (2020), published August 2024.

### Who?

> **Population:** SciFact test set of biomedical scientific claims evaluated via public leaderboard (test set size not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| MultiVerS F1 on SciFact | 72.5 | points (0-100) | 4 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims|CLM C-C1 - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims.]]: The supervised result provides the fine-tuned comparison on the same benchmark

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]: The supervised result provides a benchmark based on manually curated claim and evidence pairs


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/1c8b37375963.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/82809238afca.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/a2a0bbe1a2e1.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/af907dd66ffb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/98f91d8f63b8.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/40885b5af212.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/636af01a4e4c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/2f5dbce1313c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d618c2db6155.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/2f705800d799.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/31df69b4c123.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e25f5c2d778d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/2fa056a43b4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/03d8783b4632.txt` |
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
| `aliases` | EVD - MultiVerS, fine-tuned on manually curated claims, scored highest among the models tested on biomedical claim verification against the SciFact leaderboard labels (F1 score = 72.5). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides the supervised finetuned comparator on SciFact to benchmark zero- and few-shot LLM performance. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims/CLM C-C1 - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data/CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-de84-739b-961d-409d504c043a |
| `draftID` | E-F12 |
| `title` | Secondary: Supervised baseline leads on SciFact |
| `summary` | Secondary: Supervised baseline leads on SciFact. MultiVerS scored 72.5 F1, compared with 71.7 for GPT-4 with citation examples and 72.2 with expert-written examples (Table 3, p. 272). The ranking flagged in the automated check is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Claim verification and conclusion judging |

</details>
