---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - OpenReviewer, ReviewerGPT and AI-Review mentioned novelty less than human reviewers in annotated peer reviews, though AI-Review's ablation and soundness results differed in sign between text and plot (novelty log ratios: -0.63, -0.85, -0.79)."
evd_tier: secondary
evd_tier_reason: "Provides baseline LLM feedback aspect deviations against human reviewers to contextualize GAR's aspect alignment in F15."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - GAR discussed novelty less than humans did|EVD E-F15 · GAR discussed novelty less than humans did]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-263f-76ce-a566-522294138661
draftID: E-F16
title: "Other automated reviewers also underplayed novelty"
summary: "Other automated reviewers also underplayed novelty. Relative to human reviews, novelty log frequency ratios were −0.63 for OpenReviewer, −0.85 for ReviewerGPT, and −0.79 for AI-Review (Section 5.10, p. 16). The prose and plot appear to disagree on AI-Review’s ablation comments (Section 5.10, p. 16; Figure 5, p. 16)."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/review-generation-and-recommendation"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "16"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.80
check_writing_rules: "pass"
check_review_status: "questions linked through its parent evidence"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
taskType: "Review generation and recommendation"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Evidence

OpenReviewer, ReviewerGPT and AI-Review mentioned novelty less than human reviewers in annotated peer reviews, though AI-Review's ablation and soundness results differed in sign between text and plot (novelty log ratios: -0.63, -0.85, -0.79).

> "Implications of the Research (0.82) and moderate focus on Add ablations experiments (0.26), while underrepresenting Theoretical Soundness (-0.38) and Novelty (-0.79)."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 16, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F16-quote.png]]


> [!grounding]- Grounding screenshot: Figure 5, p. 16
> **Caption:** Figure 5 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure5-p16.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Human-annotated content comparison study.
>
> **Outcome measured:** Log frequency ratio (Predicted / Ground Truth) across feedback aspects.
>
> **Tools or models:** AI-Scientist, OpenReviewer, ReviewerGPT, and AI-Review.

### How?

> **Comparison:** Human peer reviews (ground truth denominator) and GAR.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Randomly sampled subset of agent and human peer review feedback (sample size not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| AI-Scientist Implications of the Research | 0.51 | log frequency ratio | 16 |
| AI-Scientist Clarity and Presentation | -0.22 | log frequency ratio | 16 |
| AI-Scientist Theoretical Soundness | -0.39 | log frequency ratio | 16 |
| OpenReviewer Add experiments on more datasets | 0.61 | log frequency ratio | 16 |
| OpenReviewer Implications of the Research | 0.60 | log frequency ratio | 16 |
| OpenReviewer Add ablations experiments | -0.54 | log frequency ratio | 16 |
| OpenReviewer Novelty | -0.63 | log frequency ratio | 16 |
| ReviewerGPT Add experiments on more datasets | 0.91 | log frequency ratio | 16 |
| ReviewerGPT Clarity and Presentation | 0.30 | log frequency ratio | 16 |
| ReviewerGPT Novelty | -0.85 | log frequency ratio | 16 |
| AI-Review Implications of the Research | 0.82 | log frequency ratio | 16 |
| AI-Review Add ablations experiments | 0.26 | log frequency ratio | 16 |
| AI-Review Theoretical Soundness | -0.38 | log frequency ratio | 16 |
| AI-Review Novelty | -0.79 | log frequency ratio | 16 |

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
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
| `aliases` | EVD - OpenReviewer, ReviewerGPT and AI-Review mentioned novelty less than human reviewers in annotated peer reviews, though AI-Review's ablation and soundness results differed in sign between text and plot (novelty log ratios: -0.63, -0.85, -0.79). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides baseline LLM feedback aspect deviations against human reviewers to contextualize GAR's aspect alignment in F15. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - GAR discussed novelty less than humans did/EVD E-F15 · GAR discussed novelty less than humans did]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-263f-76ce-a566-522294138661 |
| `draftID` | E-F16 |
| `title` | Other automated reviewers also underplayed novelty |
| `summary` | Other automated reviewers also underplayed novelty. Relative to human reviews, novelty log frequency ratios were −0.63 for OpenReviewer, −0.85 for ReviewerGPT, and −0.79 for AI-Review (Section 5.10, p. 16). The prose and plot appear to disagree on AI-Review’s ablation comments (Section 5.10, p. 16; Figure 5, p. 16). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.8 |
| `check_writing_rules` | pass |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Review generation and recommendation |

</details>
