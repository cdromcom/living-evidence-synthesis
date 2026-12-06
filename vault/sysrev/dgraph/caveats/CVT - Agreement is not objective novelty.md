---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The reference labels capture peer reviewers' opinions rather than objective novelty."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Primary Retrieval led the held-out benchmark|EVD E-F1 · Primary: Retrieval led the held-out benchmark]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone beat the baselines|EVD E-F2 · Primary: Fine-tuning alone beat the baselines]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Best baseline for held-out ratings|EVD E-F3 · Primary: Best baseline for held-out ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary The base model trailed fine-tuning|EVD E-F4 · Primary: The base model trailed fine-tuning]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched held-out ratings|EVD E-F5 · Primary: Mistral rarely matched held-out ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched held-out ratings|EVD E-F6 · Primary: Qwen rarely matched held-out ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched held-out ratings|EVD E-F7 · Primary: SciLlama rarely matched held-out ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on held-out reports|EVD E-F8 · Primary: Paper Reviewer trailed on held-out reports]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched held-out ratings|EVD E-F9 · Primary: OpenReviewer rarely matched held-out ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Retrieval led at the unseen venue|EVD E-F10 · Primary: Retrieval led at the unseen venue]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone also transferred to MIDL|EVD E-F11 · Primary: Fine-tuning alone also transferred to MIDL]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Best baseline for MIDL rating accuracy|EVD E-F12 · Primary: Best baseline for MIDL rating accuracy]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary The base model trailed on MIDL|EVD E-F13 · Primary: The base model trailed on MIDL]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched MIDL ratings|EVD E-F14 · Primary: Mistral rarely matched MIDL ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched MIDL ratings|EVD E-F15 · Primary: Qwen rarely matched MIDL ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched MIDL ratings|EVD E-F16 · Primary: SciLlama rarely matched MIDL ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on MIDL reports|EVD E-F17 · Primary: Paper Reviewer trailed on MIDL reports]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched MIDL ratings|EVD E-F18 · Primary: OpenReviewer rarely matched MIDL ratings]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-48f0-779d-8054-bad80447fde6
draftID: V-V3
title: "Agreement is not objective novelty"
summary: "Agreement is not objective novelty. The benchmark measures how closely model judgments match labels derived from peer reviews."
source: "[[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026|Mostafa et al. 2026]]"
citekey: mostafaNoveltyReviewerLargeScale2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/cvt"
  - "paper/mostafaNoveltyReviewerLargeScale2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/not-addressed"
  - "top/code-quality-fair/3"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/moderate"
page: "12"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M8-H3
tripod_llm_pct: 64pct
---

## Source

[[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026|Mostafa et al. 2026]]

### Caveat

The reference labels capture peer reviewers' opinions rather than objective novelty.

### Supporting Quote

