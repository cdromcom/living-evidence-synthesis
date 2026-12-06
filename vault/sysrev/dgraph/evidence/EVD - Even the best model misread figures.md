---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Sonnet, InternVL3, GPT-4o, and 4o-mini answered basic questions about MuSciClaims biology figures; Sonnet matched the human-written answers most often (exact match accuracy: 78.65% vs. 68.41%, 54.90%, 42.27%)."
evd_tier: primary
evd_tier_reason: "Directly measures the Basic Visual Understanding diagnostic capability asked in Q2 and Q4."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Vision-language models can misread basic features of figures used to support scientific claims|CLM C-C5 - Vision-language models can misread basic features of figures used to support scientific claims.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d41-c61f-77a1-96c3-529634d55deb
draftID: E-F10
title: "Even the best model misread figures"
summary: "Even the best model misread figures. Sonnet led the tested models, matching the reference answers on about 78% of basic biology figure questions (Figure 3, p. 8). The full extracted comparison is not yet confirmed by a human."
source: "[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]"
citekey: lalMuSciClaimsMultimodalScientific2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/lalMuSciClaimsMultimodalScientific2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/other"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M8-H3
tripod_llm_pct: 64pct
taskType: "Other"
---

## Source

[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]

## Evidence

Sonnet, InternVL3, GPT-4o, and 4o-mini answered basic questions about MuSciClaims biology figures; Sonnet matched the human-written answers most often (exact match accuracy: 78.65% vs. 68.41%, 54.90%, 42.27%).

> "Figure 3 shows that most models perform poorly on such questions. Sonnet performs the best, correctly answering ∼78% of the questions."<span class="cite" data-cite="Lal et al., 2025, p. 8, Diagnostics Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Lal et al., 2025, p. 8, Diagnostics Results, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-evd-E-F10-quote.png]]


> [!grounding]- Grounding screenshot: Figure 3, p. 8
> **Caption:** Figure 3 of Lal et al. 2025, the table that the numbers come from.
>
> ![[lalMuSciClaimsMultimodalScientific2025-src-figure3-p8.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Basic visual reading and value extraction from scientific figures..
>
> **Outcome measured:** accuracy: QA Exact Match accuracy (Sonnet) = 78.65 % (PDF page 8); accuracy: QA Exact Match accuracy (InternVL3) = 68.41 % (PDF page 8); accuracy: QA Exact Match accuracy (GPT-4o) = 54.90 % (PDF page 8); accuracy: QA Exact Match accuracy (4o-mini) = 42.27 % (PDF page 8).
>
> **Index test (AI system):** 4o-mini, GPT-4o, Sonnet, and InternVL3 answering basic visual reading questions about figures..

### How?

> **Reference test:** Human-created one-word gold answers about integral data points in each figure..

### When?

> **Timeframe:** Evaluation dates not reported; 4o-mini (2024-07-18), Sonnet (20241022), 4o (2024-11-20), InternVL3 date not reported; preprint July 2025..

### Who?

> **Population:** Biology scientific figures and accompanying basic one-word-answer questions from the Biology subset of MuSciClaims..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sonnet QA (EM) Accuracy | 78.65 | % | 8 |
| Intern-VL QA (EM) Accuracy | 68.41 | % | 8 |
| GPT-4o QA (EM) Accuracy | 54.90 | % | 8 |
| 4o-mini QA (EM) Accuracy | 42.27 | % | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow diagnostic coverage|CVT V-V6 - High API costs kept o3 and o4-mini out of the full diagnostic suite.]]: The diagnostic does not establish whether the omitted models share the same visual weaknesses

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Vision-language models can misread basic features of figures used to support scientific claims|CLM C-C5 - Vision-language models can misread basic features of figures used to support scientific claims.]]: The visual diagnostic checks whether models understand basic features of scientific figures


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/724ad9673dc7.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/e2da2bed71b6.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/83453a4486c3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/461135f257d4.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/2ea7e14d9f3a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d5f55b75ed4f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/8c8169859ec2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/40850767b64a.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/5795559bc266.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/748bdefda8e7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/7d4375c1d395.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/4eba3c411bab.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/b0c9c2d03236.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:48 | `caption-verify-v1.md` (not in a git repository) | `responses/3db6dc172ffb.txt` |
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
| `aliases` | EVD - Sonnet, InternVL3, GPT-4o, and 4o-mini answered basic questions about MuSciClaims biology figures; Sonnet matched the human-written answers most often (exact match accuracy: 78.65% vs. 68.41%, 54.90%, 42.27%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures the Basic Visual Understanding diagnostic capability asked in Q2 and Q4. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Vision-language models can misread basic features of figures used to support scientific claims/CLM C-C5 - Vision-language models can misread basic features of figures used to support scientific claims.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d41-c61f-77a1-96c3-529634d55deb |
| `draftID` | E-F10 |
| `title` | Even the best model misread figures |
| `summary` | Even the best model misread figures. Sonnet led the tested models, matching the reference answers on about 78% of basic biology figure questions (Figure 3, p. 8). The full extracted comparison is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/other |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Other |

</details>
