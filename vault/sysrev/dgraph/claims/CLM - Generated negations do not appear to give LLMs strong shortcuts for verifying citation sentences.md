---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e333-7a4e-86c9-27046e38df2b
draftID: C-C5
title: "Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences."
summary: "The authors interpret the lower scores without abstracts as evidence against strong shortcuts from generated negations. The tests show that abstracts helped, but do not rule out shortcuts."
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
check_detail_check: "pass (supported; by another model)"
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

Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Low F1-scores associated with citance-only settings indicate that negation generation did not introduce significant biases into the data that can be exploited by LLMs for claim verification."<span class="cite" data-cite="Alvarez et al., 2024, p. 272, Results">1</span>

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Secondary Zero-shot scores rise on the binary task|EVD E-F13 · Secondary: Zero-shot scores rise on the binary task]]: The zero-shot result with abstracts sets the comparison for the shortcut test
- [[sysrev/dgraph/evidence/EVD - Secondary Few-shot scores also rise without uncertain cases|EVD E-F14 · Secondary: Few-shot scores also rise without uncertain cases]]: The few-shot result with abstracts sets the comparison for the shortcut test
- [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers zero-shot scores|EVD E-F15 · Secondary: Withholding abstracts lowers zero-shot scores]]: The zero-shot score fell when only the citation sentence was available
- [[sysrev/dgraph/evidence/EVD - Secondary Withholding abstracts lowers few-shot scores|EVD E-F16 · Secondary: Withholding abstracts lowers few-shot scores]]: The few-shot score fell when only the citation sentence was available
- [[sysrev/dgraph/evidence/EVD - Secondary Perplexity does not distinguish generated negations|EVD E-F17 · Secondary: Perplexity does not distinguish generated negations]]: The perplexity test did not detect a difference between generated negations and original sentences

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]: The conclusion addresses whether verification scores reflect more than wording cues

### Caveats

> [!info] Caveats that apply to the evidence under this claim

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
| `aliases` | CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence/QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e333-7a4e-86c9-27046e38df2b |
| `draftID` | C-C5 |
| `title` | Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences. |
| `summary` | The authors interpret the lower scores without abstracts as evidence against strong shortcuts from generated negations. The tests show that abstracts helped, but do not rule out shortcuts. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 272 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |

</details>
