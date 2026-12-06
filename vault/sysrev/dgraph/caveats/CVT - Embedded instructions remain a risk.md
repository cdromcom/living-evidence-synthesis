---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Fast scans missed many planted errors|EVD E-F1 · Fast scans missed many planted errors]]"
  - "[[sysrev/dgraph/evidence/EVD - Standard coverage varied by detector and generator|EVD E-F3 · Standard coverage varied by detector and generator]]"
  - "[[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]]"
  - "[[sysrev/dgraph/evidence/EVD - Combined audits matched more PubPeer issues|EVD E-F9 · Combined audits matched more PubPeer issues]]"
  - "[[sysrev/dgraph/evidence/EVD - Review rankings moved closer to human rankings|EVD E-F10 · Review rankings moved closer to human rankings]]"
  - "[[sysrev/dgraph/evidence/EVD - Reviews covered more human-identified weaknesses|EVD E-F11 · Reviews covered more human-identified weaknesses]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-46b4-74d9-af76-b56b5e4fea5d
draftID: V-V4
title: "Embedded instructions remain a risk"
summary: "Embedded instructions remain a risk. A report can try to steer the model, even when the workflow requires structured outputs and manuscript evidence."
source: "[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]"
citekey: tuPaperAuditBenchBenchmarkingError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/cvt"
  - "paper/tuPaperAuditBenchBenchmarkingError2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "10"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 74pct
---

## Source

[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

### Caveat

Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.

### Supporting Quote

> [!info] Quotes
>
> "Document-level prompt injection, adversarial formatting, and parsing failures remain risks: structured JSON and evidence-anchor constraints mitigate but do not eliminate them."<span class="cite" data-cite="Tu et al., 2026, p. 10, Ethical Considerations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 10
> **Caption:** The quote from Tu et al., 2026, p. 10, Ethical Considerations, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Fast scans missed many planted errors|EVD E-F1 · Fast scans missed many planted errors]]: Fast-mode benchmark performance does not show that reports cannot steer the detector
- [[sysrev/dgraph/evidence/EVD - Standard coverage varied by detector and generator|EVD E-F3 · Standard coverage varied by detector and generator]]: Section-wise checking does not eliminate instructions embedded in documents
- [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]]: A more intensive audit workflow can still encounter document-level prompt injection
- [[sysrev/dgraph/evidence/EVD - Combined audits matched more PubPeer issues|EVD E-F9 · Combined audits matched more PubPeer issues]]: Transfer to real reports does not establish robustness to embedded instructions
- [[sysrev/dgraph/evidence/EVD - Review rankings moved closer to human rankings|EVD E-F10 · Review rankings moved closer to human rankings]]: Embedded instructions could affect the error evidence passed to the reviewer
- [[sysrev/dgraph/evidence/EVD - Reviews covered more human-identified weaknesses|EVD E-F11 · Reviews covered more human-identified weaknesses]]: The review comparison does not establish robustness to document-level prompt injection


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/83c43de3572c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/a916e5e1f1b1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/dcfa0c28061c.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/4e86140d7f29.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f266a32bc23d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/28679011e22c.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/bf7c40738c32.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/fbd8da1ac359.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/2e3aa487a5c9.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/c6cf76ae9010.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/87680de96883.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/062f4dfde0dd.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:39 | `caption-verify-v1.md` (not in a git repository) | `responses/f6eab2a02c29.txt` |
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
| `aliases` | CVT - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Fast scans missed many planted errors/EVD E-F1 · Fast scans missed many planted errors]]; [[sysrev/dgraph/evidence/EVD - Standard coverage varied by detector and generator/EVD E-F3 · Standard coverage varied by detector and generator]]; [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors/EVD E-F4 · Deeper audits found more planted errors]]; [[sysrev/dgraph/evidence/EVD - Combined audits matched more PubPeer issues/EVD E-F9 · Combined audits matched more PubPeer issues]]; [[sysrev/dgraph/evidence/EVD - Review rankings moved closer to human rankings/EVD E-F10 · Review rankings moved closer to human rankings]]; [[sysrev/dgraph/evidence/EVD - Reviews covered more human-identified weaknesses/EVD E-F11 · Reviews covered more human-identified weaknesses]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-46b4-74d9-af76-b56b5e4fea5d |
| `draftID` | V-V4 |
| `title` | Embedded instructions remain a risk |
| `summary` | Embedded instructions remain a risk. A report can try to steer the model, even when the workflow requires structured outputs and manuscript evidence. |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/cvt; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 10 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |

</details>
