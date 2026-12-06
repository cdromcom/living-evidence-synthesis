---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT zero-shot checked 100 arXiv research reports per set against authorship labels and did better on held-out human reports than on ChatGPT-generated or paraphrased reports (accuracy: 89.0% vs. 0.0% and 3.0%)."
evd_tier: primary
evd_tier_reason: "Evaluates zero-shot ChatGPT with Input-Output prompting across all five test sets."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned|CLM C-C3a - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned detectors.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM-based detectors that extract features can outperform direct prompting, though not on every test set|CLM C-C3b - LLM-based detectors that extract features can outperform direct prompting, though not on every test set.]]"
  - "[[sysrev/dgraph/claims/CLM - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports|CLM C-C6 - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d39-286e-7b40-b408-8d59d311421b
draftID: E-F15
title: "Direct ChatGPT prompting rarely spotted machine involvement"
summary: "Direct ChatGPT prompting rarely spotted machine involvement. Primary: On 100 sampled reports per set, ChatGPT scored 89.0% on human-only reports versus 0.0% on ChatGPT-only reports and 3.0% on co-created reports (Table 3, p. 12). It scored 69.0% on the mixed test and 49.0% on GPT-3 reports (Table 3, p. 12)."
source: "[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]"
citekey: abdallaBenchmarkDatasetDistinguish2023
run_id: 2026-12-05_o1b-m3
tags:
  - "dg/evd"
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
  - "task/plagiarism-and-ai-generated-text-detection"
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
check_detail_check: "minor (partly, supported, supported, supported; by another model)"
check_decision_model_score: 0.77
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 74pct
taskType: "Plagiarism and AI-generated text detection"
---

## Source

[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]

## Evidence

ChatGPT zero-shot checked 100 arXiv research reports per set against authorship labels and did better on held-out human reports than on ChatGPT-generated or paraphrased reports (accuracy: 89.0% vs. 0.0% and 3.0%).

> "ChatGPT-IO (our) (*) - 69.0% 49.0% 89.0% 0.0% 3.0%"<span class="cite" data-cite="Abdalla et al., 2023, p. 12, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Abdalla et al., 2023, p. 12, Results, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-evd-E-F15-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 12
> **Caption:** Table 3 of Abdalla et al. 2023, the table that the numbers come from.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-src-table3-p12.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Whether a scientific paper's abstract, introduction, and conclusion are human-written or machine-generated/co-created..
>
> **Outcome measured:** accuracy: Accuracy = 69.0 % (PDF page 12); accuracy: Accuracy = 49.0 % (PDF page 12); accuracy: Accuracy = 89.0 % (PDF page 12); accuracy: Accuracy = 0.0 % (PDF page 12); accuracy: Accuracy = 3.0 % (PDF page 12).
>
> **Index test (AI system):** OpenAI gpt-3.5-turbo-0613 (temperature 0.7, no fine-tuning) with Input-Output (IO) prompting returning prediction then explanation..

### How?

> **Reference test:** Ground-truth authorship labels (human-written arXiv papers versus machine-generated or ChatGPT-paraphrased papers)..

### When?

> **Timeframe:** arXiv papers up to Nov 2022; gpt-3.5-turbo-0613 (June 2023); ChatGPT fake papers from Dec 2022 release..

### Who?

> **Population:** Randomly sampled subsets of 100 arXiv papers each from five test sets: TEST, OOD-GPT3, OOD-REAL, TECG, and TEST-CC..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size per test set | 100 | papers | 12 |
| TEST accuracy | 69.0 | % | 12 |
| OOD-GPT3 accuracy | 49.0 | % | 12 |
| OOD-REAL accuracy | 89.0 | % | 12 |
| TECG accuracy | 0.0 | % | 12 |
| TEST-CC accuracy | 3.0 | % | 12 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Human labels could contain errors|CVT V-V1 - Some arXiv reports published by November 2022 may have contained machine-generated text despite being labeled human-written.]]: The ChatGPT accuracy estimates assume the sampled human-labeled reports were human-written
- [[sysrev/dgraph/caveats/CVT - Prompted and feature-based tests used samples|CVT V-V3 - API limits restricted ChatGPT prompting and its feature-based detector to 100 sampled research reports per test set.]]: Direct ChatGPT prompting was evaluated on samples rather than the full test sets
- [[sysrev/dgraph/caveats/CVT - The benchmark did not cover full reports|CVT V-V4 - PDF parsing and computing constraints restricted the benchmark to abstracts, introductions, and conclusions rather than full reports.]]: The direct ChatGPT prompts classified selected sections rather than full reports
- [[sysrev/dgraph/caveats/CVT - Benchmark results may not transfer|CVT V-V6 - Potential dataset bias limits how far detection results generalize beyond the benchmark.]]: Prompt comparisons can still depend on which kinds of reports the benchmark includes

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned|CLM C-C3a - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned detectors.]]: Direct ChatGPT prompting provides a second baseline without task-specific fine-tuning
- [[sysrev/dgraph/claims/CLM - LLM-based detectors that extract features can outperform direct prompting, though not on every test set|CLM C-C3b - LLM-based detectors that extract features can outperform direct prompting, though not on every test set.]]: Direct ChatGPT prompting provides the baseline for the feature-based comparison
- [[sysrev/dgraph/claims/CLM - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports|CLM C-C6 - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports.]]: Direct ChatGPT detection varies substantially across test sets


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
| `aliases` | EVD - ChatGPT zero-shot checked 100 arXiv research reports per set against authorship labels and did better on held-out human reports than on ChatGPT-generated or paraphrased reports (accuracy: 89.0% vs. 0.0% and 3.0%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates zero-shot ChatGPT with Input-Output prompting across all five test sets. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned/CLM C-C3a - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned detectors.]]; [[sysrev/dgraph/claims/CLM - LLM-based detectors that extract features can outperform direct prompting, though not on every test set/CLM C-C3b - LLM-based detectors that extract features can outperform direct prompting, though not on every test set.]]; [[sysrev/dgraph/claims/CLM - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports/CLM C-C6 - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-286e-7b40-b408-8d59d311421b |
| `draftID` | E-F15 |
| `title` | Direct ChatGPT prompting rarely spotted machine involvement |
| `summary` | Direct ChatGPT prompting rarely spotted machine involvement. Primary: On 100 sampled reports per set, ChatGPT scored 89.0% on human-only reports versus 0.0% on ChatGPT-only reports and 3.0% on co-created reports (Table 3, p. 12). It scored 69.0% on the mixed test and 49.0% on GPT-3 reports (Table 3, p. 12). |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/evd; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/plagiarism-and-ai-generated-text-detection |
| `page` | 12 |
| `check_detail_check` | minor (partly, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.77 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Plagiarism and AI-generated text detection |

</details>
