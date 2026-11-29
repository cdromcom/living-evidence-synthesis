---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the wider research field."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR scoring 1,000 ICLR 2023 research reports correlated more closely with human scores than four other AI reviewers|EVD E-F13 · GAR matched presentation scores most closely]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR reviews mentioned research implications and requests for more datasets more often than human reviews, but missing|EVD E-F15 · GAR discussed novelty less than humans did]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22515-6044-7302-a0f8-b08aa31acf0c
draftID: V-V1
title: "GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the wider research field."
summary: "Novelty remains hard to judge. GAR discussed novelty less often than human reviewers did."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/bougieGenerativeAdversarialReviews2024a"
page: "17"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

### Limitation

GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the wider research field.

### Supporting Quote

> [!info] Quotes
>
> "One remaining challenge is identifying genuinely groundbreaking or paradigm-shifting ideas." (Bougie and Watanabe, 2024, p. 17, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 17
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 17, Discussion, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]
- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]
- [[sysrev/dgraph/evidence/EVD - GAR scoring 1,000 ICLR 2023 research reports correlated more closely with human scores than four other AI reviewers|EVD E-F13 · GAR matched presentation scores most closely]]
- [[sysrev/dgraph/evidence/EVD - GAR reviews mentioned research implications and requests for more datasets more often than human reviews, but missing|EVD E-F15 · GAR discussed novelty less than humans did]]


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
