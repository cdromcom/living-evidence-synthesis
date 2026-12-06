---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]]"
  - "[[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]]"
  - "[[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]]"
  - "[[sysrev/dgraph/evidence/EVD - Review-tuned models led on different measures|EVD E-F4 · Review-tuned models led on different measures]]"
  - "[[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions|EVD E-F5 · Some review-tuned models struggled with instructions]]"
  - "[[sysrev/dgraph/evidence/EVD - Models tracked introductions more closely than reviewers|EVD E-F6 · Models tracked introductions more closely than reviewers]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-73ce-7151-b72c-c3e0d0f838b6
draftID: V-V2
title: "Reviews mostly cover accepted work"
summary: "Reviews mostly cover accepted work. Results may differ for a sample that includes more rejected submissions."
source: "[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]"
citekey: wuNovBenchEvaluatingLarge2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/cvt"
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

## Source

[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]

### Caveat

The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark.

### Supporting Quote

> [!info] Quotes
>
> "Second, the data used are sourced from COLING and EMNLP proceedings, where the readily available peer review text predominantly corresponds to accepted papers, potentially introducing selection bias."<span class="cite" data-cite="Wu et al., 2026, p. 9, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Wu et al., 2026, p. 9, Limitations, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]]: Zero-shot performance on mostly accepted reports may not represent performance on rejected submissions
- [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]]: Few-shot results may not generalize to submissions that reviewers judged insufficiently novel
- [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]]: The retrieval comparison does not show how retrieval performs on a representative mix of submissions
- [[sysrev/dgraph/evidence/EVD - Review-tuned models led on different measures|EVD E-F4 · Review-tuned models led on different measures]]: Relative model performance may change when rejected submissions are better represented
- [[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions|EVD E-F5 · Some review-tuned models struggled with instructions]]: The specialized reviewers were tested on a corpus dominated by accepted reports
- [[sysrev/dgraph/evidence/EVD - Models tracked introductions more closely than reviewers|EVD E-F6 · Models tracked introductions more closely than reviewers]]: The observed gap from human reviewers may differ on a corpus that includes more rejected reports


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
| `aliases` | CVT - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures/EVD E-F1 · GPT-4o led most zero-shot measures]]; [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance/EVD E-F2 · Examples helped coverage more than relevance]]; [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led/EVD E-F3 · Retrieval changed which general model led]]; [[sysrev/dgraph/evidence/EVD - Review-tuned models led on different measures/EVD E-F4 · Review-tuned models led on different measures]]; [[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions/EVD E-F5 · Some review-tuned models struggled with instructions]]; [[sysrev/dgraph/evidence/EVD - Models tracked introductions more closely than reviewers/EVD E-F6 · Models tracked introductions more closely than reviewers]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-73ce-7151-b72c-c3e0d0f838b6 |
| `draftID` | V-V2 |
| `title` | Reviews mostly cover accepted work |
| `summary` | Reviews mostly cover accepted work. Results may differ for a sample that includes more rejected submissions. |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/cvt; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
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
