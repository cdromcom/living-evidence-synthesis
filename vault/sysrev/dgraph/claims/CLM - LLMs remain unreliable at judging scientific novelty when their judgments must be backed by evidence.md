---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs evaluate the novelty of research reports|QUE Q-Q3 - How well can LLMs judge what's new about a research report's task, problem, or method]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-8df3-7601-878a-57f917060621
draftID: C-C5
title: "LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence."
summary: "The tested models did not reliably substantiate their novelty judgments, even when they correctly identified overlap with a supplied report."
source: "[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]"
citekey: zhangNovGaugeFineGrainedBenchmark2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/clm"
  - "paper/zhangNovGaugeFineGrainedBenchmark2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "1"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 78pct
---

## Claim

LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "These results suggest that current LLMs remain far from reliable scientific novelty assessment, particularly when correctness is conditioned on faithful evidence grounding."<span class="cite" data-cite="Zhang et al., 2026, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Zhang et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Primary Evidence checks sharply reduce pairwise scores|EVD E-F1 · Primary: Evidence checks sharply reduce pairwise scores]]: The gap between raw and verified scores shows weak performance under the evidence requirement
- [[sysrev/dgraph/evidence/EVD - Primary The lead changes after evidence checks|EVD E-F2 · Primary: The lead changes after evidence checks]]: The verified pairwise scores show weak evidence-backed overlap judgments
- [[sysrev/dgraph/evidence/EVD - Primary Review-tuned models score lower after verification|EVD E-F3 · Primary: Review-tuned models score lower after verification]]: The model comparison shows that evidence grounding remains a problem across systems
- [[sysrev/dgraph/evidence/EVD - Primary Grouping scores trail scores for pairs|EVD E-F9 · Primary: Grouping scores trail scores for pairs]]: The grouping results extend the reliability concern beyond pairwise comparisons

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs evaluate the novelty of research reports|QUE Q-Q3 - How well can LLMs judge what's new about a research report's task, problem, or method]]: Weak evidence grounding limits confidence in model judgments across novelty dimensions

### Caveats

> [!info] Caveats that apply to the evidence under this claim

#### Scope of coverage

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]

- [[sysrev/dgraph/caveats/CVT - No search test|CVT V-V5 - NovGauge tests novelty judgments once candidate reports are supplied, not whether models can find relevant prior work.]]

#### Evaluation reliability

- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]

- [[sysrev/dgraph/caveats/CVT - Few negative problem examples|CVT V-V3 - Uneven counts of negative cases make F1 estimates less stable for the problem dimension, which has only 33 negatives.]]

#### Source data quality

- [[sysrev/dgraph/caveats/CVT - Possible model assistance in reviews|CVT V-V4 - Some ICLR 2025-2026 reviews used to identify overlap may have been drafted with LLM assistance.]]

- [[sysrev/dgraph/caveats/CVT - Survey sources are concentrated|CVT V-V6 - The ten most-used surveys supply more than half of the verified survey sentences.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 to 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 19:25 | `draft-nodes-v6.md` (not in a git repository) | `responses/5391fa34461c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/0190fa39119d.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/5f17122fa1c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 19:35 | `adjudicate-v2.md` (not in a git repository) | `responses/3eb33614e5a5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/8863e00a8412.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/192e32c79dcc.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/ac82e6df59ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/bb6db54ed219.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/a26314ce572f.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/1862814dc1c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/68423f3a8dc1.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/2c5cf3672b13.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/238fedb1ddec.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 00:01 | `caption-verify-v1.md` (not in a git repository) | `responses/ec0be79396ba.txt` |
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
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs evaluate the novelty of research reports/QUE Q-Q3 - How well can LLMs judge what's new about a research report's task, problem, or method]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-8df3-7601-878a-57f917060621 |
| `draftID` | C-C5 |
| `title` | LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence. |
| `summary` | The tested models did not reliably substantiate their novelty judgments, even when they correctly identified overlap with a supplied report. |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/clm; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |

</details>
