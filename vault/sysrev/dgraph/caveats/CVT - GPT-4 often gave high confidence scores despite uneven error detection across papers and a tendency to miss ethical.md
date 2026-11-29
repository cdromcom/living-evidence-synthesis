---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 reviewing research reports across P1-P5 scored correctness lower and confidence higher than humans, and scored|EVD E-F6 · Prompt changes did not remove higher model confidence]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents gave slightly lower recommendations but higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]"
  - "[[sysrev/dgraph/evidence/EVD - The model reviewing edited research reports penalized overclaiming most and technical errors least relative to the|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for|EVD E-F14 · The model spotted a flipped inequality]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22516-7919-7a83-ac7c-61de22200f7b
draftID: V-V4
title: "GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors."
summary: "Error detection varied by report. High stated confidence did not establish that the model had checked technical or ethical issues."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/cvt"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Limitation

GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors.

### Supporting Quote

> [!info] Quotes
>
> "The LLM is good at finding Overclaiming, Citation Issues, and Theoretical. In contrast, Ethical Concerns and Technical may be overlooked. The ability of the LLM also varies for different papers. The LLM usually give itself a high confidence score in its rating, therefore knowing these difference values for each paper is essential for understanding which parts of the review can be trusted." (Tyser et al., 2024, p. 15, Appendix G)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 15
> **Caption:** The quote from Tyser et al., 2024, p. 15, Appendix G, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing research reports across P1-P5 scored correctness lower and confidence higher than humans, and scored|EVD E-F6 · Prompt changes did not remove higher model confidence]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing conference research reports with all venue documents gave slightly lower recommendations but higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]
- [[sysrev/dgraph/evidence/EVD - The model reviewing edited research reports penalized overclaiming most and technical errors least relative to the|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for|EVD E-F14 · The model spotted a flipped inequality]]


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
