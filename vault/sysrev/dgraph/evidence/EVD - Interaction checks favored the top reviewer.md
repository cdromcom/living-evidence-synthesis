---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 and GPT-o3 checked psychiatry and psychology research reports for exposure-mediator interaction tests, beating GPT-4o and GPT-4o-mini but trailing the best human reviewer (F1 score: 0.53-0.59 vs. 0.22-0.26 vs. 0.03-0.04 vs. 0.89)."
evd_tier: primary
evd_tier_reason: "Reports model versus human performance on exposure-mediator interaction assessment."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-6126-784b-afae-32361f375c9d
draftID: E-F9
title: "Interaction checks favored the top reviewer"
summary: "Interaction checks favored the top reviewer. For treatment-by-mediator interaction tests on the outcome, GPT-5 and GPT-o3 reached 0.53–0.59 F1 versus 0.89 for the top reviewer (Figure 4, p. -15). On the same task, GPT-4o reached 0.22–0.26 and GPT-4o-mini reached 0.03–0.04 in F1 (Figure 4, p. -15)."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]"
citekey: zhangLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/zhangLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/not-addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.69
check_writing_rules: "numbers not on the extraction card: -0.04, -0.26, -0.59"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 57pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

## Evidence

GPT-5 and GPT-o3 checked psychiatry and psychology research reports for exposure-mediator interaction tests, beating GPT-4o and GPT-4o-mini but trailing the best human reviewer (F1 score: 0.53-0.59 vs. 0.22-0.26 vs. 0.03-0.04 vs. 0.89).

> "Reasoning models (GPT-5, GPT-o3) managed slightly better performance on interaction effects, reaching moderate F1 scores (0.50–0.60 compared to 0.89 for the best human reviewer), whereas non-reasoning models showed significantly weaker outcomes." (Zhang et al. Not reported, p. 8, Results)

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Zhang et al. Not reported, p. 8, Results, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Figure 4, p. 13
> **Caption:** Figure 4 of Zhang et al. Not reported, the table that the numbers come from.
>
> ![[zhangLargeLanguageModels2026-src-figure4-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Whether studies using Baron & Kenny examined treatment-by-mediator interaction on the outcome..
>
> **Outcome measured:** accuracy: F1 range (GPT-5 and GPT-o3) = 0.53–0.59 proportion (PDF page 13); accuracy: Accuracy range (GPT-5 and GPT-o3) = 0.96–0.97 proportion (PDF page 12); accuracy: F1 (best human reviewer) = 0.89 proportion (PDF page 8); accuracy: Accuracy (best human reviewer) = 0.99 proportion (PDF page 12); accuracy: F1 range (GPT-4o) = 0.22–0.26 proportion (PDF page 13); accuracy: F1 range (GPT-4o-mini) = 0.03–0.04 proportion (PDF page 13).
>
> **Index test (AI system):** GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 with BASIC and DETAILED prompts..

### How?

> **Reference test:** Expert consensus gold-standard labels; benchmarked against best-performing human reviewer..

### When?

> **Timeframe:** Articles published 2013–2018; LLMs evaluated as of September 2025 (exact model version dates not reported)..

### Who?

> **Population:** 180 full-text mediation analysis articles published 2013–2018 in 15 top psychiatry and psychology journals..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GPT-5 and GPT-o3 F1 range | 0.53–0.59 | proportion | 18 |
| GPT-5 and GPT-o3 accuracy range | 0.96–0.97 | proportion | 18 |
| Best human reviewer F1 | 0.89 | proportion | 8 |
| Best human reviewer accuracy | 0.99 | proportion | 17 |
| GPT-4o F1 range | 0.22–0.26 | proportion | 17 |
| GPT-4o-mini F1 range | 0.03–0.04 | proportion | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]: The difficult judgments tested may not resemble those in other methodological domains
- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]: The model was not scored on how well it explained the harder judgments
- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]: When positive cases are sparse, many correct negatives can conceal missed cases
- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]: The observed GPT-5 errors may not recur at the same rate on another run
- [[sysrev/dgraph/caveats/CVT - Model comparisons do not isolate reasoning|CVT V-V8 - The benchmark did not isolate whether reasoning architecture itself improved methods appraisal.]]: Performance on harder judgments does not establish an intrinsic advantage for reasoning architectures

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: Results on difficult judgments show where model performance can fall short

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]: Performance on harder judgments shows why parity on simple extraction does not imply parity across the appraisal


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/808d909f1712.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/826cd9d84914.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/5050d076e321.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/00201cbc685c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/8d8bd64a4e58.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0990fc243d1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/b19d53222d65.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/4b1ceb619209.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f59cac057ec7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/2f1054e1da10.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/0b6bdb4b65cb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/31b84b322a06.txt` |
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
| `aliases` | EVD - GPT-5 and GPT-o3 checked psychiatry and psychology research reports for exposure-mediator interaction tests, beating GPT-4o and GPT-4o-mini but trailing the best human reviewer (F1 score: 0.53-0.59 vs. 0.22-0.26 vs. 0.03-0.04 vs. 0.89). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports model versus human performance on exposure-mediator interaction assessment. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods/CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods/CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-6126-784b-afae-32361f375c9d |
| `draftID` | E-F9 |
| `title` | Interaction checks favored the top reviewer |
| `summary` | Interaction checks favored the top reviewer. For treatment-by-mediator interaction tests on the outcome, GPT-5 and GPT-o3 reached 0.53–0.59 F1 versus 0.89 for the top reviewer (Figure 4, p. -15). On the same task, GPT-4o reached 0.22–0.26 and GPT-4o-mini reached 0.03–0.04 in F1 (Figure 4, p. -15). |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.69 |
| `check_writing_rules` | numbers not on the extraction card: -0.04, -0.26, -0.59 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
