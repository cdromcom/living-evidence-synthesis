---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - LLM evaluators can favor the first option or a longer review regardless of quality."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro|EVD E-F3 · The model judge matched the top ranks]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its|EVD E-F4 · The model judge also preferred human reviews head-to-head]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to|EVD E-F9 · Judges differed on which reviews explained scores better]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding|EVD E-F10 · Both judges rated model revision guidance higher]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific|EVD E-F11 · Judges differed on which reviews were more specific]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human|EVD E-F15 · The model found more shared points with humans]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model|EVD E-F16 · Review overlap sets had limited similarity]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22516-7060-71f9-9879-f653d3a0267d
draftID: V-V3
title: "LLM evaluators can favor the first option or a longer review regardless of quality."
summary: "Order and length can sway judges. A model judge can favor a review for how it is presented rather than what it says."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/cvt"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "5"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Limitation

LLM evaluators can favor the first option or a longer review regardless of quality.

### Supporting Quote

> [!info] Quotes
>
> "LLMs exhibit various biases that can affect their judgment. For instance, models may exhibit position bias, favoring the first option presented, or verbosity bias, where longer, more detailed responses are preferred irrespective of quality (Liu et al. 2024); (Saito et al. 2023)." (Tyser et al., 2024, p. 5, Section 3)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 5
> **Caption:** The quote from Tyser et al., 2024, p. 5, Section 3, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro|EVD E-F3 · The model judge matched the top ranks]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its|EVD E-F4 · The model judge also preferred human reviews head-to-head]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports explained scores slightly less well than human reviews to|EVD E-F9 · Judges differed on which reviews explained scores better]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored slightly higher than human reviews for guiding|EVD E-F10 · Both judges rated model revision guidance higher]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviews of a random 5% of conference research reports scored higher than human reviews for paper-specific|EVD E-F11 · Judges differed on which reviews were more specific]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human|EVD E-F15 · The model found more shared points with humans]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model|EVD E-F16 · Review overlap sets had limited similarity]]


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
