---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can detectors distinguish human-written from machine-generated research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d39-3116-76b6-ada7-06bd139ad641
draftID: Q-Q1
title: "How accurately can detectors distinguish human-written from machine-generated research reports?"
source: "[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]"
citekey: abdallaBenchmarkDatasetDistinguish2023
run_id: 2026-12-05_o1b-m3
tags:
  - "dg/que"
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
page: "1"
check_writing_rules: "flagged: no_emdash"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 74pct
summary: "How accurately can detectors distinguish human-written from machine-generated research reports?"
que_tier: primary
que_tier_reason: "Measures how accurately detectors separate human-written from machine-generated research reports. The task is authorship detection, not a judgement of quality, validity or correctness (D). It fills no cell of the overarching question, because the AI is not assessing research quality. It is outside scope as another use of AI, and no primary question exists for it to support."
taskType: "Plagiarism and AI-generated text detection"
---

## Question

How accurately can detectors distinguish human-written from machine-generated research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We also experiment with several types of classifiers—linguistic-based and transformer-based—for detecting the authorship of scientific text."<span class="cite" data-cite="Abdalla et al., 2023, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Abdalla et al., 2023, p. 1, Abstract, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar|CLM C-C1 - Authorship detectors perform well on research reports like those they trained on but lose accuracy on unfamiliar reports.]]: The claim identifies when detectors distinguish human-written and generated research reports accurately
    - [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]] (supports): The logistic regression baseline contributes a comparison of familiar and unfamiliar reports
    - [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]] (supports): The random forest baseline contributes a comparison of familiar and unfamiliar reports
    - [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]] (supports): The Galactica result tests whether the in-domain advantage extends to a transformer detector
    - [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]] (refutes): The RoBERTa result tests whether the same pattern holds for a fine-tuned detector
    - [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]] (supports): The fine-tuned GPT-3 result adds another language model to the domain comparison

- [[sysrev/dgraph/claims/CLM - LLM-based detectors that extract features can outperform direct prompting, though not on every test set|CLM C-C3b - LLM-based detectors that extract features can outperform direct prompting, though not on every test set.]]: The claim identifies a way to improve machine-authorship detection accuracy
    - [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]] (supports): Direct ChatGPT prompting provides the baseline for the feature-based comparison
    - [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]] (supports): The feature-based result shows gains over direct prompting, with an exception on the human-only set

- [[sysrev/dgraph/claims/CLM - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports|CLM C-C6 - Authorship detectors can work well on familiar research reports without generalizing well to unfamiliar reports.]]: The claim qualifies strong detection accuracy by the kind of report being tested
    - [[sysrev/dgraph/evidence/EVD - Logistic regression struggled with unfamiliar writing|EVD E-F1 · Logistic regression struggled with unfamiliar writing]] (supports): Base logistic regression shows that high in-domain accuracy need not transfer to unseen generated reports
    - [[sysrev/dgraph/evidence/EVD - GPT-3 examples improved logistic regression detection|EVD E-F2 · GPT-3 examples improved logistic regression detection]] (supports): Augmented logistic regression shows that exposure to one generator need not solve co-created detection
    - [[sysrev/dgraph/evidence/EVD - Logistic regression missed most unseen outputs|EVD E-F3 · Logistic regression missed most unseen outputs]] (supports): Removing ChatGPT examples tests how well logistic regression transfers to reports from an unseen generator
    - [[sysrev/dgraph/evidence/EVD - Random forest recognized familiar generated reports|EVD E-F4 · Random forest recognized familiar generated reports]] (supports): The base random forest compares a strong in-domain result with weaker out-of-domain results
    - [[sysrev/dgraph/evidence/EVD - GPT-3 examples helped random forest unevenly|EVD E-F5 · GPT-3 examples helped random forest unevenly]] (supports): The augmented random forest shows that strong performance on some generated sets does not carry over to all sets
    - [[sysrev/dgraph/evidence/EVD - Random forest transferred poorly without ChatGPT examples|EVD E-F6 · Random forest transferred poorly without ChatGPT examples]] (supports): The random forest without ChatGPT examples tests transfer to generated reports absent from training
    - [[sysrev/dgraph/evidence/EVD - Galactica performed best on the mixed test|EVD E-F7 · Galactica performed best on the mixed test]] (supports): The base Galactica model contributes an in-domain and out-of-domain comparison
    - [[sysrev/dgraph/evidence/EVD - Adding GPT-3 examples helped Galactica detect them|EVD E-F8 · Adding GPT-3 examples helped Galactica detect them]] (supports): The augmented Galactica a result tests whether training on more generated text improves transfer across sets
    - [[sysrev/dgraph/evidence/EVD - Galactica missed most co-created research reports|EVD E-F9 · Galactica missed most co-created research reports]] (supports): The Galactica run without ChatGPT examples tests sensitivity to changes in training coverage
    - [[sysrev/dgraph/evidence/EVD - RoBERTa favored ChatGPT detection over human recognition|EVD E-F10 · RoBERTa favored ChatGPT detection over human recognition]] (supports): The base RoBERTa result compares matched reports with reports from unfamiliar sources
    - [[sysrev/dgraph/evidence/EVD - RoBERTa caught more edits but flagged humans|EVD E-F11 · RoBERTa caught more edits but flagged humans]] (supports): The augmented RoBERTa model's strong generated-set results coexist with weak human-only accuracy
    - [[sysrev/dgraph/evidence/EVD - RoBERTa recognized more human reports without ChatGPT examples|EVD E-F12 · RoBERTa recognized more human reports without ChatGPT examples]] (supports): The RoBERTa run without ChatGPT examples adds a comparison under narrower training coverage
    - [[sysrev/dgraph/evidence/EVD - Fine-tuned Ada did not generalize to Curie|EVD E-F13 · Fine-tuned Ada did not generalize to Curie]] (supports): The fine-tuned GPT-3 model extends the comparison of matched and unfamiliar reports to another detector
    - [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie|EVD E-F14 · DetectGPT recognized humans but missed Curie]] (supports): DetectGPT contributes a zero-shot comparison across test sets
    - [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]] (supports): Direct ChatGPT detection varies substantially across test sets
    - [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]] (supports): Feature-based detection improves some test results without making performance uniform across sets

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned|CLM C-C3a - Detectors without task-specific fine-tuning identify machine-generated research reports less accurately than fine-tuned detectors.]]: The claim identifies an accuracy gap in machine-authorship detection
    - [[sysrev/dgraph/evidence/EVD - DetectGPT recognized humans but missed Curie|EVD E-F14 · DetectGPT recognized humans but missed Curie]] (supports): DetectGPT provides one baseline without task-specific fine-tuning
    - [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]] (supports): Direct ChatGPT prompting provides a second baseline without task-specific fine-tuning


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
| `aliases` | QUE - How accurately can detectors distinguish human-written from machine-generated research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-3116-76b6-ada7-06bd139ad641 |
| `draftID` | Q-Q1 |
| `title` | How accurately can detectors distinguish human-written from machine-generated research reports? |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/que; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/plagiarism-and-ai-generated-text-detection |
| `page` | 1 |
| `check_writing_rules` | flagged: no_emdash |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |
| `summary` | How accurately can detectors distinguish human-written from machine-generated research reports? |
| `que_tier` | primary |
| `que_tier_reason` | Measures how accurately detectors separate human-written from machine-generated research reports. The task is authorship detection, not a judgement of quality, validity or correctness (D). It fills no cell of the overarching question, because the AI is not assessing research quality. It is outside scope as another use of AI, and no primary question exists for it to support. |
| `taskType` | Plagiarism and AI-generated text detection |

</details>
