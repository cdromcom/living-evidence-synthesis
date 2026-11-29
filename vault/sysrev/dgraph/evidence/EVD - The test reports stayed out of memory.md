---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke GAR held out some OpenReview research reports from ICLR 2023 for testing and used reviews of the rest to initialize memory (3,797 reports total; at least 3 human reviewers per report; 1,000 test vs. 2,797 memory)."
evd_tier: tertiary
evd_tier_reason: "Descriptive statistics of the primary ICLR 2023 corpus and train/memory-versus-test split."
answers_QUE:
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-3807-7218-bba7-267088a185e7
draftID: E-F20
title: "The test reports stayed out of memory"
summary: "The test reports stayed out of memory. Of 3,797 ICLR 2023 reports, 1,000 were held out for testing, while reviews of the other 2,797 initialized GAR’s memory (Section 5, p. 9; Section 5.3, pp. 11–12). That split does not establish whether the underlying language model had seen the reports during training."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
page: "11"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.82
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Description

Bespoke GAR held out some OpenReview research reports from ICLR 2023 for testing and used reviews of the rest to initialize memory (3,797 reports total; at least 3 human reviewers per report; 1,000 test vs. 2,797 memory).

> "The remaining reviews (e.g., 2,797 for ICLR 23) in each dataset were utilized to initialize the memory module." (Bougie and Watanabe, 2024, p. 11, Results)

> [!grounding]- Grounding screenshot: quote, p. 11
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 11, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F20-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Dataset descriptive summary.
>
> **Outcome measured:** Corpus size, minimum reviewer count per paper, and memory-initialization vs test split.
>
> **Tools or models:** Not reported.

### How?

> **Comparison:** Not reported.

### When?

> **Timeframe:** ICLR 2023 submissions.

### Who?

> **Population:** ICLR 2023 submissions obtained from OpenReview.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| ICLR 2023 total papers | 3,797 | papers | 9 |
| Minimum human reviewers per paper | 3 | reviewers | 9 |
| Test set size | 1,000 | papers | 11 |
| ICLR 2023 memory-module papers | 2,797 | papers | 11 |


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
