---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 used context prompts to find novelty claims in 87 COLING 2020 NLP research report introductions from NLPeer, leading tested models against reviewer labels (accuracy: 0.89; macro-F1 score: 0.84; reviewers' Cohen's kappa: 0.83)."
evd_tier: secondary
evd_tier_reason: "Validates the accuracy of automatic novelty-description extraction used to construct NovBench."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-5c82-7a75-9590-68973d85cd46
draftID: E-F16
title: "Context helped models find novelty claims"
summary: "Context helped models find novelty claims. Against manual sentence labels, GPT-5 with nearby context led tested models with accuracy of 0.89 and macro F1 of 0.84 (Appendix A, p. 14). Macro F1 averages class-level scores that balance precision and recall. Cohen’s kappa, which adjusts for chance agreement between raters, was 0.831 for the reviewers’ novelty-claim labels (Appendix A, p. 14)."
source: "[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]"
citekey: wuNovBenchEvaluatingLarge2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/evd"
  - "paper/wuNovBenchEvaluatingLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/novelty-assessment"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "14"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.82
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 77pct
taskType: "Novelty assessment"
---

## Source

[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]

## Evidence

GPT-5 used context prompts to find novelty claims in 87 COLING 2020 NLP research report introductions from NLPeer, leading tested models against reviewer labels (accuracy: 0.89; macro-F1 score: 0.84; reviewers' Cohen's kappa: 0.83).

> "As shown in the Figure 9, the context prompt strategy yielded the best performance across all models, with GPT-5 achieving the highest Accuracy (0.89) and Macro F1 score (0.84)."<span class="cite" data-cite="Wu et al., 2026, p. 14, Appendix A">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Wu et al., 2026, p. 14, Appendix A, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-evd-E-F16-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary classification of whether an introduction sentence describes the paper's novelty.
>
> **Outcome measured:** consistency: Cohen's κ = 0.831 kappa (PDF page 14); accuracy: Accuracy = 0.89 proportion (PDF page 14); accuracy: Macro F1 = 0.84 F1 (PDF page 14).
>
> **Index test (AI system):** Mainstream LLMs (including GPT-5, GPT-5-mini, GPT-4o, GPT-4o-mini, gpt-oss-20b, qwen3-14b, deepseek-r1-14b, gemma3-12b) under zero-shot, few-shot, step-by-step, and context prompts.

### How?

> **Reference test:** Manual binary sentence annotations by 2 experienced journal and conference reviewers.

### When?

> **Timeframe:** COLING 2020 papers; models cited 2024–2025; exact annotation/run dates not reported.

### Who?

> **Population:** 87 COLING 2020 paper introductions (2,300 sentences; 533 novelty descriptions) from NLPeer.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Annotated COLING 2020 paper count | 87 | papers | 14 |
| Total annotated introduction sentences | 2,300 | sentences | 14 |
| Novelty description sentences | 533 | sentences | 14 |
| Number of human annotators | 2 | reviewers | 14 |
| Inter-rater agreement (Cohen's κ) | 0.831 | kappa | 14 |
| GPT-5 context-prompt Accuracy | 0.89 | proportion | 14 |
| GPT-5 context-prompt Macro F1 | 0.84 | F1 | 14 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]: added after a person approved Opus 5.5's check (weak): Shows strong claim extraction, the restating half of the claim, but says nothing about understanding


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/d02feab49763.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/0778c1503845.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/6afb83e00c6e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/5d4f12017abb.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/3aa4ff4e928c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/98d5de220de9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/387c77714a6e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f40aef5da2ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/dbc69868893b.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/809b5573d701.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/219a31590396.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/fc3d6149a147.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/33e6d14b4578.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/243801ed10b4.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-05 23:59 | `caption-verify-v1.md` (not in a git repository) | `responses/ad4058b85e89.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_e1-novelty (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-5 used context prompts to find novelty claims in 87 COLING 2020 NLP research report introductions from NLPeer, leading tested models against reviewer labels (accuracy: 0.89; macro-F1 score: 0.84; reviewers' Cohen's kappa: 0.83). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Validates the accuracy of automatic novelty-description extraction used to construct NovBench. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new/CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-5c82-7a75-9590-68973d85cd46 |
| `draftID` | E-F16 |
| `title` | Context helped models find novelty claims |
| `summary` | Context helped models find novelty claims. Against manual sentence labels, GPT-5 with nearby context led tested models with accuracy of 0.89 and macro F1 of 0.84 (Appendix A, p. 14). Macro F1 averages class-level scores that balance precision and recall. Cohen’s kappa, which adjusts for chance agreement between raters, was 0.831 for the reviewers’ novelty-claim labels (Appendix A, p. 14). |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 14 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Novelty assessment |

</details>
