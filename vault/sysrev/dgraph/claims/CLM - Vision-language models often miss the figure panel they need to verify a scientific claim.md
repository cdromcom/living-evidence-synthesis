---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Vision-language models often miss the figure panel they need to verify a scientific claim."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can vision-language models interpret scientific figures as evidence for a claim|QUE Q-Q4 - How well can vision-language models interpret scientific figures as evidence for a claim]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d43-3a0f-75b6-acc0-edb1ceb5a464
draftID: C-C3
title: "Vision-language models often miss the figure panel they need to verify a scientific claim."
summary: "Models struggled to isolate the relevant panels. They often included irrelevant panels rather than selecting only the evidence they needed."
source: "[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]"
citekey: lalMuSciClaimsMultimodalScientific2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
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
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "9"
check_detail_check: "minor (partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M8-H3
tripod_llm_pct: 64pct
---

## Claim

Vision-language models often miss the figure panel they need to verify a scientific claim.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "EVIDENCELOCALIZATION shows that models are bad at identifying the right panel of data, a critical flaw in their claim verification capabilities."<span class="cite" data-cite="Lal et al., 2025, p. 9, Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Lal et al., 2025, p. 9, Conclusion, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-clm-C-C3-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Picking panels first did not help|EVD E-F7 · Picking panels first did not help]]: The panel identification results test whether models can find the evidence they need
- [[sysrev/dgraph/evidence/EVD - Models selected too many irrelevant panels|EVD E-F8 · Models selected too many irrelevant panels]]: The localization diagnostic tests how panel selection affects claim verification
- [[sysrev/dgraph/evidence/EVD - Correct panel hints improved claim judgments|EVD E-F9 · Correct panel hints improved claim judgments]]: Models judged claims better when given the correct panel names than when left to find the panels themselves

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How well can vision-language models interpret scientific figures as evidence for a claim|QUE Q-Q4 - How well can vision-language models interpret scientific figures as evidence for a claim]]: Finding the relevant panel is part of interpreting a figure as evidence for a claim

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Narrow diagnostic coverage|CVT V-V6 - High API costs kept o3 and o4-mini out of the full diagnostic suite.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - Vision-language models often miss the figure panel they need to verify a scientific claim. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How well can vision-language models interpret scientific figures as evidence for a claim/QUE Q-Q4 - How well can vision-language models interpret scientific figures as evidence for a claim]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d43-3a0f-75b6-acc0-edb1ceb5a464 |
| `draftID` | C-C3 |
| `title` | Vision-language models often miss the figure panel they need to verify a scientific claim. |
| `summary` | Models struggled to isolate the relevant panels. They often included irrelevant panels rather than selecting only the evidence they needed. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 9 |
| `check_detail_check` | minor (partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |

</details>
