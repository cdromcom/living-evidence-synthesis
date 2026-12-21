---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 appraised 157 health intervention trials with RoB 2.0 and a maximal prompt, showing slight agreement with Cochrane reviewers on overall risk of bias (weighted kappa = 0.16; 95% CI: 0.01 to 0.30)."
evd_tier: primary
evd_tier_reason: "Directly measures ChatGPT-4 agreement with Cochrane reviewers on overall risk of bias using the maximal prompt."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment|CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail|CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]]"
  - "[[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias|CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]]"
  - "[[sysrev/dgraph/claims/CLM - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment|CLM C-C7 - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-212c-7dab-b443-b4f7f1fc0fb8
draftID: E-F3
title: "Maximal prompt: slight agreement on overall bias"
summary: "Maximal prompt: slight agreement on overall bias. Primary result. Compared with Cochrane reviewers, ChatGPT’s weighted kappa for overall risk of bias was 0.16, with a 95% CI of 0.01 to 0.30 (Table 3, p. 16)."
source: "[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]"
citekey: pitreChatGPTAssessingRisk2023
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/pitreChatGPTAssessingRisk2023"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/low-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "16"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.81
check_writing_rules: "numbers not on the extraction card: .30"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 75pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]

## Evidence

ChatGPT-4 appraised 157 health intervention trials with RoB 2.0 and a maximal prompt, showing slight agreement with Cochrane reviewers on overall risk of bias (weighted kappa = 0.16; 95% CI: 0.01 to 0.30).

> "Overall risk of bias rating 0.17 (0.02, 0.32) 0.11 (-0.04, 0.27) 0.16 (0.01, 0.3)"<span class="cite" data-cite="Pitre et al., 2023, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Pitre et al., 2023, p. 16, Results, highlighted on the page.
>
> ![[pitreChatGPTAssessingRisk2023-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall risk of bias rating (low, some concerns, high) using Cochrane RoB 2.0..
>
> **Outcome measured:** consistency: Weighted kappa = 0.16 none (PDF page 16).
>
> **Index test (AI system):** ChatGPT-4 (paid web interface) with AskYourPDF plugin, RoB 2.0 guidance PDF, trial PDF, protocol/registration PDF (if available), and maximal prompt with extensive instructions..

### How?

> **Reference test:** Consensus-based RoB 2.0 judgments (low, some concerns, high) by two Cochrane systematic reviewers..

### When?

> **Timeframe:** Reviews published 2022–2023 (up to August 2023; Abstract states October 2023); ChatGPT-4 run over two weeks in September–October 2023 (model snapshot date not reported)..

### Who?

> **Population:** 157 English-language parallel randomized trials (first reported outcome each) from 34 Cochrane systematic reviews of health interventions..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Weighted kappa (overall RoB, maximal prompt) | 0.16 | none | 16 |
| 95% CI lower bound | 0.01 | none | 16 |
| 95% CI upper bound | 0.3 | none | 16 |

## Caveats

> [!info] Caveats applying to this evidence

#### Reference standard reliability

- [[sysrev/dgraph/caveats/CVT - Agreement is not accuracy|CVT V-V1 - Even experienced human reviewers can disagree when applying RoB 2.0, so agreement with the reference is not a pure measure of model accuracy.]]: Human disagreement limits what the model's agreement with the reference tells us about accuracy

- [[sysrev/dgraph/caveats/CVT - The reference ratings can be wrong|CVT V-V5 - Cochrane reviewers can misapply RoB 2.0 guidance, so a disagreement does not necessarily mean the model was wrong.]]: Some mismatches may reflect errors in the reviewer ratings rather than errors by the model

#### Model limitations

- [[sysrev/dgraph/caveats/CVT - The guidance may have exceeded the model’s memory|CVT V-V2 - The model's limited memory may have prevented it from processing the full RoB 2.0 guidance.]]: The observed agreement may partly reflect incomplete access to the tool's guidance in the tested setup

- [[sysrev/dgraph/caveats/CVT - Model updates and repeated runs may change results|CVT V-V6 - Model updates and variation between responses may make the observed performance hard to reproduce.]]: The agreement estimate may differ on reruns or with later model versions

- [[sysrev/dgraph/caveats/CVT - Little is known about the model’s internals|CVT V-V10 - Limited information about the model's architecture and training data makes its appraisal performance harder to interpret.]]: Limited disclosure makes it harder to explain the maximal prompt's overall agreement result

#### Study scope and design

- [[sysrev/dgraph/caveats/CVT - Downstream effects remain unknown|CVT V-V3 - The study did not test whether rating disagreements would change systematic review conclusions or judgments about the certainty of evidence.]]: Overall agreement does not show whether the disagreements would change review conclusions

- [[sysrev/dgraph/caveats/CVT - The sample covered one trial design and language|CVT V-V4 - The study included only English-language parallel randomized trials, so its results may not generalize to other languages or trial designs.]]: The agreement estimate comes from English-language parallel trials only

- [[sysrev/dgraph/caveats/CVT - Other prompts may behave differently|CVT V-V7 - The study tested only the minimal, maximal, and optimized prompts, so other ways of prompting may produce different agreement.]]: The estimate does not establish how well prompting methods outside those tested would work

- [[sysrev/dgraph/caveats/CVT - The authors changed the clustering analysis|CVT V-V11 - Too few trials per review prevented the planned meta-analysis of agreement, so the authors instead adjusted the variance for clustering.]]: The uncertainty around agreement uses a clustering adjustment rather than the planned review-level meta-analysis

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment|CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]: Overall agreement with reviewers was weak with the maximal prompt
- [[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail|CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]]: The maximal prompt supplies an overall agreement estimate for comparison with the other prompts
- [[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias|CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]]: Weak overall agreement with the maximal prompt argues against replacing reviewers
- [[sysrev/dgraph/claims/CLM - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment|CLM C-C7 - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment.]]: The maximal prompt's weak agreement motivates testing a specialized tool but does not establish its performance


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/77613dafa1ae.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/3833af0de773.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/a0f8eb5c997b.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/4f3820f16c38.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/5f03c935744b.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/9e59e1bbafab.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/c8f7a1ceda87.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/858dc19bce68.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/55838495534f.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/4858373692b9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/d29ad43f6d4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/6e8ec75a450d.txt` |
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
| `aliases` | EVD - ChatGPT-4 appraised 157 health intervention trials with RoB 2.0 and a maximal prompt, showing slight agreement with Cochrane reviewers on overall risk of bias (weighted kappa = 0.16; 95% CI: 0.01 to 0.30). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures ChatGPT-4 agreement with Cochrane reviewers on overall risk of bias using the maximal prompt. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment/CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]; [[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail/CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]]; [[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias/CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]]; [[sysrev/dgraph/claims/CLM - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment/CLM C-C7 - Specialized machine learning tools may be more promising than general-purpose LLMs for trial bias assessment.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-212c-7dab-b443-b4f7f1fc0fb8 |
| `draftID` | E-F3 |
| `title` | Maximal prompt: slight agreement on overall bias |
| `summary` | Maximal prompt: slight agreement on overall bias. Primary result. Compared with Cochrane reviewers, ChatGPT’s weighted kappa for overall risk of bias was 0.16, with a 95% CI of 0.01 to 0.30 (Table 3, p. 16). |
| `source` | [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023/Pitre et al. 2023]] |
| `citekey` | pitreChatGPTAssessingRisk2023 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/pitreChatGPTAssessingRisk2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/low-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | numbers not on the extraction card: .30 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
