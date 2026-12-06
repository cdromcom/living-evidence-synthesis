---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Qwen3-Max checked 120 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence and missed protocol amendments more often than data availability when humans rated the items as reported (false negatives 86.2% vs. 60.4%)."
evd_tier: primary
evd_tier_reason: "Characterizes item-level false-negative error rates across individual PRISMA 2020 checklist items."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs often miss reported details such as funding sources and data availability|CLM C-C3a - LLMs often miss reported details such as funding sources and data availability.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d53-0439-725d-a49f-4adee164942a
draftID: E-F7
title: "Primary: The model missed reported protocol amendments"
summary: "Primary: The model missed reported protocol amendments. Among items humans rated as reported, Qwen3-Max missed protocol amendments in 50 of 58 cases (86.2%), versus 55 of 91 for data availability (60.4%) (Table 4a, p. 11). It missed reported search strategies in 33 of 62 cases (53.2%), versus 3 of 7 for abstract funding (42.9%) (Table 4a, p. 11)."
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
page: "11"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.93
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

Qwen3-Max checked 120 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence and missed protocol amendments more often than data availability when humans rated the items as reported (false negatives 86.2% vs. 60.4%).

> "main 24c (Registration and protocol – amendments) 8 50 58 86.2%"<span class="cite" data-cite="Kataoka et al., 2025, p. 11, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 11
> **Caption:** The quote from Kataoka et al., 2025, p. 11, Results, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-evd-E-F7-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Item-level false-negative misclassification of PRISMA 2020 checklist adherence.
>
> **Outcome measured:** accuracy: FN proportion (main 24c: Registration and protocol – amendments) = 86.2 % (PDF page 11); accuracy: FN proportion (main 27: Availability of data) = 60.4 % (PDF page 11); accuracy: FN proportion (main 7: Search strategy) = 53.2 % (PDF page 11); accuracy: FN proportion (abstract item 11: Funding) = 42.9 % (PDF page 11); accuracy: FN proportion (main 24b: Registration and protocol – access) = 20.0 % (PDF page 11); accuracy: FN proportion (main 18: Risk-of-bias in studies, lowest non-zero) = 0.8 % (PDF page 13).
>
> **Index test (AI system):** Alibaba Qwen3-Max (qwen/qwen3-max, temperature=0.0) with Markdown PRISMA 2020 checklist and JSON structured output.

### How?

> **Reference test:** PRISMA 2020 checklist adherence rated by two independent human investigators with third-reviewer adjudication.

### When?

> **Timeframe:** Evaluated September–November 2025; Tsuge et al. (2025).

### Who?

> **Population:** Complete Tsuge et al. rehabilitation dataset (n=120 systematic reviews).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/kataokaLargeLanguageModels2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| sample size (SRs) | 120 | count | 9 |
| number of highest FN-prone items highlighted | 5 | count | 9 |
| main 24c FN proportion | 86.2 | % | 11 |
| main 24c FN count | 50 | count | 11 |
| main 24c Total Positive | 58 | count | 11 |
| main 27 FN proportion | 60.4 | % | 11 |
| main 27 FN count | 55 | count | 11 |
| main 27 Total Positive | 91 | count | 11 |
| main 7 FN proportion | 53.2 | % | 11 |
| main 7 FN count | 33 | count | 11 |
| main 7 Total Positive | 62 | count | 11 |
| abstract item 11 FN proportion | 42.9 | % | 11 |
| abstract item 11 FN count | 3 | count | 11 |
| abstract item 11 Total Positive | 7 | count | 11 |
| main 24b FN proportion | 20.0 | % | 11 |
| main 24b FN count | 3 | count | 11 |
| main 24b Total Positive | 15 | count | 11 |
| main 18 FN proportion | 0.8 | % | 13 |
| main 18 FN count | 1 | count | 13 |
| main 18 Total Positive | 118 | count | 13 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Only two specialties|CVT V-V1 - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.]]: The items most often missed may differ in other specialties
- [[sysrev/dgraph/caveats/CVT - Human ratings can be inconsistent|CVT V-V2 - Human reference labels may still contain inconsistencies that affect measured model performance.]]: A mislabeled reference item may appear to be a model false negative
- [[sysrev/dgraph/caveats/CVT - Item labels differ between text and table|CVT V-V5 - Models can miss reported data availability, funding and information sources, so reviewers should check those items carefully.]]: The concentration of false negatives identifies which checklist items need closer human review

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs often miss reported details such as funding sources and data availability|CLM C-C3a - LLMs often miss reported details such as funding sources and data availability.]]: The item-level analysis identifies where models gave negative judgments despite reporting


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
| `aliases` | EVD - Qwen3-Max checked 120 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence and missed protocol amendments more often than data availability when humans rated the items as reported (false negatives 86.2% vs. 60.4%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Characterizes item-level false-negative error rates across individual PRISMA 2020 checklist items. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs often miss reported details such as funding sources and data availability/CLM C-C3a - LLMs often miss reported details such as funding sources and data availability.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d53-0439-725d-a49f-4adee164942a |
| `draftID` | E-F7 |
| `title` | Primary: The model missed reported protocol amendments |
| `summary` | Primary: The model missed reported protocol amendments. Among items humans rated as reported, Qwen3-Max missed protocol amendments in 50 of 58 cases (86.2%), versus 55 of 91 for data availability (60.4%) (Table 4a, p. 11). It missed reported search strategies in 33 of 62 cases (53.2%), versus 3 of 7 for abstract funding (42.9%) (Table 4a, p. 11). |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 11 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
