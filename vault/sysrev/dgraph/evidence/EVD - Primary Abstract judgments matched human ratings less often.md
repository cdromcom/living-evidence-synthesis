---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Qwen3-Max checked 120 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence and matched human ratings more often on main-body items than on abstract items (accuracy 80.1% vs. 71.8%; 78.2% overall)."
evd_tier: primary
evd_tier_reason: "Reports overall and section-level PRISMA 2020 adherence evaluation accuracy of Qwen3-Max on the full 120-review dataset."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d53-0430-755a-8d5f-18069f05fc9e
draftID: E-F6
title: "Primary: Abstract judgments matched human ratings less often"
summary: "Primary: Abstract judgments matched human ratings less often. Across 120 rehabilitation reviews, Qwen3-Max matched human PRISMA ratings on 80.1% of main-text items versus 71.8% of abstract items (Section Item-level error profile, p. 9). Overall PRISMA accuracy was 78.2%; sensitivity was 95.1%, compared with 49.3% specificity (Section Item-level error profile, p. 9)."
source: "[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]"
citekey: kataokaLargeLanguageModels2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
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
page: "9"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.94
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M6-H0
tripod_llm_pct: 80pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]

## Evidence

Qwen3-Max checked 120 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence and matched human ratings more often on main-body items than on abstract items (accuracy 80.1% vs. 71.8%; 78.2% overall).

> "Main-body items achieved 80.1% accuracy, while abstract items showed 71.8% accuracy."<span class="cite" data-cite="Kataoka et al., 2025, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Kataoka et al., 2025, p. 9, Results, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-evd-E-F6-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level PRISMA 2020 checklist adherence (Yes/No; main-body and abstract items).
>
> **Outcome measured:** accuracy: overall accuracy = 78.2 % (PDF page 9); accuracy: overall sensitivity = 95.1 % (PDF page 9); accuracy: overall specificity = 49.3 % (PDF page 9); accuracy: main-body items accuracy = 80.1 % (PDF page 9); accuracy: abstract items accuracy = 71.8 % (PDF page 9).
>
> **Index test (AI system):** Alibaba Qwen3-Max (qwen/qwen3-max, temperature=0.0) with Markdown PRISMA 2020 checklist and JSON structured output.

### How?

> **Reference test:** PRISMA 2020 checklist adherence rated by two independent human investigators with third-reviewer adjudication.

### When?

> **Timeframe:** Evaluated September–November 2025; Tsuge et al. (2025).

### Who?

> **Population:** Complete Tsuge et al. rehabilitation dataset (n=120 systematic reviews; 68 CC-licensed, 52 non-licensed).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/kataokaLargeLanguageModels2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| sample size (SRs) | 120 | count | 9 |
| overall accuracy | 78.2 | % | 9 |
| overall sensitivity | 95.1 | % | 9 |
| overall specificity | 49.3 | % | 9 |
| main-body items accuracy | 80.1 | % | 9 |
| abstract items accuracy | 71.8 | % | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Only two specialties|CVT V-V1 - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.]]: The broader sample still does not establish performance in other specialties
- [[sysrev/dgraph/caveats/CVT - Human ratings can be inconsistent|CVT V-V2 - Human reference labels may still contain inconsistencies that affect measured model performance.]]: Human label inconsistencies may affect the estimates from the expanded sample
- [[sysrev/dgraph/caveats/CVT - Not reliable as a standalone check|CVT V-V3 - Model performance is not reliable enough to check PRISMA adherence without human oversight.]]: Performance on the expanded sample does not justify standalone use
- [[sysrev/dgraph/caveats/CVT - Wrongly credited items can hide omissions|CVT V-V4 - False positives make expert verification necessary before model judgments inform editorial or review decisions.]]: False positives in the expanded sample remain a reason to verify model judgments

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]: The expanded evaluation shows why even a model with high sensitivity still needs human oversight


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
| `aliases` | EVD - Qwen3-Max checked 120 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence and matched human ratings more often on main-body items than on abstract items (accuracy 80.1% vs. 71.8%; 78.2% overall). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports overall and section-level PRISMA 2020 adherence evaluation accuracy of Qwen3-Max on the full 120-review dataset. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them/CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d53-0430-755a-8d5f-18069f05fc9e |
| `draftID` | E-F6 |
| `title` | Primary: Abstract judgments matched human ratings less often |
| `summary` | Primary: Abstract judgments matched human ratings less often. Across 120 rehabilitation reviews, Qwen3-Max matched human PRISMA ratings on 80.1% of main-text items versus 71.8% of abstract items (Section Item-level error profile, p. 9). Overall PRISMA accuracy was 78.2%; sensitivity was 95.1%, compared with 49.3% specificity (Section Item-level error profile, p. 9). |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.94 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
