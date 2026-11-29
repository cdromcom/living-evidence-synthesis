---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - The open-review dataset contained more research reports per NeurIPS year than per ICLR year (NeurIPS 2023: 12,345; NeurIPS 2022: 10,411; ICLR 2024: 7,404; ICLR 2023: 4,955)."
evd_tier: tertiary
evd_tier_reason: "Reports descriptive counts of the open-review conference paper corpus collected for the study."
answers_QUE:
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22516-2162-75f2-b16a-29d822cad2c8
draftID: E-F18
title: "The NeurIPS collections were larger than ICLR's"
summary: "The NeurIPS collections were larger than ICLR's. Each listed NeurIPS year contributed more reports than either listed ICLR year. These are corpus counts, not the number of reports in the preference experiment."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/evd"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "10"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.96
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

## Description

The open-review dataset contained more research reports per NeurIPS year than per ICLR year (NeurIPS 2023: 12,345; NeurIPS 2022: 10,411; ICLR 2024: 7,404; ICLR 2023: 4,955).

> "NeurIPS 2023 12345" (Tyser et al., 2024, p. 10, Appendix B)

> [!grounding]- Grounding screenshot: quote, p. 10
> **Caption:** The quote from Tyser et al., 2024, p. 10, Appendix B, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F18-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Descriptive corpus summary.
>
> **Outcome measured:** Number of papers collected per venue.
>
> **Tools or models:** Not reported.

### How?

> **Comparison:** Not reported.

### When?

> **Timeframe:** 2022–2024 conferences.

### Who?

> **Population:** Open-access conference submissions with open reviews.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| ICLR 2024 papers | 7404 | papers | 10 |
| ICLR 2023 papers | 4955 | papers | 10 |
| NeurIPS 2023 papers | 12345 | papers | 10 |
| NeurIPS 2022 papers | 10411 | papers | 10 |


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 02:44 | `picost-v7.md` (not in a git repository) | `responses/556fbb073a89.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 02:55 | `recheck-v2.md` (not in a git repository) | `responses/90be713e0665.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 02:57 | `adjudicate-v2.md` (not in a git repository) | `responses/78b8ae1d93bf.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/6ffbd0af1dce.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/e349e3011a78.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:03 | `draft-nodes-v4.md` (not in a git repository) | `responses/372c619b3558.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/7d4f7bd1036f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/146a8d9d69aa.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
