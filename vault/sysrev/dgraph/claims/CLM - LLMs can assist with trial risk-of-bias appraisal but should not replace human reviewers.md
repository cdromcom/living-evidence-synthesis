---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]"
  - "[[sysrev/dgraph/questions/QUE - How closely can LLMs match human reviewers' risk-of-bias judgments|QUE Q-Q5 - How closely can LLMs match human reviewers' risk-of-bias judgments]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-c0f3-7586-8ed0-728e1c18661f
draftID: C-C5
title: "LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers."
summary: "The results support using models to draft or triage assessments, not to make final judgments. In practice, reviewers should check model ratings even when the model does not flag high risk."
source: "[[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]"
citekey: chengHeadToHeadEvaluationLarge2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/clm"
  - "paper/chengHeadToHeadEvaluationLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "12"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 80pct
---

## Claim

LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "However, current limitations mean that LLMs should be deployed as efficient adjunct tools rather than fully autonomous raters. When integrated as a second reviewer or triage instrument, LLMs can substantially enhance the validity, consistency, and scalability of evidence synthesis, while human expertise remains essential for nuanced judgment and oversight."<span class="cite" data-cite="Cheng et al., 2026, p. 12, Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Cheng et al., 2026, p. 12, Conclusion, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

#### DeepSeek-R1 agreement

- [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]]: DeepSeek-R1's binary performance shows that it can carry out an initial risk appraisal

- [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]]: DeepSeek-R1's ternary results show useful but imperfect agreement with human ratings

#### ChatGPT-5 agreement

- [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]]: ChatGPT-5's binary performance shows that it can carry out an initial risk appraisal

- [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]]: ChatGPT-5's ternary results show useful but imperfect agreement with human ratings

#### Both models overall

- [[sysrev/dgraph/evidence/EVD - Model responses took less time than manual appraisal|EVD E-F10 · Model responses took less time than manual appraisal]]: Shorter processing times make the models practical as appraisal aids

- [[sysrev/dgraph/evidence/EVD - Models matched human low-risk ratings most often|EVD E-F18 · Models matched human low-risk ratings most often]]: Weak performance on high-risk ratings shows why human oversight remains necessary

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim distinguishes useful appraisal accuracy from the reliability needed for autonomous use
- [[sysrev/dgraph/questions/QUE - How closely can LLMs match human reviewers' risk-of-bias judgments|QUE Q-Q5 - How closely can LLMs match human reviewers' risk-of-bias judgments]]: The claim explains why matching many human ratings does not justify replacing human reviewers

### Caveats

> [!info] Caveats that apply to the evidence under this claim

#### Model judgment limits

- [[sysrev/dgraph/caveats/CVT - Overall scores mask missed high-risk judgments|CVT V-V1 - Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement.]]

- [[sysrev/dgraph/caveats/CVT - Complex layouts can hide relevant information|CVT V-V5 - Complex trial report layouts can cause models to miss information needed for risk-of-bias judgments.]]

- [[sysrev/dgraph/caveats/CVT - Clinical judgment remains necessary|CVT V-V7 - Models lack the clinical judgment to tell when inadequate controls or protocol deviations matter.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/95b0715a9c85.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/dae59d2c3d10.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/d880cc98e93d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/855a928f9adc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/76c0e609db65.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/c8fdeb748bdb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/314a02fed8b6.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/57f56a957955.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d62f11671efc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/ff6bd1041228.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/aefb668b1103.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:28 | `caption-verify-v1.md` (not in a git repository) | `responses/b7d7d58879fd.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

#### Limited generalizability

- [[sysrev/dgraph/caveats/CVT - Other appraisal tools remain untested|CVT V-V2 - The study used only Cochrane RoB-2, so performance with other appraisal tools remains untested.]]

- [[sysrev/dgraph/caveats/CVT - Model updates may change the results|CVT V-V3 - Rapid model updates make it uncertain whether later versions will reproduce the observed ratings.]]

#### Reference standard concerns

- [[sysrev/dgraph/caveats/CVT - Published human ratings are an imperfect reference|CVT V-V4 - Possible misreporting in trial reports means the human reference ratings may be imperfect.]]

- [[sysrev/dgraph/caveats/CVT - Prior exposure may inflate agreement|CVT V-V6 - Training exposure to the published trials or reviews may have inflated agreement with human ratings.]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]; [[sysrev/dgraph/questions/QUE - How closely can LLMs match human reviewers' risk-of-bias judgments/QUE Q-Q5 - How closely can LLMs match human reviewers' risk-of-bias judgments]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-c0f3-7586-8ed0-728e1c18661f |
| `draftID` | C-C5 |
| `title` | LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers. |
| `summary` | The results support using models to draft or triage assessments, not to make final judgments. In practice, reviewers should check model ratings even when the model does not flag high risk. |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/clm; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 12 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |

</details>
