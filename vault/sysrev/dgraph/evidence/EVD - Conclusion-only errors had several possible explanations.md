---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o1 matched human consensus on 10 negative oncology trials with titles and full abstracts but not with conclusions alone (6 omitted the primary endpoint; 1 cited subgroup gains; 1 blurred endpoints; 2 did not identify the winning arm as control)."
evd_tier: primary
evd_tier_reason: "Directly tests whether discrepancies between o1's conclusion-only and full-abstract classifications indicate potential spin, answering Q2 and Q3."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract|CLM C-C2 - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can flag possible spin or unclear wording in trial conclusions for human review|CLM C-C3 - LLMs can flag possible spin or unclear wording in trial conclusions for human review.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree|CLM C-C4 - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-ec17-758f-9c66-2c33890d94c3
draftID: E-F13
title: "Conclusion-only errors had several possible explanations"
summary: "Conclusion-only errors had several possible explanations. Primary result: o1 called 10 human-labeled negative trials positive from conclusions alone but correctly called them negative with titles and full abstracts (Results, p. 9). Of these, 6 conclusions omitted the primary endpoint, 1 cited a subgroup improvement, and 1 blurred the distinction between primary and secondary endpoints (Results, ..."
source: "[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]"
citekey: koechliLargeLanguageModels2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/koechliLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "13"
check_detail_check: "minor (supported, supported, partly, partly, supported; by another model)"
check_decision_model_score: 0.83
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]

## Evidence

o1 matched human consensus on 10 negative oncology trials with titles and full abstracts but not with conclusions alone (6 omitted the primary endpoint; 1 cited subgroup gains; 1 blurred endpoints; 2 did not identify the winning arm as control).

> "Table 2. Trials that were incorrectly predicted as positive by o1 when the model was only provided with the conclusion but predicted correctly when provided with the title and abstract."<span class="cite" data-cite="Koechli et al., 2025, p. 13, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Koechli et al., 2025, p. 13, Results, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-evd-E-F13-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Potential spin or unclear primary endpoint reporting in trial conclusions.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** OpenAI o1 (o1-2024-12-17, temperature 1) comparing conclusion-only versus title-and-full-abstract classifications.

### How?

> **Reference test:** Human consensus classification of trial negativity and author qualitative categorization of conclusions.

### When?

> **Timeframe:** Trials published 2005–2023; model snapshot o1-2024-12-17; API evaluation dates not reported.

### Who?

> **Population:** 10 negative oncology RCTs from the 250-trial sample (2005–2023) showing discrepant o1 classifications.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koechliLargeLanguageModels2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Discrepant trials analyzed | 10 | trials | 9 |
| Primary endpoint omitted in conclusion | 6 | trials | 9 |
| Subgroup improvement in primary endpoint | 1 | trials | 9 |
| Mixed primary and secondary endpoints without distinction | 1 | trials | 9 |
| Superior arm not identified as control arm | 2 | trials | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - No reference standard for spin|CVT V-V1 - Without a definitive standard for spin, deciding whether a flagged conclusion contains spin depends on judgment.]]: The review of flagged conclusions cannot establish spin against a definitive reference standard
- [[sysrev/dgraph/caveats/CVT - Control-arm confusion can trigger a flag|CVT V-V2 - Even a clear conclusion can trigger a false flag when the model mistakes the better-performing control arm for the intervention.]]: A flag can reflect confusion about the trial arms even when the conclusion clearly names the better treatment
- [[sysrev/dgraph/caveats/CVT - Flags need human review|CVT V-V3 - The approach is likely unsuitable for fully automated spin detection because it can flag conclusions that do not mislead.]]: Flagged cases can include conclusions that were not misleading, limiting fully automated use
- [[sysrev/dgraph/caveats/CVT - The benchmark excluded more complex trials|CVT V-V4 - The benchmark included only two-arm cancer trials with a single primary endpoint.]]: The flagged cases do not show how the spin rule works in trials with more arms or multiple primary endpoints
- [[sysrev/dgraph/caveats/CVT - The benchmark used standard hypothesis testing|CVT V-V5 - The benchmark excluded trials that used approaches other than standard hypothesis testing, such as Bayesian designs.]]: The flagged cases do not show whether the spin rule works in trials that use Bayesian designs

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract|CLM C-C2 - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract.]]: The review of flagged conclusions shows which discrepancies had wording that could be read as spin
- [[sysrev/dgraph/claims/CLM - LLMs can flag possible spin or unclear wording in trial conclusions for human review|CLM C-C3 - LLMs can flag possible spin or unclear wording in trial conclusions for human review.]]: The flagged cases illustrate why a reviewer must distinguish possible spin from other explanations
- [[sysrev/dgraph/claims/CLM - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree|CLM C-C4 - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree.]]: The review of flagged cases shows that some mismatches correspond to questionable reporting


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/736cc0fc8469.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/b13a33db785d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/b768a344d1a3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/be98a72cc3d3.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/d25eb596daa3.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/610a733c7891.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/fd5008fcd3c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/26ad3a4692e9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/c4af43c902fe.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/857d99d728c6.txt` |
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
| `aliases` | EVD - o1 matched human consensus on 10 negative oncology trials with titles and full abstracts but not with conclusions alone (6 omitted the primary endpoint; 1 cited subgroup gains; 1 blurred endpoints; 2 did not identify the winning arm as control). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly tests whether discrepancies between o1's conclusion-only and full-abstract classifications indicate potential spin, answering Q2 and Q3. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract/CLM C-C2 - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract.]]; [[sysrev/dgraph/claims/CLM - LLMs can flag possible spin or unclear wording in trial conclusions for human review/CLM C-C3 - LLMs can flag possible spin or unclear wording in trial conclusions for human review.]]; [[sysrev/dgraph/claims/CLM - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree/CLM C-C4 - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-ec17-758f-9c66-2c33890d94c3 |
| `draftID` | E-F13 |
| `title` | Conclusion-only errors had several possible explanations |
| `summary` | Conclusion-only errors had several possible explanations. Primary result: o1 called 10 human-labeled negative trials positive from conclusions alone but correctly called them negative with titles and full abstracts (Results, p. 9). Of these, 6 conclusions omitted the primary endpoint, 1 cited a subgroup improvement, and 1 blurred the distinction between primary and secondary endpoints (Results, ... |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 13 |
| `check_detail_check` | minor (supported, supported, partly, partly, supported; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
