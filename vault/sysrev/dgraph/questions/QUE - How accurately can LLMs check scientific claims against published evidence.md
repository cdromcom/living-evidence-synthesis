---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can LLMs check scientific claims against published evidence?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e108-7da2-8809-3c2afa156fcd
draftID: Q-Q1
title: "How accurately can LLMs check scientific claims against published evidence?"
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
  - "paper/alvarezZeroShotScientificClaim2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "269"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
summary: "How accurately can LLMs check scientific claims against published evidence?"
que_tier: primary
que_tier_reason: "Measures LLM accuracy at verifying scientific claims against published evidence. Verifying claims is a correctness judgement (D) on research outputs (P), measured as accuracy (O) against a labelled reference set (R). An answer fills the cells of the overarching question directly."
answers_RQ: "P, I, D, O"
taskType: "Claim verification and conclusion judging"
---

## Question

How accurately can LLMs check scientific claims against published evidence?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "In this work, we investigate whether zero-shot scientific claim verification could be enabled using large language models (LLMs) and distant supervision examples taken directly from citation texts."<span class="cite" data-cite="Alvarez et al., 2024, p. 269, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 269
> **Caption:** The quote from Alvarez et al., 2024, p. 269, Abstract, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims|CLM C-C1 - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims.]]: The conclusion compares prompted claim verification with a supervised reference model
    - [[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification|EVD E-F6 · Primary: Citation examples improve SciFact claim verification]] (supports): The citation-example prompt provides the few-shot result on the claim verification benchmark
    - [[sysrev/dgraph/evidence/EVD - Secondary Supervised baseline leads on SciFact|EVD E-F12 · Secondary: Supervised baseline leads on SciFact]] (supports): The supervised result provides the fine-tuned comparison on the same benchmark

- [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]: The conclusion identifies a source of examples for checking scientific claims against evidence
    - [[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification|EVD E-F1 · Primary: Zero-shot leads three-way citation verification]] (supports): Zero-shot verification shows that the resulting citation pairs support a workable benchmark
    - [[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification|EVD E-F6 · Primary: Citation examples improve SciFact claim verification]] (supports): The claim verification result shows that citation pairs can serve as useful prompt examples
    - [[sysrev/dgraph/evidence/EVD - Primary Expert-written examples score slightly higher|EVD E-F7 · Primary: Expert-written examples score slightly higher]] (supports): The comparison with claim examples helps assess whether citation examples can substitute for them
    - [[sysrev/dgraph/evidence/EVD - Secondary Supervised baseline leads on SciFact|EVD E-F12 · Secondary: Supervised baseline leads on SciFact]] (refutes): The supervised result provides a benchmark based on manually curated claim and evidence pairs
    - [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers zero-shot scores|EVD E-F15 · Secondary: Withholding abstracts lowers zero-shot scores]] (supports): The zero-shot score drop without abstracts shows that verification benefited from the evidence text
    - [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers few-shot scores|EVD E-F16 · Secondary: Withholding abstracts lowers few-shot scores]] (supports): The few-shot score drop without abstracts shows that verification benefited from the evidence text
    - [[sysrev/dgraph/evidence/EVD - Secondary Perplexity does not distinguish generated negations|EVD E-F17 · Secondary: Perplexity does not distinguish generated negations]] (supports): The perplexity test did not detect a wording difference between originals and generated negations

- [[sysrev/dgraph/claims/CLM - LLMs can check citation sentences against evidence without rewriting them as single claims|CLM C-C3 - LLMs can check citation sentences against evidence without rewriting them as single claims.]]: The conclusion identifies a form of scientific claim that LLMs can check directly
    - [[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification|EVD E-F1 · Primary: Zero-shot leads three-way citation verification]] (supports): The zero-shot test checks citation sentences against abstracts without rewriting them
    - [[sysrev/dgraph/evidence/EVD - Primary Citation examples lower citation verification scores|EVD E-F2 · Primary: Citation examples lower citation verification scores]] (supports): The few-shot test checks citation sentences against abstracts without rewriting them
    - [[sysrev/dgraph/evidence/EVD - Secondary Supervised baseline trails on micro-F1|EVD E-F5 · Secondary: Supervised baseline trails on micro-F1]] (supports): The supervised baseline gives context for how well prompted verification handles citation sentences

- [[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences|CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]]: The conclusion addresses whether verification scores reflect more than wording cues
    - [[sysrev/dgraph/evidence/EVD - Secondary Zero-shot scores rise on the binary task|EVD E-F13 · Secondary: Zero-shot scores rise on the binary task]] (supports): The zero-shot result with abstracts sets the comparison for the shortcut test
    - [[sysrev/dgraph/evidence/EVD - Secondary Few-shot scores also rise without uncertain cases|EVD E-F14 · Secondary: Few-shot scores also rise without uncertain cases]] (supports): The few-shot result with abstracts sets the comparison for the shortcut test
    - [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers zero-shot scores|EVD E-F15 · Secondary: Withholding abstracts lowers zero-shot scores]] (supports): The zero-shot score fell when only the citation sentence was available
    - [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers few-shot scores|EVD E-F16 · Secondary: Withholding abstracts lowers few-shot scores]] (supports): The few-shot score fell when only the citation sentence was available
    - [[sysrev/dgraph/evidence/EVD - Secondary Perplexity does not distinguish generated negations|EVD E-F17 · Secondary: Perplexity does not distinguish generated negations]] (supports): The perplexity test did not detect a difference between generated negations and original sentences

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded. No claim of this paper refutes this question.


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/1c8b37375963.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/82809238afca.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/a2a0bbe1a2e1.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/af907dd66ffb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/98f91d8f63b8.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/40885b5af212.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/636af01a4e4c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/2f5dbce1313c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d618c2db6155.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/2f705800d799.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/31df69b4c123.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e25f5c2d778d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/2fa056a43b4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/03d8783b4632.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How accurately can LLMs check scientific claims against published evidence? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e108-7da2-8809-3c2afa156fcd |
| `draftID` | Q-Q1 |
| `title` | How accurately can LLMs check scientific claims against published evidence? |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 269 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |
| `summary` | How accurately can LLMs check scientific claims against published evidence? |
| `que_tier` | primary |
| `que_tier_reason` | Measures LLM accuracy at verifying scientific claims against published evidence. Verifying claims is a correctness judgement (D) on research outputs (P), measured as accuracy (O) against a labelled reference set (R). An answer fills the cells of the overarching question directly. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Claim verification and conclusion judging |

</details>
