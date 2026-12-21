---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e222-755b-80d7-ec4a98859e1b
draftID: C-C2
title: "Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data."
summary: "Citation sentences and generated counterexamples may reduce the need to write verification examples by hand. The study did not show that the dataset could be built without expert labels."
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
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
page: "272"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
---

## Claim

Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Thus, using citation sentences directly as noisy labeled data and prompting LLMs to produce small numbers of negations and counter-examples can serve as a potential alternative to manual data curation."<span class="cite" data-cite="Alvarez et al., 2024, p. 272, Discussion &amp; Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 272
> **Caption:** The quote from Alvarez et al., 2024, p. 272, Discussion & Conclusion, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-clm-C-C2-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

#### Prompting and examples

- [[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification|EVD E-F1 · Primary: Zero-shot leads three-way citation verification]]: Zero-shot verification shows that the resulting citation pairs support a workable benchmark

- [[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification|EVD E-F6 · Primary: Citation examples improve SciFact claim verification]]: The claim verification result shows that citation pairs can serve as useful prompt examples

- [[sysrev/dgraph/evidence/EVD - Primary Expert-written examples score slightly higher|EVD E-F7 · Primary: Expert-written examples score slightly higher]]: The comparison with claim examples helps assess whether citation examples can substitute for them

#### Ablation and diagnostics

- [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers zero-shot scores|EVD E-F15 · Secondary: Withholding abstracts lowers zero-shot scores]]: The zero-shot score drop without abstracts shows that verification benefited from the evidence text

- [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers few-shot scores|EVD E-F16 · Secondary: Withholding abstracts lowers few-shot scores]]: The few-shot score drop without abstracts shows that verification benefited from the evidence text

- [[sysrev/dgraph/evidence/EVD - Secondary Perplexity does not distinguish generated negations|EVD E-F17 · Secondary: Perplexity does not distinguish generated negations]]: The perplexity test did not detect a wording difference between originals and generated negations

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Secondary Supervised baseline leads on SciFact|EVD E-F12 · Secondary: Supervised baseline leads on SciFact]]: The supervised result provides a benchmark based on manually curated claim and evidence pairs

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]: The conclusion identifies a source of examples for checking scientific claims against evidence

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Prompt wording matters|CVT V-V1 - Small changes to prompt wording could substantially change verification performance.]]
- [[sysrev/dgraph/caveats/CVT - Complex sentences remain difficult|CVT V-V2 - Even the best prompts did not prevent errors on some naturally occurring citation sentences with complex structure.]]
- [[sysrev/dgraph/caveats/CVT - Explanations went unevaluated|CVT V-V4 - The study did not assess whether models could explain their claim verification decisions.]]
- [[sysrev/dgraph/caveats/CVT - One biomedical data source|CVT V-V5 - The study tested verification only on biomedical material from SciFact and its derived citation dataset.]]
- [[sysrev/dgraph/caveats/CVT - The negation generator was retired|CVT V-V6 - The retirement of text-davinci-003 makes the SCitance negation generation step harder to reproduce.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence/QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e222-755b-80d7-ec4a98859e1b |
| `draftID` | C-C2 |
| `title` | Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data. |
| `summary` | Citation sentences and generated counterexamples may reduce the need to write verification examples by hand. The study did not show that the dataset could be built without expert labels. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 272 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |

</details>
