---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - PDF parsing and computing constraints restricted the benchmark to abstracts, introductions, and conclusions rather than full reports."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection|EVD E-F2 · GPT-3 examples improved logistic regression detection]]"
  - "[[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs|EVD E-F3 · Logistic regression missed most unseen outputs]]"
  - "[[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly|EVD E-F5 · GPT-3 examples helped random forest unevenly]]"
  - "[[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples|EVD E-F6 · Random forest transferred poorly without ChatGPT examples]]"
  - "[[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]]"
  - "[[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them|EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]]"
  - "[[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports|EVD E-F9 · Galactica missed most co-created research reports]]"
  - "[[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]"
  - "[[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans|EVD E-F11 · RoBERTa caught more edits but flagged humans]]"
  - "[[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples|EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]]"
  - "[[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]"
  - "[[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie|EVD E-F14 · DetectGPT recognized humans but missed Curie]]"
  - "[[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]"
  - "[[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d39-4738-7c41-9cab-29956649ad8d
draftID: V-V4
title: "The benchmark did not cover full reports"
summary: "The benchmark did not cover full reports. Parsing and computing constraints limited the evaluation to abstracts, introductions, and conclusions."
source: "[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]"
citekey: abdallaBenchmarkDatasetDistinguish2023
run_id: 2026-12-05_o1b-m3
tags:
  - "dg/cvt"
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
page: "100"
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

## Source

[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]

### Caveat

PDF parsing and computing constraints restricted the benchmark to abstracts, introductions, and conclusions rather than full reports.

### Supporting Quote

> [!info] Quotes
>
> "Due to the complexity of parsing PDFs, we are currently limited to specific sections (abstract, introduction, conclusion) instead of complete papers. Moreover, processing entire publications would require substantial computational efforts."<span class="cite" data-cite="Abdalla et al., 2023, p. 100, Limitations and Future Work">1</span>

> [!grounding]- Grounding screenshot: quote, p. 100
> **Caption:** The quote from Abdalla et al., 2023, p. 100, Limitations and Future Work, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]]: The base logistic regression result does not measure detection on full research reports
- [[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection|EVD E-F2 · GPT-3 examples improved logistic regression detection]]: The augmented logistic regression result applies to selected sections, not full reports
- [[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs|EVD E-F3 · Logistic regression missed most unseen outputs]]: The logistic regression training comparison does not establish performance on complete reports
- [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]]: The base random forest score describes classification from selected sections
- [[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly|EVD E-F5 · GPT-3 examples helped random forest unevenly]]: The augmented random forest was not tested with the rest of each report available
- [[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples|EVD E-F6 · Random forest transferred poorly without ChatGPT examples]]: The random forest run without ChatGPT examples was evaluated on selected sections only
- [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]]: The base Galactica result does not establish accuracy on full research reports
- [[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them|EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]]: The augmented Galactica evaluation omits sections outside the benchmark's scope
- [[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports|EVD E-F9 · Galactica missed most co-created research reports]]: The Galactica result without ChatGPT examples applies only to the selected sections
- [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]: RoBERTa combined predictions from selected sections rather than classifying complete reports
- [[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans|EVD E-F11 · RoBERTa caught more edits but flagged humans]]: The augmented RoBERTa result does not establish full-report detection accuracy
- [[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples|EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]]: The RoBERTa training comparison is restricted to the benchmarked sections
- [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]: The GPT-3 classifier was evaluated without access to complete reports
- [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie|EVD E-F14 · DetectGPT recognized humans but missed Curie]]: The DetectGPT result does not establish zero-shot detection accuracy on full reports
- [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]: The direct ChatGPT prompts classified selected sections rather than full reports
- [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]]: The feature-based detector was not evaluated on complete research reports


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
| `aliases` | CVT - PDF parsing and computing constraints restricted the benchmark to abstracts, introductions, and conclusions rather than full reports. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing/EVD E-F1 · Logistic regression struggled with unfamiliar writing]]; [[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection/EVD E-F2 · GPT-3 examples improved logistic regression detection]]; [[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs/EVD E-F3 · Logistic regression missed most unseen outputs]]; [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports/EVD E-F4 · Random forest recognized familiar generated reports]]; [[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly/EVD E-F5 · GPT-3 examples helped random forest unevenly]]; [[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples/EVD E-F6 · Random forest transferred poorly without ChatGPT examples]]; [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test/EVD E-F7 · Galactica performed best on the mixed test]]; [[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them/EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]]; [[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports/EVD E-F9 · Galactica missed most co-created research reports]]; [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition/EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]; [[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans/EVD E-F11 · RoBERTa caught more edits but flagged humans]]; [[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples/EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]]; [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie/EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]; [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie/EVD E-F14 · DetectGPT recognized humans but missed Curie]]; [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement/EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]; [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting/EVD E-F16 · Feature extraction improved on direct prompting]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-4738-7c41-9cab-29956649ad8d |
| `draftID` | V-V4 |
| `title` | The benchmark did not cover full reports |
| `summary` | The benchmark did not cover full reports. Parsing and computing constraints limited the evaluation to abstracts, introductions, and conclusions. |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/cvt; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 100 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |

</details>