> [!info] Quotes
>
> "The dataset inherits the subjectivity of peer review as ECNA labels encode reviewer opinion, not ground-truth novelty."<span class="cite" data-cite="Mostafa et al., 2026, p. 12, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Mostafa et al., 2026, p. 12, Limitations, highlighted on the page.
>
> ![[mostafaNoveltyReviewerLargeScale2026-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Primary Retrieval led the held-out benchmark|EVD E-F1 · Primary: Retrieval led the held-out benchmark]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone beat the baselines|EVD E-F2 · Primary: Fine-tuning alone beat the baselines]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Best baseline for held-out ratings|EVD E-F3 · Primary: Best baseline for held-out ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary The base model trailed fine-tuning|EVD E-F4 · Primary: The base model trailed fine-tuning]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched held-out ratings|EVD E-F5 · Primary: Mistral rarely matched held-out ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched held-out ratings|EVD E-F6 · Primary: Qwen rarely matched held-out ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched held-out ratings|EVD E-F7 · Primary: SciLlama rarely matched held-out ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on held-out reports|EVD E-F8 · Primary: Paper Reviewer trailed on held-out reports]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched held-out ratings|EVD E-F9 · Primary: OpenReviewer rarely matched held-out ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Retrieval led at the unseen venue|EVD E-F10 · Primary: Retrieval led at the unseen venue]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone also transferred to MIDL|EVD E-F11 · Primary: Fine-tuning alone also transferred to MIDL]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Best baseline for MIDL rating accuracy|EVD E-F12 · Primary: Best baseline for MIDL rating accuracy]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary The base model trailed on MIDL|EVD E-F13 · Primary: The base model trailed on MIDL]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched MIDL ratings|EVD E-F14 · Primary: Mistral rarely matched MIDL ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched MIDL ratings|EVD E-F15 · Primary: Qwen rarely matched MIDL ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched MIDL ratings|EVD E-F16 · Primary: SciLlama rarely matched MIDL ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on MIDL reports|EVD E-F17 · Primary: Paper Reviewer trailed on MIDL reports]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty
- [[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched MIDL ratings|EVD E-F18 · Primary: OpenReviewer rarely matched MIDL ratings]]: Performance against the reference ratings measures alignment with reviewer opinion, not objective novelty


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/7c377a642a65.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/7de622baf3ae.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 19:35 | `adjudicate-v2.md` (not in a git repository) | `responses/b16041d0c380.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/ecf7bccfca7a.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/bdb709adcf52.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/42916d37c74b.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b5dd7e078101.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/375e66b7c7b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/d004e5cdfd6d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/c6cd7f3ba6c1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/97a833af3c1a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f035506d890a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/eb24a83d9dbe.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b13b45b47b92.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/caa22b6324b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/3da8c3919675.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/5f03b5bcbafd.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/a69beff13b2b.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/040e92df9705.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/566c0681dea2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/2b77536b8e86.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/7c7f26854ba4.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/e0cb8a3e1627.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b46ac414137d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/8eac3c2e42f4.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b27111498ee2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b64d17553e9a.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/5e3e988473b1.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/6c0530776a65.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/184243bbd0da.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/661d93d74bd1.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/c138ef19e28c.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/a3b761c6a1f4.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_e1-novelty (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The reference labels capture peer reviewers' opinions rather than objective novelty. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Primary Retrieval led the held-out benchmark/EVD E-F1 · Primary: Retrieval led the held-out benchmark]]; [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone beat the baselines/EVD E-F2 · Primary: Fine-tuning alone beat the baselines]]; [[sysrev/dgraph/evidence/EVD - Primary Best baseline for held-out ratings/EVD E-F3 · Primary: Best baseline for held-out ratings]]; [[sysrev/dgraph/evidence/EVD - Primary The base model trailed fine-tuning/EVD E-F4 · Primary: The base model trailed fine-tuning]]; [[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched held-out ratings/EVD E-F5 · Primary: Mistral rarely matched held-out ratings]]; [[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched held-out ratings/EVD E-F6 · Primary: Qwen rarely matched held-out ratings]]; [[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched held-out ratings/EVD E-F7 · Primary: SciLlama rarely matched held-out ratings]]; [[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on held-out reports/EVD E-F8 · Primary: Paper Reviewer trailed on held-out reports]]; [[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched held-out ratings/EVD E-F9 · Primary: OpenReviewer rarely matched held-out ratings]]; [[sysrev/dgraph/evidence/EVD - Primary Retrieval led at the unseen venue/EVD E-F10 · Primary: Retrieval led at the unseen venue]]; [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone also transferred to MIDL/EVD E-F11 · Primary: Fine-tuning alone also transferred to MIDL]]; [[sysrev/dgraph/evidence/EVD - Primary Best baseline for MIDL rating accuracy/EVD E-F12 · Primary: Best baseline for MIDL rating accuracy]]; [[sysrev/dgraph/evidence/EVD - Primary The base model trailed on MIDL/EVD E-F13 · Primary: The base model trailed on MIDL]]; [[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched MIDL ratings/EVD E-F14 · Primary: Mistral rarely matched MIDL ratings]]; [[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched MIDL ratings/EVD E-F15 · Primary: Qwen rarely matched MIDL ratings]]; [[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched MIDL ratings/EVD E-F16 · Primary: SciLlama rarely matched MIDL ratings]]; [[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on MIDL reports/EVD E-F17 · Primary: Paper Reviewer trailed on MIDL reports]]; [[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched MIDL ratings/EVD E-F18 · Primary: OpenReviewer rarely matched MIDL ratings]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-48f0-779d-8054-bad80447fde6 |
| `draftID` | V-V3 |
| `title` | Agreement is not objective novelty |
| `summary` | Agreement is not objective novelty. The benchmark measures how closely model judgments match labels derived from peer reviews. |
| `source` | [[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026/Mostafa et al. 2026]] |
| `citekey` | mostafaNoveltyReviewerLargeScale2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/cvt; paper/mostafaNoveltyReviewerLargeScale2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 12 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |

</details>
