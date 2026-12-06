---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Some arXiv reports published by November 2022 may have contained machine-generated text despite being labeled human-written."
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
nodeID: 01a24d39-42b2-7f1a-b27b-bd194d43613d
draftID: V-V1
title: "Human labels could contain errors"
summary: "Human labels could contain errors. The date cutoff reduced the risk of including generated text in the human class but did not verify authorship."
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
page: "5"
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

Some arXiv reports published by November 2022 may have contained machine-generated text despite being labeled human-written.

### Supporting Quote

> [!info] Quotes
>
> "While it is still possible that some of the remaining papers were machine-generated, we deem this to be highly unlikely and only affect a negligibly small number of papers, if at all, given the lower accessibility and quality of generators before ChatGPT."<span class="cite" data-cite="Abdalla et al., 2023, p. 5, Methods">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Abdalla et al., 2023, p. 5, Methods, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]]: Potentially mislabeled human reports weaken the authorship reference for base logistic regression
- [[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection|EVD E-F2 · GPT-3 examples improved logistic regression detection]]: Potentially mislabeled human reports weaken the authorship reference for augmented logistic regression
- [[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs|EVD E-F3 · Logistic regression missed most unseen outputs]]: Excluding ChatGPT examples does not rule out machine-generated text in the human class
- [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]]: The base random forest was scored against human labels that may contain errors
- [[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly|EVD E-F5 · GPT-3 examples helped random forest unevenly]]: Adding GPT-3 examples does not address possible label errors in human reports
- [[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples|EVD E-F6 · Random forest transferred poorly without ChatGPT examples]]: The random forest run without ChatGPT examples still relies on the same human labels
- [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]]: The base Galactica evaluation assumes reports labeled human-written were written by people
- [[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them|EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]]: The augmented Galactica evaluation shares the uncertainty in the benchmark's human labels
- [[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports|EVD E-F9 · Galactica missed most co-created research reports]]: The Galactica run without ChatGPT examples still relies on the human authorship labels
- [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]: The base RoBERTa score depends on the reliability of the human authorship labels
- [[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans|EVD E-F11 · RoBERTa caught more edits but flagged humans]]: The augmented RoBERTa score depends on the reliability of the human authorship labels
- [[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples|EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]]: Removing ChatGPT training examples does not verify the provenance of human-labeled reports
- [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]: The fine-tuned GPT-3 result relies on human authorship labels that may not all be correct
- [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie|EVD E-F14 · DetectGPT recognized humans but missed Curie]]: Even a zero-shot detector depends on reliable labels when its accuracy is scored
- [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]: The ChatGPT accuracy estimates assume the sampled human-labeled reports were human-written
- [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]]: The feature-based detector's evaluation uses human authorship labels that may contain errors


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
| `aliases` | CVT - Some arXiv reports published by November 2022 may have contained machine-generated text despite being labeled human-written. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing/EVD E-F1 · Logistic regression struggled with unfamiliar writing]]; [[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection/EVD E-F2 · GPT-3 examples improved logistic regression detection]]; [[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs/EVD E-F3 · Logistic regression missed most unseen outputs]]; [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports/EVD E-F4 · Random forest recognized familiar generated reports]]; [[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly/EVD E-F5 · GPT-3 examples helped random forest unevenly]]; [[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples/EVD E-F6 · Random forest transferred poorly without ChatGPT examples]]; [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test/EVD E-F7 · Galactica performed best on the mixed test]]; [[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them/EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]]; [[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports/EVD E-F9 · Galactica missed most co-created research reports]]; [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition/EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]]; [[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans/EVD E-F11 · RoBERTa caught more edits but flagged humans]]; [[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples/EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]]; [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie/EVD E-F13 · Fine-tuned Ada did not generalize to Curie]]; [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie/EVD E-F14 · DetectGPT recognized humans but missed Curie]]; [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement/EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]; [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting/EVD E-F16 · Feature extraction improved on direct prompting]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-42b2-7f1a-b27b-bd194d43613d |
| `draftID` | V-V1 |
| `title` | Human labels could contain errors |
| `summary` | Human labels could contain errors. The date cutoff reduced the risk of including generated text in the human class but did not verify authorship. |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/cvt; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 5 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |

</details>
