---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can mistakenly credit research reports with describing methods they did not report."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately do LLMs check individual reporting checklist items|QUE Q-Q5 - How accurately do LLMs check individual reporting checklist items]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d53-1c6f-7156-89d8-958bfb7c8896
draftID: C-C3b
title: "LLMs can mistakenly credit research reports with describing methods they did not report."
summary: "The same analysis showed that a model can credit methodological details that human reviewers judge unreported."
source: "[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]"
citekey: kataokaLargeLanguageModels2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/clm"
  - "paper/kataokaLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/3"
  - "tripod-llm/compliance/high"
page: "18"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M6-H0
tripod_llm_pct: 80pct
---

## Claim

LLMs can mistakenly credit research reports with describing methods they did not report.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "false positives distributed across methodological detail items including process descriptions and analysis methods."<span class="cite" data-cite="Kataoka et al., 2025, p. 18, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 18
> **Caption:** The quote from Kataoka et al., 2025, p. 18, Discussion, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-clm-C-C3b-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Primary The model credited unreported methods|EVD E-F8 · Primary: The model credited unreported methods]]: The item-level analysis shows false positives across several types of methodological detail

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately do LLMs check individual reporting checklist items|QUE Q-Q5 - How accurately do LLMs check individual reporting checklist items]]: The claim identifies the types of checklist items that models tend to credit when they are missing

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Only two specialties|CVT V-V1 - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.]]
- [[sysrev/dgraph/caveats/CVT - Human ratings can be inconsistent|CVT V-V2 - Human reference labels may still contain inconsistencies that affect measured model performance.]]
- [[sysrev/dgraph/caveats/CVT - Wrongly credited items can hide omissions|CVT V-V4 - False positives make expert verification necessary before model judgments inform editorial or review decisions.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/122632007b50.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/e1c2d365ae40.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/bac6703cffa2.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/cdb88ab767ee.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/2ee08eb6e813.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/84f920ffb856.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/5e866da654ce.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/1aa9c51e794f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/497fe5f9dd97.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/6b06ae0374b8.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:09 | `caption-verify-v1.md` (not in a git repository) | `responses/29b636750b00.txt` |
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
| `aliases` | CLM - LLMs can mistakenly credit research reports with describing methods they did not report. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately do LLMs check individual reporting checklist items/QUE Q-Q5 - How accurately do LLMs check individual reporting checklist items]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d53-1c6f-7156-89d8-958bfb7c8896 |
| `draftID` | C-C3b |
| `title` | LLMs can mistakenly credit research reports with describing methods they did not report. |
| `summary` | The same analysis showed that a model can credit methodological details that human reviewers judge unreported. |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 18 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |

</details>
