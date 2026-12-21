---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports|QUE Q-Q1 - How accurately can detectors distinguish human-written from machine-generated research reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d39-3e51-7490-bf20-d2343533dc75
draftID: C-C6
title: "Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports."
summary: "Strong performance on familiar reports did not reliably carry over to unfamiliar or co-created reports. A high benchmark score alone is not enough to treat an individual detector verdict as proof of authorship."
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
page: "17"
check_detail_check: "pass (supported; by another model)"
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

Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "The results demonstrated varying degrees of success, with some models showing remarkable performance on specific subsets while sometimes struggling with out-of-domain data."<span class="cite" data-cite="Abdalla et al., 2023, p. 17, Conclusions">1</span>

> [!grounding]- Grounding screenshot: quote, p. 17
> **Caption:** The quote from Abdalla et al., 2023, p. 17, Conclusions, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-clm-C-C6-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

#### Logistic regression

- [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]]: Base logistic regression shows that high in-domain accuracy need not transfer to unseen generated reports

- [[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection|EVD E-F2 · GPT-3 examples improved logistic regression detection]]: Augmented logistic regression shows that exposure to one generator need not solve co-created detection

- [[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs|EVD E-F3 · Logistic regression missed most unseen outputs]]: Removing ChatGPT examples tests how well logistic regression transfers to reports from an unseen generator

#### Random forest

- [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]]: The base random forest compares a strong in-domain result with weaker out-of-domain results

- [[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly|EVD E-F5 · GPT-3 examples helped random forest unevenly]]: The augmented random forest shows that strong performance on some generated sets does not carry over to all sets

- [[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples|EVD E-F6 · Random forest transferred poorly without ChatGPT examples]]: The random forest without ChatGPT examples tests transfer to generated reports absent from training

#### Galactica

- [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]]: The base Galactica model contributes an in-domain and out-of-domain comparison

- [[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them|EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]]: The augmented Galactica a result tests whether training on more generated text improves transfer across sets

- [[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports|EVD E-F9 · Galactica missed most co-created research reports]]: The Galactica run without ChatGPT examples tests sensitivity to changes in training coverage

#### RoBERTa

- [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]: The base RoBERTa result compares matched reports with reports from unfamiliar sources

- [[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans|EVD E-F11 · RoBERTa caught more edits but flagged humans]]: The augmented RoBERTa model's strong generated-set results coexist with weak human-only accuracy

- [[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples|EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]]: The RoBERTa run without ChatGPT examples adds a comparison under narrower training coverage

#### Ada and DetectGPT

- [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]: The fine-tuned GPT-3 model extends the comparison of matched and unfamiliar reports to another detector

- [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie|EVD E-F14 · DetectGPT recognized humans but missed Curie]]: DetectGPT contributes a zero-shot comparison across test sets

#### ChatGPT-based detection

- [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]: Direct ChatGPT detection varies substantially across test sets

- [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]]: Feature-based detection improves some test results without making performance uniform across sets

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports|QUE Q-Q1 - How accurately can detectors distinguish human-written from machine-generated research reports]]: The claim qualifies strong detection accuracy by the kind of report being tested

### Caveats

> [!info] Caveats that apply to the evidence under this claim

#### Dataset quality and bias

- [[sysrev/dgraph/caveats/CVT - Human labels could contain errors|CVT V-V1 - Some arXiv reports published by November 2022 may have contained machine-generated text despite being labeled human-written.]]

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

#### Resource and scope limits

- [[sysrev/dgraph/caveats/CVT - Some training comparisons were unavailable|CVT V-V2 - Limited OpenAI API credits prevented the study from fine-tuning GPT-3 on additional training sets.]]

- [[sysrev/dgraph/caveats/CVT - Prompted and feature-based tests used samples|CVT V-V3 - API limits restricted ChatGPT prompting and its feature-based detector to 100 sampled research reports per test set.]]

- [[sysrev/dgraph/caveats/CVT - The benchmark did not cover full reports|CVT V-V4 - PDF parsing and computing constraints restricted the benchmark to abstracts, introductions, and conclusions rather than full reports.]]

- [[sysrev/dgraph/caveats/CVT - Other zero-shot detectors were not tested at scale|CVT V-V5 - The study could not test other zero-shot detectors such as GPTZero at benchmark scale.]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can different detectors distinguish human-written from machine-generated research reports/QUE Q-Q1 - How accurately can detectors distinguish human-written from machine-generated research reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-3e51-7490-bf20-d2343533dc75 |
| `draftID` | C-C6 |
| `title` | Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports. |
| `summary` | Strong performance on familiar reports did not reliably carry over to unfamiliar or co-created reports. A high benchmark score alone is not enough to treat an individual detector verdict as proof of authorship. |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/clm; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 17 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |

</details>
