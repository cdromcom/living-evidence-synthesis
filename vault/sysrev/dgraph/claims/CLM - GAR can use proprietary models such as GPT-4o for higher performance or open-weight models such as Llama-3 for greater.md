---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - GAR can use proprietary models such as GPT-4o for higher performance or open-weight models such as Llama-3 for greater flexibility and transparency."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22515-5762-7f12-8b78-2ca2c24128a7
draftID: C-C3
title: "GAR can use proprietary models such as GPT-4o for higher performance or open-weight models such as Llama-3 for greater flexibility and transparency."
summary: "GAR worked with proprietary and open-weight models, but the proprietary models led the reported comparisons. The paper does not quantify the cost tradeoff."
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
> "Our approach, therefore, remains model-agnostic, balancing the high performance of closed models like GPT-4o with the flexibility, lower cost, and transparency of open models such as Llama-3." (Bougie and Watanabe, 2024, p. 18, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 18
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 18, Discussion, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-clm-C-C3-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any|EVD E-F17 · The judge favored its own model family]]
- [[sysrev/dgraph/evidence/EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores|EVD E-F18 · The cutoff hurt the strongest backend]]
- [[sysrev/dgraph/evidence/EVD - Llama-3.1 running GAR through Ollama on an NVIDIA A100 40 GB GPU took about 20 minutes per run, with no runtime|EVD E-F19 · Only one backend had reported timing]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q1 - How well can LLMs review research reports]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - The LLMs may have seen the benchmark papers during training, which could skew their evaluations|CVT V-V3 - The LLMs may have seen the benchmark papers during training, which could skew their evaluations.]]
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
