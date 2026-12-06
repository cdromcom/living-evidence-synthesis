---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments|QUE Q-Q4 - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-7122-7c56-a8df-c697b3a6bff5
draftID: C-C5
title: "Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions."
summary: "Some models fine-tuned on peer reviews struggled to follow the benchmark instructions. Their repetitive or empty outputs limited the usefulness of their assessments."
source: "[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]"
citekey: wuNovBenchEvaluatingLarge2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/clm"
  - "paper/wuNovBenchEvaluatingLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "9"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 77pct
---

## Claim

Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Finally, we observe that some models fine-tuned on peer review data exhibit severe instruction-following issues, leading to substantial performance decrease and highlighting the need for improved fine-tuning strategies."<span class="cite" data-cite="Wu et al., 2026, p. 9, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Wu et al., 2026, p. 9, Discussion, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions|EVD E-F5 · Some review-tuned models struggled with instructions]]: The specialized model results tie some performance losses to failures to follow task instructions

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments|QUE Q-Q4 - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments]]: The claim identifies a weakness that limits the performance of some specialized reviewers

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Introductions omit evidence|CVT V-V1 - Using only research report introductions can leave out methods and results needed to judge novelty.]]
- [[sysrev/dgraph/caveats/CVT - Reviews mostly cover accepted work|CVT V-V2 - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark.]]
- [[sysrev/dgraph/caveats/CVT - The sample comes from NLP venues|CVT V-V3 - A benchmark drawn from a few NLP conferences may not generalize to venues with different review criteria.]]
- [[sysrev/dgraph/caveats/CVT - The prompts were simple|CVT V-V4 - The benchmark tests simple prompts, not advanced prompting or multi-agent review.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/d02feab49763.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/0778c1503845.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/6afb83e00c6e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/5d4f12017abb.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/3aa4ff4e928c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/98d5de220de9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/387c77714a6e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f40aef5da2ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/dbc69868893b.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/809b5573d701.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/219a31590396.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/fc3d6149a147.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/33e6d14b4578.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/243801ed10b4.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-05 23:59 | `caption-verify-v1.md` (not in a git repository) | `responses/ad4058b85e89.txt` |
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
| `aliases` | CLM - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments/QUE Q-Q4 - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-7122-7c56-a8df-c697b3a6bff5 |
| `draftID` | C-C5 |
| `title` | Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions. |
| `summary` | Some models fine-tuned on peer reviews struggled to follow the benchmark instructions. Their repetitive or empty outputs limited the usefulness of their assessments. |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/clm; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |

</details>
