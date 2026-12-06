---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers."
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-3bf8-7648-9b0c-8074ba379ead
draftID: C-C2
title: "When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers."
summary: "Past conference statistics and venue guidance brought the model's average recommendation closer to the human average. Similar averages did not mean the model agreed with humans on individual reports."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/clm"
  - "paper/tyserAIDrivenReviewSystems2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "7"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
---

## Claim

When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "When supplied with information about previous editorial decisions, the LLM aligns well with human reviewers."<span class="cite" data-cite="Tyser et al., 2024, p. 7, Section 6">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tyser et al., 2024, p. 7, Section 6, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-clm-C-C2-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Venue documents moved scores toward human ratings|EVD E-F5 · Venue documents moved scores toward human ratings]]: Recommendation means moving closer to human with added conference statistics supports the claim
- [[sysrev/dgraph/evidence/EVD - Prompt changes did not remove higher model confidence|EVD E-F6 · Prompt changes did not remove higher model confidence]]: Dimension scores across prompts show how well they match human scores
- [[sysrev/dgraph/evidence/EVD - Model recommendations were lower, but confidence higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]: Recommendation and confidence with all documents are close to human values
- [[sysrev/dgraph/evidence/EVD - The fully prompted model rated novelty higher|EVD E-F8 · The fully prompted model rated novelty higher]]: Correctness and novelty with all documents are near human values

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]: The claim concludes that scores resembled human scores once the LLM had editorial decision information

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Venue guidance needs upkeep|CVT V-V1 - The venue documents used to bring LLM review scores closer to human scores need yearly updates.]]
- [[sysrev/dgraph/caveats/CVT - Error detection varied by report|CVT V-V4 - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors.]]
- [[sysrev/dgraph/caveats/CVT - Calibration did not fix confidence|CVT V-V5 - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 to 2026-11-30 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 02:44 | `picost-v7.md` (not in a git repository) | `responses/556fbb073a89.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 02:55 | `recheck-v2.md` (not in a git repository) | `responses/90be713e0665.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 02:57 | `adjudicate-v2.md` (not in a git repository) | `responses/78b8ae1d93bf.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/6ffbd0af1dce.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/e349e3011a78.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:03 | `draft-nodes-v4.md` (not in a git repository) | `responses/372c619b3558.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/7d4f7bd1036f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/146a8d9d69aa.txt` |
> | qt_eval_a1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:08 | `que-tier-v1.md` (not in a git repository) | `responses/a19040180781.txt` |
> | qt_eval_a2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:12 | `que-tier-v1.md` (not in a git repository) | `responses/f513345780cc.txt` |
> | qt_eval_b1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:17 | `que-tier-v2.md` (not in a git repository) | `responses/319957c1f4df.txt` |
> | qt_eval_b2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:21 | `que-tier-v2.md` (not in a git repository) | `responses/314823546f21.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-30 08:54 | `link-reasons-v1.md` (not in a git repository) | `responses/0827b278d870.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers. |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-3bf8-7648-9b0c-8074ba379ead |
| `draftID` | C-C2 |
| `title` | When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers. |
| `summary` | Past conference statistics and venue guidance brought the model's average recommendation closer to the human average. Similar averages did not mean the model agreed with humans on individual reports. |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/clm; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed |
| `page` | 7 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |

</details>
