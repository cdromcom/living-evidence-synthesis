---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar reports."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports|QUE Q-Q1 - How accurately can detectors distinguish human-written from machine-generated research reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d39-3578-7d4d-a611-c93f678ac4e8
draftID: C-C1
title: "Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar reports."
summary: "Detectors often classified familiar types of report accurately but lost accuracy when tested on outputs from an unseen generator."
source: "[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]"
citekey: abdallaBenchmarkDatasetDistinguish2023
run_id: 2026-12-05_o1b-m3
tags:
  - "dg/clm"
  - "paper/abdallaBenchmarkDatasetDistinguish2023"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/not-addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "12"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 74pct
---

## Claim

Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar reports.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our simplest models, LR and RF, already achieve accuracy scores greater than 90% on the TEST dataset, suggesting that the classification task of distinguishing real and fake scientific papers is rather easy to learn if trained on comparable scientific papers. However, evaluated against out-of-domain scientific papers, accuracy scores drop significantly."<span class="cite" data-cite="Abdalla et al., 2023, p. 12, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Abdalla et al., 2023, p. 12, Results, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]]: The logistic regression baseline contributes a comparison of familiar and unfamiliar reports
- [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]]: The random forest baseline contributes a comparison of familiar and unfamiliar reports
- [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]]: The Galactica result tests whether the in-domain advantage extends to a transformer detector
- [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]: The fine-tuned GPT-3 result adds another language model to the domain comparison

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]: The RoBERTa result tests whether the same pattern holds for a fine-tuned detector

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports|QUE Q-Q1 - How accurately can detectors distinguish human-written from machine-generated research reports]]: The claim identifies when detectors distinguish human-written and generated research reports accurately

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Human labels could contain errors|CVT V-V1 - Some arXiv reports published by November 2022 may have contained machine-generated text despite being labeled human-written.]]
- [[sysrev/dgraph/caveats/CVT - Some training comparisons were unavailable|CVT V-V2 - Limited OpenAI API credits prevented the study from fine-tuning GPT-3 on additional training sets.]]
- [[sysrev/dgraph/caveats/CVT - The benchmark did not cover full reports|CVT V-V4 - PDF parsing and computing constraints restricted the benchmark to abstracts, introductions, and conclusions rather than full reports.]]
- [[sysrev/dgraph/caveats/CVT - Benchmark results may not transfer|CVT V-V6 - Potential dataset bias limits how far detection results generalize beyond the benchmark.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:03 | `pirdot-v1.md` (not in a git repository) | `responses/55b3d6b3af52.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:15 | `recheck-v3.md` (not in a git repository) | `responses/a941c24de7d4.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:17 | `adjudicate-v2.md` (not in a git repository) | `responses/5becfe1cbe1e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:04 | `draft-nodes-v6.md` (not in a git repository) | `responses/9b5530351899.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:04 | `draft-nodes-v6.md` (not in a git repository) | `responses/e7f6a1ce341f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:09 | `draft-nodes-v6.md` (not in a git repository) | `responses/081ffec80a83.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:10 | `que-tier-v2.md` (not in a git repository) | `responses/6a7d265d1fe1.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:13 | `link-reasons-v1.md` (not in a git repository) | `responses/70c5232110c5.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/221986f170c6.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/a823b09abbb6.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/396fbde57676.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1b-m3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar reports. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports/QUE Q-Q1 - How accurately can detectors distinguish human-written from machine-generated research reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-3578-7d4d-a611-c93f678ac4e8 |
| `draftID` | C-C1 |
| `title` | Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar reports. |
| `summary` | Detectors often classified familiar types of report accurately but lost accuracy when tested on outputs from an unseen generator. |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/clm; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 12 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |

</details>
