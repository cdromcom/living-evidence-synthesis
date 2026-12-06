---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - VERT5ERINI and MULTIVERS remained sensitive to which predictions human raters judged, with the text reporting a change when four rather than three systems supplied the pool (10% relative change in F1 score for both)."
evd_tier: secondary
evd_tier_reason: "Reliability check quantifying how sensitive evidence discovery and model F1 scores are to the number of pooled systems."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps|CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d47-6c38-7fd4-a1b4-8057460d7802
draftID: E-F12
title: "Adding another system changed some scores more"
summary: "Adding another system changed some scores more. Secondary result. The text reports a 10% relative verification F1 change for VerT5erini and MultiVerS when the pool grew from three to four systems (Section 5.2, p. 7)."
source: "[[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]"
citekey: waddenSciFactOpenTowardsOpenDomain2022
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/waddenSciFactOpenTowardsOpenDomain2022"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.78
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 66pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]

## Evidence

VERT5ERINI and MULTIVERS remained sensitive to which predictions human raters judged, with the text reporting a change when four rather than three systems supplied the pool (10% relative change in F1 score for both).

> "Fig. 6b shows that F1 scores stabilize as system count increases, but not as completely as for pool depth; adding a fourth system still leads a 10% change in F1 score for VERT5ERINI and MULTIVERS (Appendix D)."<span class="cite" data-cite="Wadden et al., 2022, p. 7, Dataset reliability">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Wadden et al., 2022, p. 7, Dataset reliability, highlighted on the page.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-evd-E-F12-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Sensitivity of ECAP discovery and model F1/average precision to system count.
>
> **Outcome measured:** consistency: Relative F1 change when adding 4th system (VERT5ERINI and MULTIVERS) = 10 % (PDF page 7).
>
> **Index test (AI system):** Subsets of 1 to 4 pooled systems (VERT5ERINI, PARAGRAPHJOINT, MULTIVERS, MULTIVERS10) evaluated across all 5 models.

### How?

> **Reference test:** Human expert annotations accumulated by system count.

### When?

> **Timeframe:** Models published 2021-2022; annotation began early summer 2021; paper Oct 2022.

### Who?

> **Population:** 279 claims evaluated across pools formed from 1 to 4 systems.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of system orderings (4!) | 24 | orderings | 7 |
| ECAPs discovered by 1st system | 95 | ECAPs | 8 |
| New ECAPs added by 4th system | 39 | ECAPs | 15 |
| System count added | 4 | systems | 7 |
| F1 change from adding 4th system | 10 | % | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The evidence reference may miss relevant abstracts|CVT V-V1 - Pooling predictions from fewer systems than typical TREC evaluations may leave the human evidence reference incomplete.]]: The system-count check cannot show how scores would behave with more contributors than were available

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps|CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]]: The remaining score changes show that the result depends more on who contributes than on a small increase in pool depth


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/4c2fdc9ae620.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/f243a4154e18.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:12 | `adjudicate-v2.md` (not in a git repository) | `responses/f3243fa6196e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/18224c1f3bed.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b9164c32dc59.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/304a120d15e5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:53 | `evd-fix-v1.md` (not in a git repository) | `responses/5477c45a2ba6.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/787e6fd897ea.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/82087a05788c.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/284c5f39d6ba.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/46d631ea505c.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/0d7c9528bb26.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:42 | `caption-verify-v1.md` (not in a git repository) | `responses/5941bdb8cc56.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - VERT5ERINI and MULTIVERS remained sensitive to which predictions human raters judged, with the text reporting a change when four rather than three systems supplied the pool (10% relative change in F1 score for both). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reliability check quantifying how sensitive evidence discovery and model F1 scores are to the number of pooled systems. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps/CLM C-C2 - Claim verification benchmarks built from a small pool of systems can still reveal meaningful performance gaps.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d47-6c38-7fd4-a1b4-8057460d7802 |
| `draftID` | E-F12 |
| `title` | Adding another system changed some scores more |
| `summary` | Adding another system changed some scores more. Secondary result. The text reports a 10% relative verification F1 change for VerT5erini and MultiVerS when the pool grew from three to four systems (Section 5.2, p. 7). |
| `source` | [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022/Wadden et al. 2022]] |
| `citekey` | waddenSciFactOpenTowardsOpenDomain2022 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenSciFactOpenTowardsOpenDomain2022; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.78 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 66pct |
| `taskType` | Claim verification and conclusion judging |

</details>
