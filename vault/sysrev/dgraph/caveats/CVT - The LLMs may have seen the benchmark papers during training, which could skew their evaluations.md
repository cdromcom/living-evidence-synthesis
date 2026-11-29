---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The LLMs may have seen the benchmark papers during training, which could skew their evaluations."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but|EVD E-F5 · The NeurIPS result depended on the metric]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2022 research reports beat GAR and a historical human benchmark (balanced|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2023 research reports beat GAR and a historical human benchmark (balanced|EVD E-F7 · The cutoff raised ICLR acceptance scores]]"
  - "[[sysrev/dgraph/evidence/EVD - GAR scoring 1,000 ICLR 2023 research reports correlated more closely with human scores than four other AI reviewers|EVD E-F13 · GAR matched presentation scores most closely]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22515-692c-78e6-bb43-2ba4b21e1854
draftID: V-V3
title: "The LLMs may have seen the benchmark papers during training, which could skew their evaluations."
summary: "Prior exposure could affect the results. The authors did not rule out overlap between benchmark reports and model training data."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/bougieGenerativeAdversarialReviews2024a"
page: "18"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

### Limitation

The LLMs may have seen the benchmark papers during training, which could skew their evaluations.

### Supporting Quote

> [!info] Quotes
>
> "Furthermore, we must question: Are we certain that these papers are not already part of the LLMs' training corpus?" (Bougie and Watanabe, 2024, p. 18, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 18
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 18, Discussion, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
- [[sysrev/dgraph/evidence/EVD - GAR led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but|EVD E-F5 · The NeurIPS result depended on the metric]]
- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2022 research reports beat GAR and a historical human benchmark (balanced|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]
- [[sysrev/dgraph/evidence/EVD - GAR predicting acceptance for 1,000 ICLR 2023 research reports beat GAR and a historical human benchmark (balanced|EVD E-F7 · The cutoff raised ICLR acceptance scores]]
- [[sysrev/dgraph/evidence/EVD - GAR scoring 1,000 ICLR 2023 research reports correlated more closely with human scores than four other AI reviewers|EVD E-F13 · GAR matched presentation scores most closely]]
- [[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]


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
