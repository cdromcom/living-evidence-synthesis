---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT (GPT-5) checked whether participant voices were represented in 21 healthcare AI research reports from Fazakarley et al. with JBI and usually matched human consensus (Cohen's kappa = 0.81; crude agreement = 95.2%)."
evd_tier: primary
evd_tier_reason: "Reports human-AI agreement for JBI item 8 (Participant voices represented)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal|CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]"
  - "[[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers|CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d60-7b31-7598-a742-74ec9079e730
draftID: E-F20
title: "Participant voice ratings showed close agreement"
summary: "Participant voice ratings showed close agreement. Primary result. On JBI representation of participant voices, ChatGPT matched human consensus on 95.2% of reports, with kappa .81 (Table 4, p. 5)."
source: "[[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]"
citekey: shereefdeenPilotStudyGenerative2025
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/shereefdeenPilotStudyGenerative2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.81
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 74pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]

## Evidence

ChatGPT (GPT-5) checked whether participant voices were represented in 21 healthcare AI research reports from Fazakarley et al. with JBI and usually matched human consensus (Cohen's kappa = 0.81; crude agreement = 95.2%).

> "8 .05 42.9 .81 95.2"<span class="cite" data-cite="Shereefdeen et al., 2025, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Shereefdeen et al., 2025, p. 5, Results, highlighted on the page.
>
> ![[shereefdeenPilotStudyGenerative2025-evd-E-F20-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 5
> **Caption:** Table 4 of Shereefdeen et al. 2025, the table that the numbers come from.
>
> ![[shereefdeenPilotStudyGenerative2025-src-table4-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** JBI item 8: Participant voices represented (Yes, No, Unclear/Unsure).
>
> **Outcome measured:** consistency: Cohen's kappa = .81 none (PDF page 5); consistency: Crude percent agreement = 95.2 % (PDF page 5).
>
> **Index test (AI system):** ChatGPT (GPT-5) given an iteratively developed prompt with exact JBI item descriptions and full-text PDF in a new chat per study.

### How?

> **Reference test:** Human consensus ratings from two independent reviewers (among three authors) applying the JBI qualitative checklist.

### When?

> **Timeframe:** Studies published 2020–2022; ChatGPT 4o pretested June 2025; ChatGPT (GPT-5) run and version dates not reported (received August 2025, revised November 2025).

### Who?

> **Population:** 21 peer-reviewed qualitative studies (published 2020–2022) on stakeholder beliefs regarding AI in healthcare from Fazakarley et al. (2024).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of studies | 21 | studies | 5 |
| JBI item 8 Cohen's kappa | .81 | none | 5 |
| JBI item 8 crude agreement | 95.2 | % | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Only one model in the main benchmark|CVT V-V2 - The main benchmark evaluated only ChatGPT (GPT-5), so its agreement results may not generalize to other LLMs.]]: The result on participant voices was not tested with other models

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal|CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]: The participant voices result tests whether the model and reviewers recognized the same reporting feature
- [[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers|CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]]: Representation of participant voices illustrates a different kind of checklist judgment


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/5b398375db55.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/515a541bdeb9.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/6c5421794b89.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/e2da3c38ca0f.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/e9c21fab7e4d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/8e68ed4c1b41.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/7df0728cf502.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/cf06535a1251.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/e218516e324e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/f53b90a43880.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/dce8ccd86fe9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/81505e1eb077.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/467e2152e868.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/dad6c45bc957.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/57037ceed7ec.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/2ddd99690143.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/829485bc879a.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - ChatGPT (GPT-5) checked whether participant voices were represented in 21 healthcare AI research reports from Fazakarley et al. with JBI and usually matched human consensus (Cohen's kappa = 0.81; crude agreement = 95.2%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports human-AI agreement for JBI item 8 (Participant voices represented). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal/CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]; [[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers/CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d60-7b31-7598-a742-74ec9079e730 |
| `draftID` | E-F20 |
| `title` | Participant voice ratings showed close agreement |
| `summary` | Participant voice ratings showed close agreement. Primary result. On JBI representation of participant voices, ChatGPT matched human consensus on 95.2% of reports, with kappa .81 (Table 4, p. 5). |
| `source` | [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025/Shereefdeen et al. 2025]] |
| `citekey` | shereefdeenPilotStudyGenerative2025 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/shereefdeenPilotStudyGenerative2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
