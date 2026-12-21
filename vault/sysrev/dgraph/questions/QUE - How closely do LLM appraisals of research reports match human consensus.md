---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How closely do LLM appraisals of research reports match human consensus?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f7c-7e7d-86aa-1edd04847795
draftID: Q-Q1
title: "How closely do LLM appraisals of research reports match human consensus?"
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/prompt-engineering/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "1"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How closely do LLM appraisals of research reports match human consensus?"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
que_tier: primary
que_tier_reason: "accuracy of LLMs on appraisal against human consensus"
answers_RQ: "P, I, O"
taskType: "Risk-of-bias and critical appraisal"
---

## Question

How closely do LLM appraisals of research reports match human consensus?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "The objective was to quantify the agreement of LLMs with human consensus in appraisal of scientific reporting (Preferred Reporting Items for Systematic reviews and Meta-Analyses [PRISMA]) and methodological rigor (A MeaSurement Tool to Assess systematic Reviews [AMSTAR]) of systematic reviews and design of clinical trials (PRagmatic Explanatory Continuum Indicator Summary 2 [PRECIS-2]) and to identify areas where collaboration between humans and artificial intelligence (AI) would outperform the traditional consensus process of human raters in efficiency."<span class="cite" data-cite="Woelfle et al., 2024, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Woelfle et al., 2024, p. 1, Abstract, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

#### LLM-alone accuracy

- [[sysrev/dgraph/claims/CLM - LLMs alone appraise reporting quality less accurately than human raters|CLM C-C1a - LLMs alone appraise reporting quality less accurately than human raters.]]
    - [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]

- [[sysrev/dgraph/claims/CLM - LLMs alone appraise review methodology less accurately than human raters|CLM C-C1b - LLMs alone appraise review methodology less accurately than human raters.]]
    - [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods|EVD E-F2 · Models trailed humans on review methods]]

- [[sysrev/dgraph/claims/CLM - LLMs alone are too inaccurate to appraise trial pragmatism|CLM C-C1c - LLMs alone are too inaccurate to appraise trial pragmatism.]]
    - [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]
    - [[sysrev/dgraph/evidence/EVD - Humans agreed least with each other on pragmatism|EVD E-F12 · Humans agreed least with each other on pragmatism]]

#### Model and input factors

- [[sysrev/dgraph/claims/CLM - Page-image input gives LLMs only a modest advantage in evidence appraisal|CLM C-C5 - Page-image input gives LLMs only a modest advantage in evidence appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Claude led on average, not everywhere|EVD E-F4 · Claude led on average, not everywhere]]

- [[sysrev/dgraph/claims/CLM - Newer and larger LLMs do not always appraise evidence more accurately than older or smaller models|CLM C-C2 - Newer and larger LLMs do not always appraise evidence more accurately than older or smaller models.]]
    - [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]
    - [[sysrev/dgraph/evidence/EVD - Claude led on average, not everywhere|EVD E-F4 · Claude led on average, not everywhere]]

#### Combination and quote fidelity

- [[sysrev/dgraph/claims/CLM - Combined LLM ratings match human accuracy only when most items are deferred to humans|CLM C-C3 - Combined LLM ratings match human accuracy only when most items are deferred to humans.]]
    - [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]
    - [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back|EVD E-F6 · Stricter agreement sent most methods items back]]
    - [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use|EVD E-F7 · Unanimity left few pragmatism ratings to use]]

- [[sysrev/dgraph/evidence/EVD - Quotes closely matched source wording overall|EVD E-F18 · Quotes closely matched source wording overall]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How closely do LLM appraisals of research reports match human consensus? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f7c-7e7d-86aa-1edd04847795 |
| `draftID` | Q-Q1 |
| `title` | How closely do LLM appraisals of research reports match human consensus? |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/que; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 1 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How closely do LLM appraisals of research reports match human consensus? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `que_tier` | primary |
| `que_tier_reason` | accuracy of LLMs on appraisal against human consensus |
| `answers_RQ` | P, I, O |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
