---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT (GPT-5) appraised 21 qualitative research reports on healthcare AI from Fazakarley et al. with CASP and varied in its agreement with human consensus across items (Cohen's kappa = <0.00-0.46; crude agreement = 23.8-100%)."
evd_tier: primary
evd_tier_reason: "Directly reports overall human-AI agreement range across the CASP qualitative checklist."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal|CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation|CLM C-C2a - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation.]]"
  - "[[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers|CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal|CLM C-C4 - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d60-391b-7a45-bb9c-e7cc9718e780
draftID: E-F1
title: "CASP agreement varied widely across items"
summary: "CASP agreement varied widely across items. Primary result. Against human consensus, ChatGPT’s CASP item kappas ranged from below 0.00 to 0.46, and crude agreement ranged from 23.8% to 100% (Table 4, p. 5)."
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
page: "4"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -100"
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

ChatGPT (GPT-5) appraised 21 qualitative research reports on healthcare AI from Fazakarley et al. with CASP and varied in its agreement with human consensus across items (Cohen's kappa = <0.00-0.46; crude agreement = 23.8-100%).

> "Cohen’s kappa coefficients indicated levels of agreement between ChatGPT (GPT-5) and the human reviewers ranging from none to moderate (<0.00-0.46) for CASP items and none to substantial (<0.00-0.83) for JBI items (Table 4)."<span class="cite" data-cite="Shereefdeen et al., 2025, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Shereefdeen et al., 2025, p. 4, Results, highlighted on the page.
>
> ![[shereefdeenPilotStudyGenerative2025-evd-E-F1-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 5
> **Caption:** Table 4 of Shereefdeen et al. 2025, the table that the numbers come from.
>
> ![[shereefdeenPilotStudyGenerative2025-src-table4-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall item-level methodological quality judgments across the 10-item CASP qualitative checklist (Yes, No, Unclear/Can't tell).
>
> **Outcome measured:** consistency: Cohen's kappa (range across CASP items) = <0.00-0.46 none (PDF page 4); consistency: Crude percent agreement (range across CASP items) = 23.8-100 % (PDF page 4).
>
> **Index test (AI system):** ChatGPT (GPT-5) given an iteratively developed prompt with exact CASP item descriptions and full-text PDF in a new chat per study.

### How?

> **Reference test:** Human consensus ratings from two independent reviewers (among three authors) applying the 10-item CASP qualitative checklist.

### When?

> **Timeframe:** Studies published 2020–2022; ChatGPT 4o pretested June 2025; ChatGPT (GPT-5) run and version dates not reported (received August 2025, revised November 2025).

### Who?

> **Population:** 21 peer-reviewed qualitative studies (published 2020–2022) on stakeholder beliefs regarding AI in healthcare from Fazakarley et al. (2024).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of included studies | 21 | studies | 3 |
| CASP Cohen's kappa range | <0.00-0.46 | none | 4 |
| CASP crude percent agreement minimum (item 3) | 23.8 | % | 4 |
| CASP crude percent agreement maximum (item 10) | 100 | % | 4 |
| CASP crude percent agreement range | 23.8-100 | % | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Agreement is not accuracy|CVT V-V1 - Crude percent agreement does not distinguish observed agreement from agreement expected by chance.]]: Crude CASP agreement does not adjust for chance matches
- [[sysrev/dgraph/caveats/CVT - Only one model in the main benchmark|CVT V-V2 - The main benchmark evaluated only ChatGPT (GPT-5), so its agreement results may not generalize to other LLMs.]]: The overall CASP agreement was not tested with other models
- [[sysrev/dgraph/caveats/CVT - Reasons were not checked|CVT V-V3 - The authors did not evaluate the quality of the model’s written reasons for its ratings.]]: Agreement on CASP ratings does not establish the quality of the model’s reasons
- [[sysrev/dgraph/caveats/CVT - The sample came from one review topic|CVT V-V4 - The pilot drew its small sample from one review of AI in healthcare, limiting generalization to other topics.]]: The CASP agreement results may not generalize beyond the topic reviewed
- [[sysrev/dgraph/caveats/CVT - Fixed response options can hide nuance|CVT V-V5 - The fixed response options on qualitative appraisal checklists may limit how models express context-dependent judgments.]]: CASP agreement reflects judgments fitted to fixed categories

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal|CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]: The CASP results give context for the relative strength on descriptive items
- [[sysrev/dgraph/claims/CLM - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation|CLM C-C2a - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation.]]: The CASP results put the weakest interpretive items in the context of the full checklist
- [[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers|CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]]: The CASP results provide one side of the comparison between checklists
- [[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal|CLM C-C4 - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal.]]: Variable agreement on CASP cautions against replacing human reviewers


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
| `aliases` | EVD - ChatGPT (GPT-5) appraised 21 qualitative research reports on healthcare AI from Fazakarley et al. with CASP and varied in its agreement with human consensus across items (Cohen's kappa = <0.00-0.46; crude agreement = 23.8-100%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly reports overall human-AI agreement range across the CASP qualitative checklist. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal/CLM C-C1 - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.]]; [[sysrev/dgraph/claims/CLM - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation/CLM C-C2a - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation.]]; [[sysrev/dgraph/claims/CLM - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers/CLM C-C3 - What a qualitative appraisal checklist emphasizes may shape how closely LLMs agree with human reviewers.]]; [[sysrev/dgraph/claims/CLM - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal/CLM C-C4 - LLMs are not yet reliable enough to replace human reviewers in qualitative quality appraisal.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d60-391b-7a45-bb9c-e7cc9718e780 |
| `draftID` | E-F1 |
| `title` | CASP agreement varied widely across items |
| `summary` | CASP agreement varied widely across items. Primary result. Against human consensus, ChatGPT’s CASP item kappas ranged from below 0.00 to 0.46, and crude agreement ranged from 23.8% to 100% (Table 4, p. 5). |
| `source` | [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025/Shereefdeen et al. 2025]] |
| `citekey` | shereefdeenPilotStudyGenerative2025 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/shereefdeenPilotStudyGenerative2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -100 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
