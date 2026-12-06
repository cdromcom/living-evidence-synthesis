---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - MultiVerS checked biomedical claims against S2ORC abstracts and had the highest F1 score against expert annotations on SciFact-Open, but scored lower there than on SciFact-Orig (F1 score: 52.4% vs. 72.5%)."
evd_tier: primary
evd_tier_reason: "Directly measures MULTIVERS claim verification accuracy on SCIFACT-OPEN versus SCIFACT-ORIG."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Scientific claim verifiers perform substantially worse when they search large, open-domain collections|CLM C-C1a - Scientific claim verifiers perform substantially worse when they search large, open-domain collections.]]"
  - "[[sysrev/dgraph/claims/CLM - Current scientific claim verifiers appear unready for use at scale|CLM C-C1b - Current scientific claim verifiers appear unready for use at scale.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d47-6792-78ed-8e1f-c724709f927a
draftID: E-F3
title: "MultiVerS led the open benchmark but scored lower"
summary: "MultiVerS led the open benchmark but scored lower. Primary result. Its abstract-level verification F1 of 52.4 was the highest on SciFact-Open, but below its SciFact-Orig score of 72.5 (Table 5, p. 6). Precision barely changed, from 73.8% to 73.6%, but recall fell from 71.2% to 40.7% (Table 5, p. 6)."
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
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.60
check_writing_rules: "pass"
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

MultiVerS checked biomedical claims against S2ORC abstracts and had the highest F1 score against expert annotations on SciFact-Open, but scored lower there than on SciFact-Orig (F1 score: 52.4% vs. 72.5%).

> "MULTIVERS 73.8 71.2 72.5 73.62.9 40.73.3 52.43.0 44.93.7"<span class="cite" data-cite="Wadden et al., 2022, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Wadden et al., 2022, p. 6, Results, highlighted on the page.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 5, p. 6
> **Caption:** Table 5 of Wadden et al. 2022, the table that the numbers come from.
>
> ![[waddenSciFactOpenTowardsOpenDomain2022-src-table5-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Abstract-level evidence identification and SUPPORTS/REFUTES/NEI stance classification.
>
> **Outcome measured:** accuracy: Precision (SCIFACT-ORIG) = 73.8 % (PDF page 6); accuracy: Recall (SCIFACT-ORIG) = 71.2 % (PDF page 6); accuracy: F1 (SCIFACT-ORIG) = 72.5 % (PDF page 6); accuracy: Precision (SCIFACT-OPEN) = 73.6 % (PDF page 6); accuracy: Recall (SCIFACT-OPEN) = 40.7 % (PDF page 6); accuracy: F1 (SCIFACT-OPEN) = 52.4 % (PDF page 6); accuracy: Average Precision (SCIFACT-OPEN) = 44.9 % (PDF page 6).
>
> **Index test (AI system):** MULTIVERS (VERT5ERINI retrieval + Longformer multitask model, negative sampling ratio 20).

### How?

> **Reference test:** Human expert annotations combining SCIFACT-ORIG evidence and pooled SCIFACT-OPEN annotations.

### When?

> **Timeframe:** S2ORC 2019-09-28 release; MULTIVERS (Wadden et al., 2022, formerly LongChecker); annotation began early summer 2021; paper Oct 2022.

### Who?

> **Population:** 279 biomedical claims verified against 500K S2ORC abstracts in SCIFACT-OPEN and 5K abstracts in SCIFACT-ORIG.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| SCIFACT-ORIG precision | 73.8 | % | 6 |
| SCIFACT-ORIG recall | 71.2 | % | 6 |
| SCIFACT-ORIG F1 | 72.5 | % | 6 |
| SCIFACT-OPEN precision | 73.6 | % | 6 |
| SCIFACT-OPEN precision SD | 2.9 | % | 6 |
| SCIFACT-OPEN recall | 40.7 | % | 6 |
| SCIFACT-OPEN recall SD | 3.3 | % | 6 |
| SCIFACT-OPEN F1 | 52.4 | % | 6 |
| SCIFACT-OPEN F1 SD | 3.0 | % | 6 |
| SCIFACT-OPEN average precision | 44.9 | % | 6 |
| SCIFACT-OPEN average precision SD | 3.7 | % | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The evidence reference may miss relevant abstracts|CVT V-V1 - Pooling predictions from fewer systems than typical TREC evaluations may leave the human evidence reference incomplete.]]: An incomplete reference can count genuine evidence found by a model as a false positive
- [[sysrev/dgraph/caveats/CVT - The claims came from an existing test set|CVT V-V2 - The benchmark reused claims from the original SciFact test set and added no new claims.]]: The performance result shows how the verifier handled inherited claims, not newly sampled claims
- [[sysrev/dgraph/caveats/CVT - One search system supplied all candidates|CVT V-V3 - A single retrieval system supplied all candidate abstracts for the annotation pool.]]: The pooled gold labels may miss evidence another search system would have surfaced
- [[sysrev/dgraph/caveats/CVT - The scores do not test sentence-level justifications|CVT V-V5 - The benchmark scored abstract-level labels without checking which sentences justified those labels.]]: The score measures abstract-level judgments, not whether the model identified the right supporting sentences

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Scientific claim verifiers perform substantially worse when they search large, open-domain collections|CLM C-C1a - Scientific claim verifiers perform substantially worse when they search large, open-domain collections.]]: The model comparison contributes evidence on how verification holds up in a larger collection
- [[sysrev/dgraph/claims/CLM - Current scientific claim verifiers appear unready for use at scale|CLM C-C1b - Current scientific claim verifiers appear unready for use at scale.]]: The open-domain test contributes to the judgment that verification is not ready for routine use at scale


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
| `aliases` | EVD - MultiVerS checked biomedical claims against S2ORC abstracts and had the highest F1 score against expert annotations on SciFact-Open, but scored lower there than on SciFact-Orig (F1 score: 52.4% vs. 72.5%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures MULTIVERS claim verification accuracy on SCIFACT-OPEN versus SCIFACT-ORIG. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Scientific claim verifiers perform substantially worse when they search large, open-domain collections/CLM C-C1a - Scientific claim verifiers perform substantially worse when they search large, open-domain collections.]]; [[sysrev/dgraph/claims/CLM - Current scientific claim verifiers appear unready for use at scale/CLM C-C1b - Current scientific claim verifiers appear unready for use at scale.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d47-6792-78ed-8e1f-c724709f927a |
| `draftID` | E-F3 |
| `title` | MultiVerS led the open benchmark but scored lower |
| `summary` | MultiVerS led the open benchmark but scored lower. Primary result. Its abstract-level verification F1 of 52.4 was the highest on SciFact-Open, but below its SciFact-Orig score of 72.5 (Table 5, p. 6). Precision barely changed, from 73.8% to 73.6%, but recall fell from 71.2% to 40.7% (Table 5, p. 6). |
| `source` | [[sysrev/dgraph/source/waddenSciFactOpenTowardsOpenDomain2022/Wadden et al. 2022]] |
| `citekey` | waddenSciFactOpenTowardsOpenDomain2022 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenSciFactOpenTowardsOpenDomain2022; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.6 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 66pct |
| `taskType` | Claim verification and conclusion judging |

</details>
