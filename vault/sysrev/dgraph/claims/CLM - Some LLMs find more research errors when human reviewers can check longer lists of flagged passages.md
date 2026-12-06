---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q2 - How well can LLMs identify errors in research reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d37-52e4-73f4-a625-0e5cb492b1f6
draftID: C-C3a
title: "Some LLMs find more research errors when human reviewers can check longer lists of flagged passages."
summary: "Checking longer lists surfaced more inserted errors for some models. The models that gained most at longer cutoffs also tended to return more passages."
source: "[[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]"
citekey: xiFLAWSBenchmarkError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/clm"
  - "paper/xiFLAWSBenchmarkError2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/high"
page: "16"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 76pct
---

## Claim

Some LLMs find more research errors when human reviewers can check longer lists of flagged passages.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "When sufficient manual review capacity is available, GPT 5 and DeepSeek Reasoner v3.1 may be preferable, as their performance scales with larger k."<span class="cite" data-cite="Xi et al., 2026, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Xi et al., 2026, p. 16, Results, highlighted on the page.
>
> ![[xiFLAWSBenchmarkError2026-clm-C-C3a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - The leading models changed with list length|EVD E-F4 · The leading models changed with list length]]: Detection improved for some models as more ranked candidates were considered
- [[sysrev/dgraph/evidence/EVD - Some detectors returned much longer candidate lists|EVD E-F6 · Some detectors returned much longer candidate lists]]: The models that benefited from larger cutoffs also tended to return longer candidate lists

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q2 - How well can LLMs identify errors in research reports]]: The claim shows that useful matches can occur farther down some models' ranked lists

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Not every inserted error was verifiable|CVT V-V1 - Some inserted errors cannot be identified from the research report alone, even though the benchmark requires this.]]
- [[sysrev/dgraph/caveats/CVT - Prior exposure can affect future scores|CVT V-V2 - A fixed benchmark can enter newer models' training data, so future scores may reflect prior exposure.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/c9b4f548b506.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/406d972942e6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/73c93de28480.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/c4eae395a0e4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/0e5962e1e3f8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/148c419afacd.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/54fe14e207ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/135342d03829.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/0ecd36da08db.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/afc94083b2c8.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/5976ee72b5b4.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/ebb4cbd67e18.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:46 | `caption-verify-v1.md` (not in a git repository) | `responses/292cc415ffcd.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1a-e3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Some LLMs find more research errors when human reviewers can check longer lists of flagged passages. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports/QUE Q-Q2 - How well can LLMs identify errors in research reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d37-52e4-73f4-a625-0e5cb492b1f6 |
| `draftID` | C-C3a |
| `title` | Some LLMs find more research errors when human reviewers can check longer lists of flagged passages. |
| `summary` | Checking longer lists surfaced more inserted errors for some models. The models that gained most at longer cutoffs also tended to return more passages. |
| `source` | [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026/Xi et al. 2026]] |
| `citekey` | xiFLAWSBenchmarkError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/clm; paper/xiFLAWSBenchmarkError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 16 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 76pct |

</details>
