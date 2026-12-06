---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q1 - How well can LLMs identify errors in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q2 - How well can LLMs identify methodological errors in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs identify methodological errors in research reports|QUE Q-Q3 - How well can LLMs identify methodological errors in research reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-ec80-7dfa-8b8e-d45b2e53443c
draftID: C-C4
title: "AI-assisted methodological checks can complement human peer review of clinical trial reports."
summary: "The authors argue that AI-assisted checks can complement human review, but the study did not test a combined workflow. In practice, model flags are leads for reviewers to verify."
source: "[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]"
citekey: brianLargeLanguageModels2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/clm"
  - "paper/brianLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/3"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "15"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M9-H1
tripod_llm_pct: 77pct
---

## Claim

AI-assisted methodological checks can complement human peer review of clinical trial reports.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "How best to combine human and AI review remains to be established, but these findings support AI-assisted methodological checks as a complement to human peer review."<span class="cite" data-cite="Brian et al., 2026, p. 15, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Brian et al., 2026, p. 15, Discussion, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-clm-C-C4-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Models outscored humans on original major errors|EVD E-F4 · Models outscored humans on original major errors]]: Detection on the original benchmark shows what a model check could add to human review
- [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]]: Detection on the recent trial subset shows that a model check can find errors in newer reports
- [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]]: Sensitivity on the expanded trial set shows the potential reach of a supplementary check
- [[sysrev/dgraph/evidence/EVD - Model reviews took minutes rather than hours|EVD E-F19 · Model reviews took minutes rather than hours]]: Short model review times make a supplementary check practical to run
- [[sysrev/dgraph/evidence/EVD - Higher detection sometimes cost more per review|EVD E-F20 · Higher detection sometimes cost more per review]]: Low estimated costs for some models make a supplementary check practical to run

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Models also raised concerns on control reports|EVD E-F16 · Models also raised concerns on control reports]]: Flags on unmodified reports show why model comments may still need human judgment

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q1 - How well can LLMs identify errors in research reports]]: The claim places model error detection alongside human review rather than in its place
- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q2 - How well can LLMs identify methodological errors in research reports]]: The claim identifies a supporting role for model checks of trial methods
- [[sysrev/dgraph/questions/QUE - How well can LLMs identify methodological errors in research reports|QUE Q-Q3 - How well can LLMs identify methodological errors in research reports]]: The claim frames model flags as a check for human review, not a stand-alone verdict

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Report text only|CVT V-V1 - Models saw only the trial reports, so they could not check underlying data, analysis code or undisclosed protocol deviations.]]
- [[sysrev/dgraph/caveats/CVT - Control flags are not necessarily false alarms|CVT V-V2 - Flags on unmodified reports could identify real limitations, so treating all flags as false positives can understate specificity.]]
- [[sysrev/dgraph/caveats/CVT - A narrow benchmark|CVT V-V3 - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.]]
- [[sysrev/dgraph/caveats/CVT - Historical comparison, no independent human validation|CVT V-V4 - Human reviews were historical, with no independent human check of the modified reports or model scores.]]
- [[sysrev/dgraph/caveats/CVT - Uneven model coverage|CVT V-V5 - The additional trial reports were prepared and checked by language-model agents, and only a subset of models reviewed them, once each.]]
- [[sysrev/dgraph/caveats/CVT - Agreement does not rule out shared bias|CVT V-V6 - Model judges can agree while sharing biases, such as favoring reviews that resemble their own.]]
- [[sysrev/dgraph/caveats/CVT - Prior exposure remains possible|CVT V-V7 - Earlier summaries could expose models to trial findings even when the full reports appeared after their stated training cutoffs.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/89aad2a73875.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/36434d310602.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/4558130b66de.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/a6d35b3c050d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f20aed302aa8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/65531ae9f82e.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/b5cc96ef1b0f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/1d3bf15761f8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/5665d6d0f4d5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/93e6265632c4.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/9032515e9cfb.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/a9d83bb14b91.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/9f851189992f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/30f17f329238.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/093e44675bbf.txt` |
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
| `aliases` | CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports/QUE Q-Q1 - How well can LLMs identify errors in research reports]]; [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports/QUE Q-Q2 - How well can LLMs identify methodological errors in research reports]]; [[sysrev/dgraph/questions/QUE - How well can LLMs identify methodological errors in research reports/QUE Q-Q3 - How well can LLMs identify methodological errors in research reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-ec80-7dfa-8b8e-d45b2e53443c |
| `draftID` | C-C4 |
| `title` | AI-assisted methodological checks can complement human peer review of clinical trial reports. |
| `summary` | The authors argue that AI-assisted checks can complement human review, but the study did not test a combined workflow. In practice, model flags are leads for reviewers to verify. |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/clm; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial |
| `page` | 15 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |

</details>
