---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Some users wanted more detailed explanations in review sections such as correctness."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - OpenReviewer reviews scored at the high end of the user feedback scale on Papers with Reviews, with no human review|EVD E-F17 · Submitted user ratings were all high]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22516-8a61-774a-8e78-ffb6aeb0083b
draftID: V-V6
title: "Some users wanted more detailed explanations in review sections such as correctness."
summary: "Some users wanted fuller explanations. Positive overall ratings did not rule out requests for clearer reasoning about correctness."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/cvt"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "11"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Limitation

Some users wanted more detailed explanations in review sections such as correctness.

### Supporting Quote

> [!info] Quotes
>
> "A few responses suggest that certain sections, such as correctness, could benefit from more detailed explanations or elaboration." (Tyser et al., 2024, p. 11, Appendix C)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 11
> **Caption:** The quote from Tyser et al., 2024, p. 11, Appendix C, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-cvt-V-V6-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - OpenReviewer reviews scored at the high end of the user feedback scale on Papers with Reviews, with no human review|EVD E-F17 · Submitted user ratings were all high]]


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
