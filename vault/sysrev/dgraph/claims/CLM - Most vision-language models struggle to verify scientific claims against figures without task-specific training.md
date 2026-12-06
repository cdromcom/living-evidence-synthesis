---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Most vision-language models struggle to verify scientific claims against figures without task-specific training."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs check whether figures and captions support claims in research reports|QUE Q-Q1 - How accurately can LLMs check whether figures and captions support claims in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs check claims against figures in research reports|QUE Q-Q3 - How accurately can LLMs check claims against figures in research reports]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d42-fbe7-7f03-93e1-e126bc885516
draftID: C-C1a
title: "Most vision-language models struggle to verify scientific claims against figures without task-specific training."
summary: "Most tested vision-language models struggled to verify scientific claims from figures and captions without task-specific training."
source: "[[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]"
citekey: lalMuSciClaimsMultimodalScientific2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
  - "paper/lalMuSciClaimsMultimodalScientific2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "9"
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

## Claim

Most vision-language models struggle to verify scientific claims against figures without task-specific training.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025|Lal et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We find that most VLMs are poor at this task out-of-the-box"<span class="cite" data-cite="Lal et al., 2025, p. 9, Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Lal et al., 2025, p. 9, Conclusion, highlighted on the page.
>
> ![[lalMuSciClaimsMultimodalScientific2025-clm-C-C1a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Direct judgments varied widely across models|EVD E-F1 · Direct judgments varied widely across models]]: Direct judgment scores show how well the models verify claims out of the box
- [[sysrev/dgraph/evidence/EVD - Reasoning models tied for the lead|EVD E-F2 · Reasoning models tied for the lead]]: Reasoning model scores add evidence about what models can do without task-specific training

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check whether figures and captions support claims in research reports|QUE Q-Q1 - How accurately can LLMs check whether figures and captions support claims in research reports]]: The claim describes how accurately models check claims against figures without task-specific training
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check claims against figures in research reports|QUE Q-Q3 - How accurately can LLMs check claims against figures in research reports]]: The conclusion draws on verification results across physics, chemistry, and biology

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Limited model coverage|CVT V-V1 - The model comparison covers only 12 vision-language models.]]
- [[sysrev/dgraph/caveats/CVT - No task-specific training|CVT V-V2 - The study did not test models trained specifically for claim verification.]]
- [[sysrev/dgraph/caveats/CVT - Captions only|CVT V-V3 - Models received figure captions but no other text from the research reports.]]
- [[sysrev/dgraph/caveats/CVT - English only|CVT V-V5 - The benchmark used only English-language research reports.]]
- [[sysrev/dgraph/caveats/CVT - Annotation expertise|CVT V-V7 - Graduate students with limited domain knowledge created the contradicted claims used as reference labels.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/724ad9673dc7.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/e2da2bed71b6.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/83453a4486c3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/461135f257d4.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/2ea7e14d9f3a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d5f55b75ed4f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/8c8169859ec2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/40850767b64a.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/5795559bc266.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/748bdefda8e7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/7d4375c1d395.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/4eba3c411bab.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/b0c9c2d03236.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:48 | `caption-verify-v1.md` (not in a git repository) | `responses/3db6dc172ffb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Most vision-language models struggle to verify scientific claims against figures without task-specific training. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs check whether figures and captions support claims in research reports/QUE Q-Q1 - How accurately can LLMs check whether figures and captions support claims in research reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs check claims against figures in research reports/QUE Q-Q3 - How accurately can LLMs check claims against figures in research reports]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d42-fbe7-7f03-93e1-e126bc885516 |
| `draftID` | C-C1a |
| `title` | Most vision-language models struggle to verify scientific claims against figures without task-specific training. |
| `summary` | Most tested vision-language models struggled to verify scientific claims from figures and captions without task-specific training. |
| `source` | [[sysrev/dgraph/source/lalMuSciClaimsMultimodalScientific2025/Lal et al. 2025]] |
| `citekey` | lalMuSciClaimsMultimodalScientific2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/lalMuSciClaimsMultimodalScientific2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |

</details>
