---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Scientific claim verifiers perform substantially worse when they search large, open-domain collections."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports|QUE Q-Q1 - How accurately can models verify scientific claims against research reports]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d47-6e2d-780c-b968-62fcbc6dcff8
draftID: C-C1a
title: "Scientific claim verifiers perform substantially worse when they search large, open-domain collections."
summary: "The tested scientific claim verifiers performed substantially worse on the large, open collection than on the original benchmark."
source: "[[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]"
citekey: waddenSciFactOpenTowardsOpenDomain2022
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/clm"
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
page: "9"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 66pct
---

## Claim

Scientific claim verifiers perform substantially worse when they search large, open-domain collections.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022|Wadden et al. 2022]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "the performance of existing models declines substantially when evaluated on SCIFACT-OPEN"<span class="cite" data-cite="Wadden et al., 2022, p. 9, Discussion &amp; Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Wadden et al., 2022, p. 9, Discussion & Conclusion, highlighted on the page.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-clm-C-C1a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - VerT5erini lost much more precision than recall|EVD E-F1 · VerT5erini lost much more precision than recall]]: The model comparison contributes evidence on how verification holds up in a larger collection
- [[sysrev/dgraph/evidence/EVD - ParagraphJoint lost both precision and recall|EVD E-F2 · ParagraphJoint lost both precision and recall]]: The model comparison contributes evidence on how verification holds up in a larger collection
- [[sysrev/dgraph/evidence/EVD - MultiVerS led the open benchmark but scored lower|EVD E-F3 · MultiVerS led the open benchmark but scored lower]]: The model comparison contributes evidence on how verification holds up in a larger collection
- [[sysrev/dgraph/evidence/EVD - Fewer negative examples shifted the precision and recall balance|EVD E-F4 · Fewer negative examples shifted the precision and recall balance]]: The model comparison contributes evidence on how verification holds up in a larger collection
- [[sysrev/dgraph/evidence/EVD - ARSJoint scored lower without contributing to pooling|EVD E-F5 · ARSJoint scored lower without contributing to pooling]]: The evaluation adds evidence on how a verifier fares in the larger collection

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports|QUE Q-Q1 - How accurately can models verify scientific claims against research reports]]: The claim describes how verification accuracy changes when models look for evidence in a large corpus

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - The evidence reference may miss relevant abstracts|CVT V-V1 - Pooling predictions from fewer systems than typical TREC evaluations may leave the human evidence reference incomplete.]]
- [[sysrev/dgraph/caveats/CVT - The claims came from an existing test set|CVT V-V2 - The benchmark reused claims from the original SciFact test set and added no new claims.]]
- [[sysrev/dgraph/caveats/CVT - One search system supplied all candidates|CVT V-V3 - A single retrieval system supplied all candidate abstracts for the annotation pool.]]
- [[sysrev/dgraph/caveats/CVT - ARSJoint did not help build the reference|CVT V-V4 - ARSJOINT did not contribute predictions to the human annotation pool, so its scores are not directly comparable to pooled models' scores.]]
- [[sysrev/dgraph/caveats/CVT - The scores do not test sentence-level justifications|CVT V-V5 - The benchmark scored abstract-level labels without checking which sentences justified those labels.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - Scientific claim verifiers perform substantially worse when they search large, open-domain collections. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports/QUE Q-Q1 - How accurately can models verify scientific claims against research reports]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d47-6e2d-780c-b968-62fcbc6dcff8 |
| `draftID` | C-C1a |
| `title` | Scientific claim verifiers perform substantially worse when they search large, open-domain collections. |
| `summary` | The tested scientific claim verifiers performed substantially worse on the large, open collection than on the original benchmark. |
| `source` | [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022/Wadden et al. 2022]] |
| `citekey` | waddenSciFactOpenTowardsOpenDomain2022 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/clm; paper/waddenSciFactOpenTowardsOpenDomain2022; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 66pct |

</details>
