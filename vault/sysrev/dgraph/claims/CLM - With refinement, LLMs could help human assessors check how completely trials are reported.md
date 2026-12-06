---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - With refinement, LLMs could help human assessors check how completely trials are reported."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q4 - How accurately can LLMs judge whether randomized trial reports include the details their guidelines require]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d51-0e7b-715a-90f5-41cc6a7c5f22
draftID: C-C5
title: "With refinement, LLMs could help human assessors check how completely trials are reported."
summary: "The small second-assessor test suggests that a refined system could support human reviewers. It does not show that the system can replace a second expert."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]"
citekey: jiangSPIRITCONSORTELMElementLevelAnnotated2026
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/clm"
  - "paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "22"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L6-M4-H1
tripod_llm_pct: 77pct
---

## Claim

With refinement, LLMs could help human assessors check how completely trials are reported.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Although still below inter-annotator agreement on this set (0.841), these results suggest that, with some refinement, the automated approach could effectively support semi-automated assessment workflows."<span class="cite" data-cite="Jiang et al., 2026, p. 22, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 22
> **Caption:** The quote from Jiang et al., 2026, p. 22, Discussion, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Automated retrieval fell short of expert agreement|EVD E-F20 · Automated retrieval fell short of expert agreement]]: The automated model showed agreement with consensus but fell short of independent expert agreement
- [[sysrev/dgraph/evidence/EVD - Expert passages narrowed the second-assessor gap|EVD E-F21 · Expert passages narrowed the second-assessor gap]]: Expert-selected text improved the model's agreement with the reconciled labels

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]: It interprets model accuracy in terms of a possible supporting role for guideline checks
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q4 - How accurately can LLMs judge whether randomized trial reports include the details their guidelines require]]: It considers what the agreement with trial-report experts means for using a model as a second assessor

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Humans and the model saw different evidence|CVT V-V8 - In the second-assessor test, humans received expert-selected sentences while the automated model received retrieved snippets.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/331781596bc2.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/8049440dd411.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:04 | `adjudicate-v2.md` (not in a git repository) | `responses/1ec8190877dd.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/6e56c6e50ebc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a7dfe536a8e0.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/c30ccf86dced.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/57bb974fd581.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/e9145a834617.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/7684eed556b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/93dfc5c02ac1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/ed64c9f62428.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/35f772a8b06f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/27c5559fb3bb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/6f7d2462d488.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/d347a0420194.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ce6c7e600827.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/48e4da0f9e5d.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/4b2ff321ddeb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o4-h1b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - With refinement, LLMs could help human assessors check how completely trials are reported. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q4 - How accurately can LLMs judge whether randomized trial reports include the details their guidelines require]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d51-0e7b-715a-90f5-41cc6a7c5f22 |
| `draftID` | C-C5 |
| `title` | With refinement, LLMs could help human assessors check how completely trials are reported. |
| `summary` | The small second-assessor test suggests that a refined system could support human reviewers. It does not show that the system can replace a second expert. |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 22 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |

</details>
