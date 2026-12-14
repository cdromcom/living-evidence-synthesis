---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d53-0a2e-7401-be31-b7c3f0c8d526
draftID: Q-Q1
title: "How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats?"
source: "[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]"
citekey: kataokaLargeLanguageModels2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/que"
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
  - "task/reporting-guideline-adherence-and-misreporting"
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
page: "2"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M6-H0
tripod_llm_pct: 80pct
summary: "How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats?"
que_tier: primary
que_tier_reason: "Measures LLM accuracy in checking reporting-guideline adherence of research reports under different checklist formats. This fills P (research reports), I (LLMs), D (guideline adherence checking) and O (accuracy), and the checklist format is part of the prompt/index test specification. It is a direct accuracy question for the overarching RQ."
answers_RQ: "P, I, D, O"
taskType: "Reporting-guideline adherence and misreporting"
---

## Question

How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "To address the lack of shareable benchmarks, we constructed a copyright-aware benchmark of 108 Creative Commons-licensed systematic reviews and evaluated ten large language models (LLMs) across five input formats."<span class="cite" data-cite="Kataoka et al., 2025, p. 2, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Kataoka et al., 2025, p. 2, Abstract, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs check reporting adherence more accurately with a structured checklist than with the report alone|CLM C-C1a - LLMs check reporting adherence more accurately with a structured checklist than with the report alone.]]: The claim identifies a way to improve accuracy when checking reporting adherence
    - [[sysrev/dgraph/evidence/EVD - Primary Checklists improved agreement with human ratings|EVD E-F1 · Primary: Checklists improved agreement with human ratings]] (supports): The comparison with manuscript-only input tests whether checklist guidance improves adherence judgments
    - [[sysrev/dgraph/evidence/EVD - Primary No checklist format clearly outperformed another|EVD E-F2 · Primary: No checklist format clearly outperformed another]] (supports): The format comparison includes a control without checklist guidance

- [[sysrev/dgraph/claims/CLM - LLMs check reporting adherence with similar accuracy across structured checklist formats|CLM C-C1b - LLMs check reporting adherence with similar accuracy across structured checklist formats.]]: The claim says that adherence checks were similarly accurate across the tested checklist formats
    - [[sysrev/dgraph/evidence/EVD - Primary Checklists improved agreement with human ratings|EVD E-F1 · Primary: Checklists improved agreement with human ratings]] (supports): The input comparisons put differences among formats in context alongside the no-checklist control
    - [[sysrev/dgraph/evidence/EVD - Primary No checklist format clearly outperformed another|EVD E-F2 · Primary: No checklist format clearly outperformed another]] (supports): The checklist format comparison directly tests whether representation changes accuracy

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded. No claim of this paper refutes this question.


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
| `aliases` | QUE - How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d53-0a2e-7401-be31-b7c3f0c8d526 |
| `draftID` | Q-Q1 |
| `title` | How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats? |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/que; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |
| `summary` | How accurately can LLMs check whether research reports follow reporting guidelines when given different checklist formats? |
| `que_tier` | primary |
| `que_tier_reason` | Measures LLM accuracy in checking reporting-guideline adherence of research reports under different checklist formats. This fills P (research reports), I (LLMs), D (guideline adherence checking) and O (accuracy), and the checklist format is part of the prompt/index test specification. It is a direct accuracy question for the overarching RQ. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
