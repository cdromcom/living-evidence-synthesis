---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLM-generated reviews can approach human review quality, with GPT-4o leading the tested models and sometimes scoring above human experts."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22515-52d9-7c93-9898-9cf63ba36250
draftID: C-C2
title: "LLM-generated reviews can approach human review quality, with GPT-4o leading the tested models and sometimes scoring above human experts."
summary: "GAR ranked just above human reviews in the human preference test, and the strongest tested backend led on acceptance prediction. Neither result establishes that GAR reviews are generally better than expert reviews."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/clm"
  - "paper/bougieGenerativeAdversarialReviews2024a"
page: "18"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We developed an automated paper review framework, which demonstrates that LLMs, while still evolving, can provide review quality close to human standards. GPT-4o consistently produced the best results, occasionally reaching scores above human experts." (Bougie and Watanabe, 2024, p. 18, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 18
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 18, Discussion, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-clm-C-C2-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked first ahead of human reviewers and four AI systems in pairwise|EVD E-F1 · The model judge ranked GAR first]]
- [[sysrev/dgraph/evidence/EVD - GAR reviewing 200 OpenReview research reports ranked just ahead of human reviewers and above four AI systems in|EVD E-F3 · Human judges gave GAR a narrow lead]]
- [[sysrev/dgraph/evidence/EVD - GAR used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
- [[sysrev/dgraph/evidence/EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any|EVD E-F17 · The judge favored its own model family]]
- [[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q1 - How well can LLMs review research reports]]
- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]
- [[sysrev/dgraph/questions/QUE - How consistent is LLM-generated peer-review feedback compared with feedback from human reviewers|QUE Q-Q5 - How consistent is LLM-generated peer-review feedback compared with feedback from human reviewers]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the|CVT V-V1 - GAR struggles to recognize groundbreaking ideas because its novelty module evaluates individual papers rather than the wider research field.]]
- [[sysrev/dgraph/caveats/CVT - Training-data bias can skew GAR evaluations against some research fields or authors|CVT V-V2 - Training-data bias can skew GAR evaluations against some research fields or authors.]]
- [[sysrev/dgraph/caveats/CVT - The LLMs may have seen the benchmark papers during training, which could skew their evaluations|CVT V-V3 - The LLMs may have seen the benchmark papers during training, which could skew their evaluations.]]
- [[sysrev/dgraph/caveats/CVT - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers|CVT V-V4 - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers can draw on.]]
- [[sysrev/dgraph/caveats/CVT - Historical human reviews can be superficial because reviewing is time-intensive and usually unpaid, limiting what GAR|CVT V-V5 - Historical human reviews can be superficial because reviewing is time-intensive and usually unpaid, limiting what GAR can learn from them.]]
- [[sysrev/dgraph/caveats/CVT - LLM-generated reviews can supplement human feedback but still need human oversight and should not replace reviewers|CVT V-V6 - LLM-generated reviews can supplement human feedback but still need human oversight and should not replace reviewers.]]
- [[sysrev/dgraph/caveats/CVT - The tested open-weight models produced slightly lower-quality reviews than proprietary models such as GPT-4o|CVT V-V7 - The tested open-weight models produced slightly lower-quality reviews than proprietary models such as GPT-4o.]]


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
