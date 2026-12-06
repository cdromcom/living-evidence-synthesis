---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How well can LLMs judge the risk of bias in randomized trials]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How well can LLMs judge the risk of bias in randomized trials]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-4300-7ad7-a924-8264f4e68f65
draftID: C-C1
title: "General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment."
summary: "The ChatGPT setup tested here agreed too weakly with Cochrane reviewers to provide dependable risk-of-bias judgments."
source: "[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]"
citekey: pitreChatGPTAssessingRisk2023
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/clm"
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
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "10"
check_detail_check: "fail (unsupported, partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 75pct
---

## Claim

General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our results suggest that ChatGPT, at least as it stands today, is suboptimal for facilitating risk of bias assessments."<span class="cite" data-cite="Pitre et al., 2023, p. 10, Discussion">1</span>

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]]: Overall agreement with reviewers was weak with the optimized prompt
- [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]]: Overall agreement with reviewers was weak with the minimal prompt
- [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]]: Overall agreement with reviewers was weak with the maximal prompt
- [[sysrev/dgraph/evidence/EVD - Optimized prompt fair agreement on randomization|EVD E-F4 · Optimized prompt: fair agreement on randomization]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on randomization|EVD E-F5 · Minimal prompt: slight agreement on randomization]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on randomization|EVD E-F6 · Maximal prompt: slight agreement on randomization]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Optimized prompt weakest agreement on intervention deviations|EVD E-F7 · Optimized prompt: weakest agreement on intervention deviations]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on intervention deviations|EVD E-F8 · Minimal prompt: slight agreement on intervention deviations]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on intervention deviations|EVD E-F9 · Maximal prompt: slight agreement on intervention deviations]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Optimized prompt best agreement on missing data|EVD E-F10 · Optimized prompt: best agreement on missing data]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Minimal prompt fair agreement on missing data|EVD E-F11 · Minimal prompt: fair agreement on missing data]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on missing data|EVD E-F12 · Maximal prompt: slight agreement on missing data]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on outcome measurement|EVD E-F13 · Optimized prompt: slight agreement on outcome measurement]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on outcome measurement|EVD E-F14 · Minimal prompt: slight agreement on outcome measurement]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on outcome measurement|EVD E-F15 · Maximal prompt: slight agreement on outcome measurement]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on selective reporting|EVD E-F16 · Optimized prompt: slight agreement on selective reporting]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Minimal prompt fair agreement on selective reporting|EVD E-F17 · Minimal prompt: fair agreement on selective reporting]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/evidence/EVD - Maximal prompt fair agreement on selective reporting|EVD E-F18 · Maximal prompt: fair agreement on selective reporting]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How well can LLMs judge the risk of bias in randomized trials]]: The claim answers the study aim by saying that agreement with reviewers is too low to assist with appraisal
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How well can LLMs judge the risk of bias in randomized trials]]: The claim interprets performance on the risk-of-bias tool as inadequate for assisting reviewers

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Agreement is not accuracy|CVT V-V1 - Even experienced human reviewers can disagree when applying RoB 2.0, so agreement with the reference is not a pure measure of model accuracy.]]
- [[sysrev/dgraph/caveats/CVT - Little is known about the model’s internals|CVT V-V10 - Limited information about the model's architecture and training data makes its appraisal performance harder to interpret.]]
- [[sysrev/dgraph/caveats/CVT - The authors changed the clustering analysis|CVT V-V11 - Too few trials per review prevented the planned meta-analysis of agreement, so the authors instead adjusted the variance for clustering.]]
- [[sysrev/dgraph/caveats/CVT - The guidance may have exceeded the model’s memory|CVT V-V2 - The model's limited memory may have prevented it from processing the full RoB 2.0 guidance.]]
- [[sysrev/dgraph/caveats/CVT - Downstream effects remain unknown|CVT V-V3 - The study did not test whether rating disagreements would change systematic review conclusions or judgments about the certainty of evidence.]]
- [[sysrev/dgraph/caveats/CVT - The sample covered one trial design and language|CVT V-V4 - The study included only English-language parallel randomized trials, so its results may not generalize to other languages or trial designs.]]
- [[sysrev/dgraph/caveats/CVT - The reference ratings can be wrong|CVT V-V5 - Cochrane reviewers can misapply RoB 2.0 guidance, so a disagreement does not necessarily mean the model was wrong.]]
- [[sysrev/dgraph/caveats/CVT - Model updates and repeated runs may change results|CVT V-V6 - Model updates and variation between responses may make the observed performance hard to reproduce.]]
- [[sysrev/dgraph/caveats/CVT - Other prompts may behave differently|CVT V-V7 - The study tested only the minimal, maximal, and optimized prompts, so other ways of prompting may produce different agreement.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How well can LLMs judge the risk of bias in randomized trials]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How well can LLMs judge the risk of bias in randomized trials]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-4300-7ad7-a924-8264f4e68f65 |
| `draftID` | C-C1 |
| `title` | General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment. |
| `summary` | The ChatGPT setup tested here agreed too weakly with Cochrane reviewers to provide dependable risk-of-bias judgments. |
| `source` | [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023/Pitre et al. 2023]] |
| `citekey` | pitreChatGPTAssessingRisk2023 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/pitreChatGPTAssessingRisk2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/low-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 10 |
| `check_detail_check` | fail (unsupported, partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 75pct |

</details>
